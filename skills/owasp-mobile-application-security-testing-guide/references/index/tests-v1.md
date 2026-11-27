# MASTG Tests (v1, legacy)

Original MASTG v1 tests. Most are deprecated and replaced by v2 tests (see the 'Covered by' column), but many still hold useful manual testing detail.

## Android

| ID | Test | MASVS v2 | Status | Covered by |
|---|---|---|---|---|
| [MASTG-TEST-0001](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0001.md) | Testing Local Storage for Sensitive Data | MASVS-STORAGE-1 | deprecated | MASTG-TEST-0207, MASTG-TEST-0200, MASTG-TEST-0201, MASTG-TEST-0202, MASTG-TEST-0304, MASTG-TEST-0305, MASTG-TEST-0306 |
| [MASTG-TEST-0002](../tests-v1/android/MASVS-CODE/MASTG-TEST-0002.md) | Testing Local Storage for Input Validation | MASVS-CODE-4 | deprecated | MASTG-TEST-0338 |
| [MASTG-TEST-0003](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0003.md) | Testing Logs for Sensitive Data | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0203, MASTG-TEST-0231 |
| [MASTG-TEST-0004](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0004.md) | Determining Whether Sensitive Data Is Shared with Third Parties via Embedded Services | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0318, MASTG-TEST-0319 |
| [MASTG-TEST-0005](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0005.md) | Determining Whether Sensitive Data Is Shared with Third Parties via Notifications | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0315 |
| [MASTG-TEST-0006](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0006.md) | Determining Whether the Keyboard Cache Is Disabled for Text Input Fields | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0258 |
| [MASTG-TEST-0007](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0007.md) | Determining Whether Sensitive Stored Data Has Been Exposed via IPC Mechanisms | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0339, MASTG-TEST-0355, MASTG-TEST-0356, MASTG-TEST-0357 |
| [MASTG-TEST-0008](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0008.md) | Checking for Sensitive Data Disclosure Through the User Interface | MASVS-PLATFORM-3 | deprecated | MASTG-TEST-0316 |
| [MASTG-TEST-0009](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0009.md) | Testing Backups for Sensitive Data | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0216 |
| [MASTG-TEST-0010](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0010.md) | Finding Sensitive Information in Auto-Generated Screenshots | MASVS-PLATFORM-3 | deprecated | MASTG-TEST-0289, MASTG-TEST-0291 |
| [MASTG-TEST-0011](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0011.md) | Testing Memory for Sensitive Data | MASVS-STORAGE-2 | deprecated |  |
| [MASTG-TEST-0012](../tests-v1/android/MASVS-STORAGE/MASTG-TEST-0012.md) | Testing the Device-Access-Security Policy | MASVS-STORAGE-1 | deprecated | MASTG-TEST-0247, MASTG-TEST-0249 |
| [MASTG-TEST-0013](../tests-v1/android/MASVS-CRYPTO/MASTG-TEST-0013.md) | Testing Symmetric Cryptography | MASVS-CRYPTO-1 | deprecated | MASTG-TEST-0212, MASTG-TEST-0221, MASTG-TEST-0309, MASTG-TEST-0310 |
| [MASTG-TEST-0014](../tests-v1/android/MASVS-CRYPTO/MASTG-TEST-0014.md) | Testing the Configuration of Cryptographic Standard Algorithms | MASVS-CRYPTO-1 | deprecated | MASTG-TEST-0312 |
| [MASTG-TEST-0015](../tests-v1/android/MASVS-CRYPTO/MASTG-TEST-0015.md) | Testing the Purposes of Keys | MASVS-CRYPTO-2 | deprecated | MASTG-TEST-0307, MASTG-TEST-0308 |
| [MASTG-TEST-0016](../tests-v1/android/MASVS-CRYPTO/MASTG-TEST-0016.md) | Testing Random Number Generation | MASVS-CRYPTO-1 | deprecated | MASTG-TEST-0204, MASTG-TEST-0205 |
| [MASTG-TEST-0017](../tests-v1/android/MASVS-AUTH/MASTG-TEST-0017.md) | Testing Confirm Credentials | MASVS-AUTH-2 | deprecated | MASTG-TEST-0327, MASTG-TEST-0330 |
| [MASTG-TEST-0018](../tests-v1/android/MASVS-AUTH/MASTG-TEST-0018.md) | Testing Biometric Authentication | MASVS-AUTH-2 | deprecated | MASTG-TEST-0326, MASTG-TEST-0327, MASTG-TEST-0328, MASTG-TEST-0329, MASTG-TEST-0330 |
| [MASTG-TEST-0019](../tests-v1/android/MASVS-NETWORK/MASTG-TEST-0019.md) | Testing Data Encryption on the Network | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0233, MASTG-TEST-0234, MASTG-TEST-0235, MASTG-TEST-0236, MASTG-TEST-0237, MASTG-TEST-0238, MASTG-TEST-0239 |
| [MASTG-TEST-0020](../tests-v1/android/MASVS-NETWORK/MASTG-TEST-0020.md) | Testing the TLS Settings | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0217, MASTG-TEST-0218 |
| [MASTG-TEST-0021](../tests-v1/android/MASVS-NETWORK/MASTG-TEST-0021.md) | Testing Endpoint Identify Verification | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0282, MASTG-TEST-0283, MASTG-TEST-0284, MASTG-TEST-0285, MASTG-TEST-0286 |
| [MASTG-TEST-0022](../tests-v1/android/MASVS-NETWORK/MASTG-TEST-0022.md) | Testing Custom Certificate Stores and Certificate Pinning | MASVS-NETWORK-2 | deprecated | MASTG-TEST-0242, MASTG-TEST-0243, MASTG-TEST-0244 |
| [MASTG-TEST-0023](../tests-v1/android/MASVS-NETWORK/MASTG-TEST-0023.md) | Testing the Security Provider | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0295 |
| [MASTG-TEST-0024](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0024.md) | Testing for App Permissions | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0254 |
| [MASTG-TEST-0025](../tests-v1/android/MASVS-CODE/MASTG-TEST-0025.md) | Testing for Injection Flaws | MASVS-CODE-4 | deprecated | MASTG-TEST-0339 |
| [MASTG-TEST-0026](../tests-v1/android/MASVS-CODE/MASTG-TEST-0026.md) | Testing Implicit Intents | MASVS-CODE-4 | deprecated | MASTG-TEST-0372, MASTG-TEST-0374, MASTG-TEST-0375 |
| [MASTG-TEST-0027](../tests-v1/android/MASVS-CODE/MASTG-TEST-0027.md) | Testing for URL Loading in WebViews | MASVS-CODE-4 | deprecated | MASTG-TEST-0398, MASTG-TEST-0399, MASTG-TEST-0400 |
| [MASTG-TEST-0028](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0028.md) | Testing Deep Links | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0393, MASTG-TEST-0394 |
| [MASTG-TEST-0029](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0029.md) | Testing for Sensitive Functionality Exposure Through IPC | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0364, MASTG-TEST-0365, MASTG-TEST-0366 |
| [MASTG-TEST-0030](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0030.md) | Testing for Vulnerable Implementation of PendingIntent | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0381 |
| [MASTG-TEST-0031](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0031.md) | Testing JavaScript Execution in WebViews | MASVS-PLATFORM-2 | deprecated |  |
| [MASTG-TEST-0032](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0032.md) | Testing WebView Protocol Handlers | MASVS-PLATFORM-2 | deprecated | MASTG-TEST-0250, MASTG-TEST-0251, MASTG-TEST-0252, MASTG-TEST-0253 |
| [MASTG-TEST-0033](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0033.md) | Testing for Java Objects Exposed Through WebViews | MASVS-PLATFORM-2 | deprecated | MASTG-TEST-0334 |
| [MASTG-TEST-0034](../tests-v1/android/MASVS-CODE/MASTG-TEST-0034.md) | Testing Object Persistence | MASVS-CODE-4 | deprecated | MASTG-TEST-0337 |
| [MASTG-TEST-0035](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0035.md) | Testing for Overlay Attacks | MASVS-PLATFORM-3 | deprecated | MASTG-TEST-0340 |
| [MASTG-TEST-0036](../tests-v1/android/MASVS-CODE/MASTG-TEST-0036.md) | Testing Enforced Updating | MASVS-CODE-2 | deprecated | MASTG-TEST-0392, MASTG-TEST-0382 |
| [MASTG-TEST-0037](../tests-v1/android/MASVS-PLATFORM/MASTG-TEST-0037.md) | Testing WebViews Cleanup | MASVS-PLATFORM-2 | deprecated | MASTG-TEST-0320 |
| [MASTG-TEST-0038](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0038.md) | Making Sure that the App is Properly Signed | MASVS-RESILIENCE-2 | deprecated | MASTG-TEST-0224, MASTG-TEST-0225 |
| [MASTG-TEST-0039](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0039.md) | Testing whether the App is Debuggable | MASVS-RESILIENCE-4 | deprecated | MASTG-TEST-0226, MASTG-TEST-0227 |
| [MASTG-TEST-0040](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0040.md) | Testing for Debugging Symbols | MASVS-RESILIENCE-3 | deprecated | MASTG-TEST-0288 |
| [MASTG-TEST-0041](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0041.md) | Testing for Debugging Code and Verbose Error Logging | MASVS-RESILIENCE-3 | deprecated | MASTG-TEST-0263 |
| [MASTG-TEST-0042](../tests-v1/android/MASVS-CODE/MASTG-TEST-0042.md) | Checking for Weaknesses in Third Party Libraries | MASVS-CODE-3 | deprecated | MASTG-TEST-0272, MASTG-TEST-0274 |
| [MASTG-TEST-0043](../tests-v1/android/MASVS-CODE/MASTG-TEST-0043.md) | Memory Corruption Bugs | MASVS-CODE-4 | deprecated |  |
| [MASTG-TEST-0044](../tests-v1/android/MASVS-CODE/MASTG-TEST-0044.md) | Make Sure That Free Security Features Are Activated | MASVS-CODE-4 | deprecated | MASTG-TEST-0222, MASTG-TEST-0223 |
| [MASTG-TEST-0045](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0045.md) | Testing Root Detection | MASVS-RESILIENCE-1 | deprecated | MASTG-TEST-0324, MASTG-TEST-0325 |
| [MASTG-TEST-0046](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0046.md) | Testing Anti-Debugging Detection | MASVS-RESILIENCE-4 | deprecated | MASTG-TEST-0352, MASTG-TEST-0353 |
| [MASTG-TEST-0047](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0047.md) | Testing File Integrity Checks | MASVS-RESILIENCE-2 | deprecated | MASTG-TEST-0338 |
| [MASTG-TEST-0048](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0048.md) | Testing Reverse Engineering Tools Detection | MASVS-RESILIENCE-4 | deprecated | MASTG-TEST-0341 |
| [MASTG-TEST-0049](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0049.md) | Testing Emulator Detection | MASVS-RESILIENCE-1 | deprecated | MASTG-TEST-0351 |
| [MASTG-TEST-0050](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0050.md) | Testing Runtime Integrity Checks | MASVS-RESILIENCE-2 | deprecated | MASTG-TEST-0341 |
| [MASTG-TEST-0051](../tests-v1/android/MASVS-RESILIENCE/MASTG-TEST-0051.md) | Testing Obfuscation | MASVS-RESILIENCE-3 | deprecated | MASTG-TEST-0368, MASTG-TEST-0369 |

