# MASTG-TEST-0357: References to Oversharing of File-Based Content Providers

- **platform:** android
- **type:** static, config, code, manual
- **maswe:** MASWE-0018
- **best-practices:** MASTG-BEST-0049
- **knowledge:** MASTG-KNOW-0020, MASTG-KNOW-0117

## Overview

If the app exports an Android content provider without enforcing access restrictions, external callers may open private files through `content://` URIs. This test checks whether exported providers expose sensitive stored data to callers that don't hold the required permissions.

## Steps

1. Use [MASTG-TECH-0013: Reverse Engineering Android Apps](../../../techniques/android/MASTG-TECH-0013.md) to reverse engineer the app.
2. Use [MASTG-TECH-0159: Verify Usage of File-Based Content Providers](../../../techniques/android/MASTG-TECH-0159.md) to identify exported file-based content providers and inspect their path configurations.
3. Use [MASTG-TECH-0014: Static Analysis on Android](../../../techniques/android/MASTG-TECH-0014.md) to look for the relevant APIs.

## Observation

The output should contain a list of exported file-based content providers with their path configurations, and a list of code locations where provider-backed file access occurs.

## Evaluation

The test case fails if the app exports a `FileProvider` and if the provider's path configuration allows access outside the intended shared directory (for example, via `<root-path>`, `path="/"`, `path="."`, or `path=""`).

**Further Validation Required:**

Inspect each reported code location using [MASTG-TECH-0023: Reviewing Decompiled Java Code](../../../techniques/android/MASTG-TECH-0023.md) to determine whether the exposure is security-relevant:

- Determine whether `FileProvider.getUriForFile()` is called with attacker-controlled input (for example, values derived from URI query parameters or user input).
- Determine whether the provider enforces appropriate access control, by using in the Android Manifest `android:permission` and an adequate protection level like `dangerous` or `signature`.
