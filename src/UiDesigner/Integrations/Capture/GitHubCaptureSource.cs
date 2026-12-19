using System.Net;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;

namespace UiDesigner.Capture;

/// <summary>
/// The capture on GitHub Actions: the workflow <c>capture-base.yml</c> of this repository (<c>workflow_dispatch</c>) builds the base's StartApp of a branch on a throwaway database and uploads the pages as the artifact
/// <c>capture</c>. The app only starts it and downloads the zip, with a fine-grained token (this repository only, Actions: read and write) that the owner put in. It talks to <c>api.github.com</c> only; the artifact's redirect is followed
/// by hand and only to a GitHub storage host over https, and the token is never sent there.
/// </summary>
public sealed class GitHubCaptureSource(CaptureStore store, HttpMessageHandler? handler = null) : ICaptureSource
{
    private const string Repo = "Juloc/ui-designer", BaseRepo = "Juloc/base", Workflow = "capture-base.yml", Ref = "dev", Api = "https://api.github.com";
    private readonly HttpClient _http = new(handler ?? new HttpClientHandler { AllowAutoRedirect = false }) { Timeout = TimeSpan.FromSeconds(60) };

    private HttpRequestMessage Req(HttpMethod m, string path, string accept = "application/vnd.github+json")
    {
        var r = new HttpRequestMessage(m, Api + path);
        r.Headers.Authorization = new AuthenticationHeaderValue("Bearer", store.ReadToken() ?? "");
        r.Headers.Accept.ParseAdd(accept);
        r.Headers.UserAgent.ParseAdd("ui-designer-capture");
        r.Headers.Add("X-GitHub-Api-Version", "2022-11-28");
        return r;
    }

    public async Task<string?> HeadAsync(string branch, CancellationToken ct)
    {
        if (!CaptureStore.BranchOk(branch)) return null;
        using var res = await _http.SendAsync(Req(HttpMethod.Get, $"/repos/{BaseRepo}/commits/{branch}", "application/vnd.github.sha"), ct);
        if (!res.IsSuccessStatusCode) return null;
        var sha = (await res.Content.ReadAsStringAsync(ct)).Trim();
        return sha.Length == 40 && sha.All(Uri.IsHexDigit) ? sha : null;
    }

    public async Task<string?> StartAsync(string branch, string job, CancellationToken ct)
    {
        var r = Req(HttpMethod.Post, $"/repos/{Repo}/actions/workflows/{Workflow}/dispatches");
        r.Content = new StringContent(JsonSerializer.Serialize(new { @ref = Ref, inputs = new { branch, job } }), Encoding.UTF8, "application/json");
        using var res = await _http.SendAsync(r, ct);
        return res.StatusCode switch
        {
            HttpStatusCode.NoContent => null,
            HttpStatusCode.Unauthorized or HttpStatusCode.Forbidden or HttpStatusCode.NotFound => "capture.token_refused",
            _ => "capture.start_failed",
        };
    }

    public async Task<RunState> PollAsync(string job, CancellationToken ct)
    {
        using var list = await _http.SendAsync(Req(HttpMethod.Get, $"/repos/{Repo}/actions/workflows/{Workflow}/runs?event=workflow_dispatch&per_page=20"), ct);
        if (!list.IsSuccessStatusCode) return new(RunPhase.Failed, Error: "capture.token_refused");
        using var doc = JsonDocument.Parse(await list.Content.ReadAsStringAsync(ct));
        foreach (var run in doc.RootElement.GetProperty("workflow_runs").EnumerateArray())
        {
            if (run.GetProperty("display_title").GetString() != "capture " + job) continue;
            if (run.GetProperty("status").GetString() != "completed") return new(RunPhase.Running);
            if (run.GetProperty("conclusion").GetString() != "success") return new(RunPhase.Failed, Error: "capture.run_failed");
            var id = run.GetProperty("id").GetInt64();
            using var arts = await _http.SendAsync(Req(HttpMethod.Get, $"/repos/{Repo}/actions/runs/{id}/artifacts"), ct);
            if (!arts.IsSuccessStatusCode) return new(RunPhase.Failed, Error: "capture.no_artifact");
            using var a = JsonDocument.Parse(await arts.Content.ReadAsStringAsync(ct));
            foreach (var art in a.RootElement.GetProperty("artifacts").EnumerateArray())
                if (art.GetProperty("name").GetString() == "capture" && !art.GetProperty("expired").GetBoolean()) return new(RunPhase.Done, art.GetProperty("id").GetInt64());
            return new(RunPhase.Failed, Error: "capture.no_artifact");
        }
        return new(RunPhase.NotFound);   // the run is not listed yet (a few seconds after the dispatch)
    }

    public async Task<Stream?> DownloadAsync(long artifact, CancellationToken ct)
    {
        using var first = await _http.SendAsync(Req(HttpMethod.Get, $"/repos/{Repo}/actions/artifacts/{artifact}/zip"), ct);
        if (first.StatusCode is not (HttpStatusCode.Found or HttpStatusCode.MovedPermanently or HttpStatusCode.TemporaryRedirect) || first.Headers.Location is not { IsAbsoluteUri: true } to) return null;
        if (to.Scheme != Uri.UriSchemeHttps || !(to.Host.EndsWith(".githubusercontent.com", StringComparison.Ordinal) || to.Host.EndsWith(".blob.core.windows.net", StringComparison.Ordinal))) return null;
        // the storage address carries its own signature: no token goes there
        using var second = new HttpRequestMessage(HttpMethod.Get, to);
        var res = await _http.SendAsync(second, HttpCompletionOption.ResponseHeadersRead, ct);
        if (!res.IsSuccessStatusCode || res.Content.Headers.ContentLength is > 100L * 1024 * 1024) { res.Dispose(); return null; }
        var copy = new MemoryStream();
        await using (var s = await res.Content.ReadAsStreamAsync(ct)) await s.CopyToAsync(copy, ct);
        res.Dispose();
        copy.Position = 0;
        return copy;
    }
}
