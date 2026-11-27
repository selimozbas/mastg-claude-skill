# MASTG-TEST-0246: Runtime Use of Secure Screen Lock Detection APIs

- **platform:** ios
- **type:** dynamic, hooks
- **maswe:** MASWE-0017
- **knowledge:** MASTG-KNOW-0056

## Overview

This test is the dynamic counterpart to [MASTG-TEST-0248: References to APIs for Detecting Secure Screen Lock](MASTG-TEST-0248.md).

In this case we'll hook [`LAContext.canEvaluatePolicy(.deviceOwnerAuthentication)`](https://developer.apple.com/documentation/localauthentication/lacontext/canevaluatepolicy(_:error:)) API or data stored with the [`kSecAttrAccessibleWhenPasscodeSetThisDeviceOnly`](https://developer.apple.com/documentation/security/ksecattraccessiblewhenpasscodesetthisdeviceonly) attribute.

## Steps

1. Use [MASTG-TECH-0056: Installing Apps](../../../techniques/ios/MASTG-TECH-0056.md) to install the app.
2. Use [MASTG-TECH-0095: Method Hooking](../../../techniques/ios/MASTG-TECH-0095.md) to hook the relevant APIs.
3. Exercise the app extensively to trigger as many flows as possible and enter sensitive data wherever you can.

## Observation

The output should contain a list of locations where relevant APIs are used.

## Evaluation

The test case fails if an app doesn't use any API to verify the secure screen lock presence.
