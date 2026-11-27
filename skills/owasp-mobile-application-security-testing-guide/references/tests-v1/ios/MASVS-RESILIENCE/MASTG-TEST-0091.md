# MASTG-TEST-0091: Testing Reverse Engineering Tools Detection

- **platform:** ios
- **profiles:** R
- **masvs_v2_id:** MASVS-RESILIENCE-4
- **masvs_v1_id:** MSTG-RESILIENCE-4
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0354: Runtime Use of Hook Detection Techniques](../../../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0354.md). New version available in MASTG V2

## Overview

Launch the app with various reverse engineering tools and frameworks installed on your test device, such as [MASTG-TOOL-0031: Frida](../../../tools/generic/MASTG-TOOL-0031.md), [MASTG-TOOL-0139: ElleKit](../../../tools/ios/MASTG-TOOL-0139.md), or [MASTG-TOOL-0066: SSL Kill Switch 3](../../../tools/ios/MASTG-TOOL-0066.md).

The app should respond in some way to the presence of those tools. For example by:

- Alerting the user and asking for accepting liability.
- Preventing execution by gracefully terminating.
- Securely wiping any sensitive data stored on the device.
- Reporting to a backend server, e.g, for fraud detection.

Next, work on bypassing the detection of the reverse engineering tools and answer the following questions:

- Can the mechanisms be bypassed trivially (e.g., by hooking a single API function)?
- How difficult is identifying the detection code via static and dynamic analysis?
- Did you need to write custom code to disable the defenses? How much time did you need?
- What is your assessment of the difficulty of bypassing the mechanisms?
