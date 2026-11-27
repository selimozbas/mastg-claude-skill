# MASTG-DEMO-0058: Using KeyGenParameterSpec with a Broken ECB Block Mode

- **platform:** android
- **test:** MASTG-TEST-0350
- **code:** kotlin

## Sample

This code demonstrates the risks of using AES in ECB mode (which is a broken mode of operation) using three scenarios:

1. Importing a raw AES key into AndroidKeyStore with the purpose "decrypt" and mode "ECB"
2. Importing a raw AES key into AndroidKeyStore with the purpose "encrypt" and mode "ECB"
3. Generating an AES key in AndroidKeyStore with the purpose "encrypt" or "decrypt" and mode "ECB"

Current versions of Android prohibit the use of keys with ECB in some cases. For example, it is possible to use such a key for decryption but not to encrypt data by default, unless randomized encryption is explicitly disabled (bad practice).

**`MastgTest.kt`**

```kotlin
package org.owasp.mastestapp

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.security.keystore.KeyProtection
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import android.util.Base64
import javax.crypto.spec.SecretKeySpec

class MastgTest(private val context: Context) {

    fun mastgTest(): String {

        val results = mutableListOf<String>()
        var rawKey: SecretKey? = null
        var encryptedData: ByteArray? = null
        var decryptedData: ByteArray? = null

        try {
            // Suppose we received the raw key from a secure source and we want to use it for decryption.
            val rawKeyString = "43ede5660e82123ee091d6b4c8f7d150"
            val keyBytes = rawKeyString.chunked(2).map { it.toInt(16).toByte() }.toByteArray()
            rawKey = SecretKeySpec(keyBytes, KeyProperties.KEY_ALGORITHM_AES)

            // The cipher text is 'Hello from OWASP MASTG!' AES/ECB encrypted using CyberChef:
            // https://gchq.github.io/CyberChef/#recipe=AES_Encrypt(%7B'option':'Hex','string':'43ede5660e82123ee091d6b4c8f7d150'%7D,%7B'option':'Hex','string':''%7D,'ECB','Raw','Hex',%7B'option':'Hex','string':''%7D)&input=SGVsbG8gZnJvbSBPV0FTUCBNQVNURyE
            val encryptedDataString = "20b0eef4e5ad3d8984a4fb94f6001885f0ce25104cb8251f600624b46dcefb92"
            encryptedData = encryptedDataString.chunked(2).map { it.toInt(16).toByte() }.toByteArray()

            val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
            val alias = "importedAesKey"
            val entry = KeyStore.SecretKeyEntry(rawKey)
            val protection = KeyProtection.Builder(KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_ECB)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_PKCS7)
                .build()
            keyStore.setEntry(alias, entry, protection)
            val importedKey = keyStore.getKey(alias, null) as SecretKey
            val cipher2 = Cipher.getInstance("AES/ECB/PKCS7Padding").apply {
                init(Cipher.DECRYPT_MODE, importedKey)
            }
            decryptedData = cipher2.doFinal(encryptedData)
            val decryptedString = String(decryptedData)
            results.add("\n[*] Keystore-imported AES ECB key decryption (plaintext):\n\n$decryptedString")
        } catch (e: Exception) {
            results.add("\n[!] Keystore-imported AES ECB key decryption error:\n\n${e.message}")
        }

        // Import the raw key into AndroidKeyStore with the purpose "encrypt" and mode "ECB"
        // The import succeeds in this case because we explicitly disable randomized encryption (bad practice)
        try {
            if (rawKey == null || encryptedData == null) {
                throw IllegalStateException("Key or data missing for encryption")
            }
            val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
            val alias = "importedAesKey2"
            val entry = KeyStore.SecretKeyEntry(rawKey)
            val protection = KeyProtection.Builder(KeyProperties.PURPOSE_ENCRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_ECB)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_PKCS7)
                .setRandomizedEncryptionRequired(false) // For demonstration purposes, we disable randomized encryption
                .build()
            keyStore.setEntry(alias, entry, protection)
            val importedKey = keyStore.getKey(alias, null) as SecretKey
            val cipher3 = Cipher.getInstance("AES/ECB/PKCS7Padding").apply {
                init(Cipher.ENCRYPT_MODE, importedKey)
            }
            val encryptedBytes = cipher3.doFinal(decryptedData)
            val encrypted = Base64.encodeToString(encryptedBytes, Base64.DEFAULT)

            results.add("\n\n[*] Keystore-imported AES ECB key encryption (ciphertext):\n\n$encrypted")
        } catch (e: Exception) {
            results.add("\n\n[!] Keystore-imported AES ECB key encryption error:\n\n${e.message}")
        }

        // Generate a raw key in the AndroidKeyStore with the purpose "encrypt" or "decrypt" and and mode "ECB"
        // The generation fails in this case because we don't disable randomized encryption
        try {
            val keyAlias = "testKeyGenParameter"
            val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
            val spec = KeyGenParameterSpec.Builder(
                keyAlias,
                KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
            )
                .setBlockModes(KeyProperties.BLOCK_MODE_ECB)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_PKCS7)
                // .setRandomizedEncryptionRequired(false) // Disabling randomized encryption would allow the key to be used in ECB mode.
                .build()
            KeyGenerator.getInstance(
                KeyProperties.KEY_ALGORITHM_AES,
                "AndroidKeyStore"
            ).apply {
                init(spec)
                generateKey()
            }

            val secretKey = keyStore.getKey(keyAlias, null) as SecretKey
            val cipher = Cipher.getInstance("AES/ECB/PKCS7Padding").apply {
                init(Cipher.ENCRYPT_MODE, secretKey)
            }
            val encrypted = Base64.encodeToString(cipher.doFinal(decryptedData), Base64.DEFAULT)
            results.add("\n[*] Keystore-generated AES ECB key encryption (ciphertext):\n\n$encrypted")
        } catch (e: Exception) {
            results.add("\n[!] Keystore-generated AES ECB error:\n\n${e.message}")
        }

        return results.joinToString("\n")
    }
}
```

