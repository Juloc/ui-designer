using Base.Service;
using Base.Ui;
using Base.Web.Pages;

namespace UiDesigner.Stage;

/// <summary>
/// The settings of the designer: the base's appearance card (light or dark, the person's own colour, the language), which posts to the base's own address and leads back here.
/// The account, the devices, the people and the installation are pages of the base. Any signed-in person may change their own settings, whatever the role.
/// </summary>
[Page("/settings", Permissions.Session)]
public sealed class SettingsPage : Page
{
    private Caller _caller = null!;

    public override ValueTask Load(PageContext c)
    {
        _caller = c.Caller!;
        return ValueTask.CompletedTask;
    }

    public override void Define(PageBody page)
    {
        page.Title("settings.title").Layout("columns");
        page.Add(AppearanceCard.For(_caller, Form, "/settings"));
    }
}
