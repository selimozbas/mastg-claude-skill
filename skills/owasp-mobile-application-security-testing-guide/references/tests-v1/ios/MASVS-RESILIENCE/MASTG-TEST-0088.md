# MASTG-TEST-0088: Testing Jailbreak Detection

- **platform:** ios
- **profiles:** R
- **masvs_v2_id:** MASVS-RESILIENCE-1
- **masvs_v1_id:** MSTG-RESILIENCE-1
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0240: Jailbreak Detection in Code](../../../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0240.md), [MASTG-TEST-0241: Runtime Use of Jailbreak Detection Techniques](../../../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0241.md). New version available in MASTG V2

## Overview

To test for jailbreak detection install the app on a jailbroken device.

**Launch the app and see what happens:**

If it implements jailbreak detection, you might notice one of the following things:

- The app crashes and closes immediately, without any notification.
- A pop-up window indicates that the app won't run on a jailbroken device.

Note that crashes might be an indicator of jailbreak detection but the app may be crashing for any other reasons, e.g. it may have a bug. We recommend to test the app on non-jailbroken device first, especially when you're testing preproduction versions.

**Launch the app and try to bypass Jailbreak Detection using an automated tool:**

If it implements jailbreak detection, you might be able to see indicators of that in the output of the tool. See [MASTG-TECH-0152: Bypassing Jailbreak Detection](../../../techniques/ios/MASTG-TECH-0152.md).

**Reverse Engineer the app:**

The app might be using techniques that are not implemented in the automated tools that you've used. If that's the case you must reverse engineer the app to find proofs. See [MASTG-KNOW-0084: Jailbreak Detection](../../../knowledge/ios/MASVS-RESILIENCE/MASTG-KNOW-0084.md).
