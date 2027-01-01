#!/usr/bin/env python3
"""Build upload-ready skill zips for Claude desktop and claude.ai.

Each zip holds one skill folder at its root (skill-name/SKILL.md ...).
Zips are deterministic, so CI can check that dist/ matches the source.
  python3 scripts/build_zips.py          # write dist/*.zip
  python3 scripts/build_zips.py --check  # fail if dist/ is stale
"""
import io, pathlib, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Skills that need no terminal, API key or server: safe for zip upload.
ZIP_SKILLS = [
    "plugins/start-here/skills/voice-interview-page",
    "plugins/start-here/skills/seo-landing-page-writer",
    "plugins/start-here/skills/longform-to-shorts",
    "plugins/start-here/skills/team-source-of-truth",
    "plugins/start-here/skills/agent-bus",
    "plugins/marketing/skills/public-relations",
    "plugins/marketing/skills/launch",
    "plugins/marketing/skills/review-reply-drafter",
    "plugins/marketing/skills/gbp-offer-campaign",
    "plugins/marketing/skills/networking-follow-up",
    "plugins/marketing/skills/directory-listings",
    "plugins/decisions/skills/first-principles",
    "plugins/decisions/skills/red-team",
    "plugins/decisions/skills/number-trace",
    "plugins/decisions/skills/acquisition-due-diligence",
    "plugins/decisions/skills/daily-sweep",
]
EXTRA = {  # license files carried into adapted skills' zips
    "plugins/marketing/skills/public-relations": ["NOTICE", "plugins/marketing/LICENSE-marketingskills"],
    "plugins/marketing/skills/launch": ["NOTICE", "plugins/marketing/LICENSE-marketingskills"],
}

def build(rel):
    src = ROOT / rel
    name = src.name
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        files = sorted(p for p in src.rglob("*") if p.is_file() and p.name != ".DS_Store")
        entries = [(f"{name}/{p.relative_to(src).as_posix()}", p.read_bytes()) for p in files]
        entries += [(f"{name}/{pathlib.Path(e).name}", (ROOT / e).read_bytes()) for e in EXTRA.get(rel, [])]
        for arc, data in sorted(entries):
            info = zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    return name, buf.getvalue()

def main():
    check = "--check" in sys.argv
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    stale = []
    for rel in ZIP_SKILLS:
        name, data = build(rel)
        out = dist / f"{name}.zip"
        if check:
            if not out.exists() or out.read_bytes() != data:
                stale.append(out.name)
        else:
            out.write_bytes(data)
            print(f"wrote dist/{out.name} ({len(data)} bytes)")
    if stale:
        print("FAIL: dist/ is stale, run python3 scripts/build_zips.py:", ", ".join(stale))
        return 1
    if check:
        print("PASS: dist/ matches source")
    return 0

if __name__ == "__main__":
    sys.exit(main())
