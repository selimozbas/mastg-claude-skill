# MASTG-DEMO-0106: Extracting Sensitive Data from Cipher.doFinal via Frida Hooking

- **platform:** android
- **test:** MASTG-TEST-0341
- **kind:** fail
- **code:** kotlin

## Sample

This sample encrypts and decrypts a sensitive API key using AES/GCM via the Android KeyStore. The app does not implement any runtime hook detection mechanisms. On the contrary, [MASTG-DEMO-0107: Detecting Frida hooks and terminating the application on response](MASTG-DEMO-0107.md) demonstrates a runtime hook detection mechanism.

!!! note
    This is a series of correlated tests.

    - This test is a failed test (failed defence/successful attack) against a data exfiltration attack.
    - [MASTG-DEMO-0107: Detecting Frida hooks and terminating the application on response](MASTG-DEMO-0107.md) is a successful test (successful defense/failed attack) against the attack of `MASTG-DEMO-0106`.
    - [MASTG-DEMO-0108: Bypassing Frida Detection in /proc/self/maps to Extract Sensitive Data](MASTG-DEMO-0108.md) is a failed test (failed defence/successful attack) against the defenses of [MASTG-DEMO-0107: Detecting Frida hooks and terminating the application on response](MASTG-DEMO-0107.md) by using a more "complex" attack.

**`MastgTest.kt`**

```kotlin
package org.owasp.mastestapp

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.Base64
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

class MastgTest(private val context: Context) {

    private val sensitiveApiKey = "sk-OWASP-MAS-SuperSecretKey-1234567890"
    private val keyAlias = "mastgCipherKey"

    private fun getOrCreateSecretKey(): SecretKey {
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        return if (keyStore.containsAlias(keyAlias)) {
            (keyStore.getEntry(keyAlias, null) as KeyStore.SecretKeyEntry).secretKey
        } else {
            KeyGenerator.getInstance(
                KeyProperties.KEY_ALGORITHM_AES,
                "AndroidKeyStore"
            ).apply {
                init(
                    KeyGenParameterSpec.Builder(
                        keyAlias,
                        KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
                    )
                        .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                        .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                        .build()
                )
            }.generateKey()
        }
    }

    fun mastgTest(): String {
        return try {
            val key = getOrCreateSecretKey()

            // Encrypt the sensitive API key
            val encryptCipher = Cipher.getInstance("AES/GCM/NoPadding")
            encryptCipher.init(Cipher.ENCRYPT_MODE, key)
            val iv = encryptCipher.iv
            val encryptedBytes = encryptCipher.doFinal(sensitiveApiKey.toByteArray(Charsets.UTF_8))
            val encryptedData = Base64.encodeToString(iv + encryptedBytes, Base64.DEFAULT)

            // Decrypt to verify
            val decodedData = Base64.decode(encryptedData, Base64.DEFAULT)
            val ivFromData = decodedData.copyOfRange(0, 12)
            val ciphertext = decodedData.copyOfRange(12, decodedData.size)

            val decryptCipher = Cipher.getInstance("AES/GCM/NoPadding")
            decryptCipher.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(128, ivFromData))
            val decryptedBytes = decryptCipher.doFinal(ciphertext)
            val decryptedString = String(decryptedBytes, Charsets.UTF_8)

            "Encryption and decryption successful.\n" +
                "Encrypted: $encryptedData\n" +
                "Decrypted: $decryptedString"
        } catch (e: Exception) {
            "Error: ${e.message}"
        }
    }
}
```

## Steps

1. Install the app on a device ([MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md))
2. Make sure you have [MASTG-TOOL-0145: Frooky](../../../tools/generic/MASTG-TOOL-0145.md) installed on your machine and the frida-server running on the device
3. Run `run.sh` to spawn the app with Frida
4. Click the **Start** button
5. Stop the script by pressing `Ctrl+C` and/or `q` to quit the Frida CLI

**`hooks.json`**

```json
{
  "category": "CRYPTO",
  "hooks": [
    {
      "class": "javax.crypto.Cipher",
      "methods": [
        "doFinal"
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

The output contains all instances of `Cipher.doFinal()` method calls found at runtime. A backtrace is also provided to help identify the location in the code. The first `doFinal` call reveals the sensitive API key in plaintext as the input parameter during encryption and the second call reveals it as the return value during decryption.

**`output.json`**

```json
{
    "type": "summary",
    "hooks": [
        {
            "class": "javax.crypto.Cipher",
            "method": "doFinal",
            "overloads": [
                {
                    "args": [
                        "java.nio.ByteBuffer",
                        "java.nio.ByteBuffer"
                    ]
                },
                {
                    "args": [
                        "[B",
                        "int"
                    ]
                },
                {
                    "args": [
                        "[B",
                        "int",
                        "int",
                        "[B"
                    ]
                },
                {
                    "args": [
                        "[B",
                        "int",
                        "int",
                        "[B",
                        "int"
                    ]
                },
                {
                    "args": []
                },
                {
                    "args": [
                        "[B"
                    ]
                },
                {
                    "args": [
                        "[B",
                        "int",
                        "int"
                    ]
                }
            ]
        }
    ],
    "totalHooks": 7,
    "errors": [],
    "totalErrors": 0
}
{
    "id": "292363a7-8955-4051-9855-fed077c7226f",
    "type": "hook",
    "category": "CRYPTO",
    "time": "2026-02-09T14:00:41.068Z",
    "class": "javax.crypto.Cipher",
    "method": "doFinal",
    "instanceId": 55738552,
    "stackTrace": [
        "javax.crypto.Cipher.doFinal(Native Method)",
        "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:48)",
        "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
        "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
        "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
        "java.lang.Thread.run(Thread.java:1119)"
    ],
    "inputParameters": [
        {
            "declaredType": "[B",
            "value": "sk-OWASP-MAS-SuperSecretKey-1234567890"
        }
    ],
    "returnValue": [
        {
            "declaredType": "[B",
            "value": "0x8bd458cea5ccefd16f2ea6b7604d9e9aa65ca5cf8918b60ce36eb3d1890bb58a447134c8c3d5724984e7cd3eb2e794262ad22273e741..."
        }
    ]
}
{
    "id": "f5b1e085-e2c0-4778-93e2-d3f30bc03438",
    "type": "hook",
    "category": "CRYPTO",
    "time": "2026-02-09T14:00:41.074Z",
    "class": "javax.crypto.Cipher",
    "method": "doFinal",
    "instanceId": 61410961,
    "stackTrace": [
        "javax.crypto.Cipher.doFinal(Native Method)",
        "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:58)",
        "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
        "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
        "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
        "java.lang.Thread.run(Thread.java:1119)"
    ],
    "inputParameters": [
        {
            "declaredType": "[B",
            "value": "0x8bd458cea5ccefd16f2ea6b7604d9e9aa65ca5cf8918b60ce36eb3d1890bb58a447134c8c3d5724984e7cd3eb2e794262ad22273e741..."
        }
    ],
    "returnValue": [
        {
            "declaredType": "[B",
            "value": "sk-OWASP-MAS-SuperSecretKey-1234567890"
        }
    ]
}
```

## Evaluation

The test fails because the hook executes successfully and the sensitive API key `sk-OWASP-MAS-SuperSecretKey-1234567890` is extracted in plaintext from the `Cipher.doFinal()` calls. The app lacks runtime integrity verification, allowing instrumentation tools to intercept cryptographic operations without any defensive response.
