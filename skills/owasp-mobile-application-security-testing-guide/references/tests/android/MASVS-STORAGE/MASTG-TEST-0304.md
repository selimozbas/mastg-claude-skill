# MASTG-TEST-0304: References to Sensitive Data Unencrypted via Android Room Database

- **platform:** android
- **type:** static, code
- **maswe:** MASWE-0001
- **knowledge:** MASTG-KNOW-0037
- **status:** placeholder

> **Placeholder test.** Upstream has not written this test yet; only the intent below exists.
>
> This test checks if the app uses the default SQLite API (e.g., `SQLiteOpenHelper`, `context.openOrCreateDatabase`) to store sensitive data (e.g., tokens, PII) in an unencrypted database file within the app's sandbox. It confirms the absence of secure alternatives like SQLCipher or encrypted databases.
