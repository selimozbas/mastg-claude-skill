# MASTG-TEST-0288: Debugging Symbols in Native Binaries

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0061

## Overview

This test checks whether the app includes debugging symbols in its native binaries. Debugging symbols can provide valuable information during reverse engineering and vulnerability analysis by exposing sensitive implementation details such as function names, variable names, and source file references.

## Steps

1. Use [MASTG-TECH-0140: Obtaining Debugging Information and Symbols](../../../techniques/android/MASTG-TECH-0140.md) to retrieve any debugging information present in the native binaries.

## Observation

The output should identify all instances of debugging information in the native binaries.

## Evaluation

The test case fails if debugging information is present in any native binary, including if actual debugging symbols were successfully extracted.
