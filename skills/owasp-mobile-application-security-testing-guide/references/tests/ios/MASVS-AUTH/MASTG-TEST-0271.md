# MASTG-TEST-0271: Runtime Use Of APIs Detecting Biometric Enrollment Changes

- **platform:** ios
- **type:** dynamic, hooks
- **maswe:** MASWE-0022
- **knowledge:** MASTG-KNOW-0056

## Overview

This test is the dynamic counterpart to [MASTG-TEST-0270: References to APIs Detecting Biometric Enrollment Changes](MASTG-TEST-0270.md).

In this case we'll hook [`SecAccessControlCreateWithFlags`](https://developer.apple.com/documentation/security/secaccesscontrolcreatewithflags(_:_:_:_:)) and its specific flags.

## Steps

1. Use [MASTG-TECH-0056: Installing Apps](../../../techniques/ios/MASTG-TECH-0056.md) to install the app.
2. Use [MASTG-TECH-0095: Method Hooking](../../../techniques/ios/MASTG-TECH-0095.md) to hook the relevant APIs.
3. Exercise the app extensively to trigger as many flows as possible and enter sensitive data wherever you can.

## Observation

The output should contain a list of locations where the `SecAccessControlCreateWithFlags` function is called including all used flags.

## Evaluation

The test case fails if the app uses `SecAccessControlCreateWithFlags` with any flag except the `kSecAccessControlBiometryCurrentSet` flag for any sensitive data resource worth protecting.
