# MASTG-TEST-0017: Testing Confirm Credentials

- **platform:** android
- **profiles:** L2
- **masvs_v2_id:** MASVS-AUTH-2
- **masvs_v1_id:** MSTG-AUTH-1, MSTG-STORAGE-11
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0327: References to APIs for Event-Bound Biometric Authentication](../../../tests/android/MASVS-AUTH/MASTG-TEST-0327.md), [MASTG-TEST-0330: References to APIs for Keys used in Biometric Authentication with Extended Validity Duration](../../../tests/android/MASVS-AUTH/MASTG-TEST-0330.md). New version available in MASTG V2

## Overview

## Static Analysis

Make sure that the unlocked key is used during the application flow. For example, the key may be used to decrypt local storage or a message received from a remote endpoint. If the application simply checks whether the user has unlocked the key or not, the application may be vulnerable to a local authentication bypass.

## Dynamic Analysis

Validate the duration of time (seconds) for which the key is authorized to be used after the user is successfully authenticated. This is only needed if `setUserAuthenticationRequired` is used.
