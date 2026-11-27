# MASTG-TEST-0044: Make Sure That Free Security Features Are Activated

- **platform:** android
- **profiles:** L1, L2
- **masvs_v2_id:** MASVS-CODE-4
- **masvs_v1_id:** MSTG-CODE-9
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0222: Position Independent Code (PIC) Not Enabled](../../../tests/android/MASVS-CODE/MASTG-TEST-0222.md), [MASTG-TEST-0223: Stack Canaries Not Enabled](../../../tests/android/MASVS-CODE/MASTG-TEST-0223.md). New version available in MASTG V2

## Overview

## Static Analysis

Test the app native libraries to determine if they have the PIE and stack smashing protections enabled.

You can use [MASTG-TOOL-0129: rabin2](../../../tools/generic/MASTG-TOOL-0129.md) to get the binary information. We'll use the [MASTG-APP-0015: Android UnCrackable L4](../../../apps/android/MASTG-APP-0015.md) v1.0 APK as an example.

All native libraries must have `canary` and `pic` both set to `true`.

That's the case for `libnative-lib.so`:

```sh
rabin2 -I lib/x86_64/libnative-lib.so | grep -E "canary|pic"
canary   true
pic      true
```

But not for `libtool-checker.so`:

```sh
rabin2 -I lib/x86_64/libtool-checker.so | grep -E "canary|pic"
canary   false
pic      true
```

In this example, `libtool-checker.so` must be recompiled with stack smashing protection support.