## iOS

| ID | Test | MASVS v2 | Status | Covered by |
|---|---|---|---|---|
| [MASTG-TEST-0052](../tests-v1/ios/MASVS-STORAGE/MASTG-TEST-0052.md) | Testing Local Data Storage | MASVS-STORAGE-1 | deprecated | MASTG-TEST-0299, MASTG-TEST-0300, MASTG-TEST-0301, MASTG-TEST-0302, MASTG-TEST-0303 |
| [MASTG-TEST-0053](../tests-v1/ios/MASVS-STORAGE/MASTG-TEST-0053.md) | Checking Logs for Sensitive Data | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0296, MASTG-TEST-0297 |
| [MASTG-TEST-0054](../tests-v1/ios/MASVS-STORAGE/MASTG-TEST-0054.md) | Determining Whether Sensitive Data Is Shared with Third Parties | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0206, MASTG-TEST-0281 |
| [MASTG-TEST-0055](../tests-v1/ios/MASVS-STORAGE/MASTG-TEST-0055.md) | Finding Sensitive Data in the Keyboard Cache | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0313, MASTG-TEST-0314 |
| [MASTG-TEST-0056](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0056.md) | Determining Whether Sensitive Data Is Exposed via IPC Mechanisms | MASVS-PLATFORM-1 | deprecated |  |
| [MASTG-TEST-0057](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0057.md) | Checking for Sensitive Data Disclosed Through the User Interface | MASVS-PLATFORM-3 | deprecated | MASTG-TEST-0346, MASTG-TEST-0347 |
| [MASTG-TEST-0058](../tests-v1/ios/MASVS-STORAGE/MASTG-TEST-0058.md) | Testing Backups for Sensitive Data | MASVS-STORAGE-2 | deprecated | MASTG-TEST-0215, MASTG-TEST-0298 |
| [MASTG-TEST-0059](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0059.md) | Testing Auto-Generated Screenshots for Sensitive Information | MASVS-PLATFORM-3 | deprecated | MASTG-TEST-0290 |
| [MASTG-TEST-0060](../tests-v1/ios/MASVS-STORAGE/MASTG-TEST-0060.md) | Testing Memory for Sensitive Data | MASVS-STORAGE-2 | deprecated |  |
| [MASTG-TEST-0061](../tests-v1/ios/MASVS-CRYPTO/MASTG-TEST-0061.md) | Verifying the Configuration of Cryptographic Standard Algorithms | MASVS-CRYPTO-1 | deprecated | MASTG-TEST-0209, MASTG-TEST-0210, MASTG-TEST-0211 |
| [MASTG-TEST-0062](../tests-v1/ios/MASVS-CRYPTO/MASTG-TEST-0062.md) | Testing Key Management | MASVS-CRYPTO-2 | deprecated | MASTG-TEST-0213, MASTG-TEST-0214 |
| [MASTG-TEST-0063](../tests-v1/ios/MASVS-CRYPTO/MASTG-TEST-0063.md) | Testing Random Number Generation | MASVS-CRYPTO-1 | deprecated | MASTG-TEST-0311 |
| [MASTG-TEST-0064](../tests-v1/ios/MASVS-AUTH/MASTG-TEST-0064.md) | Testing Biometric Authentication | MASVS-AUTH-2 | deprecated | MASTG-TEST-0266, MASTG-TEST-0267, MASTG-TEST-0268, MASTG-TEST-0269, MASTG-TEST-0270, MASTG-TEST-0271 |
| [MASTG-TEST-0065](../tests-v1/ios/MASVS-NETWORK/MASTG-TEST-0065.md) | Testing Data Encryption on the Network | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0321, MASTG-TEST-0322, MASTG-TEST-0236 |
| [MASTG-TEST-0066](../tests-v1/ios/MASVS-NETWORK/MASTG-TEST-0066.md) | Testing the TLS Settings | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0342, MASTG-TEST-0343, MASTG-TEST-0344, MASTG-TEST-0345, MASTG-TEST-0348 |
| [MASTG-TEST-0067](../tests-v1/ios/MASVS-NETWORK/MASTG-TEST-0067.md) | Testing Endpoint Identity Verification | MASVS-NETWORK-1 | deprecated | MASTG-TEST-0322, MASTG-TEST-0342, MASTG-TEST-0396, MASTG-TEST-0397 |
| [MASTG-TEST-0068](../tests-v1/ios/MASVS-NETWORK/MASTG-TEST-0068.md) | Testing Custom Certificate Stores and Certificate Pinning | MASVS-NETWORK-2 | deprecated | MASTG-TEST-0385 |
| [MASTG-TEST-0069](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0069.md) | Testing App Permissions | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0360, MASTG-TEST-0361, MASTG-TEST-0362, MASTG-TEST-0363 |
| [MASTG-TEST-0070](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0070.md) | Testing Universal Links | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0370, MASTG-TEST-0371, MASTG-TEST-0395 |
| [MASTG-TEST-0071](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0071.md) | Testing UIActivity Sharing | MASVS-PLATFORM-1 | deprecated |  |
| [MASTG-TEST-0072](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0072.md) | Testing App Extensions | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0388, MASTG-TEST-0389, MASTG-TEST-0299, MASTG-TEST-0346, MASTG-TEST-0347 |
| [MASTG-TEST-0073](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0073.md) | Testing UIPasteboard | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0276, MASTG-TEST-0277, MASTG-TEST-0278, MASTG-TEST-0279, MASTG-TEST-0280 |
| [MASTG-TEST-0075](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0075.md) | Testing Custom URL Schemes | MASVS-PLATFORM-1 | deprecated | MASTG-TEST-0370, MASTG-TEST-0371 |
| [MASTG-TEST-0076](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0076.md) | Testing iOS WebViews | MASVS-PLATFORM-2 | deprecated | MASTG-TEST-0331, MASTG-TEST-0332, MASTG-TEST-0333 |
| [MASTG-TEST-0077](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0077.md) | Testing WebView Protocol Handlers | MASVS-PLATFORM-2 | deprecated | MASTG-TEST-0335, MASTG-TEST-0336 |
| [MASTG-TEST-0078](../tests-v1/ios/MASVS-PLATFORM/MASTG-TEST-0078.md) | Determining Whether Native Methods Are Exposed Through WebViews | MASVS-PLATFORM-2 | deprecated | MASTG-TEST-0376, MASTG-TEST-0377, MASTG-TEST-0378, MASTG-TEST-0379, MASTG-TEST-0380 |
| [MASTG-TEST-0079](../tests-v1/ios/MASVS-CODE/MASTG-TEST-0079.md) | Testing Object Persistence | MASVS-CODE-4 | deprecated | MASTG-TEST-0386, MASTG-TEST-0302 |
| [MASTG-TEST-0080](../tests-v1/ios/MASVS-CODE/MASTG-TEST-0080.md) | Testing Enforced Updating | MASVS-CODE-2 | deprecated | MASTG-TEST-0383, MASTG-TEST-0384 |
| [MASTG-TEST-0081](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0081.md) | Making Sure that the App Is Properly Signed | MASVS-RESILIENCE-2 | deprecated | MASTG-TEST-0220 |
| [MASTG-TEST-0082](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0082.md) | Testing whether the App is Debuggable | MASVS-RESILIENCE-4 | deprecated | MASTG-TEST-0261 |
| [MASTG-TEST-0083](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0083.md) | Testing for Debugging Symbols | MASVS-RESILIENCE-3 | deprecated | MASTG-TEST-0219 |
| [MASTG-TEST-0084](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0084.md) | Testing for Debugging Code and Verbose Error Logging | MASVS-RESILIENCE-3 | deprecated | MASTG-TEST-0358, MASTG-TEST-0359 |
| [MASTG-TEST-0085](../tests-v1/ios/MASVS-CODE/MASTG-TEST-0085.md) | Checking for Weaknesses in Third Party Libraries | MASVS-CODE-3 | deprecated | MASTG-TEST-0273, MASTG-TEST-0275 |
| [MASTG-TEST-0086](../tests-v1/ios/MASVS-CODE/MASTG-TEST-0086.md) | Memory Corruption Bugs | MASVS-CODE-4 | deprecated |  |
| [MASTG-TEST-0087](../tests-v1/ios/MASVS-CODE/MASTG-TEST-0087.md) | Make Sure That Free Security Features Are Activated | MASVS-CODE-4 | deprecated | MASTG-TEST-0228, MASTG-TEST-0229, MASTG-TEST-0230 |
| [MASTG-TEST-0088](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0088.md) | Testing Jailbreak Detection | MASVS-RESILIENCE-1 | deprecated | MASTG-TEST-0240, MASTG-TEST-0241 |
| [MASTG-TEST-0089](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0089.md) | Testing Anti-Debugging Detection | MASVS-RESILIENCE-4 | deprecated | MASTG-TEST-0401, MASTG-TEST-0402 |
| [MASTG-TEST-0090](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0090.md) | Testing File Integrity Checks | MASVS-RESILIENCE-2 | deprecated | MASTG-TEST-0387 |
| [MASTG-TEST-0091](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0091.md) | Testing Reverse Engineering Tools Detection | MASVS-RESILIENCE-4 | deprecated | MASTG-TEST-0354 |
| [MASTG-TEST-0092](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0092.md) | Testing Emulator Detection | MASVS-RESILIENCE-1 | deprecated | MASTG-TEST-0367 |
| [MASTG-TEST-0093](../tests-v1/ios/MASVS-RESILIENCE/MASTG-TEST-0093.md) | Testing Obfuscation | MASVS-RESILIENCE-3 | deprecated | MASTG-TEST-0391 |
