# MASTG-TEST-0222: Position Independent Code (PIC) Not Enabled

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0045
- **knowledge:** MASTG-KNOW-0006

## Overview

This test case checks if the [native libraries](../../../guide/0x04h-Testing-Code-Quality.md#binary-protection-mechanisms) of the app are compiled without enabling [Position Independent Code (PIC)](../../../guide/0x04h-Testing-Code-Quality.md#position-independent-code), a common mitigation technique against memory corruption attacks.

Since Android 5.0 (API level 21), Android requires [all dynamically linked executables to support PIE](https://source.android.com/docs/security/enhancements/#android-5).

> [Build System Maintainers Guide - Additional Required Arguments](https://android.googlesource.com/platform/ndk/%2B/master/docs/BuildSystemMaintainers.md#additional-required-arguments): Android requires Position-independent executables beginning with API 21. Clang builds PIE executables by default. If invoking the linker directly or not using Clang, use `-pie` when linking.

## Steps

1. Use [MASTG-TECH-0157: Extracting Bundled Native Libraries](../../../techniques/android/MASTG-TECH-0157.md) to extract the native libraries from the app package.
2. Use [MASTG-TECH-0115: Obtaining Compiler-Provided Security Features](../../../techniques/android/MASTG-TECH-0115.md) on each native library to obtain the compiler-provided security features.

## Observation

The output should show all the security features enabled for each native library, including PIC.

## Evaluation

The test case fails if PIC is disabled.
