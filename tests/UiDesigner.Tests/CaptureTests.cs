using System.IO.Compression;
using System.Text;
using UiDesigner.Capture;

namespace UiDesigner.Tests;

/// <summary>The logic of "Neu einlesen": the store (what is installed, what is refused, the old capture stays) and the one job. No network, no database: the source is a fake.</summary>
public sealed class CaptureTests : IDisposable
{
    private readonly string _root = Path.Combine(Path.GetTempPath(), "uid-cap-" + Guid.NewGuid().ToString("N"));

    public void Dispose() { if (Directory.Exists(_root)) Directory.Delete(_root, true); }

    private static MemoryStream Zip(Func<string, bool>? skip = null, string commit = "abc1234", Action<ZipArchive>? extra = null)
    {
        var ms = new MemoryStream();
        using (var z = new ZipArchive(ms, ZipArchiveMode.Create, true))
        {
            void Add(string name, string text) { if (skip?.Invoke(name) == true) return; using var w = new StreamWriter(z.CreateEntry(name).Open(), new UTF8Encoding(false)); w.Write(text); }
            foreach (var p in CaptureStore.RequiredPages) Add(p + ".html", "<html><link href=\"assets/app.css\">" + new string('x', 2100) + "</html>");
            Add("assets/app.css", "a{}");
            Add("provenance.json", "{\"branch\":\"feat/x\",\"appCommit\":\"" + commit + "\",\"capturedAt\":\"2026-12-19T10:00Z\"}");
            extra?.Invoke(z);
        }
        ms.Position = 0;
        return ms;
    }

    private CaptureStore Store(bool token = true) { var s = new CaptureStore(_root); if (token) s.WriteToken("github_pat_" + new string('a', 30)); return s; }

    [Fact]
    public void A_whole_capture_is_installed_and_served_from_the_volume()
    {
        var store = Store();
        Assert.Null(store.Find("live/base-start/overview.html"));
        Assert.False(store.HasCurrent);
        Assert.Null(store.Install(Zip()));
        Assert.True(store.HasCurrent);
        Assert.NotNull(store.Find("live/base-start/overview.html"));
        Assert.NotNull(store.Find("live/base-start/assets/app.css"));
        Assert.Equal("abc1234", store.Info()?.Commit);
        Assert.Null(store.Find("live/todo/home.html"));
    }

    [Fact]
    public void An_incomplete_capture_is_refused_and_the_old_one_stays()
    {
        var store = Store();
        Assert.Null(store.Install(Zip(commit: "old0000")));
        Assert.Equal("capture.incomplete", store.Install(Zip(skip: n => n == "timeline.html", commit: "new1111")));
        Assert.Equal("capture.incomplete", store.Install(Zip(skip: n => n == "assets/app.css", commit: "new2222")));
        Assert.Equal("capture.incomplete", store.Install(Zip(skip: n => n == "provenance.json", commit: "new3333")));
        Assert.Equal("old0000", store.Info()?.Commit);
        Assert.DoesNotContain(Directory.GetDirectories(_root), d => Path.GetFileName(d).StartsWith("incoming-"));
        Assert.Null(store.Install(Zip(commit: "new4444")));
        Assert.Equal("new4444", store.Info()?.Commit);
    }

    [Theory]
    [InlineData("../evil.html")]
    [InlineData("assets/../../evil.html")]
    [InlineData("/abs.html")]
    [InlineData(".hidden")]
    public void A_zip_with_a_name_that_leaves_the_folder_is_refused(string name)
    {
        var store = Store();
        Assert.Equal("capture.bad_zip", store.Install(Zip(extra: z => { using var w = new StreamWriter(z.CreateEntry(name).Open()); w.Write("x"); })));
        Assert.Null(store.Info());
        Assert.False(File.Exists(Path.Combine(Path.GetDirectoryName(_root)!, "evil.html")));
    }

    [Fact]
    public void Garbage_is_not_a_capture() => Assert.Equal("capture.bad_zip", Store().Install(new MemoryStream(Encoding.UTF8.GetBytes("not a zip"))));

