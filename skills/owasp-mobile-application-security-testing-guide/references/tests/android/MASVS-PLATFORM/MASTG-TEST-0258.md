# MASTG-TEST-0258: References to Keyboard Caching Attributes in UI Elements

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0036
- **best-practices:** MASTG-BEST-0019
- **knowledge:** MASTG-KNOW-0055

## Overview

This test verifies that the app appropriately configures text input fields to prevent the keyboard from caching sensitive information, such as passwords or personal data.

Android apps can configure the behavior of text input fields using:

- From layout files within the `res/layout` directory:
    - Using the `android:inputType` XML attributes.
- Programmatically in the code:
    - By calling the `setInputType` method on input fields and passing appropriate input type values.
    - In Jetpack Compose, by using the [`KeyboardOptions` constructors](https://developer.android.com/reference/kotlin/androidx/compose/foundation/text/KeyboardOptions#public-constructors_1) and setting the `keyboardType` and `autoCorrect` parameters.

See section "Non-Caching Input Types" in [MASTG-KNOW-0055: Keyboard Cache](../../../knowledge/android/MASVS-STORAGE/MASTG-KNOW-0055.md) for more details on the input types that prevent keyboard caching of sensitive information.

## Steps

1. Use [MASTG-TECH-0013: Reverse Engineering Android Apps](../../../techniques/android/MASTG-TECH-0013.md) to reverse engineer the app.
2. Use [MASTG-TECH-0014: Static Analysis on Android](../../../techniques/android/MASTG-TECH-0014.md) to look for the relevant APIs.
3. Use [MASTG-TECH-0007: Exploring the App Package](../../../techniques/android/MASTG-TECH-0007.md) to extract the layout files from the app package.

## Observation

The output should include:

- All `android:inputType` XML attributes, if using XML for the UI.
- All calls to the `setInputType` method and the input type values passed to it.

## Evaluation

The test case fails if there are any fields handling sensitive data for which the app does not use non-caching input types.
