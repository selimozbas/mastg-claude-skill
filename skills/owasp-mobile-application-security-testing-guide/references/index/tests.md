# MASTG Tests (v2)

Current MASTG tests, grouped by platform and MASVS category. Each test is tied to a MASWE weakness. `placeholder` tests only describe intent; prefer `active` ones and fall back to the matching v1 test (see `tests-v1.md`) for coverage gaps.

## Android — MASVS-STORAGE

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0200](../tests/android/MASVS-STORAGE/MASTG-TEST-0200.md) | Files Written to External Storage | dynamic, filesystem, manual | MASWE-0002 | active |
| [MASTG-TEST-0201](../tests/android/MASVS-STORAGE/MASTG-TEST-0201.md) | Runtime Use of APIs to Access External Storage | dynamic, hooks, manual | MASWE-0002 | active |
| [MASTG-TEST-0202](../tests/android/MASVS-STORAGE/MASTG-TEST-0202.md) | References to APIs and Permissions for Accessing External Storage | static, code, manual | MASWE-0002 | active |
| [MASTG-TEST-0203](../tests/android/MASVS-STORAGE/MASTG-TEST-0203.md) | Runtime Use of Logging APIs | dynamic, hooks | MASWE-0005 | active |
| [MASTG-TEST-0207](../tests/android/MASVS-STORAGE/MASTG-TEST-0207.md) | Runtime Storage of Unencrypted Data in the App Sandbox | dynamic, filesystem | MASWE-0001 | active |
| [MASTG-TEST-0216](../tests/android/MASVS-STORAGE/MASTG-TEST-0216.md) | Sensitive Data Not Excluded From Backup | dynamic, filesystem | MASWE-0006 | active |
| [MASTG-TEST-0231](../tests/android/MASVS-STORAGE/MASTG-TEST-0231.md) | References to Logging APIs | static, code | MASWE-0005 | active |
| [MASTG-TEST-0262](../tests/android/MASVS-STORAGE/MASTG-TEST-0262.md) | References to Backup Configurations Not Excluding Sensitive Data | static, code | MASWE-0006 | active |
| [MASTG-TEST-0287](../tests/android/MASVS-STORAGE/MASTG-TEST-0287.md) | Runtime Storage of Unencrypted Data via the SharedPreferences API | dynamic, hooks, manual | MASWE-0001 | active |
| [MASTG-TEST-0304](../tests/android/MASVS-STORAGE/MASTG-TEST-0304.md) | References to Sensitive Data Unencrypted via Android Room Database | static, code | MASWE-0001 | placeholder |
| [MASTG-TEST-0305](../tests/android/MASVS-STORAGE/MASTG-TEST-0305.md) | Sensitive Data Stored Unencrypted via DataStore | static, dynamic | MASWE-0001 | placeholder |
| [MASTG-TEST-0306](../tests/android/MASVS-STORAGE/MASTG-TEST-0306.md) | References to Sensitive Data Stored Unencrypted via Android Room DB | static, code | MASWE-0001 | placeholder |

## Android — MASVS-CRYPTO

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0204](../tests/android/MASVS-CRYPTO/MASTG-TEST-0204.md) | Insecure Random API Usage | static, code, manual | MASWE-0012 | active |
| [MASTG-TEST-0205](../tests/android/MASVS-CRYPTO/MASTG-TEST-0205.md) | Non-random Sources Usage | static, code, manual | MASWE-0012 | active |
| [MASTG-TEST-0208](../tests/android/MASVS-CRYPTO/MASTG-TEST-0208.md) | Insufficient Key Sizes | static, code | MASWE-0013 | active |
| [MASTG-TEST-0212](../tests/android/MASVS-CRYPTO/MASTG-TEST-0212.md) | Use of Hardcoded Cryptographic Keys in Code | static, code | MASWE-0003 | active |
| [MASTG-TEST-0221](../tests/android/MASVS-CRYPTO/MASTG-TEST-0221.md) | Broken Symmetric Encryption Algorithms | static, code, manual | MASWE-0007 | active |
| [MASTG-TEST-0232](../tests/android/MASVS-CRYPTO/MASTG-TEST-0232.md) | Broken Symmetric Encryption Modes | static, code, manual | MASWE-0007 | active |
| [MASTG-TEST-0307](../tests/android/MASVS-CRYPTO/MASTG-TEST-0307.md) | References to Asymmetric Key Pairs Used For Multiple Purposes | static, code | MASWE-0007 | active |
| [MASTG-TEST-0308](../tests/android/MASVS-CRYPTO/MASTG-TEST-0308.md) | Runtime Use of Asymmetric Key Pairs Used For Multiple Purposes | dynamic, hooks | MASWE-0007 | active |
| [MASTG-TEST-0309](../tests/android/MASVS-CRYPTO/MASTG-TEST-0309.md) | References to Reused Initialization Vectors in Symmetric Encryption | static, code | MASWE-0007 | placeholder |
| [MASTG-TEST-0310](../tests/android/MASVS-CRYPTO/MASTG-TEST-0310.md) | Runtime Use of Reused Initialization Vectors in Symmetric Encryption | dynamic, hooks | MASWE-0007 | placeholder |
| [MASTG-TEST-0312](../tests/android/MASVS-CRYPTO/MASTG-TEST-0312.md) | References to Explicit Security Provider in Cryptographic APIs | static, code | MASWE-0007 | active |
| [MASTG-TEST-0350](../tests/android/MASVS-CRYPTO/MASTG-TEST-0350.md) | Runtime Use of Broken Symmetric Encryption Modes | dynamic, hooks, manual | MASWE-0007 | active |

