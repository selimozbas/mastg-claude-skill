# MASTG-TEST-0050: Testing Runtime Integrity Checks

- **platform:** android
- **profiles:** R
- **masvs_v2_id:** MASVS-RESILIENCE-2
- **masvs_v1_id:** MSTG-RESILIENCE-6
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0341: Runtime Use of Hook Detection Techniques](../../../tests/android/MASVS-RESILIENCE/MASTG-TEST-0341.md). New version available in MASTG V2

## Effectiveness Assessment

Make sure that all file-based detection of reverse engineering tools is disabled. Then, inject code by using Xposed, Frida, and Substrate, and attempt to install native hooks and Java method hooks. The app should detect the "hostile" code in its memory and respond accordingly.

Work on bypassing the checks with the following techniques:

1. Patch the integrity checks. Disable the unwanted behavior by overwriting the respective bytecode or native code with NOP instructions.
2. Use Frida or Xposed to hook the APIs used for detection and return fake values.
