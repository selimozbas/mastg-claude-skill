# MASTG-TEST-0306: References to Sensitive Data Stored Unencrypted via Android Room DB

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0001
- **status:** placeholder

> **Placeholder test.** Upstream has not written this test yet; only the intent below exists.
>
> This test checks if the app uses the Android Room Persistence Library to store sensitive data (e.g., tokens, PII) without integrating an encryption layer (e.g., SQLCipher). It confirms the database file is stored in plaintext within the app's private sandbox.
