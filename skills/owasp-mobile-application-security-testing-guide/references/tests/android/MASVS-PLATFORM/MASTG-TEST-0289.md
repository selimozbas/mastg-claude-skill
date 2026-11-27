# MASTG-TEST-0289: Runtime Verification of Sensitive Content Exposure in Screenshots During App Backgrounding

- **platform:** android
- **type:** dynamic, filesystem, manual
- **maswe:** MASWE-0038
- **best-practices:** MASTG-BEST-0014
- **knowledge:** MASTG-KNOW-0053
- **prerequisites:** identify-sensitive-screens

## Overview

This test verifies that the app hides sensitive content from the screen when it moves to the background. This is important because Android captures a task screenshot of the app UI when it moves to the background. This screenshot is used for the [Recents screen](https://developer.android.com/guide/components/activities/recents) and transitions, and can expose sensitive content if the app does not protect it.

## Steps

1. Exercise your app until you get to each of the screens identified as sensitive. While on each of those screens, move the app to the background (for example by pressing **Home** or opening the **Recents screen** and exiting it) and continue to the next screen.
2. Use [MASTG-TECH-0002: Host-Device Data Transfer](../../../techniques/android/MASTG-TECH-0002.md) to copy the screenshots taken by the system to your laptop for further analysis. The system stores the screenshots in their containers `/data/system_ce/0/snapshots` or `/data/system`.

## Observation

The output should include a collection of screenshots cached when the app entered the background state.

## Evaluation

The test case fails if any screenshot displays sensitive data that should have been protected.

**Further Validation Required:**

Inspect each screenshot visually, looking for sensitive information such as passwords, tokens, personally identifiable information, or other sensitive content that should not be exposed when the app is in the background.
