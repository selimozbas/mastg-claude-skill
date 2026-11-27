# OWASP Mobile Application Security Testing Guide (MASTG) — Claude Skill

The **OWASP Mobile Application Security Testing Guide (MASTG)** packaged as a [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) and Claude Code plugin.

It gives Claude the complete OWASP methodology for Android and iOS app security testing, together with the two standards it is built on:

- **MASTG**: v2 tests plus the legacy v1 tests, techniques, tools, knowledge articles, best practices, demos (code, scripts and output inlined), reference apps, and the guide chapters
- **MASVS** (Mobile Application Security Verification Standard): all v2 controls and category chapters
- **MASWE** (Mobile Application Security Weakness Enumeration): all weaknesses

<!-- BEGIN GENERATED STATS -->
This build: 202 v2 tests (188 written, the rest placeholders), 92 v1 tests, 169 techniques, 137 tools, 142 knowledge articles, 75 best practices, 159 demos, 29 reference apps, 78 MASWE weaknesses, 24 MASVS controls.
<!-- END GENERATED STATS -->

Cross references such as `@MASTG-TECH-0058` are turned into relative links, so Claude can follow a test to the techniques, tools and fixes it uses. Claude loads only the files a task needs, so the full guide doesn't fill the context window.

> Community packaging, not an official OWASP project. The content belongs to the OWASP Foundation and the MASTG, MASVS and MASWE contributors.

## What you can ask

- "Make a MASTG test plan for our Android banking app (L2 profile)."
- "How do I run MASTG-TEST-0215 on this IPA?"
- "Review this Kotlin code against MASVS-STORAGE and MASVS-CRYPTO."
- "Which MASWE weaknesses cover certificate pinning, and how do I test them on iOS?"
- "Bypass root detection in my test app with Frida, following the MASTG technique."
- "Write up this finding with its MASTG, MASWE and MASVS IDs."

## Install

### Claude Code (plugin)

```bash
/plugin marketplace add selimozbas/mastg-claude-skill
/plugin install owasp-mobile-application-security-testing-guide@owasp-mobile-application-security-testing-guide
```

These are typed inside Claude Code. From a regular terminal, use the CLI instead:

```bash
claude plugin marketplace add selimozbas/mastg-claude-skill
claude plugin install owasp-mobile-application-security-testing-guide@owasp-mobile-application-security-testing-guide
```

### Claude Code (manual)

```bash
git clone https://github.com/selimozbas/mastg-claude-skill.git
cp -r mastg-claude-skill/skills/owasp-mobile-application-security-testing-guide ~/.claude/skills/
```

### Claude.ai / Claude Desktop

Download the repository as a ZIP, zip the `skills/owasp-mobile-application-security-testing-guide` folder on its own, and upload it under **Settings → Capabilities → Skills**.

## Layout

```
skills/owasp-mobile-application-security-testing-guide/
├── SKILL.md                # workflow, how MASVS/MASWE/MASTG fit together, reporting format
└── references/
    ├── index/              # ID → file tables: tests, tests-v1, techniques, tools, knowledge,
    │                       #   best-practices, demos, apps, maswe, masvs
    ├── tests/              # MASTG v2 tests by platform and MASVS category
    ├── tests-v1/           # legacy MASTG v1 tests (mostly deprecated, kept for detail)
    ├── techniques/ tools/ knowledge/ best-practices/ demos/ apps/ prerequisites/
    ├── guide/              # MASTG chapters (general, Android, iOS)
    ├── maswe/              # MASWE weaknesses
    └── masvs/              # MASVS chapters and controls
scripts/build.py            # regenerates references/ from upstream
UPSTREAM_VERSION            # the upstream commits this build comes from
```

## Updating from upstream

```bash
git clone --depth 1 https://github.com/OWASP/mastg.git /tmp/mastg
git clone --depth 1 https://github.com/OWASP/maswe.git /tmp/maswe
git clone --depth 1 https://github.com/OWASP/masvs.git /tmp/masvs
python3 scripts/build.py /tmp/mastg /tmp/maswe /tmp/masvs
```

The current build tracks the default branches listed in `UPSTREAM_VERSION`. Images, Crackmes and binary samples are not bundled; image captions are kept.

## Responsible use

The skill tells Claude to confirm authorization and scope before testing an app or its backend. Only test apps you own or are explicitly permitted to test.

## Related skills

- [OWASP Web Security Testing Guide (WSTG)](https://github.com/selimozbas/owasp-web-security-testing-guide-skill)
- [OWASP ASVS](https://github.com/selimozbas/asvs-claude-skill)

## License

Content: © OWASP Foundation and the MASTG, MASVS and MASWE contributors, [CC BY-SA 4.0](LICENSE), from [OWASP/mastg](https://github.com/OWASP/mastg), [OWASP/masvs](https://github.com/OWASP/masvs) and [OWASP/maswe](https://github.com/OWASP/maswe). Changes: content reorganized into skill reference files, `@ID` references turned into links, demo files inlined, images replaced by their captions, indexes generated. This repository is distributed under the same license.
