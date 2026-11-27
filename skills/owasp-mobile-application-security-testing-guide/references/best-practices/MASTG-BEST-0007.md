# MASTG-BEST-0007: Debuggable Flag Disabled in the AndroidManifest

- **platform:** android
- **knowledge:** MASTG-KNOW-0007

Ensure the debuggable flag in the AndroidManifest.xml is set to `false` for all release builds.

**Note:** Disabling debugging via the `debuggable` flag is an important first step but does not fully protect the app from advanced attacks. Skilled attackers can enable debugging through various means, such as binary patching (see [MASTG-TECH-0038: Patching](../techniques/android/MASTG-TECH-0038.md)) to allow attachment of a debugger or the use of binary instrumentation tools like [MASTG-TOOL-0001: Frida (Android)](../tools/android/MASTG-TOOL-0001.md) to achieve similar capabilities. For apps requiring a higher level of security, consider implementing anti-debugging techniques as an additional layer of defense. Refer to [MASWE-0064: Debugger Detection Not Implemented](../maswe/MASVS-RESILIENCE/MASWE-0064.md) for detailed guidance.
