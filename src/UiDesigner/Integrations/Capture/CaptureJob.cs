namespace UiDesigner.Capture;

/// <summary>Where the capture runs: asks the workflow to make it, follows it and hands over the zip. The real one talks to GitHub; a test brings its own.</summary>
public interface ICaptureSource
{
    /// <summary>Starts the capture of <paramref name="branch"/>; <paramref name="job"/> is a random word the run carries so it can be found again. Returns null or a failure code.</summary>
    Task<string?> StartAsync(string branch, string job, CancellationToken ct);

    /// <summary>The run of <paramref name="job"/>: not found yet, running, failed (code) or finished with the id of its artifact.</summary>
    Task<RunState> PollAsync(string job, CancellationToken ct);

    Task<Stream?> DownloadAsync(long artifact, CancellationToken ct);

    /// <summary>The commit (full hash) at the head of the base's <paramref name="branch"/>, or null when it cannot be read (no such branch, GitHub refused).</summary>
    Task<string?> HeadAsync(string branch, CancellationToken ct);
}

public enum RunPhase { NotFound, Running, Failed, Done }

public sealed record RunState(RunPhase Phase, long Artifact = 0, string? Error = null);

/// <summary>What the stage shows: one job at a time, the step in words, the newest capture, and whether a token is there.</summary>
public sealed record CaptureStatus(string State, string? Step, string? Branch, string? Error, CaptureInfo? Current, bool TokenSet, DateTimeOffset? Started, bool Auto = false);

/// <summary>
/// The one capture job. Steps: <c>start</c> (ask the workflow), <c>wait</c> (it builds the base's StartApp on a throwaway database and takes the pages), <c>download</c>, <c>install</c>. A second press while one runs is refused.
/// The old capture stays until the new one is installed whole; a failed job leaves it alone (CaptureStore.Install).
/// </summary>
public sealed class CaptureJob(CaptureStore store, ICaptureSource source, Func<TimeSpan, CancellationToken, Task>? delay = null, TimeSpan? poll = null, TimeSpan? limit = null, TimeProvider? clock = null)
{
    private readonly object _lock = new();
    private readonly Func<TimeSpan, CancellationToken, Task> _delay = delay ?? Task.Delay;
    private readonly TimeSpan _poll = poll ?? TimeSpan.FromSeconds(3), _limit = limit ?? TimeSpan.FromMinutes(15);
    private string _state = "idle";
    private string? _step, _branch, _error;
    private DateTimeOffset? _started;
    private bool _auto;
    private string? _lastTried;
    private Task _running = Task.CompletedTask;

    public CaptureStatus Status()
    {
        lock (_lock) return new(_state, _step, _branch, _error, store.Info(), store.HasToken, _started, _auto);
    }

    /// <summary>Starts a job in the background. Returns a failure code (<c>capture.busy</c>, <c>capture.no_token</c>, <c>capture.bad_branch</c>) or null.</summary>
    public string? Start(string branch) => Start(branch, false);

    private string? Start(string branch, bool auto)
    {
        if (!CaptureStore.BranchOk(branch)) return "capture.bad_branch";
        if (!store.HasToken) return "capture.no_token";
        lock (_lock)
        {
            if (_state == "running") return "capture.busy";
            _state = "running"; _step = "start"; _branch = branch; _error = null; _auto = auto; _started = (clock ?? TimeProvider.System).GetUtcNow();
            _running = Task.Run(() => RunAsync(branch));
        }
        return null;
    }

    /// <summary>
    /// The watch: looks at the head of the branch of the newest capture (<c>dev</c> when there is none) and starts a capture by itself when the head is not the commit of that capture.
    /// Does nothing while a job runs or without a token. A head that was tried is not tried again until it changes, so a failing build does not loop. Returns true when it started one.
    /// </summary>
    public async Task<bool> CheckAsync(CancellationToken ct)
    {
        if (!store.HasToken) return false;
        lock (_lock) if (_state == "running") return false;
        var info = store.Info();
        var branch = CaptureStore.BranchOk(info?.Branch) ? info!.Branch! : "dev";
        string? head;
        try { head = await source.HeadAsync(branch, ct); }
        catch (Exception e) when (e is HttpRequestException or IOException or OperationCanceledException or System.Text.Json.JsonException) { return false; }
        if (head is not { Length: >= 7 }) return false;
        if (info?.Commit is { Length: >= 7 } have && head.StartsWith(have, StringComparison.OrdinalIgnoreCase)) return false;
        lock (_lock)
        {
            if (_lastTried == head) return false;
            _lastTried = head;
        }
        return Start(branch, true) is null;
    }

    /// <summary>Waits for the running job (tests).</summary>
    public Task Idle() { lock (_lock) return _running; }

    private void Step(string step) { lock (_lock) _step = step; }

    private void End(string state, string? error)
    {
        lock (_lock)
        {
            _state = state; _step = null; _error = error;
            if (error is "capture.timeout" or "capture.unreachable" or "capture.start_failed") _lastTried = null;   // a hiccup: the next look may try again
        }
    }

    private async Task RunAsync(string branch)
    {
        try
        {
            var job = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(6)).ToLowerInvariant();
            using var cts = new CancellationTokenSource(_limit);
            var ct = cts.Token;
            if (await source.StartAsync(branch, job, ct) is { } started) { End("failed", started); return; }
            Step("wait");
            RunState run;
            while (true)
            {
                await _delay(_poll, ct);
                run = await source.PollAsync(job, ct);
                if (run.Phase == RunPhase.Failed) { End("failed", run.Error ?? "capture.run_failed"); return; }
                if (run.Phase == RunPhase.Done) break;
            }
            Step("download");
            await using var zip = await source.DownloadAsync(run.Artifact, ct);
            if (zip is null) { End("failed", "capture.no_artifact"); return; }
            Step("install");
            using var buffered = new MemoryStream();
            await zip.CopyToAsync(buffered, ct);
            buffered.Position = 0;
            var bad = store.Install(buffered);
            End(bad is null ? "done" : "failed", bad);
        }
        catch (OperationCanceledException) { End("failed", "capture.timeout"); }
        catch (Exception e) when (e is HttpRequestException or IOException) { End("failed", "capture.unreachable"); }
    }
}
