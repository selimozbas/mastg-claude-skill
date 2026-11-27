# MASTG-TEST-0225: Usage of Insecure APK Signature Key Size

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0056
- **knowledge:** MASTG-KNOW-0003

## Overview

For Android apps, the cryptographic strength of the APK signature is essential for maintaining the app's integrity and authenticity. Using a signature key with insufficient length, such as an RSA key shorter than 2048 bits, weakens security, making it easier for attackers to compromise the signature. This vulnerability could allow malicious actors to forge signatures, tamper with the app's code, or distribute unauthorized, modified versions.

## Steps

1. Use [MASTG-TECH-0116: Obtaining Information about the APK Signature](../../../techniques/android/MASTG-TECH-0116.md) to list the additional signature information.

## Observation

The output should contain the information about the key size in a line like: `Signer #1 key size (bits):`.

## Evaluation

The test case fails if any of the key sizes (in bits) is less than 2048 (RSA). For example, `Signer #1 key size (bits): 1024`.
