# MASTG-DEMO-0036: Debuggable Entitlement Enabled in the entitlements.plist with rabin2

- **platform:** ios
- **test:** MASTG-TEST-0261
- **code:** swift

## Sample

The sample code includes the entitlements.plist file with the `get-task-allow' entitlement, which makes the app debuggable.

**`MASTestApp.entitlements`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>get-task-allow</key>
	<true/>
</dict>
</plist>
```

## Steps

1. Unzip the app package and locate the main binary file ([MASTG-TECH-0058: Exploring the App Package](../../../techniques/ios/MASTG-TECH-0058.md)), which in this case is `./Payload/MASTestApp.app/MASTestApp`.
2. Run [MASTG-TOOL-0129: rabin2](../../../tools/generic/MASTG-TOOL-0129.md) with the `-OC` options to obtain the entitlements file.

**`run.sh`**

```bash
rabin2 -OC MASTestApp | grep -A1 get-task-allow
```

## Observation

The output reveals the value of the `get-task-allow` entitlement.

**`output.asm`**

```asm
        <key>get-task-allow</key>
        <true/>
```

## Evaluation

The test fails because the app is debuggable due to the `get-task-allow` entitlement being present and set to `true`.