## Android — MASVS-AUTH

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0326](../tests/android/MASVS-AUTH/MASTG-TEST-0326.md) | References to APIs Allowing Fallback to Non-Biometric Authentication | static, code | MASWE-0021 | active |
| [MASTG-TEST-0327](../tests/android/MASVS-AUTH/MASTG-TEST-0327.md) | References to APIs for Event-Bound Biometric Authentication | static, code | MASWE-0020 | active |
| [MASTG-TEST-0328](../tests/android/MASVS-AUTH/MASTG-TEST-0328.md) | References to APIs Detecting Biometric Enrollment Changes | static, code | MASWE-0022 | active |
| [MASTG-TEST-0329](../tests/android/MASVS-AUTH/MASTG-TEST-0329.md) | References to APIs Enforcing Authentication without Explicit User Action | static, code | MASWE-0020 | active |
| [MASTG-TEST-0330](../tests/android/MASVS-AUTH/MASTG-TEST-0330.md) | References to APIs for Keys used in Biometric Authentication with Extended Validity Duration | static, code | MASWE-0020 | active |

## Android — MASVS-NETWORK

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0217](../tests/android/MASVS-NETWORK/MASTG-TEST-0217.md) | Insecure TLS Protocols Explicitly Allowed in Code | static, code | MASWE-0026 | active |
| [MASTG-TEST-0218](../tests/android/MASVS-NETWORK/MASTG-TEST-0218.md) | Insecure TLS Protocols in Network Traffic | dynamic, network | MASWE-0026 | active |
| [MASTG-TEST-0233](../tests/android/MASVS-NETWORK/MASTG-TEST-0233.md) | Hardcoded HTTP URLs | static, code | MASWE-0026 | active |
| [MASTG-TEST-0234](../tests/android/MASVS-NETWORK/MASTG-TEST-0234.md) | Missing Implementation of Server Hostname Verification with SSLSockets | static, code | MASWE-0027 | active |
| [MASTG-TEST-0235](../tests/android/MASVS-NETWORK/MASTG-TEST-0235.md) | Android App Configurations Allowing Cleartext Traffic | static, code | MASWE-0026 | active |
| [MASTG-TEST-0236](../tests/android/MASVS-NETWORK/MASTG-TEST-0236.md) | Cleartext Traffic Observed on the Network | dynamic, network | MASWE-0026 | active |
| [MASTG-TEST-0237](../tests/android/MASVS-NETWORK/MASTG-TEST-0237.md) | Cross-Platform Framework Configurations Allowing Cleartext Traffic | static, code | MASWE-0026 | placeholder |
| [MASTG-TEST-0238](../tests/android/MASVS-NETWORK/MASTG-TEST-0238.md) | Runtime Use of Network APIs Transmitting Cleartext Traffic | dynamic, hooks | MASWE-0026 | placeholder |
| [MASTG-TEST-0239](../tests/android/MASVS-NETWORK/MASTG-TEST-0239.md) | Using low-level APIs (e.g. Socket) to set up a custom HTTP connection | static, code | MASWE-0026 | placeholder |
| [MASTG-TEST-0242](../tests/android/MASVS-NETWORK/MASTG-TEST-0242.md) | Missing Certificate Pinning in Network Security Configuration | static, code | MASWE-0028 | active |
| [MASTG-TEST-0243](../tests/android/MASVS-NETWORK/MASTG-TEST-0243.md) | Expired Certificate Pins in the Network Security Configuration | static, code | MASWE-0028 | active |
| [MASTG-TEST-0244](../tests/android/MASVS-NETWORK/MASTG-TEST-0244.md) | Missing Certificate Pinning in Network Traffic | dynamic, network | MASWE-0028 | active |
| [MASTG-TEST-0282](../tests/android/MASVS-NETWORK/MASTG-TEST-0282.md) | Unsafe Custom Trust Evaluation | static, code, manual | MASWE-0027 | active |
| [MASTG-TEST-0283](../tests/android/MASVS-NETWORK/MASTG-TEST-0283.md) | Incorrect Implementation of Server Hostname Verification | static, code, manual | MASWE-0027 | active |
| [MASTG-TEST-0284](../tests/android/MASVS-NETWORK/MASTG-TEST-0284.md) | Incorrect SSL Error Handling in WebViews | static, code, manual | MASWE-0027 | active |
| [MASTG-TEST-0285](../tests/android/MASVS-NETWORK/MASTG-TEST-0285.md) | Outdated Android Version Allowing Trust in User-Provided CAs | static, code | MASWE-0027 | active |
| [MASTG-TEST-0286](../tests/android/MASVS-NETWORK/MASTG-TEST-0286.md) | Network Security Configuration Allowing Trust in User-Provided CAs | static, code | MASWE-0027 | active |
| [MASTG-TEST-0295](../tests/android/MASVS-NETWORK/MASTG-TEST-0295.md) | GMS Security Provider Not Updated | static, code | MASWE-0027 | active |

