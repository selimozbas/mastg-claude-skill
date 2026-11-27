# MASTG Demos

Worked examples (MASTG-DEMO) of a test against sample code, with the scripts and output inlined. `fail` = the sample is vulnerable, `pass` = it is not.

## android

| ID | Title | Test | Kind |
|---|---|---|---|
| [MASTG-DEMO-0001](../demos/android/MASVS-STORAGE/MASTG-DEMO-0001.md) | File System Snapshots from External Storage | MASTG-TEST-0200 |  |
| [MASTG-DEMO-0002](../demos/android/MASVS-STORAGE/MASTG-DEMO-0002.md) | External Storage APIs Tracing with Frida | MASTG-TEST-0201 |  |
| [MASTG-DEMO-0003](../demos/android/MASVS-STORAGE/MASTG-DEMO-0003.md) | App Writing to External Storage without Scoped Storage Restrictions | MASTG-TEST-0202 |  |
| [MASTG-DEMO-0004](../demos/android/MASVS-STORAGE/MASTG-DEMO-0004.md) | App Writing to External Storage with Scoped Storage Restrictions | MASTG-TEST-0202 |  |
| [MASTG-DEMO-0005](../demos/android/MASVS-STORAGE/MASTG-DEMO-0005.md) | App Writing to External Storage via the MediaStore API | MASTG-TEST-0202 |  |
| [MASTG-DEMO-0006](../demos/android/MASVS-STORAGE/MASTG-DEMO-0006.md) | Tracing Common Logging APIs Looking for Secrets | MASTG-TEST-0203 |  |
| [MASTG-DEMO-0007](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0007.md) | Common Uses of Insecure Random APIs | MASTG-TEST-0204 |  |
| [MASTG-DEMO-0008](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0008.md) | Uses of Non-random Sources | MASTG-TEST-0205 |  |
| [MASTG-DEMO-0009](../demos/android/MASVS-PRIVACY/MASTG-DEMO-0009.md) | Detecting Undeclared PII in Network Traffic | MASTG-TEST-0206 |  |
| [MASTG-DEMO-0010](../demos/android/MASVS-STORAGE/MASTG-DEMO-0010.md) | File System Snapshots from Internal Storage | MASTG-TEST-0207 |  |
| [MASTG-DEMO-0012](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0012.md) | Cryptographic Key Generation With Insufficient Key Length | MASTG-TEST-0208 |  |
| [MASTG-DEMO-0017](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0017.md) | Use of Hardcoded AES Key in SecretKeySpec with semgrep | MASTG-TEST-0212 |  |
| [MASTG-DEMO-0020](../demos/android/MASVS-STORAGE/MASTG-DEMO-0020.md) | Data Exclusion using backup_rules.xml with Backup Manager | MASTG-TEST-0216 |  |
| [MASTG-DEMO-0022](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0022.md) | Uses of Broken Symmetric Encryption Algorithms in Cipher with semgrep | MASTG-TEST-0221 |  |
| [MASTG-DEMO-0023](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0023.md) | Uses of Broken Encryption Modes in Cipher with semgrep | MASTG-TEST-0232 |  |
| [MASTG-DEMO-0025](../demos/android/MASVS-CODE/MASTG-DEMO-0025.md) | Uses of Build.VERSION.SDK_INT with semgrep | MASTG-TEST-0245 |  |
| [MASTG-DEMO-0027](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0027.md) | Runtime Use of KeyguardManager.isDeviceSecure and BiometricManager.canAuthenticate APIs with Frida | MASTG-TEST-0249 |  |
| [MASTG-DEMO-0028](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0028.md) | Uses of KeyguardManager.isDeviceSecure and BiometricManager.canAuthenticate with semgrep | MASTG-TEST-0247 |  |
| [MASTG-DEMO-0029](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0029.md) | Uses of WebViews Allowing Content Access with semgrep | MASTG-TEST-0250 |  |
| [MASTG-DEMO-0030](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0030.md) | Uses of WebViews Allowing Content Access with Frida | MASTG-TEST-0251 |  |
| [MASTG-DEMO-0031](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0031.md) | Uses of WebViews Allowing Local File Access with Frida | MASTG-TEST-0253 |  |
| [MASTG-DEMO-0032](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0032.md) | Uses of WebViews Allowing Local File Access with semgrep | MASTG-TEST-0252 |  |
| [MASTG-DEMO-0033](../demos/android/MASVS-PRIVACY/MASTG-DEMO-0033.md) | Dangerous Permissions in the AndroidManifest with semgrep | MASTG-TEST-0254 |  |
| [MASTG-DEMO-0034](../demos/android/MASVS-STORAGE/MASTG-DEMO-0034.md) | Backup and Restore App Data with semgrep | MASTG-TEST-0262 |  |
| [MASTG-DEMO-0035](../demos/android/MASVS-STORAGE/MASTG-DEMO-0035.md) | Data Exclusion using backup_rules.xml with adb backup | MASTG-TEST-0216 |  |
| [MASTG-DEMO-0037](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0037.md) | App Leaking Information about Unclosed SQL Cursor via StrictMode | MASTG-TEST-0263 |  |
| [MASTG-DEMO-0038](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0038.md) | Detecting StrictMode Uses with Frida | MASTG-TEST-0264 |  |
| [MASTG-DEMO-0039](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0039.md) | Detecting StrictMode PenaltyLog Usage with Semgrep | MASTG-TEST-0265 |  |
| [MASTG-DEMO-0040](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0040.md) | Debuggable Flag Enabled in the AndroidManifest with semgrep | MASTG-TEST-0226 |  |
| [MASTG-DEMO-0048](../demos/android/MASVS-NETWORK/MASTG-DEMO-0048.md) | SSLSocket Connection to Wrong Host Server Allowed by Lack of HostnameVerifier | MASTG-TEST-0234 | fail |
| [MASTG-DEMO-0049](../demos/android/MASVS-NETWORK/MASTG-DEMO-0049.md) | SSLSocket Connection to Wrong Host Server Blocked by HostnameVerifier | MASTG-TEST-0234 | pass |
| [MASTG-DEMO-0050](../demos/android/MASVS-CODE/MASTG-DEMO-0050.md) | Identifying Insecure Dependencies in Android Studio | MASTG-TEST-0272 |  |
| [MASTG-DEMO-0051](../demos/android/MASVS-CODE/MASTG-DEMO-0051.md) | Identifying Insecure Dependencies through SBOM Creation | MASTG-TEST-0272 |  |
| [MASTG-DEMO-0054](../demos/android/MASVS-NETWORK/MASTG-DEMO-0054.md) | Use of a TrustManager that Does Not Validate Certificate Chains | MASTG-TEST-0282 |  |
| [MASTG-DEMO-0055](../demos/android/MASVS-NETWORK/MASTG-DEMO-0055.md) | Use of the HostnameVerifier that Allows Any Hostname | MASTG-TEST-0283 |  |
| [MASTG-DEMO-0056](../demos/android/MASVS-NETWORK/MASTG-DEMO-0056.md) | WebView Ignoring TLS Errors in onReceivedSslError | MASTG-TEST-0284 |  |
| [MASTG-DEMO-0057](../demos/android/MASVS-NETWORK/MASTG-DEMO-0057.md) | Network Security Configuration Allows User-Added Certificates | MASTG-TEST-0286 |  |
| [MASTG-DEMO-0058](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0058.md) | Using KeyGenParameterSpec with a Broken ECB Block Mode | MASTG-TEST-0350 |  |
| [MASTG-DEMO-0059](../demos/android/MASVS-STORAGE/MASTG-DEMO-0059.md) | Using SharedPreferences to Write Sensitive Data Unencrypted to the App Sandbox | MASTG-TEST-0287 | fail |
| [MASTG-DEMO-0060](../demos/android/MASVS-STORAGE/MASTG-DEMO-0060.md) | App Writing Sensitive Data to Sandbox using EncryptedSharedPreferences | MASTG-TEST-0287 | pass |
| [MASTG-DEMO-0061](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0061.md) | Uses of FLAG_SECURE with semgrep | MASTG-TEST-0291 |  |
| [MASTG-DEMO-0062](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0062.md) | Enabling Screenshots in Recents via setRecentsScreenshotEnabled with semgrep | MASTG-TEST-0292 |  |
| [MASTG-DEMO-0063](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0063.md) | Incorrectly Preventing Screenshots with SecureFlagPolicy in Compose Dialogs with semgrep | MASTG-TEST-0293 |  |
| [MASTG-DEMO-0064](../demos/android/MASVS-STORAGE/MASTG-DEMO-0064.md) | Uses of Caching UI Elements with semgrep | MASTG-TEST-0258 |  |
| [MASTG-DEMO-0068](../demos/android/MASVS-STORAGE/MASTG-DEMO-0068.md) | Sensitive Data in Unencrypted SQLite | MASTG-TEST-0304 |  |
| [MASTG-DEMO-0069](../demos/android/MASVS-STORAGE/MASTG-DEMO-0069.md) | Sensitive Data Stored Unencrypted via DataStore | MASTG-TEST-0305 |  |
| [MASTG-DEMO-0070](../demos/android/MASVS-STORAGE/MASTG-DEMO-0070.md) | Sensitive Data Stored Unencrypted via Room Database | MASTG-TEST-0306 |  |
| [MASTG-DEMO-0071](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0071.md) | References to Asymmetric Key Pairs Used For Multiple Purposes with Semgrep | MASTG-TEST-0307 |  |
| [MASTG-DEMO-0072](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0072.md) | Runtime Use of Asymmetric Key Pairs Used For Multiple Purposes With Frida | MASTG-TEST-0308 |  |
| [MASTG-DEMO-0075](../demos/android/MASVS-CRYPTO/MASTG-DEMO-0075.md) | Uses of Explicit Security Providers in Cryptographic APIs with semgrep | MASTG-TEST-0312 |  |
| [MASTG-DEMO-0078](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0078.md) | App Leaking Sensitive Data via Notifications | MASTG-TEST-0315 |  |
| [MASTG-DEMO-0079](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0079.md) | App Exposing Access and Verification Codes in Text Input Fields | MASTG-TEST-0316 |  |
| [MASTG-DEMO-0081](../demos/android/MASVS-PRIVACY/MASTG-DEMO-0081.md) | Sensitive User Data Sent to Firebase Analytics with Frida | MASTG-TEST-0319 |  |
| [MASTG-DEMO-0082](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0082.md) | WebView WebStorage Cleanup | MASTG-TEST-0320 |  |
| [MASTG-DEMO-0087](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0087.md) | Uses of Root Detection Techniques with Semgrep | MASTG-TEST-0324 | pass |
| [MASTG-DEMO-0088](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0088.md) | Runtime Detection of Root Detection Mechanisms | MASTG-TEST-0325 |  |
| [MASTG-DEMO-0089](../demos/android/MASVS-AUTH/MASTG-DEMO-0089.md) | Uses of BiometricPrompt with Device Credential Fallback with semgrep | MASTG-TEST-0326 |  |
| [MASTG-DEMO-0090](../demos/android/MASVS-AUTH/MASTG-DEMO-0090.md) | Uses of BiometricPrompt with Event-Bound Authentication with semgrep | MASTG-TEST-0327 |  |
| [MASTG-DEMO-0091](../demos/android/MASVS-AUTH/MASTG-DEMO-0091.md) | Uses of setInvalidatedByBiometricEnrollment with semgrep | MASTG-TEST-0328 |  |
| [MASTG-DEMO-0092](../demos/android/MASVS-AUTH/MASTG-DEMO-0092.md) | Uses of BiometricPrompt without Explicit User Confirmation with semgrep | MASTG-TEST-0329 |  |
| [MASTG-DEMO-0093](../demos/android/MASVS-AUTH/MASTG-DEMO-0093.md) | Uses of Extended Validity Duration in setUserAuthenticationParameters with semgrep | MASTG-TEST-0330 |  |
| [MASTG-DEMO-0097](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0097.md) | Sensitive Data and Functionality Exposed Through WebView JavaScript Bridges | MASTG-TEST-0334 |  |
| [MASTG-DEMO-0100](../demos/android/MASVS-CODE/MASTG-DEMO-0100.md) | Object Deserialization Using Serializable with semgrep | MASTG-TEST-0337 |  |
| [MASTG-DEMO-0101](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0101.md) | References to Storage Integrity Check APIs with semgrep | MASTG-TEST-0338 |  |
| [MASTG-DEMO-0102](../demos/android/MASVS-CODE/MASTG-DEMO-0102.md) | SQL Injection via URI Path and Selection in Android Content Providers | MASTG-TEST-0339 |  |
| [MASTG-DEMO-0103](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0103.md) | Missing Overlay Protection on a Sensitive View | MASTG-TEST-0340 |  |
| [MASTG-DEMO-0104](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0104.md) | App Requesting SYSTEM_ALERT_WINDOW Permission | MASTG-TEST-0340 | attack |
| [MASTG-DEMO-0105](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0105.md) | Activity-Level Overlay Protection Using setHideOverlayWindows | MASTG-TEST-0340 | pass |
| [MASTG-DEMO-0106](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0106.md) | Extracting Sensitive Data from Cipher.doFinal via Frida Hooking | MASTG-TEST-0341 | fail |
| [MASTG-DEMO-0107](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0107.md) | Detecting Frida hooks and terminating the application on response | MASTG-TEST-0341 | pass |
| [MASTG-DEMO-0108](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0108.md) | Bypassing Frida Detection in /proc/self/maps to Extract Sensitive Data | MASTG-TEST-0341 | fail |
| [MASTG-DEMO-0114](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0114.md) | Detecting Emulator Detection Checks with Frida | MASTG-TEST-0351 | pass |
| [MASTG-DEMO-0115](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0115.md) | JDWP Debugging Checks in App Code | MASTG-TEST-0352 | pass |
| [MASTG-DEMO-0116](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0116.md) | Native Anti-Debugging Checks with TracerPid and ptrace | MASTG-TEST-0352 | pass |
| [MASTG-DEMO-0120](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0120.md) | Uses of Unauthorized Access to Exported Content Providers | MASTG-TEST-0355 | fail |
| [MASTG-DEMO-0121](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0121.md) | Unauthorized Access to Database Records through Exported Content Provider | MASTG-TEST-0356 | fail |
| [MASTG-DEMO-0122](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0122.md) | Oversharing via FileProvider with Unrestricted Path Configuration | MASTG-TEST-0357 | fail |
| [MASTG-DEMO-0123](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0123.md) | Exfiltration of Private Files via FileProvider URI Grant Oversharing | MASTG-TEST-0357 | attack |
| [MASTG-DEMO-0128](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0128.md) | Sensitive Data Exposed Through an Unprotected Activity | MASTG-TEST-0364 | fail |
| [MASTG-DEMO-0129](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0129.md) | Sensitive Action Exposed Through an Unprotected Service | MASTG-TEST-0365 | fail |
| [MASTG-DEMO-0130](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0130.md) | Sensitive Action Exposed Through an Unprotected Manifest-Declared Broadcast Receiver | MASTG-TEST-0366 | fail |
| [MASTG-DEMO-0132](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0132.md) | Root Detection Logic in Java/Kotlin Layer Only Protected by Identifier Renaming | MASTG-TEST-0368 | fail |
| [MASTG-DEMO-0133](../demos/android/MASVS-RESILIENCE/MASTG-DEMO-0133.md) | Root Detection Logic in Native Layer with Insufficient Obfuscation | MASTG-TEST-0369 | fail |
| [MASTG-DEMO-0136](../demos/android/MASVS-CODE/MASTG-DEMO-0136.md) | Internal Activity Communication via Implicit Intent | MASTG-TEST-0372 | fail |
| [MASTG-DEMO-0138](../demos/android/MASVS-CODE/MASTG-DEMO-0138.md) | Leaking Sensitive Information via Implicit Intents | MASTG-TEST-0374 | fail |
| [MASTG-DEMO-0139](../demos/android/MASVS-CODE/MASTG-DEMO-0139.md) | Path Traversal via Malicious ContentProvider Filename | MASTG-TEST-0375 | fail |
| [MASTG-DEMO-0140](../demos/android/MASVS-CODE/MASTG-DEMO-0140.md) | Attacker App Registering for Internal Implicit Intent | MASTG-TEST-0372 | attack |
| [MASTG-DEMO-0141](../demos/android/MASVS-CODE/MASTG-DEMO-0141.md) | Attacker App Returning Malicious ContentProvider Filename | MASTG-TEST-0375 | attack |
| [MASTG-DEMO-0147](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0147.md) | Uses of Insecure PendingIntent | MASTG-TEST-0381 |  |
| [MASTG-DEMO-0151](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0151.md) | Deep Link Intent Filter Missing android:autoVerify with semgrep | MASTG-TEST-0393 | fail |
| [MASTG-DEMO-0152](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0152.md) | Custom URL Scheme Handler Without Input Validation with semgrep | MASTG-TEST-0394 | fail |
| [MASTG-DEMO-0156](../demos/android/MASVS-CODE/MASTG-DEMO-0156.md) | SafeBrowsing Disabled Detection with semgrep | MASTG-TEST-0399 |  |
| [MASTG-DEMO-0157](../demos/android/MASVS-CODE/MASTG-DEMO-0157.md) | Uses of WebViewClient URL Loading Handlers with semgrep | MASTG-TEST-0398 |  |
| [MASTG-DEMO-0158](../demos/android/MASVS-CODE/MASTG-DEMO-0158.md) | Runtime Use of WebViewClient URL Loading Handlers with Frida | MASTG-TEST-0400 |  |
| [MASTG-DEMO-0159](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0159.md) | Sensitive Views Without Accessibility Data Sensitivity | MASTG-TEST-0403 |  |
| [MASTG-DEMO-0160](../demos/android/MASVS-PLATFORM/MASTG-DEMO-0160.md) | Runtime Accessibility Data Sensitivity of Sensitive Views with Frida | MASTG-TEST-0404 |  |

