using System.IO.Compression;
using System.Text.Json;

namespace UiDesigner.Capture;

/// <summary>
/// Where the live captures of the base's StartApp are kept: the data volume (<c>BASE_DATA/capture</c>), never the image. <c>current/</c> is the newest complete capture; a new one is unpacked
/// beside it, checked, and only then swapped in, so the old capture stays until the new one is whole. The stage serves <c>live/base-start/...</c> from <c>current/</c> first and from the image's
/// own copy when there is none. Also holds the GitHub token the owner put in (a file with mode 0600 in the same folder).
/// </summary>
public sealed class CaptureStore(string root)
{
    /// <summary>The pages the stage shows for "Basis" (apps/base.json); a capture without one of them is not installed.</summary>
    public static readonly string[] RequiredPages = ["overview", "items", "timeline", "item", "new", "settings", "account", "appearance"];

    private const long MaxBytes = 80L * 1024 * 1024;
    private const int MaxEntries = 4000;
    private static readonly object Gate = new();

    private string Current => Path.Combine(root, "current");
    private string TokenFile => Path.Combine(root, "github-token");

    /// <summary>The prefix of the stage's addresses that come from here.</summary>
    public const string Prefix = "live/base-start/";

    /// <summary>The file of a stage address (<c>live/base-start/x.html</c>) in the newest capture, or null (then the image's copy answers). Only inside <c>current/</c>, no dot segment, no hidden file.</summary>
    public FileInfo? Find(string relative)
    {
        if (!relative.StartsWith(Prefix, StringComparison.Ordinal)) return null;
        var rest = relative[Prefix.Length..];
        if (rest.Length == 0 || rest.Contains('\\') || rest.Contains('\0') || rest.Split('/').Any(s => s.Length == 0 || s.StartsWith('.'))) return null;
        var full = Path.GetFullPath(Path.Combine(Current, rest));
        if (!full.StartsWith(Path.GetFullPath(Current) + Path.DirectorySeparatorChar, StringComparison.Ordinal)) return null;
        var file = new FileInfo(full);
        return file.Exists ? file : null;
    }

    /// <summary>Whether a whole capture is installed (its <c>provenance.json</c> is there).</summary>
    public bool HasCurrent => File.Exists(Path.Combine(Current, "provenance.json"));

    /// <summary>What the newest capture says about itself (branch, commit, time), or null when there is none.</summary>
    public CaptureInfo? Info()
    {
        try
        {
            var f = Path.Combine(Current, "provenance.json");
            if (!File.Exists(f)) return null;
            using var doc = JsonDocument.Parse(File.ReadAllText(f));
            string? S(string n) => doc.RootElement.TryGetProperty(n, out var v) && v.ValueKind == JsonValueKind.String ? v.GetString() : null;
            return new CaptureInfo(S("branch"), S("appCommit"), S("capturedAt"));
        }
        catch (Exception e) when (e is IOException or JsonException or UnauthorizedAccessException) { return null; }
    }

    /// <summary>
    /// Unpacks a zip into a folder beside <c>current/</c>, checks it (names stay inside, size and count bounded, every required page there, <c>provenance.json</c> readable, every <c>assets/</c> file a page names
    /// there) and swaps it in. Returns null when installed, else the code of the failure. A failed capture leaves <c>current/</c> alone.
    /// </summary>
    public string? Install(Stream zip)
    {
        Directory.CreateDirectory(root);
        var incoming = Path.Combine(root, "incoming-" + Guid.NewGuid().ToString("N"));
        try
        {
            using (var archive = new ZipArchive(zip, ZipArchiveMode.Read))
            {
                if (archive.Entries.Count > MaxEntries) return "capture.too_big";
                long total = 0;
                foreach (var e in archive.Entries)
                {
                    var name = e.FullName;
                    if (name.EndsWith('/')) continue;
                    if (name.Contains('\\') || name.StartsWith('/') || name.Split('/').Any(s => s is "" or "." or ".." || s.StartsWith('.'))) return "capture.bad_zip";
                    total += e.Length;
                    if (total > MaxBytes) return "capture.too_big";
                    var target = Path.GetFullPath(Path.Combine(incoming, name));
                    if (!target.StartsWith(incoming + Path.DirectorySeparatorChar, StringComparison.Ordinal)) return "capture.bad_zip";
                    Directory.CreateDirectory(Path.GetDirectoryName(target)!);
                    e.ExtractToFile(target);
                }
            }
            var bad = Check(incoming);
            if (bad is not null) return bad;
            lock (Gate)
            {
                var old = Path.Combine(root, "old-" + Guid.NewGuid().ToString("N"));
                if (Directory.Exists(Current)) Directory.Move(Current, old);
                Directory.Move(incoming, Current);
                if (Directory.Exists(old)) Directory.Delete(old, true);
            }
            return null;
        }
        catch (Exception e) when (e is InvalidDataException or IOException or UnauthorizedAccessException) { return "capture.bad_zip"; }
        finally { if (Directory.Exists(incoming)) Directory.Delete(incoming, true); }
    }

    private static string? Check(string dir)
    {
        foreach (var p in RequiredPages)
            if (!File.Exists(Path.Combine(dir, p + ".html"))) return "capture.incomplete";
        try { using var _ = JsonDocument.Parse(File.ReadAllText(Path.Combine(dir, "provenance.json"))); }
        catch (Exception e) when (e is IOException or JsonException) { return "capture.incomplete"; }
        foreach (var p in RequiredPages)
        {
            var html = File.ReadAllText(Path.Combine(dir, p + ".html"));
            if (html.Length < 2000) return "capture.incomplete";
            foreach (System.Text.RegularExpressions.Match m in System.Text.RegularExpressions.Regex.Matches(html, "(?:href|src)=\"(assets/[^\"#?]+)"))
                if (!File.Exists(Path.Combine(dir, m.Groups[1].Value))) return "capture.incomplete";
        }
        return null;
    }

    public bool HasToken => ReadToken() is not null;

    public string? ReadToken()
    {
        try { return File.Exists(TokenFile) ? File.ReadAllText(TokenFile).Trim() is { Length: > 0 } t ? t : null : null; }
        catch (IOException) { return null; }
    }

    public void WriteToken(string token)
    {
        Directory.CreateDirectory(root);
        var tmp = TokenFile + ".tmp";
        File.WriteAllText(tmp, token);
        if (!OperatingSystem.IsWindows()) File.SetUnixFileMode(tmp, UnixFileMode.UserRead | UnixFileMode.UserWrite);
        File.Move(tmp, TokenFile, true);
    }

    /// <summary>A GitHub token as one word of the characters GitHub uses; nothing else is ever stored or sent in a header.</summary>
    public static bool TokenOk(string? t) => t is { Length: >= 20 and <= 255 } && t.All(c => char.IsAsciiLetterOrDigit(c) || c == '_');

    /// <summary>A git branch name the workflow may be given: letters, digits and <c>._/-</c>, no leading dash, no <c>..</c>, no <c>//</c>, no trailing slash or dot.</summary>
    public static bool BranchOk(string? b) => b is { Length: >= 1 and <= 100 } && b.All(c => char.IsAsciiLetterOrDigit(c) || c is '.' or '_' or '/' or '-')
        && b[0] != '-' && b[0] != '/' && !b.Contains("..") && !b.Contains("//") && !b.EndsWith('/') && !b.EndsWith('.') && !b.EndsWith(".lock");
}

public sealed record CaptureInfo(string? Branch, string? Commit, string? At);