When executing the code, you will see the following results for each of the three scenarios:

1. Decryption succeeds because that's always allowed.
2. Encryption succeeds. The import succeeds in this case because we explicitly disable randomized encryption (bad practice). Otherwise, `KeyStore.setEntry` would fail with an error similar to the one for scenario 3.
3. Encryption cannot even happen because the generation fails (`KeyGenerator.init` specifically) due to randomized encryption not being disabled. The error says `"Randomized encryption (IND-CPA) required but may be violated by block mode: ECB. See android.security.keystore.KeyGenParameterSpec documentation"`.

## Steps

1. Install the app on a device ([MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md))
2. Make sure you have [MASTG-TOOL-0145: Frooky](../../../tools/generic/MASTG-TOOL-0145.md) installed on your machine and the frida-server running on the device
3. Run `run.sh` to spawn the app with Frida
4. Click the **Start** button
5. Stop the script by pressing `Ctrl+C` and/or `q` to quit the Frida CLI

These are the relevant methods we are hooking to detect the use of ECB and whether randomized encryption is disabled:

- Setting block modes:
    - [`KeyGenParameterSpec.Builder#setBlockModes(...)`](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setBlockModes(java.lang.String[]))
    - [`KeyProtection.Builder#setBlockModes(...)`](https://developer.android.com/reference/android/security/keystore/KeyProtection.Builder#setBlockModes(java.lang.String[])).
- Enabling/disabling randomized encryption:
    - [`KeyGenParameterSpec.Builder#setRandomizedEncryptionRequired`](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setRandomizedEncryptionRequired(boolean))
    - [`KeyProtection.Builder#setRandomizedEncryptionRequired`](https://developer.android.com/reference/android/security/keystore/KeyProtection.Builder#setRandomizedEncryptionRequired(boolean))

**`hooks.json`**

```json
{
    "category": "CRYPTO",
    "hooks": [
    {
      "class": "android.security.keystore.KeyGenParameterSpec$Builder",
      "methods": [
        "setBlockModes",
        "setRandomizedEncryptionRequired"
      ]
    },
    {
      "class": "android.security.keystore.KeyProtection$Builder",
      "methods": [
        "setBlockModes",
        "setRandomizedEncryptionRequired"
      ]
    }
  ]
}
```

**`run.sh`**

```bash
#!/bin/bash
frooky -U -f org.owasp.mastestapp --platform android hooks.json
```

## Observation

The output shows all instances of block modes that were found at runtime. A backtrace is also provided to help identify the location in the code. If randomized encryption is disabled, that is also indicated in the output.

**`output.json`**

```json
{
  "type": "summary",
  "hooks": [
    {
      "class": "android.security.keystore.KeyGenParameterSpec$Builder",
      "method": "setBlockModes",
      "overloads": [
        {
          "args": [
            "[Ljava.lang.String;"
          ]
        }
      ]
    },
    {
      "class": "android.security.keystore.KeyGenParameterSpec$Builder",
      "method": "setRandomizedEncryptionRequired",
      "overloads": [
        {
          "args": [
            "boolean"
          ]
        }
      ]
    },
    {
      "class": "android.security.keystore.KeyProtection$Builder",
      "method": "setBlockModes",
      "overloads": [
        {
          "args": [
            "[Ljava.lang.String;"
          ]
        }
      ]
    },
    {
      "class": "android.security.keystore.KeyProtection$Builder",
      "method": "setRandomizedEncryptionRequired",
      "overloads": [
        {
          "args": [
            "boolean"
          ]
        }
      ]
    }
  ],
  "totalHooks": 4,
  "errors": [],
  "totalErrors": 0
}
{
  "id": "69fcc602-8499-4746-8ee7-97c956bbd723",
  "type": "hook",
  "category": "CRYPTO",
  "time": "2026-01-23T10:39:26.826Z",
  "class": "android.security.keystore.KeyProtection$Builder",
  "method": "setBlockModes",
  "instanceId": 200219135,
  "stackTrace": [
    "android.security.keystore.KeyProtection$Builder.setBlockModes(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:38)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "[Ljava.lang.String;",
      "value": [
        "ECB"
      ]
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.security.keystore.KeyProtection$Builder",
      "value": "<instance: android.security.keystore.KeyProtection$Builder>",
      "runtimeType": "android.security.keystore.KeyProtection$Builder",
      "instanceId": "200219135",
      "instanceToString": "android.security.keystore.KeyProtection$Builder@bef19ff"
    }
  ]
}
{
  "id": "e6d0e206-a1d8-4a81-a8d6-a2724544e2b2",
  "type": "hook",
  "category": "CRYPTO",
  "time": "2026-01-23T10:39:26.846Z",
  "class": "android.security.keystore.KeyProtection$Builder",
  "method": "setBlockModes",
  "instanceId": 262917418,
  "stackTrace": [
    "android.security.keystore.KeyProtection$Builder.setBlockModes(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:63)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "[Ljava.lang.String;",
      "value": [
        "ECB"
      ]
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.security.keystore.KeyProtection$Builder",
      "value": "<instance: android.security.keystore.KeyProtection$Builder>",
      "runtimeType": "android.security.keystore.KeyProtection$Builder",
      "instanceId": "262917418",
      "instanceToString": "android.security.keystore.KeyProtection$Builder@fabcd2a"
    }
  ]
}
{
  "id": "4e405ddc-7d7d-4854-8c42-df0e94818756",
  "type": "hook",
  "category": "CRYPTO",
  "time": "2026-01-23T10:39:26.848Z",
  "class": "android.security.keystore.KeyProtection$Builder",
  "method": "setRandomizedEncryptionRequired",
  "instanceId": 262917418,
  "stackTrace": [
    "android.security.keystore.KeyProtection$Builder.setRandomizedEncryptionRequired(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:65)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "boolean",
      "value": false
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.security.keystore.KeyProtection$Builder",
      "value": "<instance: android.security.keystore.KeyProtection$Builder>",
      "runtimeType": "android.security.keystore.KeyProtection$Builder",
      "instanceId": "262917418",
      "instanceToString": "android.security.keystore.KeyProtection$Builder@fabcd2a"
    }
  ]
}
{
  "id": "67452c16-d74c-4312-97da-f52c3933cb06",
  "type": "hook",
  "category": "CRYPTO",
  "time": "2026-01-23T10:39:26.858Z",
  "class": "android.security.keystore.KeyGenParameterSpec$Builder",
  "method": "setBlockModes",
  "instanceId": 220550939,
  "stackTrace": [
    "android.security.keystore.KeyGenParameterSpec$Builder.setBlockModes(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:89)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "[Ljava.lang.String;",
      "value": [
        "ECB"
      ]
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.security.keystore.KeyGenParameterSpec$Builder",
      "value": "<instance: android.security.keystore.KeyGenParameterSpec$Builder>",
      "runtimeType": "android.security.keystore.KeyGenParameterSpec$Builder",
      "instanceId": "220550939",
      "instanceToString": "android.security.keystore.KeyGenParameterSpec$Builder@d25571b"
    }
  ]
}
```

## Evaluation

The test fails because the `KeyGenParameterSpec.Builder#setBlockModes(...)` and `KeyProtection.Builder#setBlockModes(...)` methods have been called with ECB.

**`evaluation.txt`**

```
Class: android.security.keystore.KeyProtection$Builder, Method: setBlockModes, Block modes: ECB
Class: android.security.keystore.KeyProtection$Builder, Method: setBlockModes, Block modes: ECB
Class: android.security.keystore.KeyGenParameterSpec$Builder, Method: setBlockModes, Block modes: ECB
```

**`evaluate.sh`**

```bash
#!/bin/bash

jq -r -s '
  flatten
  | .[]
  | select(
      .method=="setBlockModes"
      and any(.inputParameters[]?.value[]?; . == "ECB")
    )
  | "Class: \(.class), Method: \(.method), Block modes: \([.inputParameters[]?.value[]?] | join(", "))"
' output.json > evaluation.txt
```

Regardless of whether the encryption succeeds or not, ECB should never be used in security-sensitive apps. Also, being present in the app may indicate issues in other parts of the app ecosystem (e.g., backend services).
