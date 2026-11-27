# MASTG-TECH-0135: Bypassing Biometric Authentication

- **platform:** ios

This technique can typically be used to bypass biometric authentication in apps that perform it by only returning a _success_ or _failure_ result (e.g., `if authenticated {...}` check) **instead of using the [`SecAccessControlCreateWithFlags`](https://developer.apple.com/documentation/security/secaccesscontrolcreatewithflags(_:_:_:_:)) Keychain API and requiring user presence**.

## Method for Jailbroken and Non-jailbroken Devices

If you have a jailbroken device with frida-server installed, you can bypass biometric authentication by running [MASTG-TOOL-0038: objection](../../tools/generic/MASTG-TOOL-0038.md) with the `ios ui biometrics_bypass` command:

```bash
objection -n "MASTestApp" start
ios ui biometrics_bypass
```

See the sample output below for using this technique against the [MASTG-DEMO-0042: Runtime Use of LAContext.evaluatePolicy with Frida](../../demos/ios/MASVS-AUTH/MASTG-DEMO-0042.md) demo app.

*[Figure omitted: see upstream guide]*
*[Figure omitted: see upstream guide]*

## Method for Non-jailbroken Devices

[MASTG-TOOL-0038: objection](../../tools/generic/MASTG-TOOL-0038.md) cannot attach to apps on non-jailbroken devices unless the app has been repackaged with the `get-task-allow` flag. [MASTG-TECH-0084: Debugging](MASTG-TECH-0084.md) describes how to re-sign an app with this flag. After re-signing, you can use the same method as with jailbroken devices.
