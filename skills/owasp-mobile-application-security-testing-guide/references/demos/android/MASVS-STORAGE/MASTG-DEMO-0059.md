# MASTG-DEMO-0059: Using SharedPreferences to Write Sensitive Data Unencrypted to the App Sandbox

- **platform:** android
- **test:** MASTG-TEST-0287
- **kind:** fail
- **code:** kotlin

## Sample

The sample app stores sensitive data in `SharedPreferences`, which writes XML files inside the app's private sandbox storage.

Under normal Android sandboxing, other apps cannot directly read these files. However, if the app data directory becomes accessible, for example on a rooted or compromised device or through backup extraction, any unencrypted values stored in these XML files can be read directly.

The app stores the following sensitive data using the `SharedPreferences` API, both with and without encryption:

- An AWS key is stored encrypted
- A GitHub token is stored unencrypted
- A set of PEM-encoded private keys is stored unencrypted

When encryption is performed, it uses a securely generated key stored in the Android KeyStore.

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
import androidx.core.content.edit

class MastgTest(private val context: Context) {
    private val awsKey = "AKIAABCDEFGHIJKLMNOP"
    private val githubToken = "ghp_1234567890abcdefghijklmnopqrstuvABCD"
    private val preSharedKeys = hashSetOf(
        "-----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=\n-----END PRIVATE KEY-----",
        "-----BEGIN PRIVATE KEY-----\ngJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=\n-----END PRIVATE KEY-----"
    )
    private val keyAlias = "mastgKey"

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

    private fun encrypt(plainText: String): String {
        val cipher = Cipher.getInstance("AES/GCM/NoPadding")
        cipher.init(Cipher.ENCRYPT_MODE, getOrCreateSecretKey())
        val iv = cipher.iv
        val encryptedBytes = cipher.doFinal(plainText.toByteArray(Charsets.UTF_8))
        val combined = iv + encryptedBytes
        return Base64.encodeToString(combined, Base64.DEFAULT)
    }

    fun mastgTest(): String {
        return try {
            var returnStatus = ""
            val sharedPref = context.getSharedPreferences(
                "MasSharedPref_Sensitive_Data",
                Context.MODE_PRIVATE
            )
            sharedPref.edit {
                putString("UnencryptedGitHubToken", githubToken)
                returnStatus += "[FAIL]: Stored unencrypted sensitive data (Github Token) using putString.\n\n"

                putString("EncryptedAwsKey", encrypt(awsKey))
                returnStatus += "[OK]: Stored encrypted sensitive data (AWS key) using putString.\n\n"

                putStringSet("UnencryptedPreSharedKeys", preSharedKeys)
                returnStatus += "[FAIL]: Stored unencrypted binary keys using putStringSet.\n\n"
            }
            returnStatus
        } catch (e: Exception) {
            "Error during MastgTest: ${e.message ?: "Unknown error"}"
        }
    }
}
```

On a rooted device, you can inspect the shared preferences file created in the app sandbox. For example, run the following command:

```sh
adb shell su -c 'cat /data/data/org.owasp.mastestapp/shared_prefs/MasSharedPref_Sensitive_Data.xml'
```

Which returns:

**`MasSharedPref_Sensitive_Data.xml`**

```xml
<?xml version='1.0' encoding='utf-8' standalone='yes' ?>
<map>
    <string name="EncryptedAwsKey">biRVGn5dDNR9qcRSqLRVNqmf3NU85RNm6P6qDNEpUZ4qE/fc0iLw/RcU+s8FB00K&#10;    </string>
    <set name="UnencryptedPreSharedKeys">
        <string>-----BEGIN PRIVATE KEY-----&#10;MIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=&#10;-----END PRIVATE KEY-----</string>
        <string>-----BEGIN PRIVATE KEY-----&#10;gJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=&#10;-----END PRIVATE KEY-----</string>
    </set>
    <string name="UnencryptedGitHubToken">ghp_1234567890abcdefghijklmnopqrstuvABCD</string>
