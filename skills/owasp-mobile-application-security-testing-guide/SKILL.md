---
name: owasp-mobile-application-security-testing-guide
description: OWASP Mobile Application Security Testing Guide (MASTG) — the OWASP methodology for Android and iOS app security testing and mobile pentesting, bundled with the MASVS controls and MASWE weaknesses it tests against. Use it to plan, run, and report authorized tests of mobile apps (APK/IPA, Kotlin/Java, Swift/Objective-C, Flutter, React Native) and to review mobile code, test by test (MASTG-TEST), with techniques, tools, best practices and demos. Use this skill whenever the user mentions OWASP MASTG, MSTG, MASVS, MASWE, the Mobile Security Testing Guide, a MASTG/MASVS/MASWE ID (e.g. MASTG-TEST-0215, MASVS-STORAGE-2), a mobile pentest, assessment or checklist, or asks how to test an Android or iOS app for insecure data storage, Keychain/Keystore, weak crypto, certificate pinning, WebViews, deep links, intents, biometrics, root/jailbreak detection, anti-tampering, Frida, objection, jadx, MobSF, or reverse engineering, even if they don't name OWASP.
license: CC-BY-SA-4.0 (content from the OWASP MASTG, MASVS and MASWE)
---

# OWASP Mobile Application Security Testing Guide (MASTG)

This skill bundles the OWASP Mobile Application Security (MAS) project: the MASTG (tests, techniques, tools, knowledge, best practices, demos, reference apps, guide chapters), the MASVS v2 controls, and the MASWE weaknesses. Everything lives under `references/`. It is large (several MB), so read only what a task needs, starting from the indexes in `references/index/`.

<!-- BEGIN GENERATED STATS -->
This build: 202 v2 tests (188 written, the rest placeholders), 92 v1 tests, 169 techniques, 137 tools, 142 knowledge articles, 75 best practices, 159 demos, 29 reference apps, 78 MASWE weaknesses, 24 MASVS controls.
<!-- END GENERATED STATS -->

## How the pieces fit

```
MASVS control  (what the app must do)        e.g. MASVS-STORAGE-2 "prevents leakage of sensitive data"
  └─ MASWE weakness (what can go wrong)      e.g. MASWE-0006 "Sensitive data not excluded from backup"
       └─ MASTG test (how to check it)       e.g. MASTG-TEST-0215 (iOS), steps + observation + evaluation
            ├─ MASTG-TECH technique / MASTG-TOOL tool used in the steps
            ├─ MASTG-KNOW background knowledge
            ├─ MASTG-BEST best practice (the fix)
            └─ MASTG-DEMO worked example with code, script and output
```

Cross references inside the files are relative Markdown links (`[MASTG-TECH-0058: ...](../../techniques/...)`), so follow them to the technique, tool or best practice a step mentions.

## Before testing anything live

Mobile testing techniques include repackaging apps, bypassing root/jailbreak detection and pinning, hooking with Frida, and intercepting traffic. Before you run any of that against an app or its backend, make sure the user is authorized: their own app, a lab/reference app (`references/index/apps.md`), a signed engagement, or a bug bounty whose scope includes the app and its APIs. If scope is unclear, ask. Don't extract or exfiltrate real users' data beyond what is needed to prove a finding, and don't help defeat protections of apps the user has no right to test (e.g. DRM, anti-cheat, or banking apps out of scope).

Reading the guide, writing test plans, reviewing the user's own source code, and explaining a weakness need no such check.

## How to work with the guide

1. **Work out the task.** Common shapes:
   - *Full assessment / test plan* — pick the platform(s) and the MASVS categories in scope, then list the tests per category.
   - *One weakness, control or ID* — open that file directly (ID → file via the indexes).
   - *Code review (white-box)* — map the code's features (storage, crypto, network config, WebViews, IPC/intents/URL schemes, auth) to MASVS categories, then read each matching test's Steps/Evaluation and the linked MASTG-BEST to know what to look for. Tests of type `static`/`code` translate directly into code checks; `demos/` show vulnerable vs. fixed code.
   - *Mobile app with a backend* — the MASTG covers the app; test its server APIs with web/API testing methodology (e.g. OWASP WSTG) as well.
   - *Reporting* — see the format below.
