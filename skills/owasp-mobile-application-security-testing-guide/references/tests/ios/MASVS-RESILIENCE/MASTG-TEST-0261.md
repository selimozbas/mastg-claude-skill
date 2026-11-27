# MASTG-TEST-0261: Debuggable Entitlement Enabled in the entitlements.plist

- **platform:** ios
- **type:** static, code
- **maswe:** MASWE-0063
- **knowledge:** MASTG-KNOW-0062

## Overview

The test evaluates whether an iOS application is configured to allow debugging. If an app is debuggable, attackers can leverage debugging tools (see [MASTG-TECH-0084: Debugging](../../../techniques/ios/MASTG-TECH-0084.md)) to analyse the runtime behaviour of the app, and potentially compromise sensitive data or functionality.

## Steps

1. Use [MASTG-TECH-0058: Exploring the App Package](../../../techniques/ios/MASTG-TECH-0058.md) to unzip the app package.
2. Use [MASTG-TECH-0111: Extracting Entitlements from MachO Binaries](../../../techniques/ios/MASTG-TECH-0111.md) to extract entitlements from the main binary.

## Observation

The output should contain the entitlements embedded in the app.

## Evaluation

The test case fails if the `get-task-allow` entitlement is present and set to `true`.
