# MASTG-TEST-0263: Logging of StrictMode Violations

- **platform:** android
- **type:** dynamic, logs
- **maswe:** MASWE-0061

## Overview

This test checks whether an app enables [`StrictMode`](../../../guide/0x05i-Testing-Code-Quality-and-Build-Settings.md#strictmode) in production. While useful for developers to log policy violations such as disk I/O or network operations in production apps, leaving `StrictMode` enabled can expose sensitive implementation details in the logs that could be exploited by attackers.

The target of this test is the production build of the app.

## Steps

1. Use [MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md) to install the app.
2. Use [MASTG-TECH-0009: Monitoring System Logs](../../../techniques/android/MASTG-TECH-0009.md) to show the system logs `StrictMode` creates.
3. Open the app and let it execute.

## Observation

The output should contain a list of log statements related to `StrictMode`.

## Evaluation

The test case fails if an app logs any `StrictMode` policy violations.