## Android — MASVS-PLATFORM

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0250](../tests/android/MASVS-PLATFORM/MASTG-TEST-0250.md) | References to Content Provider Access in WebViews | static, code | MASWE-0034 | active |
| [MASTG-TEST-0251](../tests/android/MASVS-PLATFORM/MASTG-TEST-0251.md) | Runtime Use of Content Provider Access APIs in WebViews | dynamic, hooks, manual | MASWE-0034 | active |
| [MASTG-TEST-0252](../tests/android/MASVS-PLATFORM/MASTG-TEST-0252.md) | References to Local File Access in WebViews | static, code | MASWE-0034 | active |
| [MASTG-TEST-0253](../tests/android/MASVS-PLATFORM/MASTG-TEST-0253.md) | Runtime Use of Local File Access APIs in WebViews | dynamic, hooks, manual | MASWE-0034 | active |
| [MASTG-TEST-0258](../tests/android/MASVS-PLATFORM/MASTG-TEST-0258.md) | References to Keyboard Caching Attributes in UI Elements | static, code | MASWE-0036 | active |
| [MASTG-TEST-0289](../tests/android/MASVS-PLATFORM/MASTG-TEST-0289.md) | Runtime Verification of Sensitive Content Exposure in Screenshots During App Backgrounding | dynamic, filesystem, manual | MASWE-0038 | active |
| [MASTG-TEST-0291](../tests/android/MASVS-PLATFORM/MASTG-TEST-0291.md) | References to Screen Capturing Prevention APIs | static, code | MASWE-0038 | active |
| [MASTG-TEST-0292](../tests/android/MASVS-PLATFORM/MASTG-TEST-0292.md) | `setRecentsScreenshotEnabled` Not Used to Prevent Screenshots When Backgrounded | static, code | MASWE-0038 | placeholder |
| [MASTG-TEST-0293](../tests/android/MASVS-PLATFORM/MASTG-TEST-0293.md) | `setSecure` Not Used to Prevent Screenshots in SurfaceViews | static, code | MASWE-0038 | placeholder |
| [MASTG-TEST-0294](../tests/android/MASVS-PLATFORM/MASTG-TEST-0294.md) | `SecureOn` Not Used to Prevent Screenshots in Compose Dialogs | static, code | MASWE-0038 | placeholder |
| [MASTG-TEST-0315](../tests/android/MASVS-PLATFORM/MASTG-TEST-0315.md) | Sensitive Data Exposed via Notifications | static, code | MASWE-0037 | active |
| [MASTG-TEST-0316](../tests/android/MASVS-PLATFORM/MASTG-TEST-0316.md) | App Exposing User Authentication Data in Text Input Fields | static, code, manual | MASWE-0036, MASWE-0040 | active |
| [MASTG-TEST-0320](../tests/android/MASVS-PLATFORM/MASTG-TEST-0320.md) | WebViews Not Cleaning Up Sensitive Data | dynamic, hooks | MASWE-0001 | active |
| [MASTG-TEST-0334](../tests/android/MASVS-PLATFORM/MASTG-TEST-0334.md) | Native Code Exposed Through WebViews | static, code, manual | MASWE-0034 | active |
| [MASTG-TEST-0340](../tests/android/MASVS-PLATFORM/MASTG-TEST-0340.md) | References to Overlay Attack Protections | static, code | MASWE-0036 | active |
| [MASTG-TEST-0355](../tests/android/MASVS-PLATFORM/MASTG-TEST-0355.md) | References to Unauthorized Database Access through Content Providers | static, config, manual | MASWE-0018 | active |
| [MASTG-TEST-0356](../tests/android/MASVS-PLATFORM/MASTG-TEST-0356.md) | Runtime Verification of Unauthorized Database Access through Content Providers | dynamic, filesystem, manual | MASWE-0018 | active |
| [MASTG-TEST-0357](../tests/android/MASVS-PLATFORM/MASTG-TEST-0357.md) | References to Oversharing of File-Based Content Providers | static, config, code, manual | MASWE-0018 | active |
| [MASTG-TEST-0364](../tests/android/MASVS-PLATFORM/MASTG-TEST-0364.md) | Exported And Unprotected Activities That Expose Sensitive Functionality | static, config, code, manual | MASWE-0018 | active |
| [MASTG-TEST-0365](../tests/android/MASVS-PLATFORM/MASTG-TEST-0365.md) | Exported And Unprotected Services That Expose Sensitive Functionality | static, config, code, manual | MASWE-0018 | active |
| [MASTG-TEST-0366](../tests/android/MASVS-PLATFORM/MASTG-TEST-0366.md) | Exported And Unprotected Broadcast Receivers That Expose Sensitive Functionality | static, config, code, manual | MASWE-0018 | active |
| [MASTG-TEST-0381](../tests/android/MASVS-PLATFORM/MASTG-TEST-0381.md) | References to Insecure PendingIntent Creation | static | MASWE-0032 | active |
| [MASTG-TEST-0393](../tests/android/MASVS-PLATFORM/MASTG-TEST-0393.md) | Use of Unverified App Links | static, config | MASWE-0029 | active |
| [MASTG-TEST-0394](../tests/android/MASVS-PLATFORM/MASTG-TEST-0394.md) | Missing Input Validation in Custom URL Scheme Handlers | static, code, manual | MASWE-0029 | active |
| [MASTG-TEST-0403](../tests/android/MASVS-PLATFORM/MASTG-TEST-0403.md) | References to Accessibility Data Sensitivity APIs | static, code, manual | MASWE-0040 | active |
| [MASTG-TEST-0404](../tests/android/MASVS-PLATFORM/MASTG-TEST-0404.md) | Runtime Verification of Accessibility Data Sensitivity | dynamic, hooks, manual | MASWE-0040 | active |