    [Theory]
    [InlineData("dev", true)]
    [InlineData("feat/look-pages", true)]
    [InlineData("release-1.2", true)]
    [InlineData("", false)]
    [InlineData("-x", false)]
    [InlineData("a..b", false)]
    [InlineData("a b", false)]
    [InlineData("a;rm", false)]
    [InlineData("a$(x)", false)]
    [InlineData("a//b", false)]
    [InlineData("x/", false)]
    public void Only_a_plain_branch_name_goes_to_the_workflow(string branch, bool ok) => Assert.Equal(ok, CaptureStore.BranchOk(branch));

    [Fact]
    public void The_token_is_kept_in_a_file_with_owner_rights_only_and_checked_by_shape()
    {
        var store = Store(token: false);
        Assert.False(store.HasToken);
        Assert.False(CaptureStore.TokenOk("short"));
        Assert.False(CaptureStore.TokenOk(new string('a', 30) + " x"));
        store.WriteToken("github_pat_" + new string('b', 30));
        Assert.True(store.HasToken);
        if (!OperatingSystem.IsWindows()) Assert.Equal(UnixFileMode.UserRead | UnixFileMode.UserWrite, File.GetUnixFileMode(Path.Combine(_root, "github-token")));
    }

    private sealed class FakeSource(Func<int, RunState> poll, Func<MemoryStream?>? zip = null, string? startError = null) : ICaptureSource
    {
        public string? Branch, Head; public int Polls, Starts;
        public Task<string?> StartAsync(string branch, string job, CancellationToken ct) { Branch = branch; Starts++; return Task.FromResult(startError); }
        public Task<RunState> PollAsync(string job, CancellationToken ct) => Task.FromResult(poll(++Polls));
        public Task<Stream?> DownloadAsync(long artifact, CancellationToken ct) => Task.FromResult<Stream?>((zip ?? (() => Zip()))());
        public Task<string?> HeadAsync(string branch, CancellationToken ct) { HeadBranch = branch; return Task.FromResult(Head); }
        public string? HeadBranch;
    }

    private static CaptureJob Job(CaptureStore store, ICaptureSource source, TimeSpan? limit = null) => new(store, source, (_, ct) => Task.CompletedTask, TimeSpan.Zero, limit);

    [Fact]
    public async Task A_job_runs_through_waits_for_the_run_and_installs()
    {
        var store = Store();
        var source = new FakeSource(n => n < 3 ? new(RunPhase.NotFound) : n < 5 ? new(RunPhase.Running) : new(RunPhase.Done, 7));
        var job = Job(store, source);
        Assert.Null(job.Start("feat/look-pages"));
        await job.Idle();
        var s = job.Status();
        Assert.Equal("done", s.State);
        Assert.Equal("feat/look-pages", source.Branch);
        Assert.Equal("abc1234", s.Current?.Commit);
        Assert.Equal(5, source.Polls);
    }

    [Fact]
    public async Task A_second_press_while_one_runs_is_refused_and_a_missing_token_or_bad_branch_never_starts()
    {
        var gate = new TaskCompletionSource();
        var store = Store();
        var job = new CaptureJob(store, new FakeSource(_ => new(RunPhase.Done, 1)), (_, ct) => gate.Task, TimeSpan.Zero);
        Assert.Null(job.Start("dev"));
        Assert.Equal("capture.busy", job.Start("dev"));
        gate.SetResult();
        await job.Idle();
        Assert.Equal("capture.bad_branch", job.Start("a b"));
        Assert.Equal("capture.no_token", Job(new CaptureStore(Path.Combine(_root, "none")), new FakeSource(_ => new(RunPhase.NotFound))).Start("dev"));
    }

