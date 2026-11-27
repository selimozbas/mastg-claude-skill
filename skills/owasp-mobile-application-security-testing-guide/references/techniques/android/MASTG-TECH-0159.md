# MASTG-TECH-0159: Verify Usage of File-Based Content Providers

- **platform:** android

See [MASTG-KNOW-0117: Android ContentProvider](../../knowledge/android/MASVS-CODE/MASTG-KNOW-0117.md) for an overview of Android ContentProviders, including URI structure, access control, and query handling.

This technique describes how to identify file based content providers.

## Using the AndroidManifest

Use [MASTG-TECH-0117: Obtaining Information from the AndroidManifest](MASTG-TECH-0117.md), to identify exported activities that are set to `android:exported="true"`.

Extract `res/xml/*.xml` and check for `FileProvider` path declarations. Flag any usage of:

- `path="."`,
- `path=""`,
- `path="/"` or
- `<root-path>`.

## Using the Decompiled Source Code

Use [MASTG-TECH-0017: Decompiling Java Code](MASTG-TECH-0017.md) to decompile the APK and for each `FileProvider.getUriForFile(...)` call in the reversed code, trace the File argument to its source. Flag calls where the argument is derived from attacker controlled input like URI query parameters.
