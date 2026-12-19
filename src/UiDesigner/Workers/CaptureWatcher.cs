using UiDesigner.Capture;

namespace UiDesigner.Workers;

/// <summary>
/// Keeps the stage's capture of the base current by itself: every two minutes it asks <see cref="CaptureJob.CheckAsync"/> whether the base branch of the newest capture has a newer commit,
/// and the job starts a capture when it has. Without a token it asks nothing of GitHub. The button "Neu einlesen" stays as the manual way.
/// </summary>
public sealed class CaptureWatcher(CaptureJob job, ILogger<CaptureWatcher> log) : BackgroundService
{
    public static readonly TimeSpan Every = TimeSpan.FromMinutes(2);

    protected override async Task ExecuteAsync(CancellationToken stop)
    {
        try
        {
            await Task.Delay(TimeSpan.FromSeconds(20), stop);
            using var timer = new PeriodicTimer(Every);
            do
            {
                try { if (await job.CheckAsync(stop)) log.LogInformation("capture: the base moved, a new capture started"); }
                catch (Exception e) when (e is not OperationCanceledException) { log.LogWarning("capture watch failed: {Type}", e.GetType().Name); }
            }
            while (await timer.WaitForNextTickAsync(stop));
        }
        catch (OperationCanceledException) { }
    }
}