## Android — MASVS-CODE

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0222](../tests/android/MASVS-CODE/MASTG-TEST-0222.md) | Position Independent Code (PIC) Not Enabled | static, code | MASWE-0045 | active |
| [MASTG-TEST-0223](../tests/android/MASVS-CODE/MASTG-TEST-0223.md) | Stack Canaries Not Enabled | static, code | MASWE-0045 | active |
| [MASTG-TEST-0245](../tests/android/MASVS-CODE/MASTG-TEST-0245.md) | References to Platform Version APIs | static, code | MASWE-0041 | active |
| [MASTG-TEST-0272](../tests/android/MASVS-CODE/MASTG-TEST-0272.md) | Identify Dependencies with Known Vulnerabilities in the Android Project | static, code | MASWE-0044 | active |
| [MASTG-TEST-0274](../tests/android/MASVS-CODE/MASTG-TEST-0274.md) | Dependencies with Known Vulnerabilities in the App's SBOM | static, developer | MASWE-0044 | active |
| [MASTG-TEST-0337](../tests/android/MASVS-CODE/MASTG-TEST-0337.md) | References to Object Deserialization of Untrusted Data | static, code | MASWE-0050 | active |
| [MASTG-TEST-0339](../tests/android/MASVS-CODE/MASTG-TEST-0339.md) | SQL Injection in Content Providers | static, code | MASWE-0050 | active |
| [MASTG-TEST-0372](../tests/android/MASVS-CODE/MASTG-TEST-0372.md) | Implicit Intents Used for Internal App Communication | static, code, manual | MASWE-0032 | active |
| [MASTG-TEST-0374](../tests/android/MASVS-CODE/MASTG-TEST-0374.md) | References to Implicit Intents Carrying Sensitive Extras | static, code, manual | MASWE-0032 | active |
| [MASTG-TEST-0375](../tests/android/MASVS-CODE/MASTG-TEST-0375.md) | Missing Validation of Data Returned from Implicit Intents | dynamic, hooks, manual | MASWE-0050 | active |
| [MASTG-TEST-0382](../tests/android/MASVS-CODE/MASTG-TEST-0382.md) | Runtime Use of Enforced Updating APIs | dynamic, network, hooks, manual | MASWE-0043 | active |
| [MASTG-TEST-0392](../tests/android/MASVS-CODE/MASTG-TEST-0392.md) | References to Enforced Updating APIs | static, code, manual | MASWE-0043 | active |
| [MASTG-TEST-0398](../tests/android/MASVS-CODE/MASTG-TEST-0398.md) | References to WebViewClient URL Loading Handlers | static, code, manual | MASWE-0035 | active |
| [MASTG-TEST-0399](../tests/android/MASVS-CODE/MASTG-TEST-0399.md) | SafeBrowsing Disabled | static, config, code | MASWE-0035 | active |
| [MASTG-TEST-0400](../tests/android/MASVS-CODE/MASTG-TEST-0400.md) | Runtime Use of WebViewClient URL Loading Handlers | dynamic, hooks, manual | MASWE-0035 | active |

