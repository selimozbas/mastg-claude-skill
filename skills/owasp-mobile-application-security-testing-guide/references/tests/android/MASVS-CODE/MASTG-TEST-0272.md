# MASTG-TEST-0272: Identify Dependencies with Known Vulnerabilities in the Android Project

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0044

## Overview

In this test case we will identify dependencies in Android Studio.

## Steps

1. Use [MASTG-TECH-0131: Software Composition Analysis (SCA) of Android Dependencies at Build Time](../../../techniques/android/MASTG-TECH-0131.md) to scan through the build environment of Android Studio by using Gradle.

## Observation

The output should include the dependency and the CVE identifiers for any dependency with known vulnerabilities.

## Evaluation

The test case fails if you can find dependencies with known vulnerabilities.
