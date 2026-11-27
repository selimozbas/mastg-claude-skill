# MASTG-TEST-0015: Testing the Purposes of Keys

- **platform:** android
- **profiles:** L2
- **masvs_v2_id:** MASVS-CRYPTO-2
- **masvs_v1_id:** MSTG-CRYPTO-5
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0307: References to Asymmetric Key Pairs Used For Multiple Purposes](../../../tests/android/MASVS-CRYPTO/MASTG-TEST-0307.md), [MASTG-TEST-0308: Runtime Use of Asymmetric Key Pairs Used For Multiple Purposes](../../../tests/android/MASVS-CRYPTO/MASTG-TEST-0308.md). 

## Overview

## Static Analysis

Identify all instances where cryptography is used. You can look for:

- classes `Cipher`, `Mac`, `MessageDigest`, `Signature`
- interfaces `Key`, `PrivateKey`, `PublicKey`, `SecretKey`
- functions `getInstance`, `generateKey`
- exceptions `KeyStoreException`, `CertificateException`, `NoSuchAlgorithmException`
- classes importing `java.security.*`, `javax.crypto.*`, `android.security.*`, `android.security.keystore.*`

For each identified instance, identify its purpose and its type. It can be used:

- for encryption/decryption - to ensure data confidentiality
- for signing/verifying - to ensure integrity of data (as well as accountability in some cases)
- for maintenance - to protect keys during certain sensitive operations (such as being imported to the KeyStore)

Additionally, you should identify the business logic which uses identified instances of cryptography.

During verification the following checks should be performed:

- are all keys used according to the purpose defined during its creation? (it is relevant to KeyStore keys, which can have KeyProperties defined)
- for asymmetric keys, is the private key being exclusively used for signing and the public key encryption?
- are symmetric keys used for multiple purposes? A new symmetric key should be generated if it's used in a different context.
- is cryptography used according to its business purpose?

## Dynamic Analysis

You can use [MASTG-TECH-0033: Method Tracing](../../../techniques/android/MASTG-TECH-0033.md) on cryptographic methods to determine input / output values such as the keys that are being used. Monitor file system access while cryptographic operations are being performed to assess where key material is written to or read from. For example, monitor the file system by using the [API monitor](https://github.com/m0bilesecurity/RMS-Runtime-Mobile-Security#8-api-monitor---android-only) of [MASTG-TOOL-0037: RMS Runtime Mobile Security](../../../tools/generic/MASTG-TOOL-0037.md).
