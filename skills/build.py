"""Build the skill files and zip archives published under /humanrights/skills/.

    python skills/build.py

1. Copies _shared/mcp_call.py into each skill kept here, with that skill's server address.
2. Zips each of these skills (folder name inside the zip = skill name, the layout claude.ai's upload and
   ~/.claude/skills expect).
3. Fetches the three skills of the UN Human Rights Database from github.com/lszoszk/mcp-unhrdb (where they are
   maintained, as a Claude Code plugin) and zips them too, for claude.ai, which takes zips only.
The other tools publish their own zips (see README.md). Timestamps are fixed, so the same sources give the
same bytes.
"""
import json
import subprocess
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCAL = {  # skill folder -> its MCP server
    "african-charter-research": "https://150.254.115.204/banjul-mcp/mcp",
    "human-rights-law-search": "https://150.254.115.204/ihrl-search/mcp",
}
UNHRDB = ("lszoszk/mcp-unhrdb", "plugins/unhrdb/skills",
          ["un-human-rights-research", "un-citation-check", "treaty-body-case-law"])
STAMP = (2026, 1, 1, 0, 0, 0)


def write_zip(name, files):
    """files: list of (path inside the skill folder, bytes)."""
    target = HERE / f"{name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel, data in sorted(files):
            zi = zipfile.ZipInfo(f"{name}/{rel}", STAMP)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o755 if rel.endswith(".py") else 0o644) << 16
            z.writestr(zi, data)
    print(f"{target.name}: {target.stat().st_size / 1e3:.1f} kB")


def main():
    template = (HERE / "_shared" / "mcp_call.py").read_text()
    for name, url in LOCAL.items():
        script = HERE / name / "scripts" / "mcp_call.py"
        script.parent.mkdir(exist_ok=True)
        script.write_text(template.replace("__ENDPOINT__", url))
        script.chmod(0o755)
        files = [(p.relative_to(HERE / name).as_posix(), p.read_bytes())
                 for p in (HERE / name).rglob("*") if p.is_file() and "__pycache__" not in p.parts]
        write_zip(name, files)

    repo, base, names = UNHRDB
    sha = subprocess.run(["gh", "api", f"repos/{repo}/commits/HEAD", "--jq", ".sha"],
                         capture_output=True, text=True, check=True).stdout.strip()
    tree = json.loads(subprocess.run(["gh", "api", f"repos/{repo}/git/trees/{sha}?recursive=1"],
                                     capture_output=True, text=True, check=True).stdout)["tree"]
    for name in names:
        files = []
        for t in tree:
            if t["type"] == "blob" and t["path"].startswith(f"{base}/{name}/"):
                raw = f"https://raw.githubusercontent.com/{repo}/{sha}/{t['path']}"
                with urllib.request.urlopen(raw, timeout=60) as r:
                    files.append((t["path"][len(base) + len(name) + 2:], r.read()))
        write_zip(name, files)
    print(f"UN Human Rights Database skills from {repo}@{sha[:7]}")


if __name__ == "__main__":
    main()
