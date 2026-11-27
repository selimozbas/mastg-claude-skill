# MASTG-TEST-0314: Runtime Monitoring of Text Fields Eligible for Keyboard Caching

- **platform:** ios
- **type:** dynamic, hooks
- **maswe:** MASWE-0036
- **best-practices:** MASTG-BEST-0026
- **knowledge:** MASTG-KNOW-0100
- **prerequisites:** identify-sensitive-data

## Overview

This test complements [MASTG-TEST-0313: References to APIs for Preventing Keyboard Caching of Text Fields](MASTG-TEST-0313.md). It monitors text inputs in the app at runtime, for example [`UITextField`](https://developer.apple.com/documentation/uikit/uitextfield), [`UITextView`](https://developer.apple.com/documentation/uikit/uitextview) or [`UISearchBar`](https://developer.apple.com/documentation/uikit/uisearchbar), and checks whether they are eligible for keyboard caching when the user enters sensitive information.

## Steps

1. Use [MASTG-TECH-0056: Installing Apps](../../../techniques/ios/MASTG-TECH-0056.md) to install the app.
2. Use [MASTG-TECH-0095: Method Hooking](../../../techniques/ios/MASTG-TECH-0095.md) to hook the relevant APIs.
3. Exercise the app extensively to trigger as many flows as possible and enter sensitive data wherever you can.

## Observation

The output should allow the tester to associate each text entry with the corresponding input field and its protection status. At minimum it should contain:

- The input widget details, including class and accessibility identifier when available.
- The input traits relevant to keyboard caching, for example: `isSecureTextEntry`, `autocorrectionType`, `spellCheckingType`, and any other traits or flags that influence keyboard prediction or caching.
- The entered values so they can be correlated with sensitive information.

## Evaluation

The test case fails if any UI inputs that may handle sensitive values (for example, usernames, passwords, email addresses, credit card numbers, recovery codes) are eligible for keyboard caching. This occurs when:

- `isSecureTextEntry` is not enabled, or
- `autocorrectionType` is set to `default` or `yes`, or
- `spellCheckingType` is set to `default` or `yes`.

**Expected False Negatives:**

This test may produce false negatives if the app uses custom text input controls that do not rely on standard UIKit classes such as `UITextField` or `UITextView` (for example in custom UI frameworks or game engines), or if text entry is handled through nonstandard abstractions that prevent reliable observation of input traits at runtime.
