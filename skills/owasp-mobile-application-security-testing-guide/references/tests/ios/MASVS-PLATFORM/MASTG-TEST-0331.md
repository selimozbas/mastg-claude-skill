# MASTG-TEST-0331: Use of Deprecated WebView APIs

- **platform:** ios
- **type:** static, code
- **maswe:** MASWE-0035
- **best-practices:** MASTG-BEST-0032
- **knowledge:** MASTG-KNOW-0076

## Overview

In this test, we look for references to `UIWebView` ([MASTG-KNOW-0076: WebViews](../../../knowledge/ios/MASVS-PLATFORM/MASTG-KNOW-0076.md)), a deprecated component since iOS 12.0, in favor of `WKWebView`. `UIWebView` presents security and performance risks: it does not allow JavaScript to be fully disabled, lacks process isolation (which `WKWebView` provides), and doesn't support modern web security features like Content Security Policy (CSP).

## Steps

1. Use [MASTG-TECH-0058: Exploring the App Package](../../../techniques/ios/MASTG-TECH-0058.md) to extract the relevant binaries from app package.
2. Use [MASTG-TECH-0066: Static Analysis on iOS](../../../techniques/ios/MASTG-TECH-0066.md) to look for the relevant APIs in the app binaries.

## Observation

The output should contain a list of locations where `UIWebView`s are used.

## Evaluation

The test case fails if any use of `UIWebView` is found in the app.