2. **Find the tests.**
   - `references/index/tests.md` — v2 tests by platform and MASVS category (with MASWE and type: static, dynamic, network, manual).
   - `references/index/maswe.md` and `masvs.md` — when you start from a weakness or a control.
   - `references/index/tests-v1.md` — legacy v1 tests. Use them where v2 only has a `placeholder`, or for the deep manual detail; each lists which v2 tests replace it.
3. **Read the test file before acting.** Don't test from memory: tests name exact APIs, files and evaluation criteria that differ between Android and iOS and between API levels/iOS versions. v2 tests follow: Overview → Steps → Observation → Evaluation.
4. **Follow the linked techniques and tools** for the "how" (e.g. obtaining the IPA/APK, decompiling, hooking, intercepting traffic). Also check `references/prerequisites/` when a test lists one (identifying sensitive data, first-party domains, security-relevant contexts) — these decide what counts as a finding.
5. **Fit the tests to the app.** Skip what can't apply (no WebViews → skip WebView tests) and say so, so coverage stays explicit. Respect profiles: L1 (baseline), L2 (defense-in-depth), R (resilience against reverse engineering), P (privacy).
6. **Record results per test ID** using the reporting format below.

### Planning a full assessment

A typical order, each phase feeding the next:

1. **Setup and recon** — obtain the app, set up a device/emulator, decompile, map components and permissions: `references/guide/0x05b-Android-Security-Testing.md`, `0x06b-iOS-Security-Testing.md`, and the platform techniques index.
2. **MASVS-STORAGE** and **MASVS-CRYPTO** — local data, logs, backups, Keystore/Keychain, algorithms and keys.
3. **MASVS-AUTH** — local/biometric authentication and session handling on the client.
4. **MASVS-NETWORK** — TLS configuration, cleartext traffic, certificate pinning (intercept traffic per the network techniques).
5. **MASVS-PLATFORM** — IPC, exported components, deep links, WebViews, clipboard, screenshots, UI leakage.
6. **MASVS-CODE** — third-party libraries, input validation, binary protections, platform version enforcement.
7. **MASVS-RESILIENCE** (R profile only, when requested) — root/jailbreak, debugger, emulator, tamper and hook detection, obfuscation.
8. **MASVS-PRIVACY** — data minimization, tracking, permissions, transparency.

Background reading per category lives in `references/guide/` (`0x04*` general, `0x05*` Android, `0x06*` iOS) and in the knowledge articles (`references/index/knowledge.md`).

## Reporting findings

Reference findings by MASTG test ID, and add the MASWE weakness and MASVS control so the report maps to the standard:

```markdown
### <Short title> (MASTG-TEST-NNNN)
- **Weakness / control:** MASWE-NNNN — <title>; MASVS-<CATEGORY>-N
- **Platform / profile:** Android | iOS; L1 / L2 / R / P
- **Severity:** Critical / High / Medium / Low / Info, with the reasoning (likelihood x impact, attacker preconditions such as physical access, root, or a malicious app on the device)
- **Affected:** class/method, file in the app container, manifest/Info.plist entry, endpoint
- **Description:** what is wrong and why it matters
- **Steps to reproduce:** commands, scripts (Frida/r2), and evidence (output, screenshots described)
- **Remediation:** from the linked MASTG-BEST, adapted to the app's stack
- **References:** MASTG test, MASWE, MASVS, CWE where useful
```

Mark anything not confirmed on a device or in the code as unverified. When a test's evaluation depends on context (is this data sensitive? is this domain first-party?), state the assumption.

## Other useful references

- `references/index/techniques.md`, `tools.md` — by platform (android, ios, generic, network)
- `references/index/demos.md` — runnable examples per test, with code and expected output
- `references/index/best-practices.md` — fixes to cite in remediation
- `references/masvs/03-Using_the_MASVS.md`, `04-Assessment_and_Certification.md` — profiles and how assessments are scoped
- `references/guide/0x04c-Tampering-and-Reverse-Engineering.md` — reverse engineering foundations
- `references/guide/0x04b-Mobile-App-Security-Testing.md` — testing types, SDLC and methodology

---

Content © OWASP Foundation and the MASTG, MASVS and MASWE contributors, licensed CC BY-SA 4.0 (https://github.com/OWASP/mastg, https://github.com/OWASP/masvs, https://github.com/OWASP/maswe). This skill is a community packaging and is not an official OWASP project.