    [Fact]
    public async Task A_failed_run_a_bad_zip_and_a_timeout_leave_the_old_capture_alone()
    {
        var store = Store();
        Assert.Null(store.Install(Zip(commit: "keep000")));

        var failed = Job(store, new FakeSource(_ => new(RunPhase.Failed, Error: "capture.run_failed")));
        failed.Start("dev"); await failed.Idle();
        Assert.Equal(("failed", "capture.run_failed"), (failed.Status().State, failed.Status().Error));

        var broken = Job(store, new FakeSource(_ => new(RunPhase.Done, 1), () => new MemoryStream(Encoding.UTF8.GetBytes("nope"))));
        broken.Start("dev"); await broken.Idle();
        Assert.Equal("capture.bad_zip", broken.Status().Error);

        var incomplete = Job(store, new FakeSource(_ => new(RunPhase.Done, 1), () => Zip(skip: n => n == "new.html")));
        incomplete.Start("dev"); await incomplete.Idle();
        Assert.Equal("capture.incomplete", incomplete.Status().Error);

        var never = new CaptureJob(store, new FakeSource(_ => new(RunPhase.Running)), async (_, ct) => await Task.Delay(5, ct), TimeSpan.Zero, TimeSpan.FromMilliseconds(80));
        never.Start("dev"); await never.Idle();
        Assert.Equal("capture.timeout", never.Status().Error);

        Assert.Equal("keep000", store.Info()?.Commit);
        var again = Job(store, new FakeSource(_ => new(RunPhase.Done, 1)));
        Assert.Null(again.Start("dev"));   // after a failure the next press works
        await again.Idle();
        Assert.Equal("done", again.Status().State);
    }

    [Fact]
    public async Task A_refusal_at_the_start_is_shown_as_its_code()
    {
        var job = Job(Store(), new FakeSource(_ => new(RunPhase.NotFound), startError: "capture.token_refused"));
        job.Start("dev"); await job.Idle();
        Assert.Equal("capture.token_refused", job.Status().Error);
    }

    [Fact]
    public async Task The_watch_starts_a_capture_only_when_the_head_moved_and_never_loops_on_a_failing_one()
    {
        var store = Store();
        Assert.Null(store.Install(Zip(commit: "abc1234")));   // branch feat/x
        var source = new FakeSource(_ => new(RunPhase.Done, 1), () => Zip(commit: "def5678")) { Head = "abc1234" + new string('0', 33) };
        var job = Job(store, source);
        Assert.False(await job.CheckAsync(default));          // same commit: nothing to do
        Assert.Equal("feat/x", source.HeadBranch);            // it watches the branch of the capture
        Assert.Equal(0, source.Starts);

        source.Head = "def5678" + new string('0', 33);
        Assert.True(await job.CheckAsync(default));
        Assert.True(job.Status().Auto);
        await job.Idle();
        Assert.Equal("done", job.Status().State);
        Assert.Equal("def5678", job.Status().Current?.Commit);
        Assert.False(await job.CheckAsync(default));          // the new capture is the head

        var bad = new FakeSource(_ => new(RunPhase.Failed, Error: "capture.run_failed")) { Head = "9999999" + new string('0', 33) };
        var failing = Job(store, bad);
        Assert.True(await failing.CheckAsync(default)); await failing.Idle();
        Assert.False(await failing.CheckAsync(default));      // the same head is not tried again
        Assert.Equal(1, bad.Starts);
        bad.Head = "8888888" + new string('0', 33);
        Assert.True(await failing.CheckAsync(default));       // a new head is
        await failing.Idle();
    }

    [Fact]
    public async Task The_watch_does_nothing_without_a_token_or_a_readable_head_or_while_a_job_runs()
    {
        var noToken = Job(new CaptureStore(Path.Combine(_root, "none")), new FakeSource(_ => new(RunPhase.Done, 1)) { Head = new string('a', 40) });
        Assert.False(await noToken.CheckAsync(default));
        var unreadable = Job(Store(), new FakeSource(_ => new(RunPhase.Done, 1)) { Head = null });
        Assert.False(await unreadable.CheckAsync(default));
        var gate = new TaskCompletionSource();
        var busy = new CaptureJob(Store(), new FakeSource(_ => new(RunPhase.Done, 1)) { Head = new string('b', 40) }, (_, ct) => gate.Task, TimeSpan.Zero);
        busy.Start("dev");
        Assert.False(await busy.CheckAsync(default));
        gate.SetResult(); await busy.Idle();
    }
}