## Android — MASVS-RESILIENCE

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0224](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0224.md) | Usage of Insecure APK Signature Version | static, code | MASWE-0056 | active |
| [MASTG-TEST-0225](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0225.md) | Usage of Insecure APK Signature Key Size | static, code | MASWE-0056 | active |
| [MASTG-TEST-0226](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0226.md) | Debuggable Flag Enabled in the AndroidManifest | static, code | MASWE-0063 | active |
| [MASTG-TEST-0227](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0227.md) | Debugging Enabled for WebViews | static, code | MASWE-0063 | active |
| [MASTG-TEST-0247](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0247.md) | References to APIs for Detecting Secure Screen Lock | static, code | MASWE-0017 | active |
| [MASTG-TEST-0249](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0249.md) | Runtime Use of Secure Screen Lock Detection APIs | dynamic, hooks | MASWE-0017 | active |
| [MASTG-TEST-0263](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0263.md) | Logging of StrictMode Violations | dynamic, logs | MASWE-0061 | active |
| [MASTG-TEST-0264](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0264.md) | Runtime Use of StrictMode APIs | dynamic, hooks | MASWE-0061 | active |
| [MASTG-TEST-0265](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0265.md) | References to StrictMode APIs | static, code | MASWE-0061 | active |
| [MASTG-TEST-0288](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0288.md) | Debugging Symbols in Native Binaries | static, code | MASWE-0061 | active |
| [MASTG-TEST-0324](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0324.md) | References to Root Detection Mechanisms | static, code | MASWE-0051 | active |
| [MASTG-TEST-0325](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0325.md) | Runtime Use of Root Detection Techniques | dynamic, hooks | MASWE-0051 | active |
| [MASTG-TEST-0338](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0338.md) | References to Storage Integrity Check APIs | static, code, manual | MASWE-0057 | active |
| [MASTG-TEST-0341](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0341.md) | Runtime Use of Hook Detection Techniques | dynamic, hooks | MASWE-0058 | active |
| [MASTG-TEST-0351](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0351.md) | Runtime Use of Emulator Detection Techniques | dynamic, hooks | MASWE-0053 | active |
| [MASTG-TEST-0352](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0352.md) | References to Debugging Detection APIs | static, code, manual | MASWE-0064 | active |
| [MASTG-TEST-0353](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0353.md) | Runtime Use of Debugging Detection APIs | dynamic, hooks, manual | MASWE-0064 | active |
| [MASTG-TEST-0368](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0368.md) | Insufficient Obfuscation of Security-Relevant Java/Kotlin Code | static, code, manual | MASWE-0059 | active |
| [MASTG-TEST-0369](../tests/android/MASVS-RESILIENCE/MASTG-TEST-0369.md) | Insufficient Obfuscation of Security-Relevant Native Code | static, package, manual | MASWE-0059 | active |

## Android — MASVS-PRIVACY

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0206](../tests/android/MASVS-PRIVACY/MASTG-TEST-0206.md) | Undeclared PII in Network Traffic Capture | dynamic, network | MASWE-0073 | active |
| [MASTG-TEST-0254](../tests/android/MASVS-PRIVACY/MASTG-TEST-0254.md) | Dangerous App Permissions | static, code | MASWE-0066 | active |
| [MASTG-TEST-0255](../tests/android/MASVS-PRIVACY/MASTG-TEST-0255.md) | Permission Requests Not Minimized |  | MASWE-0066 | placeholder |
| [MASTG-TEST-0256](../tests/android/MASVS-PRIVACY/MASTG-TEST-0256.md) | Missing Permission Rationale |  | MASWE-0066 | placeholder |
| [MASTG-TEST-0257](../tests/android/MASVS-PRIVACY/MASTG-TEST-0257.md) | Not Resetting Unused Permissions |  | MASWE-0066 | placeholder |
| [MASTG-TEST-0318](../tests/android/MASVS-PRIVACY/MASTG-TEST-0318.md) | References to SDK APIs Known to Handle Sensitive User Data | static, code | MASWE-0073 | active |
| [MASTG-TEST-0319](../tests/android/MASVS-PRIVACY/MASTG-TEST-0319.md) | Runtime Use of SDK APIs Known to Handle Sensitive User Data | dynamic, hooks | MASWE-0073 | active |

## iOS — MASVS-STORAGE

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0215](../tests/ios/MASVS-STORAGE/MASTG-TEST-0215.md) | Sensitive Data Not Marked For Backup Exclusion | static, code | MASWE-0006 | active |
| [MASTG-TEST-0296](../tests/ios/MASVS-STORAGE/MASTG-TEST-0296.md) | Sensitive Data Exposure in Logs | dynamic, logs | MASWE-0005 | active |
| [MASTG-TEST-0297](../tests/ios/MASVS-STORAGE/MASTG-TEST-0297.md) | Sensitive Data Exposure Through Logging APIs | static, code | MASWE-0005 | active |
| [MASTG-TEST-0298](../tests/ios/MASVS-STORAGE/MASTG-TEST-0298.md) | Runtime Monitoring of Files Eligible for Backup | dynamic, hooks | MASWE-0006 | active |
| [MASTG-TEST-0299](../tests/ios/MASVS-STORAGE/MASTG-TEST-0299.md) | Data Protection Classes for Files in Private Storage | dynamic, filesystem | MASWE-0001 | active |
| [MASTG-TEST-0300](../tests/ios/MASVS-STORAGE/MASTG-TEST-0300.md) | References to APIs for Storing Unencrypted Data in Private Storage | static, code | MASWE-0001 | active |
| [MASTG-TEST-0301](../tests/ios/MASVS-STORAGE/MASTG-TEST-0301.md) | Runtime Use of APIs for Storing Unencrypted Data in Private Storage | dynamic, hooks | MASWE-0001 | active |
| [MASTG-TEST-0302](../tests/ios/MASVS-STORAGE/MASTG-TEST-0302.md) | Sensitive Data Unencrypted in Private Storage Files | dynamic, filesystem | MASWE-0001 | active |
| [MASTG-TEST-0303](../tests/ios/MASVS-STORAGE/MASTG-TEST-0303.md) | References to APIs for Storing Unencrypted Data in Shared Storage | static, code | MASWE-0002 | active |
| [MASTG-TEST-0313](../tests/ios/MASVS-STORAGE/MASTG-TEST-0313.md) | References to APIs for Preventing Keyboard Caching of Text Fields | static, code, manual | MASWE-0036 | active |
| [MASTG-TEST-0314](../tests/ios/MASVS-STORAGE/MASTG-TEST-0314.md) | Runtime Monitoring of Text Fields Eligible for Keyboard Caching | dynamic, hooks | MASWE-0036 | active |
| [MASTG-TEST-0388](../tests/ios/MASVS-STORAGE/MASTG-TEST-0388.md) | References to Sensitive Data Stored Unprotected in Shared App Group Containers | static, code, manual | MASWE-0001 | active |

