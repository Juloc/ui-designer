using Base.Core;
using Base.Service;
using Base.Web;
using Microsoft.AspNetCore.StaticFiles;

namespace UiDesigner.Stage;

/// <summary>
/// The designer itself: the built stage (<c>/</c>), the kit (<c>/kit/...</c>) and the live pages (<c>/live/...</c>), files made at build time by <c>designer/src/build.py</c> and
/// copied beside the app in <c>stage/</c>. Not one of them is public: every request needs a session and the permission <see cref="Permission"/>, asked the way a page asks it
/// (SEC-03); a visitor without a session is led to the sign-in, a script or a frame is refused with 401.
/// <para>
/// One deliberate exception to SEC-02, for these files only: the stage is one page with its script and styles written into it and it shows the live pages in frames of its own
/// origin, so its answers carry <see cref="Csp"/> (inline script and style, frames of this origin) and <c>SAMEORIGIN</c> instead of the base's strict policy. The files are the
/// designer's own, made at build time, never made from what a person or a server sends; every page of the base keeps the strict policy.
/// </para>
/// </summary>
public static class StageFiles
{
    /// <summary>The right to see the designer. The role "admin" holds every permission; the role "member" has this one.</summary>
    public const string Permission = "stage.read";

    private const string Csp = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; "
                             + "frame-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'self'; form-action 'none'";

    private static readonly FileExtensionContentTypeProvider Types = new();

    /// <summary>Maps the stage and its three folders. <paramref name="root"/> is the folder the build put the files in.</summary>
    public static void MapStage(this IEndpointRouteBuilder app, string root)
    {
        root = Path.GetFullPath(root);
        app.MapGet("/", (HttpContext ctx) => Serve(ctx, root, "index.html")).ExcludeFromDescription();
        app.MapGet("/kit/{**path}", (HttpContext ctx, string path) => Serve(ctx, root, "kit/" + path)).ExcludeFromDescription();
        app.MapGet("/live/{**path}", (HttpContext ctx, string path) => Serve(ctx, root, "live/" + path)).ExcludeFromDescription();
        app.MapGet("/live-image/{**path}", (HttpContext ctx, string path) => Serve(ctx, root, "live-image/" + path)).ExcludeFromDescription();   // the capture the image carries, apart from the newest one in the data volume ("Alt" on the stage)
        app.MapGet("/compare/{**path}", (HttpContext ctx, string path) => Serve(ctx, root, "compare/" + path)).ExcludeFromDescription();   // the comparison view's one css file
    }

    private static async Task Serve(HttpContext ctx, string root, string relative)
    {
        var request = ctx.Request;
        SecurityHeaders.Apply(ctx);
        var scope = ctx.RequestServices.GetRequiredService<RequestScope>();
        scope.Enter();
        var app = ctx.RequestServices.GetRequiredService<AppId>();
        // the session of a window of the desk counts too, and a renewed one goes back to the browser (as in the base's own doors)
        var cookie = Cookies.ReadSession(app, request);
        var caller = await scope.ResolveCallerAsync(cookie.Value, ctx.RequestAborted);
        if (scope.NewSessionToken is { } fresh) Cookies.WriteSession(ctx.Response, request, app, fresh, cookie.Framed);
        if (caller is null)
        {
            // a person who opens the address goes to the sign-in and comes back; a frame or a script only gets the refusal
            if (relative == "index.html" && request.Headers.Accept.ToString().Contains("text/html", StringComparison.Ordinal))
            {
                ctx.Response.StatusCode = StatusCodes.Status303SeeOther;
                ctx.Response.Headers.Location = "/sign-in?next=" + Uri.EscapeDataString("/");
                ctx.Response.Headers.CacheControl = "no-store";
            }
            else await HttpErrors.WriteAsync(ctx, Error.Unauthorized());
            return;
        }
        if (!scope.Allows(Permission)) { await HttpErrors.WriteAsync(ctx, Error.Forbidden()); return; }

        // the capture of "Basis" is one whole folder: the newest one in the data volume when there is one (its own pages and assets, never mixed with the image's), else the image's own copy
        var imageOnly = relative.StartsWith("live-image/", StringComparison.Ordinal);
        if (imageOnly) relative = "live/" + relative["live-image/".Length..];
        var captures = ctx.RequestServices.GetService<UiDesigner.Capture.CaptureStore>();
        var file = !imageOnly && captures is not null && relative.StartsWith(UiDesigner.Capture.CaptureStore.Prefix, StringComparison.Ordinal) && captures.HasCurrent ? captures.Find(relative) : Find(root, relative);
        if (file is null) { await HttpErrors.WriteAsync(ctx, Error.NotFound()); return; }
        var response = ctx.Response;
        response.Headers.ContentSecurityPolicy = Csp;
        response.Headers.XFrameOptions = "SAMEORIGIN";
        response.Headers.CacheControl = "private, no-cache";
        var type = Types.TryGetContentType(file.Name, out var known) ? known : "application/octet-stream";
        response.ContentType = type.StartsWith("text/", StringComparison.Ordinal) || type is "application/javascript" or "application/json" or "image/svg+xml" ? type + "; charset=utf-8" : type;
        var etag = "\"" + file.LastWriteTimeUtc.Ticks.ToString("x") + "-" + file.Length.ToString("x") + "\"";
        response.Headers.ETag = etag;
        if (request.Headers.IfNoneMatch == etag) { response.StatusCode = StatusCodes.Status304NotModified; return; }
        response.ContentLength = file.Length;
        await response.SendFileAsync(file.FullName, ctx.RequestAborted);
    }

    /// <summary>The file for a relative address, only inside <paramref name="root"/>: no dot segments, no back slash, no hidden file, no folder.</summary>
    private static FileInfo? Find(string root, string relative)
    {
        if (relative.Contains('\\') || relative.Contains('\0') || relative.Split('/').Any(s => s.Length == 0 || s.StartsWith('.'))) return null;
        var full = Path.GetFullPath(Path.Combine(root, relative));
        if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal)) return null;
        var file = new FileInfo(full);
        return file.Exists ? file : null;
    }
}
