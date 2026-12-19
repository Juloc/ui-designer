using Base.Accounts;
using Base.Core;
using Base.Service;
using Base.Ui;
using Base.Web;
using Microsoft.Extensions.DependencyInjection.Extensions;
using UiDesigner.Capture;
using UiDesigner.Stage;

namespace UiDesigner;

/// <summary>
/// The designer as an app of the family (owner's decision 2026-12-03): the base's sign-in, account, people and settings pages, and behind them the designer itself, the stage with every
/// screen of every app (<see cref="StageFiles"/>). It keeps no data of its own: the app has no tables, no services and no rows.
/// </summary>
public static class UiDesignerHost
{
    public const string AppIdValue = "ui-designer";

    /// <summary>The app's definition. The roles and their permissions are the one table of SEC-03; the role "admin" holds every permission and names none.</summary>
    public static BaseAppOptions Options => new(AppIdValue, "UI Designer", typeof(UiDesignerHost).Assembly)
    {
        Description = new Localized("The look of the app family: every part and every screen of every app, on the phone and on the computer.", "Das Aussehen der App-Familie: jedes Teil und jede Seite jeder App, auf dem Handy und am Computer."),
        Icon = "grid",
        // the menu: the stage, and the settings at the foot (and in the person menu)
        Places =
        [
            new("/", "nav.stage", "grid", StageFiles.Permission),
            new("/settings", "settings.title", "sliders", Permissions.Session, Foot: true),
        ],
        Roles =
        [
            new(Roles.Admin, new Localized("Administrator", "Administration")),
            new("member", new Localized("Member", "Mitglied"), [StageFiles.Permission]),
        ],
    };

    /// <summary>Makes the app. The connection string comes from the setting BASE_DB. <paramref name="configure"/> lets a test change the host (for example the test server).</summary>
    public static WebApplication Build(string[] args, Action<WebApplicationBuilder>? configure = null)
    {
        var builder = WebApplication.CreateSlimBuilder(args);
        configure?.Invoke(builder);
        builder.AddBase(Options);
        // the live capture of the base's StartApp ("Neu einlesen"): kept in the data volume, made on GitHub Actions (docs/HOW.md)
        var captureRoot = Path.Combine(builder.Configuration["BASE_DATA"] ?? "data", "capture");
        builder.Services.AddSingleton(new CaptureStore(captureRoot));
        builder.Services.TryAddSingleton<ICaptureSource>(sp => new GitHubCaptureSource(sp.GetRequiredService<CaptureStore>()));
        builder.Services.AddSingleton<CaptureJob>();
        builder.Services.AddHostedService<UiDesigner.Workers.CaptureWatcher>();   // looks at the base branch every two minutes and starts a capture when it moved
        var app = builder.Build();
        app.UseBase();
        app.MapBase();
        // the designer: the files the build put beside the app (stage/), behind the session
        app.MapStage(Path.Combine(AppContext.BaseDirectory, "stage"));
        return app;
    }

    /// <summary>Brings the schema up to date, writes the setup code to the log while there is no account, then starts.</summary>
    public static async Task StartAsync(WebApplication app)
    {
        await app.StartBaseAsync();
        await app.StartAsync();
    }
}

public static class UiDesignerProgram
{
    public static async Task Main(string[] args)
    {
        var app = UiDesignerHost.Build(args);
        await UiDesignerHost.StartAsync(app);
        await app.WaitForShutdownAsync();
    }
}