## iOS — MASVS-CRYPTO

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0209](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0209.md) | Insufficient Key Sizes | static, code | MASWE-0013 | active |
| [MASTG-TEST-0210](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0210.md) | Broken Symmetric Encryption Algorithms | static, code, manual | MASWE-0007 | active |
| [MASTG-TEST-0211](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0211.md) | Broken Hashing Algorithms | static, code, manual | MASWE-0008 | active |
| [MASTG-TEST-0213](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0213.md) | Use of Hardcoded Cryptographic Keys in Code | static, code, manual | MASWE-0003 | active |
| [MASTG-TEST-0214](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0214.md) | Hardcoded Cryptographic Keys in Files | static, code, manual | MASWE-0003 | active |
| [MASTG-TEST-0311](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0311.md) | Insecure Random API Usage | static, code, manual | MASWE-0012 | active |
| [MASTG-TEST-0317](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0317.md) | Broken Symmetric Encryption Modes | static, code, manual | MASWE-0007 | active |
| [MASTG-TEST-0349](../tests/ios/MASVS-CRYPTO/MASTG-TEST-0349.md) | Runtime Use of Insecure Random APIs | dynamic, hooks, manual | MASWE-0012 | active |

## iOS — MASVS-AUTH

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0266](../tests/ios/MASVS-AUTH/MASTG-TEST-0266.md) | References to APIs for Event-Bound Biometric Authentication | static, code | MASWE-0020 | active |
| [MASTG-TEST-0267](../tests/ios/MASVS-AUTH/MASTG-TEST-0267.md) | Runtime Use Of Event-Bound Biometric Authentication | dynamic, hooks | MASWE-0020 | active |
| [MASTG-TEST-0268](../tests/ios/MASVS-AUTH/MASTG-TEST-0268.md) | References to APIs Allowing Fallback to Non-Biometric Authentication | static, code | MASWE-0021 | active |
| [MASTG-TEST-0269](../tests/ios/MASVS-AUTH/MASTG-TEST-0269.md) | Runtime Use Of APIs Allowing Fallback to Non-Biometric Authentication | dynamic, hooks | MASWE-0021 | active |
| [MASTG-TEST-0270](../tests/ios/MASVS-AUTH/MASTG-TEST-0270.md) | References to APIs Detecting Biometric Enrollment Changes | static, code | MASWE-0022 | active |
| [MASTG-TEST-0271](../tests/ios/MASVS-AUTH/MASTG-TEST-0271.md) | Runtime Use Of APIs Detecting Biometric Enrollment Changes | dynamic, hooks | MASWE-0022 | active |

## iOS — MASVS-NETWORK

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0321](../tests/ios/MASVS-NETWORK/MASTG-TEST-0321.md) | Hardcoded HTTP URLs | static, code | MASWE-0026 | active |
| [MASTG-TEST-0322](../tests/ios/MASVS-NETWORK/MASTG-TEST-0322.md) | App Transport Security Configurations Allowing Cleartext Traffic | static, code, manual | MASWE-0026 | active |
| [MASTG-TEST-0323](../tests/ios/MASVS-NETWORK/MASTG-TEST-0323.md) | Uses of Low-Level Networking APIs for Cleartext Traffic | static, code, manual | MASWE-0026 | active |
| [MASTG-TEST-0342](../tests/ios/MASVS-NETWORK/MASTG-TEST-0342.md) | References to Weak ATS TLS Policy Exceptions in Info.plist | static, code | MASWE-0026 | active |
| [MASTG-TEST-0343](../tests/ios/MASVS-NETWORK/MASTG-TEST-0343.md) | URLSession TLS Protocol Configuration | static, code, manual | MASWE-0026 | active |
| [MASTG-TEST-0344](../tests/ios/MASVS-NETWORK/MASTG-TEST-0344.md) | Network.framework TLS Protocol Configuration | static, code, manual | MASWE-0026 | active |
| [MASTG-TEST-0345](../tests/ios/MASVS-NETWORK/MASTG-TEST-0345.md) | Embedded or Third-party TLS Stack Configuration | static, code, manual | MASWE-0026 | active |
| [MASTG-TEST-0348](../tests/ios/MASVS-NETWORK/MASTG-TEST-0348.md) | Insecure TLS Protocols in Network Traffic | dynamic, network | MASWE-0026 | active |
| [MASTG-TEST-0385](../tests/ios/MASVS-NETWORK/MASTG-TEST-0385.md) | Missing Certificate Pinning in ATS | static | MASWE-0028 | active |
| [MASTG-TEST-0396](../tests/ios/MASVS-NETWORK/MASTG-TEST-0396.md) | References to URLSessionDelegate Bypassing Certificate Validation | static, code, manual | MASWE-0027 | active |
| [MASTG-TEST-0397](../tests/ios/MASVS-NETWORK/MASTG-TEST-0397.md) | References to WKNavigationDelegate Bypassing Certificate Validation | static, code, manual | MASWE-0027 | active |