## ios

| ID | Title | Test | Kind |
|---|---|---|---|
| [MASTG-DEMO-0011](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0011.md) | Uses of Insufficient Key Size in SecKeyCreateRandomKey with r2 | MASTG-TEST-0209 |  |
| [MASTG-DEMO-0013](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0013.md) | Use of Hardcoded RSA Private Key in SecKeyCreateWithData with r2 | MASTG-TEST-0213 |  |
| [MASTG-DEMO-0014](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0014.md) | Use of Hardcoded ECDSA Private Key in CryptoKit with r2 | MASTG-TEST-0213 |  |
| [MASTG-DEMO-0015](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0015.md) | Uses of Broken Hashing Algorithms in CommonCrypto with r2 | MASTG-TEST-0211 |  |
| [MASTG-DEMO-0016](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0016.md) | Uses of Broken Hashing Algorithms in CryptoKit with r2 | MASTG-TEST-0211 |  |
| [MASTG-DEMO-0018](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0018.md) | Uses of Broken Encryption Algorithms in CommonCrypto with r2 | MASTG-TEST-0210 |  |
| [MASTG-DEMO-0019](../demos/ios/MASVS-STORAGE/MASTG-DEMO-0019.md) | Uses of isExcludedFromBackupKey with r2 | MASTG-TEST-0215 |  |
| [MASTG-DEMO-0021](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0021.md) | Uses of Jailbreak Detection Techniques with r2 | MASTG-TEST-0240 |  |
| [MASTG-DEMO-0024](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0024.md) | Uses of LAContext.canEvaluatePolicy with r2 | MASTG-TEST-0248 |  |
| [MASTG-DEMO-0026](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0026.md) | Runtime Use of LAContext.canEvaluatePolicy with Frida | MASTG-TEST-0246 |  |
| [MASTG-DEMO-0036](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0036.md) | Debuggable Entitlement Enabled in the entitlements.plist with rabin2 | MASTG-TEST-0261 |  |
| [MASTG-DEMO-0041](../demos/ios/MASVS-AUTH/MASTG-DEMO-0041.md) | Uses of LAContext.evaluatePolicy with r2 | MASTG-TEST-0266 |  |
| [MASTG-DEMO-0042](../demos/ios/MASVS-AUTH/MASTG-DEMO-0042.md) | Runtime Use of LAContext.evaluatePolicy with Frida | MASTG-TEST-0267 |  |
| [MASTG-DEMO-0043](../demos/ios/MASVS-AUTH/MASTG-DEMO-0043.md) | Uses of kSecAccessControlUserPresence with r2 | MASTG-TEST-0268 |  |
| [MASTG-DEMO-0044](../demos/ios/MASVS-AUTH/MASTG-DEMO-0044.md) | Runtime Use of kSecAccessControlUserPresence with Frida | MASTG-TEST-0269 |  |
| [MASTG-DEMO-0045](../demos/ios/MASVS-AUTH/MASTG-DEMO-0045.md) | Lack of kSecAccessControlBiometryCurrentSet Use with r2 | MASTG-TEST-0270 |  |
| [MASTG-DEMO-0046](../demos/ios/MASVS-AUTH/MASTG-DEMO-0046.md) | Lack of kSecAccessControlBiometryCurrentSet Use at Runtime with Frida | MASTG-TEST-0271 |  |
| [MASTG-DEMO-0047](../demos/ios/MASVS-AUTH/MASTG-DEMO-0047.md) | Runtime Use of the Keychain Not Requiring User Presence with Frida | MASTG-TEST-0266 | fail |
| [MASTG-DEMO-0052](../demos/ios/MASVS-CODE/MASTG-DEMO-0052.md) | Scanning Package Manager Artifacts for Insecure iOS Dependencies | MASTG-TEST-0273 |  |
| [MASTG-DEMO-0053](../demos/ios/MASVS-CODE/MASTG-DEMO-0053.md) | Identifying Insecure Dependencies in SwiftPM through SBOM creation | MASTG-TEST-0275 |  |
| [MASTG-DEMO-0065](../demos/ios/MASVS-STORAGE/MASTG-DEMO-0065.md) | Uses of Logging APIs with r2 | MASTG-TEST-0297 |  |
| [MASTG-DEMO-0066](../demos/ios/MASVS-STORAGE/MASTG-DEMO-0066.md) | Sensitive Data Logging with idevicesyslog | MASTG-TEST-0296 |  |
| [MASTG-DEMO-0067](../demos/ios/MASVS-STORAGE/MASTG-DEMO-0067.md) | Runtime Tracking of Files Eligible for Backup with Frida | MASTG-TEST-0298 |  |
| [MASTG-DEMO-0073](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0073.md) | Uses of Insecure Random Number Generation with r2 | MASTG-TEST-0311 |  |
| [MASTG-DEMO-0074](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0074.md) | Uses of Insecure Random Number Generation with frida-trace | MASTG-TEST-0349 |  |
| [MASTG-DEMO-0076](../demos/ios/MASVS-STORAGE/MASTG-DEMO-0076.md) | Keyboard Caching Not Prevented for Sensitive Data with r2 | MASTG-TEST-0313 |  |
| [MASTG-DEMO-0077](../demos/ios/MASVS-STORAGE/MASTG-DEMO-0077.md) | Runtime Monitoring of Text Fields Eligible for Keyboard Caching with Frida | MASTG-TEST-0314 |  |
| [MASTG-DEMO-0080](../demos/ios/MASVS-CRYPTO/MASTG-DEMO-0080.md) | Uses of Broken Encryption Modes in CommonCrypto with r2 | MASTG-TEST-0317 |  |
| [MASTG-DEMO-0083](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0083.md) | Insecure ATS Configuration Allowing Cleartext Traffic | MASTG-TEST-0322 | fail |
| [MASTG-DEMO-0084](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0084.md) | Hardcoded HTTP URLs in iOS Binary | MASTG-TEST-0321 | fail |
| [MASTG-DEMO-0085](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0085.md) | Uses of Network Framework Bypassing ATS | MASTG-TEST-0323 | fail |
| [MASTG-DEMO-0086](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0086.md) | Uses of BSD Sockets Bypassing ATS | MASTG-TEST-0323 | fail |
| [MASTG-DEMO-0094](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0094.md) | Use of the Deprecated UIWebView | MASTG-TEST-0331 | fail |
| [MASTG-DEMO-0095](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0095.md) | Attacker-Controlled Input in a WebView Leading to Unintended Navigation | MASTG-TEST-0332 | fail |
| [MASTG-DEMO-0096](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0096.md) | HTML Injection in a Local WebView Leading to Local File Access | MASTG-TEST-0333 | fail |
| [MASTG-DEMO-0098](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0098.md) | References to File Access in WebViews with radare2 | MASTG-TEST-0335 |  |
| [MASTG-DEMO-0099](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0099.md) | Runtime Monitoring of WebView File Access with Frida | MASTG-TEST-0336 |  |
| [MASTG-DEMO-0109](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0109.md) | ATS TLS Policy Exceptions in Info.plist | MASTG-TEST-0342 | fail |
| [MASTG-DEMO-0110](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0110.md) | URLSession Minimum TLS Version Lowered in Code | MASTG-TEST-0343 | fail |
| [MASTG-DEMO-0111](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0111.md) | Network.framework TLS Minimum Version Lowered via sec_protocol_options | MASTG-TEST-0344 | fail |
| [MASTG-DEMO-0112](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0112.md) | Text Input Fields Not Hiding Sensitive Data | MASTG-TEST-0346 | fail |
| [MASTG-DEMO-0113](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0113.md) | Runtime Monitoring of Text Input Fields Not Hiding Sensitive Data | MASTG-TEST-0347 | fail |
| [MASTG-DEMO-0117](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0117.md) | Extracting Sensitive Data from CCCrypt via Frida Hooking | MASTG-TEST-0354 | fail |
| [MASTG-DEMO-0118](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0118.md) | Detecting Frida Hooks Before Sensitive Cryptographic Operations | MASTG-TEST-0354 | pass |
| [MASTG-DEMO-0119](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0119.md) | Bypassing Frida D-Bus Port Detection to Extract Sensitive Data | MASTG-TEST-0354 | fail |
| [MASTG-DEMO-0124](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0124.md) | Logging APIs Exposing Implementation Details with r2 | MASTG-TEST-0358 |  |
| [MASTG-DEMO-0125](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0125.md) | Implementation Details Exposed in App Logs | MASTG-TEST-0359 |  |
| [MASTG-DEMO-0126](../demos/ios/MASVS-PRIVACY/MASTG-DEMO-0126.md) | Runtime Location Capture with a Deceptive Purpose String | MASTG-TEST-0361 |  |
| [MASTG-DEMO-0127](../demos/ios/MASVS-PRIVACY/MASTG-DEMO-0127.md) | Unjustified Capability Exposure due to Excessive Entitlements | MASTG-TEST-0363 |  |
| [MASTG-DEMO-0131](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0131.md) | Detecting Virtual Device Detection Checks with Frida | MASTG-TEST-0367 | pass |
| [MASTG-DEMO-0134](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0134.md) | Custom URL Scheme Handler Without Input Validation | MASTG-TEST-0370 | fail |
| [MASTG-DEMO-0135](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0135.md) | Custom URL Scheme Handler with Source Validation | MASTG-TEST-0371 | pass |
| [MASTG-DEMO-0142](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0142.md) | Sensitive Data and Functionality Exposed Through a WKWebView Native Bridge | MASTG-TEST-0376 | fail |
| [MASTG-DEMO-0143](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0143.md) | Sensitive Data Returned to Page JavaScript via evaluateJavaScript in a WKScriptMessageHandler | MASTG-TEST-0377 | fail |
| [MASTG-DEMO-0144](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0144.md) | Password Field Rendered in WebView DOM Without Native Overlay | MASTG-TEST-0378 | fail |
| [MASTG-DEMO-0145](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0145.md) | DOM Inspection Using evaluateJavaScript Without Content World Isolation | MASTG-TEST-0379 | fail |
| [MASTG-DEMO-0146](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0146.md) | Sensitive Data Written into WebView DOM via evaluateJavaScript | MASTG-TEST-0380 | fail |
| [MASTG-DEMO-0148](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0148.md) | Missing Certificate Pinning in ATS | MASTG-TEST-0385 | fail |
| [MASTG-DEMO-0149](../demos/ios/MASVS-CODE/MASTG-DEMO-0149.md) | References to Object Deserialization of a URL Scheme Payload with r2 | MASTG-TEST-0386 |  |
| [MASTG-DEMO-0150](../demos/ios/MASVS-RESILIENCE/MASTG-DEMO-0150.md) | References to Storage Integrity Check APIs with radare2 | MASTG-TEST-0387 | fail |
| [MASTG-DEMO-0153](../demos/ios/MASVS-PLATFORM/MASTG-DEMO-0153.md) | Universal Link Handler Without Input Validation | MASTG-TEST-0395 | fail |
| [MASTG-DEMO-0154](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0154.md) | URLSessionDelegate Accepting Any Server Certificate | MASTG-TEST-0396 | fail |
| [MASTG-DEMO-0155](../demos/ios/MASVS-NETWORK/MASTG-DEMO-0155.md) | WKNavigationDelegate Accepting Any Server Certificate | MASTG-TEST-0397 | fail |