</map>
```

The unencrypted token and private-key values are visible in the XML file if the app data directory can be accessed.

## Steps

1. Install the app on a device ([MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md))
2. Make sure you have [MASTG-TOOL-0145: Frooky](../../../tools/generic/MASTG-TOOL-0145.md) installed on your machine and the frida-server running on the device
3. Run `run.sh` to spawn the app with Frida
4. Click the **Start** button
5. Stop the script by pressing `Ctrl+C` and/or `q` to quit the Frida CLI

These are the relevant methods we are hooking to detect the use of `SharedPreferences` to write strings:
    - [`SharedPreferences.Editor.putString(...)`](https://developer.android.com/reference/android/content/SharedPreferences.Editor#putString(java.lang.String,%20java.lang.String))
    - [`SharedPreferences.Editor.putStringSet(...)`](https://developer.android.com/reference/android/content/SharedPreferences.Editor#putStringSet(java.lang.String,%20java.util.Set))

Our hooks also trace calls to cryptographic methods to help determine whether the written values are encrypted or not; whether the Android KeyStore is used; and whether Base64 encoding is used to convert binary data to strings:
    - [`javax.crypto.Cipher.*(...)`](https://developer.android.com/reference/javax/crypto/Cipher)
    - [`java.security.KeyStore.*(...)`](https://developer.android.com/reference/java/security/KeyStore)
    - [`javax.crypto.KeyGenerator.*(...)`](https://developer.android.com/reference/javax/crypto/KeyGenerator)
    - [`android.util.Base64.*(...)`](https://developer.android.com/reference/android/util/Base64)

**`hooks.json`**

```json
{
  "category": "STORAGE",
  "hooks": [
    {
      "class": "android.app.SharedPreferencesImpl$EditorImpl",
      "methods": [
        "putString",
        "putStringSet"
      ]
    },
    {
      "class": "javax.crypto.Cipher",
      "methods": [
        "getInstance",
        "doFinal",
        "init",
        "update"
      ]
    },
    {
      "class": "java.security.KeyStore",
      "methods": [
        "setEntry",
        "getEntry"
      ]
    },
    {
      "class": "javax.crypto.KeyGenerator",
      "methods": [
        "getInstance",
        "generateKey"
      ]
    },
    {
      "class": "android.util.Base64",
      "methods": [
        "encodeToString",
        "decode"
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

The output shows all instances of strings written via `SharedPreferences` that were found at runtime. A backtrace is also provided to help identify the corresponding locations in the code.

**`output.json`**

```json
{
  "type": "summary",
  "hooks": [
    {
      "class": "android.app.SharedPreferencesImpl$EditorImpl",
      "method": "putString",
      "overloads": [
        {
          "args": [
            "java.lang.String",
            "java.lang.String"
          ]
        }
      ]
    },
    {
      "class": "android.app.SharedPreferencesImpl$EditorImpl",
      "method": "putStringSet",
      "overloads": [
        {
          "args": [
            "java.lang.String",
            "java.util.Set"
          ]
        }
      ]
    },
    {
      "class": "javax.crypto.Cipher",
      "method": "getInstance",
      "overloads": [
        {
          "args": [
            "java.lang.String"
          ]
        },
        {
          "args": [
            "java.lang.String",
            "java.lang.String"
          ]
        },
        {
          "args": [
            "java.lang.String",
            "java.security.Provider"
          ]
        }
      ]
    },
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
    },
    {
      "class": "javax.crypto.Cipher",
      "method": "init",
      "overloads": [
        {
          "args": [
            "int",
            "java.security.Key"
          ]
        },
        {
          "args": [
            "int",
            "java.security.Key",
            "java.security.AlgorithmParameters"
          ]
        },
        {
          "args": [
            "int",
            "java.security.Key",
            "java.security.AlgorithmParameters",
            "java.security.SecureRandom"
          ]
        },
        {
          "args": [
            "int",
            "java.security.Key",
            "java.security.SecureRandom"
          ]
        },
        {
          "args": [
            "int",
            "java.security.Key",
            "java.security.spec.AlgorithmParameterSpec"
          ]
        },
        {
          "args": [
            "int",
            "java.security.Key",
            "java.security.spec.AlgorithmParameterSpec",
            "java.security.SecureRandom"
          ]
        },
        {
          "args": [
            "int",
            "java.security.cert.Certificate"
          ]
        },
        {
          "args": [
            "int",
            "java.security.cert.Certificate",
            "java.security.SecureRandom"
          ]
        }
      ]
    },
    {
      "class": "javax.crypto.Cipher",
      "method": "update",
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
    },
    {
      "class": "java.security.KeyStore",
      "method": "setEntry",
      "overloads": [
        {
          "args": [
            "java.lang.String",
            "java.security.KeyStore$Entry",
            "java.security.KeyStore$ProtectionParameter"
          ]
        }
      ]
    },
    {
      "class": "java.security.KeyStore",
      "method": "getEntry",
      "overloads": [
        {
          "args": [
            "java.lang.String",
            "java.security.KeyStore$ProtectionParameter"
          ]
        }
      ]
    },
    {
      "class": "javax.crypto.KeyGenerator",
      "method": "getInstance",
      "overloads": [
        {
          "args": [
            "java.lang.String"
          ]
        },
        {
          "args": [
            "java.lang.String",
            "java.lang.String"
          ]
        },
        {
          "args": [
            "java.lang.String",
            "java.security.Provider"
          ]
        }
      ]
    },
    {
      "class": "javax.crypto.KeyGenerator",
      "method": "generateKey",
      "overloads": [
        {
          "args": []
        }
      ]
    },
    {
      "class": "android.util.Base64",
      "method": "encodeToString",
      "overloads": [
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
            "int"
          ]
        }
      ]
    },
    {
      "class": "android.util.Base64",
      "method": "decode",
      "overloads": [
        {
          "args": [
            "java.lang.String",
            "int"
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
            "int"
          ]
        }
      ]
    }
  ],
  "totalHooks": 36,
  "errors": [],
  "totalErrors": 0
}
{
  "id": "01a447e3-123a-4b9a-9eb9-fbad77f9469e",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.666Z",
  "class": "android.app.SharedPreferencesImpl$EditorImpl",
  "method": "putString",
  "instanceId": 55738552,
  "stackTrace": [
    "android.app.SharedPreferencesImpl$EditorImpl.putString(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:61)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "java.lang.String",
      "value": "UnencryptedGitHubToken"
    },
    {
      "declaredType": "java.lang.String",
      "value": "ghp_1234567890abcdefghijklmnopqrstuvABCD"
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.content.SharedPreferences$Editor",
      "value": "<instance: android.content.SharedPreferences$Editor, $className: android.app.SharedPreferencesImpl$EditorImpl>",
      "runtimeType": "android.app.SharedPreferencesImpl$EditorImpl",
      "instanceId": "55738552",
      "instanceToString": "android.app.SharedPreferencesImpl$EditorImpl@35280b8"
    }
  ]
}
{
  "id": "9c70cac2-5f9f-40e9-971a-d730be3c52a5",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.671Z",
  "class": "javax.crypto.Cipher",
  "method": "getInstance",
  "instanceId": "error",
  "stackTrace": [
    "javax.crypto.Cipher.getInstance(Native Method)",
    "org.owasp.mastestapp.MastgTest.encrypt(MastgTest.kt:45)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "java.lang.String",
      "value": "AES/GCM/NoPadding"
    }
  ],
  "returnValue": [
    {
      "declaredType": "javax.crypto.Cipher",
      "value": "<instance: javax.crypto.Cipher>",
      "runtimeType": "javax.crypto.Cipher",
      "instanceId": "110203382",
      "instanceToString": "javax.crypto.Cipher@69191f6"
    }
  ]
}
{
  "id": "f84c02e3-860f-443a-bc49-6470496cdfa2",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.676Z",
  "class": "java.security.KeyStore",
  "method": "getEntry",
  "instanceId": 12077559,
  "stackTrace": [
    "java.security.KeyStore.getEntry(Native Method)",
    "org.owasp.mastestapp.MastgTest.getOrCreateSecretKey(MastgTest.kt:25)",
    "org.owasp.mastestapp.MastgTest.encrypt(MastgTest.kt:46)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "java.lang.String",
      "value": "mastgKey"
    },
    {
      "declaredType": "java.security.KeyStore$ProtectionParameter",
      "value": "void"
    }
  ],
  "returnValue": [
    {
      "declaredType": "java.security.KeyStore$Entry",
      "value": "<instance: java.security.KeyStore$Entry, $className: java.security.KeyStore$SecretKeyEntry>",
      "runtimeType": "java.security.KeyStore$SecretKeyEntry",
      "instanceId": "17494116",
      "instanceToString": "Secret key entry with algorithm AES"
    }
  ]
}
{
  "id": "c23f048e-0eb1-4a37-ac46-97a1188e6c04",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.688Z",
  "class": "javax.crypto.Cipher",
  "method": "init",
  "instanceId": 110203382,
  "stackTrace": [
    "javax.crypto.Cipher.init(Native Method)",
    "javax.crypto.Cipher.init(Cipher.java:1103)",
    "javax.crypto.Cipher.init(Native Method)",
    "org.owasp.mastestapp.MastgTest.encrypt(MastgTest.kt:46)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)"
  ],
  "inputParameters": [
    {
      "declaredType": "int",
      "value": 1
    },
    {
      "declaredType": "java.security.Key",
      "value": {},
      "runtimeType": "android.security.keystore2.AndroidKeyStoreSecretKey",
      "instanceId": "138347213",
      "instanceToString": "android.security.keystore2.AndroidKeyStoreSecretKey@2033f68b"
    },
    {
      "declaredType": "java.security.SecureRandom",
      "value": "<instance: java.security.SecureRandom>",
      "runtimeType": "java.security.SecureRandom",
      "instanceId": "220040851",
      "instanceToString": "OpenSSLRandom"
    }
  ],
  "returnValue": [
    {
      "declaredType": "void",
      "value": "void"
    }
  ]
}
{
  "id": "da7f45f5-46ed-42d3-9be2-fe6f4e500012",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.684Z",
  "class": "javax.crypto.Cipher",
  "method": "init",
  "instanceId": 110203382,
  "stackTrace": [
    "javax.crypto.Cipher.init(Native Method)",
    "org.owasp.mastestapp.MastgTest.encrypt(MastgTest.kt:46)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "int",
      "value": 1
    },
    {
      "declaredType": "java.security.Key",
      "value": {},
      "runtimeType": "android.security.keystore2.AndroidKeyStoreSecretKey",
      "instanceId": "138347213",
      "instanceToString": "android.security.keystore2.AndroidKeyStoreSecretKey@2033f68b"
    }
  ],
  "returnValue": [
    {
      "declaredType": "void",
      "value": "void"
    }
  ]
}
{
  "id": "27227ac7-35f7-42e2-9e57-2fc143755510",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.696Z",
  "class": "javax.crypto.Cipher",
  "method": "doFinal",
  "instanceId": 110203382,
  "stackTrace": [
    "javax.crypto.Cipher.doFinal(Native Method)",
    "org.owasp.mastestapp.MastgTest.encrypt(MastgTest.kt:48)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "[B",
      "value": "AKIAABCDEFGHIJKLMNOP"
    }
  ],
  "returnValue": [
    {
      "declaredType": "[B",
      "value": "0xa8b45536a99fdcd53ce51366e8feaa0cd129519e2a13f7dcd222f0fd1714facf05074d0a..."
    }
  ]
}
{
  "id": "9641f1c6-764d-4bc6-a6ca-b838558596dc",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.702Z",
  "class": "android.util.Base64",
  "method": "encodeToString",
  "instanceId": "error",
  "stackTrace": [
    "android.util.Base64.encodeToString(Native Method)",
    "org.owasp.mastestapp.MastgTest.encrypt(MastgTest.kt:50)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "[B",
      "value": "0x6e24551a7e5d0cd47da9c452a8b45536a99fdcd53ce51366e8feaa0cd129519e2a13f7dcd222f0fd1714facf05074d0a..."
    },
    {
      "declaredType": "int",
      "value": 0
    }
  ],
  "returnValue": [
    {
      "declaredType": "java.lang.String",
      "value": "biRVGn5dDNR9qcRSqLRVNqmf3NU85RNm6P6qDNEpUZ4qE/fc0iLw/RcU+s8FB00K\n"
    }
  ]
}
{
  "id": "e7280a72-64c6-4900-b015-a33233a25f0f",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.705Z",
  "class": "android.app.SharedPreferencesImpl$EditorImpl",
  "method": "putString",
  "instanceId": 55738552,
  "stackTrace": [
    "android.app.SharedPreferencesImpl$EditorImpl.putString(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:64)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "java.lang.String",
      "value": "EncryptedAwsKey"
    },
    {
      "declaredType": "java.lang.String",
      "value": "biRVGn5dDNR9qcRSqLRVNqmf3NU85RNm6P6qDNEpUZ4qE/fc0iLw/RcU+s8FB00K\n"
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.content.SharedPreferences$Editor",
      "value": "<instance: android.content.SharedPreferences$Editor, $className: android.app.SharedPreferencesImpl$EditorImpl>",
      "runtimeType": "android.app.SharedPreferencesImpl$EditorImpl",
      "instanceId": "55738552",
      "instanceToString": "android.app.SharedPreferencesImpl$EditorImpl@35280b8"
    }
  ]
}
{
  "id": "3e1d561d-73aa-440b-9f0c-2a4c7869ee9b",
  "type": "hook",
  "category": "STORAGE",
  "time": "2026-01-23T10:50:12.706Z",
  "class": "android.app.SharedPreferencesImpl$EditorImpl",
  "method": "putStringSet",
  "instanceId": 55738552,
  "stackTrace": [
    "android.app.SharedPreferencesImpl$EditorImpl.putStringSet(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:67)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$12$lambda$11(MainActivity.kt:101)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$Pm6AsbKBmypP53K-UABM21E_Xxk(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda3.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "java.lang.String",
      "value": "UnencryptedPreSharedKeys"
    },
    {
      "declaredType": "java.util.Set",
      "value": "-----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=\n-----END PRIVATE KEY-----,-----BEGIN PRIVATE KEY-----\ngJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=\n-----END PRIVATE KEY-----",
      "runtimeType": "java.util.HashSet",
      "instanceId": "197525193",
      "instanceToString": "[-----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=\n-----END PRIVATE KEY-----, -----BEGIN PRIVATE KEY-----\ngJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=\n-----END PRIVATE KEY-----]"
    }
  ],
  "returnValue": [
    {
      "declaredType": "android.content.SharedPreferences$Editor",
      "value": "<instance: android.content.SharedPreferences$Editor, $className: android.app.SharedPreferencesImpl$EditorImpl>",
      "runtimeType": "android.app.SharedPreferencesImpl$EditorImpl",
      "instanceId": "55738552",
      "instanceToString": "android.app.SharedPreferencesImpl$EditorImpl@35280b8"
    }
  ]
}
```

## Evaluation

The test fails because secrets are written to SharedPreferences without encryption.

In `output.json` we can identify several entries that use the `SharedPreferences` API to write strings to the app's local sandbox—in this case, to `/data/data/org.owasp.mastestapp/shared_prefs/MasSharedPref_Sensitive_Data.xml`.

Determining if a string is encrypted or not, especially with crypto keys can be challenging.

### Option 1: High level trace inspection

After slightly processing the output using `jq`, we can get a high level view of the relevant calls, which can help us identify unencrypted secrets.

**`evaluation.txt`**

```
Class: android.app.SharedPreferencesImpl$EditorImpl, Method: putString, Params: UnencryptedGitHubToken, ghp_1234567890abcdefghijklmnopqrstuvABCD
Class: javax.crypto.Cipher, Method: getInstance, Params: AES/GCM/NoPadding
Class: java.security.KeyStore, Method: getEntry, Params: mastgKey, void
Class: javax.crypto.Cipher, Method: init, Params: 1, <instance: java.security.Key, $className: android.security.keystore2.AndroidKeyStoreSecretKey>, <instance: java.security.SecureRandom>
Class: javax.crypto.Cipher, Method: init, Params: 1, <instance: java.security.Key, $className: android.security.keystore2.AndroidKeyStoreSecretKey>
Class: javax.crypto.Cipher, Method: doFinal, Params: AKIAABCDEFGHIJKLMNOP
Class: android.util.Base64, Method: encodeToString, Params: 0x53e09f5c462870a214466544f752de9dab78e423147bbf8274f34f81c28e6474b3725fe8457be0cddc5b4330fc75ed6b..., 0
Class: android.app.SharedPreferencesImpl$EditorImpl, Method: putString, Params: EncryptedAwsKey, U+CfXEYocKIURmVE91Lenat45CMUe7+CdPNPgcKOZHSzcl/oRXvgzdxbQzD8de1r

Class: android.app.SharedPreferencesImpl$EditorImpl, Method: putStringSet, Params: UnencryptedPreSharedKeys, -----BEGIN PRIVATE KEY-----
MIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=
-----END PRIVATE KEY-----,-----BEGIN PRIVATE KEY-----
gJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=
-----END PRIVATE KEY-----
```

**`evaluate.sh`**

```bash
#!/bin/bash

jq -r -s '
  flatten
  | .[]
  | "Class: \(.class), Method: \(.method), Params: \([.inputParameters[]?.value?] | join(", "))"
' output.json > evaluation.txt
```

Here we can see that:

- the value `ghp_1234567890a...` is not preceded by any Cipher calls when written via `putString`.
- the value `V1QyXhGV88RQLmMjoTLLl...` has several calls to Cipher and then a `putString`.
- the set of values `MIIEvAIBADAN...` and `gJXS9EwpuzK8...` are also not preceded by any Cipher calls when written via `putStringSet`.

### Option 2: Pattern matching

At this point you could use a secrets detection tool such as [MASTG-TOOL-0144: gitleaks](../../../tools/generic/MASTG-TOOL-0144.md) to try to detect any secrets present in cleartext or encoded.

```sh
cat ./output.json | gitleaks -v stdin

    ○
    │╲
    │ ○
    ○ ░
    ░    gitleaks

Finding:     "value": "-----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=\n-...,-----BEGIN PRIVATE ...
Secret:      -----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCAmIwggJeAgEAAoGBALfX7kbfFv3pc3JjOHQ=\n-...
RuleID:      private-key
Entropy:     4.884846

Finding:     ...END PRIVATE KEY-----,-----BEGIN PRIVATE KEY-----\ngJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=\n-----END PRIVAT...
Secret:      -----BEGIN PRIVATE KEY-----\ngJXS9EwpuzK8U1TOgfplwfKEVngCE2D5FNBQWvNmuHHbigmTCabsA=\n-----END PRIVAT...
RuleID:      private-key
Entropy:     4.945110

Finding:     "value": "AKIAABCDEFGHIJKLMNOP
Secret:      AKIAABCDEFGHIJKLMNOP
RuleID:      aws-access-token
Entropy:     3.884184

Finding:     "value": "ghp_1234567890abcdefghijklmnopqrstuvABCD
Secret:      ghp_1234567890abcdefghijklmnopqrstuvABCD
RuleID:      github-pat
Entropy:     5.171928
```

#### Option 3: Detailed trace inspection

The provided `output.json` in this case allows you to trace the written values back to cryptographic method calls and this way find out whether they are encrypted. For example, let's analyze the `EncryptedAwsKey` with value `V1QyXhGV88RQLmMjoTLLl...`:

- `V1QyXhGV88RQLmMjoTLLl...` is the return value of `Base64.encodeToString` for the input `0x5754325e1195f3c45...`.
- `0xa132cb95022985be` is the return value of `Cipher.doFinal` for the input `AKIAABCDEFGHIJKLMNOP`.

However, we cannot find any calls to `Base64.encodeToString` or `Cipher.*` for the `preSharedKeys` values written by `putStringSet` (`MIIEvAIBADAN...` and `gJXS9EwpuzK8...`).

#### Option 4: Manual reverse engineering

You can confirm this by reverse engineering the app and inspecting the code. Review the `stackTrace` of the `putString` and `putStringSet` entries, then navigate to the corresponding locations in the code. For example, open the `org.owasp.mastestapp.MastgTest.mastgTest` method and try to trace back the input parameters to determine whether they are encrypted.