## iOS — MASVS-PLATFORM

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0276](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0276.md) | Use of the iOS General Pasteboard | static, code, manual | MASWE-0036 | active |
| [MASTG-TEST-0277](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0277.md) | Sensitive Data in the iOS General Pasteboard at Runtime | dynamic, hooks | MASWE-0036 | active |
| [MASTG-TEST-0278](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0278.md) | Pasteboard Contents Not Cleared After Use | static, code | MASWE-0036 | active |
| [MASTG-TEST-0279](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0279.md) | Pasteboard Contents Not Expiring | static, code | MASWE-0036 | active |
| [MASTG-TEST-0280](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0280.md) | Pasteboard Contents Not Restricted to Local Device | static, code | MASWE-0036 | active |
| [MASTG-TEST-0290](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0290.md) | Runtime Verification of Sensitive Content Exposure in Screenshots During App Backgrounding | dynamic, filesystem | MASWE-0038 | active |
| [MASTG-TEST-0331](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0331.md) | Use of Deprecated WebView APIs | static, code | MASWE-0035 | active |
| [MASTG-TEST-0332](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0332.md) | Attacker-Controlled URI in WebViews | static, code, manual | MASWE-0035 | active |
| [MASTG-TEST-0333](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0333.md) | Overly Broad File Read Access in WebViews | static, code, manual | MASWE-0034 | active |
| [MASTG-TEST-0335](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0335.md) | WebView File Origin Access Relaxed by Configuration | static, code, manual | MASWE-0034 | active |
| [MASTG-TEST-0336](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0336.md) | Runtime Setting of Relaxed WebView File Origin Policies | dynamic, hooks, manual | MASWE-0034 | active |
| [MASTG-TEST-0346](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0346.md) | References to APIs Hiding Sensitive Data in Text Input Fields | static, code, manual | MASWE-0036 | active |
| [MASTG-TEST-0347](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0347.md) | Runtime Use of APIs Hiding Sensitive Data in Text Input Fields | dynamic, hooks | MASWE-0036 | active |
| [MASTG-TEST-0370](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0370.md) | Missing Input Validation in Custom URL Scheme Handlers | static, code | MASWE-0029 | active |
| [MASTG-TEST-0371](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0371.md) | Missing Source Validation in Custom URL Scheme Handlers | static, code | MASWE-0029 | active |
| [MASTG-TEST-0376](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0376.md) | References to Native Bridge APIs in WebViews | static, code | MASWE-0034 | active |
| [MASTG-TEST-0377](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0377.md) | References to `evaluateJavaScript` Used as Bridge Reply in `WKScriptMessageHandler` | static, code, manual | MASWE-0034 | active |
| [MASTG-TEST-0378](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0378.md) | References to Password Fields in WebView-Loaded HTML | static, code, manual | MASWE-0034 | active |
| [MASTG-TEST-0379](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0379.md) | References to `evaluateJavaScript` Without Content World Isolation | static, code | MASWE-0034 | active |
| [MASTG-TEST-0380](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0380.md) | References to `evaluateJavaScript` Writing Sensitive Data into WebView DOM | static, code, manual | MASWE-0034 | active |
| [MASTG-TEST-0389](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0389.md) | References to the App-Wide Restriction of Custom Keyboards | static, code, manual | MASWE-0031 | active |
| [MASTG-TEST-0390](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0390.md) | Full Access Requested by a Custom Keyboard Extension | static, code, manual | MASWE-0066 | active |
| [MASTG-TEST-0395](../tests/ios/MASVS-PLATFORM/MASTG-TEST-0395.md) | Missing Input Validation in Universal Link Handlers | static, code, manual | MASWE-0029 | active |

