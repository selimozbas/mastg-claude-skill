# MASTG-TEST-0319: Runtime Use of SDK APIs Known to Handle Sensitive User Data

- **platform:** android
- **type:** dynamic, hooks
- **maswe:** MASWE-0073
- **prerequisites:** identify-sensitive-data

## Overview

This test is the dynamic counterpart to [MASTG-TEST-0318: References to SDK APIs Known to Handle Sensitive User Data](MASTG-TEST-0318.md).

In this case we will hook any SDK methods known to handle sensitive user data.

## Steps

1. Use [MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md) to install the app.
2. Use [MASTG-TECH-0043: Method Hooking](../../../techniques/android/MASTG-TECH-0043.md) to hook the relevant API calls.
3. Exercise the app extensively to trigger as many flows as possible and enter sensitive data wherever you can.

## Observation

The output should list the locations where SDK methods are called, their stacktrace (call hierarchy leading to the call), and the arguments (values) passed to the SDK method at runtime.

## Evaluation

The test case fails if you can find sensitive user data being passed to these SDK methods in the app code, indicating that the app is sharing sensitive user data with the third-party SDK.
