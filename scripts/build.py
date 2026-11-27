#!/usr/bin/env python3
"""Build the OWASP Mobile Application Security Testing Guide (MASTG) skill.

Usage:
    git clone --depth 1 https://github.com/OWASP/mastg.git /tmp/mastg
    git clone --depth 1 https://github.com/OWASP/maswe.git /tmp/maswe
    git clone --depth 1 https://github.com/OWASP/masvs.git /tmp/masvs
    python3 scripts/build.py /tmp/mastg /tmp/maswe /tmp/masvs

The script copies MASTG content (tests, techniques, tools, knowledge, best
practices, demos, apps, guide chapters), the MASWE weaknesses and the MASVS
controls into the skill's references/ folder. It resolves "@MASTG-..." style
cross references into relative Markdown links, inlines demo source files,
replaces images by their captions, writes per-type indexes, and records the
upstream commits it was built from.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "owasp-mobile-application-security-testing-guide"
REFS = SKILL / "references"
STATS_START = "<!-- BEGIN GENERATED STATS -->"
STATS_END = "<!-- END GENERATED STATS -->"

MASVS_CATEGORIES = [
    "MASVS-STORAGE", "MASVS-CRYPTO", "MASVS-AUTH", "MASVS-NETWORK",
    "MASVS-PLATFORM", "MASVS-CODE", "MASVS-RESILIENCE", "MASVS-PRIVACY",
]
GUIDE_SKIP = {"index.md", "cover.md", "metadata.md", "CHANGELOG.md", "SUMMARY.md",
              "0x01-Foreword.md", "0x02a-Frontispiece.md", "0x02c-Acknowledgements.md"}
MASVS_DOCS = ["03-Using_the_MASVS.md", "04-Assessment_and_Certification.md"]

DEMO_TEXT_EXT = {
    ".md", ".sh", ".txt", ".kt", ".xml", ".swift", ".java", ".r2", ".asm", ".json",
    ".js", ".plist", ".yml", ".yaml", ".log", ".cpp", ".c", ".h", ".m", ".entitlements",
    ".py", ".diff", ".pro", ".gradle", ".kts", ".dart",
}
LANG = {
    ".kt": "kotlin", ".kts": "kotlin", ".swift": "swift", ".java": "java", ".js": "javascript",
    ".sh": "bash", ".xml": "xml", ".plist": "xml", ".entitlements": "xml", ".json": "json",
    ".yml": "yaml", ".yaml": "yaml", ".py": "python", ".cpp": "cpp", ".c": "c", ".h": "c",
    ".m": "objectivec", ".asm": "asm", ".diff": "diff", ".dart": "dart", ".r2": "",
}
MAX_INLINE = 40_000  # bytes per inlined demo file

FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
IMG_MD_RE = re.compile(r"!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?")
IMG_HTML_RE = re.compile(r"<img\b[^>]*?>", re.I)
ALT_RE = re.compile(r'alt="([^"]*)"', re.I)
REF_RE = re.compile(r"@(MASTG-(?:TEST|TECH|TOOL|KNOW|BEST|DEMO|APP)-\d{4}|MASWE-\d{4}|MASVS-[A-Z]+(?:-\d+)?)\b")
INCLUDE_RE = re.compile(r"^([ \t]*)\{\{\s*([^}]+?)\s*\}\}[ \t]*$")
FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})")
DOC_LINK_RE = re.compile(r"\]\((?:\.\./)+Document/([^)#\s]+\.md)(#[^)\s]*)?\)")
SECTION_INDEX_RE = re.compile(r"\]\((?:\.\./)+(tests|tests-beta|techniques|tools|knowledge|best-practices|demos|apps)/index\.md\)")
SECTION_INDEX = {"tests": "tests.md", "tests-beta": "tests.md", "techniques": "techniques.md", "tools": "tools.md",
                 "knowledge": "knowledge.md", "best-practices": "best-practices.md", "demos": "demos.md", "apps": "apps.md"}
UP_LINK_RE = re.compile(r"\]\((?:\.\./)+(MASTG|MASVS|MASWE)/([^)\s]*)\)")


@dataclass
class Item:
    id: str
    kind: str
    title: str
    dest: Path  # relative to SKILL
    meta: dict = field(default_factory=dict)


def parse_front(text: str) -> tuple[dict, str]:
    """Minimal YAML front-matter reader: scalars, [a, b] lists and '- item' lists."""
    m = FRONT_RE.match(text)
    if not m:
        return {}, text
    meta: dict = {}
    key = None
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        if line.startswith((" ", "\t", "-")) and key:
            s = line.strip()
            if s.startswith("- "):
                if not isinstance(meta.get(key), list):
                    meta[key] = []
                meta[key].append(s[2:].strip().strip("'\""))
            continue
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        key, val = key.strip(), val.strip()
        if val.startswith("[") and val.endswith("]"):
            meta[key] = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
        elif val:
            meta[key] = val.strip("'\"")
        else:
            meta[key] = ""
    return meta, text[m.end():]


def strip_images(text: str) -> str:
    def md(m: re.Match) -> str:
        return f"*[Figure omitted: {m.group(1).strip() or 'see upstream guide'}]*"

    def html(m: re.Match) -> str:
        alt = ALT_RE.search(m.group(0))
        return f"*[Figure omitted: {alt.group(1) if alt and alt.group(1) else 'see upstream guide'}]*"

    return IMG_HTML_RE.sub(html, IMG_MD_RE.sub(md, text))


def esc(s: str) -> str:
    return s.replace("|", "\\|").strip()


def rel(from_file: Path, to_file: Path) -> str:
    return os.path.relpath(SKILL / to_file, (SKILL / from_file).parent).replace(os.sep, "/")


def front_block(meta: dict, keys: list[str]) -> str:
    """Re-emit the useful metadata as a compact bullet list under the title."""
    out = []
    for k in keys:
        v = meta.get(k)
        if not v:
            continue
        if isinstance(v, list):
            v = ", ".join(v)
        out.append(f"- **{k}:** {v}")
    return "\n".join(out)


class Builder:
    def __init__(self, mastg: Path, maswe: Path, masvs: Path):
        self.mastg, self.maswe, self.masvs = mastg, maswe, masvs
        self.items: dict[str, Item] = {}
        self.pending: list[tuple[Item, str]] = []  # (item, body) written after all ids are known
        self.guide_files: dict[str, Path] = {}

    # ---------- collection ----------
    def register(self, item: Item, src: Path | None = None):
        prev = self.items.get(item.id)
        if prev is not None:
            sys.exit(f"error: duplicate id {item.id}: {prev.dest} and {item.dest}"
                     + (f" (from {src})" if src else ""))
        self.items[item.id] = item

    def add(self, kind: str, src: Path, dest: Path, meta_keys: list[str], body_override: str | None = None):
        text = src.read_text(encoding="utf-8")
        meta, body = parse_front(text)
        if body_override is not None:
            body = body_override
        elif src.is_relative_to(self.mastg):
            body = self.inline_includes(src.parent, body)
        ident = meta.get("id") or src.stem
        title = meta.get("title", ident).strip()
        item = Item(ident, kind, title, dest, meta)
        self.register(item, src)
        header = f"# {ident}: {title}\n\n"
        mb = front_block(meta, meta_keys)
        if mb:
            header += mb + "\n\n"
        if meta.get("status") == "deprecated":
            header += ("> **Deprecated (MASTG v1 test).** "
                       + (f"Covered by: {', '.join('@' + c for c in meta.get('covered_by', []))}. " if meta.get("covered_by") else "")
                       + (meta.get("deprecation_note", "") or "") + "\n\n")
        if meta.get("status") == "placeholder":
            header += ("> **Placeholder test.** Upstream has not written this test yet; only the intent below exists."
                       + (f"\n>\n> {meta['note']}" if meta.get("note") else "") + "\n\n")
        self.pending.append((item, header + body.lstrip("\n")))

    def collect(self):
        m = self.mastg
        test_keys = ["platform", "type", "profiles", "masvs_v2_id", "masvs_v1_id", "maswe",
                     "best-practices", "knowledge", "prerequisites", "status"]
        for src in sorted((m / "tests-beta").rglob("MASTG-TEST-*.md")):
            self.add("test", src, Path("references/tests") / src.relative_to(m / "tests-beta"), test_keys)
        for src in sorted((m / "tests").rglob("MASTG-TEST-*.md")):
            self.add("test-v1", src, Path("references/tests-v1") / src.relative_to(m / "tests"), test_keys)
        for src in sorted((m / "techniques").rglob("MASTG-TECH-*.md")):
            self.add("technique", src, Path("references/techniques") / src.relative_to(m / "techniques"), ["platform"])
        for src in sorted((m / "tools").rglob("MASTG-TOOL-*.md")):
            self.add("tool", src, Path("references/tools") / src.relative_to(m / "tools"), ["platform", "source", "status"])
        for src in sorted((m / "knowledge").rglob("MASTG-KNOW-*.md")):
            self.add("knowledge", src, Path("references/knowledge") / src.relative_to(m / "knowledge"), ["platform", "masvs_category", "status"])
        for src in sorted((m / "best-practices").glob("MASTG-BEST-*.md")):
            self.add("best", src, Path("references/best-practices") / src.name, ["platform", "knowledge", "status"])
        for src in sorted((m / "apps").rglob("MASTG-APP-*.md")):
            self.add("app", src, Path("references/apps") / src.relative_to(m / "apps"), ["platform", "source"])
        for src in sorted((m / "demos").rglob("MASTG-DEMO-*.md")):
            if src.stem != src.parent.name:
                continue
            body = self.inline_includes(src.parent, parse_front(src.read_text(encoding="utf-8"))[1])
            dest = Path("references/demos") / src.parent.relative_to(m / "demos").parent / src.name
            self.add("demo", src, dest, ["platform", "test", "kind", "code", "tools"], body_override=body)
        for src in sorted((self.maswe / "weaknesses").rglob("MASWE-*.md")):
            self.add("maswe", src, Path("references/maswe") / src.relative_to(self.maswe / "weaknesses"),
                     ["requirement", "platform", "profiles", "status"])
        for src in sorted((self.masvs / "controls").glob("MASVS-*.md")):
            text = src.read_text(encoding="utf-8")
            meta, body = parse_front(text)
            item = Item(src.stem, "masvs", src.stem, Path("references/masvs/controls") / src.name, meta)
            self.register(item, src)
            self.pending.append((item, body))

    def safe_include(self, base: Path, p: str) -> Path | None:
        """Resolve an include path; only files inside the MASTG checkout are allowed."""
        f = (base / p).resolve()
        if not f.is_relative_to(self.mastg):
            print(f"warning: include {p!r} in {base} points outside the MASTG checkout; skipped", file=sys.stderr)
            return None
        return f if f.is_file() else None

    def inline_includes(self, demo_dir: Path, body: str) -> str:
        """Expand mkdocs '{{ file # file }}' include lines, outside fenced code only.

        A line is expanded only if at least one of its parts is an existing file inside the
        MASTG checkout, so template syntax such as '{{ .Values.key }}' is left as it is.
        """

        def expand(m: re.Match) -> str | None:
            indent = m.group(1)
            parts = [p.strip() for p in m.group(2).split("#") if p.strip()]
            files = [(p, self.safe_include(demo_dir, p)) for p in parts]
            if not any(f for _, f in files):
                return None
            blocks = []
            for p, f in files:
                name = os.path.normpath(p)
                if f is None:
                    blocks.append(f"*[File `{name}` not found upstream]*")
                    continue
                if f.suffix.lower() not in DEMO_TEXT_EXT and f.suffix != "":
                    blocks.append(f"*[Binary file `{name}` omitted]*")
                    continue
                raw = f.read_bytes()
                note = ""
                if len(raw) > MAX_INLINE:
                    raw = raw[:MAX_INLINE]
                    note = f"\n*[`{name}` truncated at {MAX_INLINE // 1000} KB; see upstream]*"
                data = raw.decode("utf-8", errors="ignore" if note else "replace")
                longest = max((len(r) for r in re.findall(r"`+", data)), default=0)
                fence = "`" * max(3, longest + 1)
                lang = LANG.get(f.suffix.lower(), "")
                blocks.append(f"**`{Path(name).name}`**\n\n{fence}{lang}\n{data.rstrip()}\n{fence}{note}")
            text = "\n\n".join(blocks)
            return "\n".join(indent + line if line else line for line in text.splitlines())

        out, fence = [], None
        for line in body.split("\n"):
            fm = FENCE_RE.match(line)
            if fm:
                marker = fm.group(1)
                if fence is None:
                    fence = marker
                elif marker[0] == fence[0] and len(marker) >= len(fence):
                    fence = None
                out.append(line)
                continue
            m = INCLUDE_RE.match(line) if fence is None else None
            new = expand(m) if m else None
            out.append(line if new is None else new)
        return "\n".join(out)

    def collect_guide(self):
        for src in sorted((self.mastg / "Document").glob("0x*.md")):
            if src.name in GUIDE_SKIP:
                continue
            dest = Path("references/guide") / src.name
            self.guide_files[src.name] = dest
            self.pending.append((Item(src.stem, "guide", src.stem, dest), src.read_text(encoding="utf-8")))
        for p in sorted((self.mastg / "prerequisites").glob("*.md")):
            dest = Path("references/prerequisites") / p.name
            self.pending.append((Item(p.stem, "prereq", p.stem, dest), p.read_text(encoding="utf-8")))
        for name in MASVS_DOCS + [f"{i:02d}-{c}.md" for i, c in zip(range(5, 13), MASVS_CATEGORIES)]:
            src = self.masvs / "Document" / name
            if src.exists():
                dest = Path("references/masvs") / name
                cat = re.sub(r"^\d+-", "", src.stem)
                if cat in MASVS_CATEGORIES:
                    self.register(Item(cat, "masvs-cat", cat, dest), src)
                self.pending.append((Item(src.stem, "masvs-doc", src.stem, dest), src.read_text(encoding="utf-8")))

    # ---------- writing ----------
    def resolve(self, item: Item, text: str) -> str:
        def ref(m: re.Match) -> str:
            ident = m.group(1)
            target = self.items.get(ident)
            if target is None:
                return f"`{ident}`"
            if target.dest == item.dest:
                return f"`{ident}`"
            return f"[{ident}: {target.title}]({rel(item.dest, target.dest)})"

        def doc(m: re.Match) -> str:
            target = self.guide_files.get(Path(m.group(1)).name)
            if target is None:
                return f"](https://mas.owasp.org/MASTG/{m.group(1)[:-3]}/{m.group(2) or ''})"
            return f"]({rel(item.dest, target)}{m.group(2) or ''})"

        def up(m: re.Match) -> str:
            path = re.sub(r"(index)?\.md", "", m.group(2))
            return f"](https://mas.owasp.org/{m.group(1)}/{path})"

        text = strip_images(text)
        text = DOC_LINK_RE.sub(doc, text)
        text = UP_LINK_RE.sub(up, text)
        text = SECTION_INDEX_RE.sub(
            lambda m: f"]({rel(item.dest, Path('references/index') / SECTION_INDEX[m.group(1)])})", text)
        return REF_RE.sub(ref, text)

    def write_all(self):
        for item, body in self.pending:
            out = SKILL / item.dest
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(self.resolve(item, body).rstrip() + "\n", encoding="utf-8")

    # ---------- indexes ----------
    def by_kind(self, kind: str) -> list[Item]:
        return sorted((i for i in self.items.values() if i.kind == kind), key=lambda i: i.id)

    def link(self, idx: Path, it: Item) -> str:
        return f"[{it.id}]({rel(idx, it.dest)})"

    def write_index(self, name: str, title: str, intro: str, sections: list[tuple[str, list[str], list[list[str]]]]):
        idx = Path("references/index") / name
        lines = [f"# {title}", "", intro, ""]
        for heading, cols, rows in sections:
            if not rows:
                continue
            lines += [f"## {heading}", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
            lines += ["| " + " | ".join(r) + " |" for r in rows]
            lines.append("")
        (SKILL / idx).parent.mkdir(parents=True, exist_ok=True)
        (SKILL / idx).write_text("\n".join(lines), encoding="utf-8")

    @staticmethod
    def check_indexed(name: str, items: list[Item], placed: set[str]):
        missing = sorted(i.id for i in items if i.id not in placed)
        if missing:
            sys.exit(f"error: {name} would leave out {', '.join(missing)} (unknown platform/category folder)")

    def lst(self, v) -> str:
        return ", ".join(v) if isinstance(v, list) else (v or "")

    def build_indexes(self):
        I = Path("references/index/x.md")
        # tests v2
        secs, placed = [], set()
        for plat in ("android", "ios"):
            for cat in MASVS_CATEGORIES:
                rows = []
                for t in self.by_kind("test"):
                    # Group by the upstream folder: some tests have platform "network" in frontmatter.
                    if t.dest.parts[2] == plat and t.dest.parts[3] == cat:
                        status = t.meta.get("status", "") or "active"
                        rows.append([self.link(I, t), esc(t.title), self.lst(t.meta.get("type")),
                                     self.lst(t.meta.get("maswe")), status])
                        placed.add(t.id)
                secs.append((f"{plat.capitalize() if plat == 'android' else 'iOS'} — {cat}",
                             ["ID", "Test", "Type", "MASWE", "Status"], rows))
        self.check_indexed("tests.md", self.by_kind("test"), placed)
        self.write_index("tests.md", "MASTG Tests (v2)",
                         "Current MASTG tests, grouped by platform and MASVS category. Each test is tied to a "
                         "MASWE weakness. `placeholder` tests only describe intent; prefer `active` ones and fall "
                         "back to the matching v1 test (see `tests-v1.md`) for coverage gaps.", secs)
        # tests v1
        secs = []
        for plat in ("android", "ios"):
            rows = [[self.link(I, t), esc(t.title), self.lst(t.meta.get("masvs_v2_id")),
                     t.meta.get("status", "") or "active", self.lst(t.meta.get("covered_by"))]
                    for t in self.by_kind("test-v1") if t.dest.parts[2] == plat]
            secs.append(("Android" if plat == "android" else "iOS", ["ID", "Test", "MASVS v2", "Status", "Covered by"], rows))
        self.write_index("tests-v1.md", "MASTG Tests (v1, legacy)",
                         "Original MASTG v1 tests. Most are deprecated and replaced by v2 tests (see the "
                         "'Covered by' column), but many still hold useful manual testing detail.", secs)
        # simple per-platform indexes
        simple = [
            ("techniques.md", "technique", "MASTG Techniques", "How-to procedures (MASTG-TECH) referenced by tests: setup, extraction, static and dynamic analysis, tampering."),
            ("tools.md", "tool", "MASTG Tools", "Tools (MASTG-TOOL) referenced by tests and techniques."),
            ("knowledge.md", "knowledge", "MASTG Knowledge", "Background articles (MASTG-KNOW) on platform APIs and security mechanisms."),
            ("best-practices.md", "best", "MASTG Best Practices", "Mitigations (MASTG-BEST) that tests point to for remediation."),
            ("apps.md", "app", "MASTG Reference Apps", "Intentionally vulnerable and reference apps (MASTG-APP) for practice."),
        ]
        for fname, kind, title, intro in simple:
            groups: dict[str, list[list[str]]] = {}
            for it in self.by_kind(kind):
                plat = self.lst(it.meta.get("platform")) or "generic"
                extra = self.lst(it.meta.get("masvs_category")) if kind == "knowledge" else self.lst(it.meta.get("status"))
                groups.setdefault(plat, []).append([self.link(I, it), esc(it.title), extra])
            col = "MASVS category" if kind == "knowledge" else "Status"
            self.write_index(fname, title, intro, [(g, ["ID", "Title", col], r) for g, r in sorted(groups.items())])
        # demos
        groups = {}
        for it in self.by_kind("demo"):
            groups.setdefault(it.meta.get("platform", "generic"), []).append(
                [self.link(I, it), esc(it.title), self.lst(it.meta.get("test")), self.lst(it.meta.get("kind"))])
        self.write_index("demos.md", "MASTG Demos",
                         "Worked examples (MASTG-DEMO) of a test against sample code, with the scripts and output inlined. "
                         "`fail` = the sample is vulnerable, `pass` = it is not.",
                         [(g, ["ID", "Title", "Test", "Kind"], r) for g, r in sorted(groups.items())])
        # maswe
        secs = []
        for cat in MASVS_CATEGORIES:
            rows = [[self.link(I, w), esc(w.title), self.lst(w.meta.get("platform")), self.lst(w.meta.get("profiles")),
                     w.meta.get("status", "") or "new"]
                    for w in self.by_kind("maswe") if w.dest.parts[2] == cat]
            secs.append((cat, ["ID", "Weakness", "Platform", "Profiles", "Status"], rows))
        self.write_index("maswe.md", "MASWE — Mobile Application Security Weakness Enumeration",
                         "Weaknesses that MASTG v2 tests check for, grouped by MASVS category.", secs)
        # masvs
        rows = [[self.link(I, c), esc((SKILL / c.dest).read_text(encoding="utf-8").split("## Control", 1)[-1].strip().split("\n\n")[0])]
                for c in self.by_kind("masvs")]
        self.write_index("masvs.md", "MASVS v2 Controls",
                         "The Mobile Application Security Verification Standard controls. Category chapters with "
                         "full descriptions are in `../masvs/`.", [("Controls", ["ID", "Control"], rows)])

    def stats(self) -> dict[str, int]:
        c: dict[str, int] = {}
        for it in self.items.values():
            c[it.kind] = c.get(it.kind, 0) + 1
        return c


def git_rev(path: Path) -> str:
    return subprocess.run(["git", "-C", str(path), "log", "-1", "--format=%H %cs"],
                          capture_output=True, text=True, check=False).stdout.strip() or "unknown"


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    mastg, maswe, masvs = (Path(a).resolve() for a in sys.argv[1:])
    expected = {"mastg": (mastg, ["tests-beta", "techniques", "tools", "knowledge", "Document"]),
                "maswe": (maswe, ["weaknesses"]), "masvs": (masvs, ["controls", "Document"])}
    for label, (path, subdirs) in expected.items():
        missing = [d for d in subdirs if not (path / d).is_dir()]
        if missing:
            sys.exit(f"error: {path} doesn't look like the {label} repository (missing {', '.join(missing)}). "
                     "Arguments must be in the order: mastg maswe masvs")
    if REFS.exists():
        shutil.rmtree(REFS)
    b = Builder(mastg, maswe, masvs)
    b.collect()
    b.collect_guide()
    b.write_all()
    b.build_indexes()

    s = b.stats()
    active = sum(1 for t in b.by_kind("test") if t.meta.get("status") != "placeholder")
    stats = (f"{STATS_START}\nThis build: {s.get('test', 0)} v2 tests ({active} written, the rest placeholders), "
             f"{s.get('test-v1', 0)} v1 tests, {s.get('technique', 0)} techniques, {s.get('tool', 0)} tools, "
             f"{s.get('knowledge', 0)} knowledge articles, {s.get('best', 0)} best practices, {s.get('demo', 0)} demos, "
             f"{s.get('app', 0)} reference apps, {s.get('maswe', 0)} MASWE weaknesses, {s.get('masvs', 0)} MASVS controls.\n{STATS_END}")
    for md in (SKILL / "SKILL.md", ROOT / "README.md"):
        text = md.read_text(encoding="utf-8")
        text, n = re.subn(re.escape(STATS_START) + ".*?" + re.escape(STATS_END), lambda _: stats, text, flags=re.S)
        if n != 1:
            sys.exit(f"error: expected one {STATS_START} ... {STATS_END} block in {md}, found {n}")
        md.write_text(text, encoding="utf-8")

    (ROOT / "UPSTREAM_VERSION").write_text(
        f"mastg: https://github.com/OWASP/mastg {git_rev(mastg)}\n"
        f"maswe: https://github.com/OWASP/maswe {git_rev(maswe)}\n"
        f"masvs: https://github.com/OWASP/masvs {git_rev(masvs)}\n", encoding="utf-8")
    print(stats.splitlines()[1])


if __name__ == "__main__":
    main()
