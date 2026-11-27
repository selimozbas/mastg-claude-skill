# MASTG-TEST-0310: Runtime Use of Reused Initialization Vectors in Symmetric Encryption

- **platform:** android
- **type:** dynamic, hooks
- **maswe:** MASWE-0007
- **status:** placeholder

> **Placeholder test.** Upstream has not written this test yet; only the intent below exists.
>
> Reusing a symmetric key is acceptable when IVs or nonces follow the rules defined for the mode. NIST SP 800 38A states that CBC requires a fresh or unpredictable IV for every encryption. NIST SP 800 38D states that counter based modes require a nonce that never repeats under the same key. Repeating a key and IV or nonce pair defeats confidentiality and can also undermine integrity.