## iOS — MASVS-CODE

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0228](../tests/ios/MASVS-CODE/MASTG-TEST-0228.md) | Position Independent Code (PIC) not Enabled | static, code | MASWE-0045 | active |
| [MASTG-TEST-0229](../tests/ios/MASVS-CODE/MASTG-TEST-0229.md) | Stack Canaries Not enabled | static, code | MASWE-0045 | active |
| [MASTG-TEST-0230](../tests/ios/MASVS-CODE/MASTG-TEST-0230.md) | Automatic Reference Counting (ARC) not enabled | static, code | MASWE-0045 | active |
| [MASTG-TEST-0273](../tests/ios/MASVS-CODE/MASTG-TEST-0273.md) | Identify Dependencies with Known Vulnerabilities by Scanning Dependency Managers Artifacts | static, code | MASWE-0044 | active |
| [MASTG-TEST-0275](../tests/ios/MASVS-CODE/MASTG-TEST-0275.md) | Dependencies with Known Vulnerabilities in the App's SBOM | static, developer | MASWE-0044 | active |
| [MASTG-TEST-0383](../tests/ios/MASVS-CODE/MASTG-TEST-0383.md) | References to Enforced Updating APIs | static, code, manual | MASWE-0043 | active |
| [MASTG-TEST-0384](../tests/ios/MASVS-CODE/MASTG-TEST-0384.md) | Runtime Use of Enforced Updating APIs | dynamic, network, hooks, manual | MASWE-0043 | active |
| [MASTG-TEST-0386](../tests/ios/MASVS-CODE/MASTG-TEST-0386.md) | References to Object Deserialization of Untrusted Data | static, code, manual | MASWE-0050 | active |

## iOS — MASVS-RESILIENCE

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0219](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0219.md) | Testing for Debugging Symbols | static, code | MASWE-0061 | active |
| [MASTG-TEST-0220](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0220.md) | Usage of Outdated Code Signature Format | static, code | MASWE-0056 | active |
| [MASTG-TEST-0240](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0240.md) | Jailbreak Detection in Code | static, code | MASWE-0051 | active |
| [MASTG-TEST-0241](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0241.md) | Runtime Use of Jailbreak Detection Techniques | dynamic, hooks | MASWE-0051 | active |
| [MASTG-TEST-0246](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0246.md) | Runtime Use of Secure Screen Lock Detection APIs | dynamic, hooks | MASWE-0017 | active |
| [MASTG-TEST-0248](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0248.md) | References to APIs for Detecting Secure Screen Lock | static, code | MASWE-0017 | active |
| [MASTG-TEST-0261](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0261.md) | Debuggable Entitlement Enabled in the entitlements.plist | static, code | MASWE-0063 | active |
| [MASTG-TEST-0354](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0354.md) | Runtime Use of Hook Detection Techniques | dynamic, hooks | MASWE-0058 | active |
| [MASTG-TEST-0358](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0358.md) | Implementation Details Exposure Through Logging APIs | static, code | MASWE-0061 | active |
| [MASTG-TEST-0359](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0359.md) | Implementation Details Exposure in Logs | dynamic, logs | MASWE-0061 | active |
| [MASTG-TEST-0367](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0367.md) | Runtime Use of Virtual Device Detection Techniques | dynamic | MASWE-0053 | active |
| [MASTG-TEST-0387](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0387.md) | References to Storage Integrity Check APIs | static, code, manual | MASWE-0057 | active |
| [MASTG-TEST-0391](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0391.md) | Insufficient Obfuscation of Security-Relevant Native Code | static, package, manual | MASWE-0059 | active |
| [MASTG-TEST-0401](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0401.md) | References to Debugging Detection APIs | static, code, manual | MASWE-0064 | active |
| [MASTG-TEST-0402](../tests/ios/MASVS-RESILIENCE/MASTG-TEST-0402.md) | Runtime Use of Debugging Detection APIs | dynamic, hooks, manual | MASWE-0064 | active |

## iOS — MASVS-PRIVACY

| ID | Test | Type | MASWE | Status |
|---|---|---|---|---|
| [MASTG-TEST-0281](../tests/ios/MASVS-PRIVACY/MASTG-TEST-0281.md) | Undeclared Known Tracking Domains | static, dynamic | MASWE-0074 | active |
| [MASTG-TEST-0360](../tests/ios/MASVS-PRIVACY/MASTG-TEST-0360.md) | Purpose String Accuracy for Reachable Protected Resource Access | static, config, manual | MASWE-0066 | active |
| [MASTG-TEST-0361](../tests/ios/MASVS-PRIVACY/MASTG-TEST-0361.md) | Runtime Use of Protected Resource APIs Without Accurate Purpose Strings | dynamic, hooks, manual | MASWE-0066 | active |
| [MASTG-TEST-0362](../tests/ios/MASVS-PRIVACY/MASTG-TEST-0362.md) | Entitlements for Unjustified Capability Exposure | static, package, manual | MASWE-0066 | active |
| [MASTG-TEST-0363](../tests/ios/MASVS-PRIVACY/MASTG-TEST-0363.md) | Runtime Use of Entitlement-Backed APIs for Unjustified Capability Exposure | dynamic, hooks, manual | MASWE-0066 | active |
