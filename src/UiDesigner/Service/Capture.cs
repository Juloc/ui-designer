using Base.Core;
using Base.Service;
using UiDesigner.Capture;

namespace UiDesigner.Service;

/// <summary>The permission to renew the capture and to set its token: the role "admin" holds it (it holds every permission); nobody else is given it.</summary>
public static class CapturePermission
{
    public const string Renew = "stage.recapture";
}

public sealed record BranchInput(string? Branch);
public sealed record TokenInput(string? Token);

/// <summary>What the stage button "Neu einlesen" asks: the state of the one capture job, the newest capture and whether a token is set. Read-only; the token is never part of the answer.</summary>
[ServiceEndpoint("GET", "/api/v1/capture")]
[NoTool("the stage's own button; no tool of an AI")]
public sealed class ReadCapture(CaptureJob job) : Service<None, CaptureStatus>
{
    public override ServiceInfo Info => new(Op.Execute, UiDesigner.Stage.StageFiles.Permission);

    protected override ValueTask<Result<CaptureStatus>> Run(Call<None> c) => ValueTask.FromResult<Result<CaptureStatus>>(job.Status());
}

/// <summary>Presses "Neu einlesen": starts the capture of a base branch (default <c>dev</c>) on GitHub Actions. One job at a time.</summary>
[ServiceEndpoint("POST", "/api/v1/capture")]
[NoTool("the stage's own button; no tool of an AI")]
public sealed class StartCapture(CaptureJob job) : Service<BranchInput, None>
{
    public override ServiceInfo Info => new(Op.Execute, CapturePermission.Renew);

    protected override ValueTask<Result<None>> Run(Call<BranchInput> c)
    {
        var branch = string.IsNullOrWhiteSpace(c.In.Branch) ? "dev" : c.In.Branch.Trim();
        return ValueTask.FromResult<Result<None>>(job.Start(branch) switch
        {
            null => new None(),
            "capture.busy" => Error.Conflict("capture.busy", "A capture is already running."),
            var code => Error.Invalid(code, "The capture cannot start."),
        });
    }
}

/// <summary>Stores the GitHub token the capture needs (a fine-grained token for this repository, Actions read and write) in a file of the data volume. Never shown again.</summary>
[ServiceEndpoint("PUT", "/api/v1/capture/token")]
[NoTool("a secret is never handed to an AI")]
public sealed class SetCaptureToken(CaptureStore store) : Service<TokenInput, None>
{
    public override ServiceInfo Info => new(Op.Execute, CapturePermission.Renew) { Danger = Danger.Dangerous, Secret = true };

    protected override Error? Validate(TokenInput input) => CaptureStore.TokenOk(input.Token?.Trim()) ? null : Error.Invalid("capture.bad_token", "That is not a GitHub token.");

    protected override ValueTask<Result<None>> Run(Call<TokenInput> c)
    {
        store.WriteToken(c.In.Token!.Trim());
        return ValueTask.FromResult<Result<None>>(new None());
    }
}
