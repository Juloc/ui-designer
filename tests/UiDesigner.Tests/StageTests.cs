using System.Net;

namespace UiDesigner.Tests;

/// <summary>
/// The designer (the stage, the kit and the live pages) is served only behind the session (SEC-03), with the policy that lets its own script run and its live pages
/// show in frames of its own origin, while the pages of the base keep the strict one (SEC-01, SEC-02). These are the protecting parts; how the stage looks is the
/// walkthrough's and the eye's part (TEST-01, TEST-02).
/// </summary>
public class StageTests
{
    private const string LivePage = "/live/todo/home.html";

    [Theory]
    [InlineData("/")]
    [InlineData("/kit/demo.html")]
    [InlineData(LivePage)]
    [InlineData("/live/todo/assets/missing.css")]
    [InlineData("/compare/variants.css")]
    [InlineData("/live-image/base-start/overview.html")]
    public async Task Nothing_of_the_designer_is_public(string path)
    {
        await using var kit = await AppKit.StartAsync();
        var request = new HttpRequestMessage(HttpMethod.Get, path);
        request.Headers.Add("Accept", "text/html");
        var response = await kit.Client.SendAsync(request);
        // a visitor who opens the address is led to the sign-in, a frame or a script is refused; neither carries a byte of the designer
        Assert.True(response.StatusCode is HttpStatusCode.SeeOther or HttpStatusCode.Unauthorized, $"{path}: {(int)response.StatusCode}");
        Assert.DoesNotContain("liveframe", await response.Content.ReadAsStringAsync());
        if (path == "/") Assert.Equal("/sign-in?next=%2F", response.Headers.Location?.OriginalString);
    }

    [Fact]
    public async Task The_image_copy_of_a_capture_is_served_under_live_image_to_a_signed_in_person_only()
    {
        await using var kit = await AppKit.StartAsync();
        var member = await kit.AddPersonAsync("Test Member", "member");
        var page = await kit.Client.SendAsync(kit.Get("/live-image/todo/home.html", member.Token));
        Assert.Equal(HttpStatusCode.OK, page.StatusCode);
        Assert.Equal(HttpStatusCode.NotFound, (await kit.Client.SendAsync(kit.Get("/live-image/todo/nothing.html", member.Token))).StatusCode);
        Assert.Equal(HttpStatusCode.NotFound, (await kit.Client.SendAsync(kit.Get("/live-image/a/..%2f..%2findex.html", member.Token))).StatusCode);
    }

    [Fact]
    public async Task A_signed_in_person_gets_the_stage_and_a_live_page_with_the_policy_of_the_designer()
    {
        await using var kit = await AppKit.StartAsync();
        var member = await kit.AddPersonAsync("Test Member", "member");

        var stage = await kit.Client.SendAsync(kit.Get("/", member.Token));
        Assert.Equal(HttpStatusCode.OK, stage.StatusCode);
        Assert.StartsWith("text/html", stage.Content.Headers.ContentType?.ToString());
        var html = await stage.Content.ReadAsStringAsync();
        Assert.Contains("liveframe", html);                // the stage's script, which shows the live pages in two frames
        Assert.Contains("\"todo\"", html);                 // the data of the apps is in it
        var csp = stage.Headers.GetValues("Content-Security-Policy").Single();
        // the whole documented exception (docs/DECISIONS.md, StageFiles.Csp), each directive as it is written
        var directives = csp.Split(';', StringSplitOptions.TrimEntries | StringSplitOptions.RemoveEmptyEntries).ToDictionary(d => d.Split(' ')[0], d => d);
        Assert.Equal("script-src 'self' 'unsafe-inline'", directives["script-src"]);
        Assert.Equal("style-src 'self' 'unsafe-inline'", directives["style-src"]);
        Assert.Equal("form-action 'none'", directives["form-action"]);
        Assert.Equal("object-src 'none'", directives["object-src"]);
        Assert.Equal("base-uri 'none'", directives["base-uri"]);
        Assert.Equal("frame-src 'self'", directives["frame-src"]);
        Assert.Equal("frame-ancestors 'self'", directives["frame-ancestors"]);
        Assert.Equal("default-src 'self'", directives["default-src"]);
        Assert.DoesNotContain("http:", csp);   // no foreign origin anywhere in it (also covers https:)
        Assert.DoesNotContain("//", csp);
        Assert.DoesNotContain("*", csp);
        Assert.Equal(2, directives.Values.Count(d => d.Contains("unsafe-inline")));   // only script-src and style-src
        Assert.Equal("SAMEORIGIN", stage.Headers.GetValues("X-Frame-Options").Single());
        var cache = stage.Headers.GetValues("Cache-Control").Single();
        Assert.True(cache.Contains("private") && cache.Contains("no-cache"), cache);

        // a live frame: the page, the kit and font it asks for, from the same origin
        var live = await kit.Client.SendAsync(kit.Get(LivePage, member.Token));
        Assert.Equal(HttpStatusCode.OK, live.StatusCode);
        var page = await live.Content.ReadAsStringAsync();
        Assert.Contains("<html", page);
        var etag = live.Headers.ETag!.ToString();
        var again = kit.Get(LivePage, member.Token);
        again.Headers.Add("If-None-Match", etag);
        Assert.Equal(HttpStatusCode.NotModified, (await kit.Client.SendAsync(again)).StatusCode);

        var kitCss = await kit.Client.SendAsync(kit.Get("/kit/kit.css", member.Token));
        Assert.Equal(HttpStatusCode.OK, kitCss.StatusCode);
        Assert.StartsWith("text/css", kitCss.Content.Headers.ContentType?.ToString());

        // the comparison view's one css file, scoped by the attribute the stage sets
        var variants = await kit.Client.SendAsync(kit.Get("/compare/variants.css", member.Token));
        Assert.Equal(HttpStatusCode.OK, variants.StatusCode);
        Assert.StartsWith("text/css", variants.Content.Headers.ContentType?.ToString());
        Assert.Contains("html[data-variant", await variants.Content.ReadAsStringAsync());
    }

