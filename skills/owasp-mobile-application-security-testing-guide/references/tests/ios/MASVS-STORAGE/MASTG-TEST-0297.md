# MASTG-TEST-0297: Sensitive Data Exposure Through Logging APIs

- **platform:** ios
- **type:** static, code
- **maswe:** MASWE-0005
- **best-practices:** MASTG-BEST-0022
- **knowledge:** MASTG-KNOW-0101
- **prerequisites:** identify-sensitive-data

## Overview

On the iOS platform, logging APIs like `NSLog`, `NSAssert`, `NSCAssert`, `print`, and `printf` can inadvertently lead to the leakage of sensitive information. Log messages are recorded in the console, and you can access them by using [MASTG-TECH-0060: Monitoring System Logs](../../../techniques/ios/MASTG-TECH-0060.md). Although other apps on the device cannot read these logs, direct logging is generally discouraged due to its potential for data leakage.

This test uses static analysis to verify whether an app contains logging APIs that take sensitive data as input.

This test focuses on logged sensitive data. For tests specifically targeting implementation details exposed through logs, see [MASTG-TEST-0358: Implementation Details Exposure Through Logging APIs](../MASVS-RESILIENCE/MASTG-TEST-0358.md) and [MASTG-TEST-0359: Implementation Details Exposure in Logs](../MASVS-RESILIENCE/MASTG-TEST-0359.md).

## Steps

1. Use [MASTG-TECH-0058: Exploring the App Package](../../../techniques/ios/MASTG-TECH-0058.md) to extract the relevant binaries from app package.
2. Use [MASTG-TECH-0066: Static Analysis on iOS](../../../techniques/ios/MASTG-TECH-0066.md) to look for the relevant APIs in the app binaries.

## Observation

The output should include the location of logging functions or other relevant logging references. Check the decompiled code to verify whether they receive sensitive data as input.

## Evaluation

The test case fails if the app contains implemented logging paths that log sensitive data.