    [Fact]
    public async Task The_pages_of_the_base_keep_the_strict_policy()
    {
        await using var kit = await AppKit.StartAsync();
        var admin = await kit.AddPersonAsync("Test Admin", "admin");
        var settings = await kit.Client.SendAsync(kit.Get("/settings", admin.Token));
        Assert.Equal(HttpStatusCode.OK, settings.StatusCode);
        var csp = settings.Headers.GetValues("Content-Security-Policy").Single();
        Assert.DoesNotContain("unsafe-inline", csp);
        Assert.Contains("frame-ancestors 'none'", csp);
        Assert.Equal("DENY", settings.Headers.GetValues("X-Frame-Options").Single());
    }

    [Theory]
    [InlineData("/")]
    [InlineData("/kit/kit.css")]
    [InlineData(LivePage)]
    public async Task A_signed_in_person_without_the_right_to_see_the_designer_is_refused(string path)
    {
        await using var kit = await AppKit.StartAsync();
        var nobody = await kit.AddPersonAsync("Test Nobody", "nobody");   // a role the app does not define: no permission at all
        var response = await kit.Client.SendAsync(kit.Get(path, nobody.Token));
        Assert.Equal(HttpStatusCode.Forbidden, response.StatusCode);
        Assert.DoesNotContain("liveframe", await response.Content.ReadAsStringAsync());
    }

    [Theory]
    // the test client collapses "/live/../x" and "/live/%2e%2e/x" before it sends, so those never reach the guard; these reach StageFiles.Find
    [InlineData("/live/a/..%2f..%2findex.html")]
    [InlineData("/kit/%2e%2e%2findex.html")]
    [InlineData("/kit/..%2findex.html")]
    [InlineData("/kit/..%5cindex.html")]
    [InlineData("/kit/a%5cb.css")]
    // "/kit/kit.css%00.png" is not here: the server refuses a null character in the path before the app sees it (the guard keeps its own check)
    [InlineData("/live/todo")]
    [InlineData("/live/todo/")]
    [InlineData("/live/nothing-here.html")]
    [InlineData("/kit/.hidden")]
    public async Task Only_files_of_the_designer_are_served(string path)
    {
        await using var kit = await AppKit.StartAsync();
        var admin = await kit.AddPersonAsync("Test Admin", "admin");
        var response = await kit.Client.SendAsync(kit.Get(path, admin.Token));
        Assert.True(response.StatusCode is HttpStatusCode.NotFound or HttpStatusCode.BadRequest, $"{path}: {(int)response.StatusCode}");
        Assert.DoesNotContain("liveframe", await response.Content.ReadAsStringAsync());
    }
}
