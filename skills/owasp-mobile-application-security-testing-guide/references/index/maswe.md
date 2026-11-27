# MASWE — Mobile Application Security Weakness Enumeration

Weaknesses that MASTG v2 tests check for, grouped by MASVS category.

## MASVS-STORAGE

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0001](../maswe/MASVS-STORAGE/MASWE-0001.md) | Sensitive Data Stored Unencrypted in Private Storage | android, ios | L2, EUDIW | new |
| [MASWE-0002](../maswe/MASVS-STORAGE/MASWE-0002.md) | Sensitive Data Stored Unencrypted Outside of Private Storage | android, ios | L1, L2, EUDIW | new |
| [MASWE-0003](../maswe/MASVS-STORAGE/MASWE-0003.md) | Cryptographic Keys Stored Outside of Platform Keystore | android, ios | L1, L2, EUDIW | new |
| [MASWE-0004](../maswe/MASVS-STORAGE/MASWE-0004.md) | Sensitive Data Hardcoded in the App Package | android, ios | L1, L2, EUDIW | new |
| [MASWE-0005](../maswe/MASVS-STORAGE/MASWE-0005.md) | Insertion of Sensitive Data into Logs | android, ios | L1, L2, EUDIW | new |
| [MASWE-0006](../maswe/MASVS-STORAGE/MASWE-0006.md) | Sensitive Data Not Excluded From Backup | android, ios | L1, L2, EUDIW | new |

## MASVS-CRYPTO

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0007](../maswe/MASVS-CRYPTO/MASWE-0007.md) | Improper Encryption | android, ios | L1, L2, EUDIW | new |
| [MASWE-0008](../maswe/MASVS-CRYPTO/MASWE-0008.md) | Improper Hashing | android, ios | L1, L2, EUDIW | new |
| [MASWE-0009](../maswe/MASVS-CRYPTO/MASWE-0009.md) | Improper Use of Message Authentication Code (MAC) | android, ios | L1, L2, EUDIW | new |
| [MASWE-0010](../maswe/MASVS-CRYPTO/MASWE-0010.md) | Improper Generation of Cryptographic Signatures | android, ios | L1, L2, EUDIW | new |
| [MASWE-0011](../maswe/MASVS-CRYPTO/MASWE-0011.md) | Improper Verification of Cryptographic Signature | android, ios | L1, L2, EUDIW | new |
| [MASWE-0012](../maswe/MASVS-CRYPTO/MASWE-0012.md) | Improper Random Number Generation | android, ios | L1, L2, EUDIW | new |
| [MASWE-0013](../maswe/MASVS-CRYPTO/MASWE-0013.md) | Improper Cryptographic Key Generation | android, ios | L1, L2, EUDIW | new |
| [MASWE-0014](../maswe/MASVS-CRYPTO/MASWE-0014.md) | Improper Cryptographic Key Derivation | android, ios | L1, L2, EUDIW | new |
| [MASWE-0015](../maswe/MASVS-CRYPTO/MASWE-0015.md) | Cryptographic Key Rotation Not Implemented | android, ios | L2, EUDIW | new |
| [MASWE-0016](../maswe/MASVS-CRYPTO/MASWE-0016.md) | Cryptographic Key Access Not Restricted | android, ios | L2, EUDIW | new |
| [MASWE-0017](../maswe/MASVS-CRYPTO/MASWE-0017.md) | Device Secure Lock Not Enforced | android, ios | L2, EUDIW | new |

## MASVS-AUTH

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0018](../maswe/MASVS-AUTH/MASWE-0018.md) | Lack of Authentication or Authorization on App Components | android, ios | L1, L2, EUDIW | new |
| [MASWE-0019](../maswe/MASVS-AUTH/MASWE-0019.md) | Lack of Auto-fill Support for Credential Providers | android, ios | L1, L2, EUDIW | new |
| [MASWE-0020](../maswe/MASVS-AUTH/MASWE-0020.md) | Local Authentication Can Be Bypassed | android, ios | L2, EUDIW | new |
| [MASWE-0021](../maswe/MASVS-AUTH/MASWE-0021.md) | Fallback to Non-biometric Credentials Allowed for Sensitive Transactions | android, ios | L2, EUDIW | new |
| [MASWE-0022](../maswe/MASVS-AUTH/MASWE-0022.md) | Crypto Keys Not Invalidated on New Biometric Enrollment | android, ios | L2, EUDIW | new |
| [MASWE-0023](../maswe/MASVS-AUTH/MASWE-0023.md) | Step-Up Authentication Not Implemented for Sensitive Actions | android, ios | L2, EUDIW | new |
| [MASWE-0024](../maswe/MASVS-AUTH/MASWE-0024.md) | Sensitive Data Accessible After Session Termination | android, ios | L2, EUDIW | new |
| [MASWE-0025](../maswe/MASVS-AUTH/MASWE-0025.md) | Lack of Non-Repudiation for Critical Actions | android, ios | L2, EUDIW | new |

## MASVS-NETWORK

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0026](../maswe/MASVS-NETWORK/MASWE-0026.md) | Network Traffic Not Encrypted | android, ios | L1, L2, EUDIW | new |
| [MASWE-0027](../maswe/MASVS-NETWORK/MASWE-0027.md) | Insecure Certificate Validation | android, ios | L1, L2, EUDIW | new |
| [MASWE-0028](../maswe/MASVS-NETWORK/MASWE-0028.md) | Insecure Identity Pinning | android, ios | L2, EUDIW | new |

## MASVS-PLATFORM

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0029](../maswe/MASVS-PLATFORM/MASWE-0029.md) | Insecure Deep Links | android, ios | L1, L2, EUDIW | new |
| [MASWE-0030](../maswe/MASVS-PLATFORM/MASWE-0030.md) | Improper Use of the Clipboard | android, ios | L1, L2, EUDIW | new |
| [MASWE-0031](../maswe/MASVS-PLATFORM/MASWE-0031.md) | Allowing Untrusted App Extensions | ios | L1, L2, EUDIW | new |
| [MASWE-0032](../maswe/MASVS-PLATFORM/MASWE-0032.md) | Insecure Intents | android | L1, L2, EUDIW | new |
| [MASWE-0033](../maswe/MASVS-PLATFORM/MASWE-0033.md) | Sensitive Native Functionality Exposed in WebViews | android, ios | L1, L2, EUDIW | new |
| [MASWE-0034](../maswe/MASVS-PLATFORM/MASWE-0034.md) | WebViews Allow Access to Local Resources with Untrusted Content | android, ios | L1, L2, EUDIW | new |
| [MASWE-0035](../maswe/MASVS-PLATFORM/MASWE-0035.md) | WebViews Loading Untrusted Content | android, ios | L1, L2, EUDIW | new |
| [MASWE-0036](../maswe/MASVS-PLATFORM/MASWE-0036.md) | Unnecessary Exposure of Sensitive Data via the User Interface | android, ios | L2, EUDIW | new |
| [MASWE-0037](../maswe/MASVS-PLATFORM/MASWE-0037.md) | Unnecessary Exposure of Sensitive Data via Notifications | android, ios | L2, EUDIW | new |
| [MASWE-0038](../maswe/MASVS-PLATFORM/MASWE-0038.md) | Insufficient Protection of Sensitive Data from Screenshots or Screen Recordings | android, ios | L2, EUDIW | new |
| [MASWE-0039](../maswe/MASVS-PLATFORM/MASWE-0039.md) | App Vulnerable to Overlay Attacks | android, ios | L2, EUDIW | new |
| [MASWE-0040](../maswe/MASVS-PLATFORM/MASWE-0040.md) | Sensitive Data Leaked via Accessibility Services | android, ios | L2, EUDIW | new |

## MASVS-CODE

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0041](../maswe/MASVS-CODE/MASWE-0041.md) | Running on a Recent Platform Version Not Ensured | android, ios | L2, EUDIW | new |
| [MASWE-0042](../maswe/MASVS-CODE/MASWE-0042.md) | Latest Platform Version Not Targeted | android, ios | L1, L2, EUDIW | new |
| [MASWE-0043](../maswe/MASVS-CODE/MASWE-0043.md) | Enforced Updating Not Implemented | android, ios | L2, EUDIW | new |
| [MASWE-0044](../maswe/MASVS-CODE/MASWE-0044.md) | Dependencies with Known Vulnerabilities | android, ios | L1, L2, EUDIW | new |
| [MASWE-0045](../maswe/MASVS-CODE/MASWE-0045.md) | Compiler-Provided Security Features Not Used | android, ios | L2, EUDIW | new |
| [MASWE-0046](../maswe/MASVS-CODE/MASWE-0046.md) | Use of Deprecated APIs or Functionality | android, ios | L2, EUDIW | new |
| [MASWE-0047](../maswe/MASVS-CODE/MASWE-0047.md) | Using Non-Standard APIs for Security-Critical Functionality | android, ios | L1, L2, EUDIW | new |
| [MASWE-0048](../maswe/MASVS-CODE/MASWE-0048.md) | Malicious Code Included in the App | android, ios | L1, L2, EUDIW | new |
| [MASWE-0049](../maswe/MASVS-CODE/MASWE-0049.md) | Unsafe Dynamic Code Loading | android, ios | L2, EUDIW | new |
| [MASWE-0050](../maswe/MASVS-CODE/MASWE-0050.md) | Unsafe Handling of Untrusted Data | android, ios | L1, L2, EUDIW | new |

## MASVS-RESILIENCE

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0051](../maswe/MASVS-RESILIENCE/MASWE-0051.md) | Root/Jailbreak Detection Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0052](../maswe/MASVS-RESILIENCE/MASWE-0052.md) | App Virtualization Environment Detection Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0053](../maswe/MASVS-RESILIENCE/MASWE-0053.md) | Emulated or Virtual Device Detection Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0054](../maswe/MASVS-RESILIENCE/MASWE-0054.md) | Device Attestation Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0055](../maswe/MASVS-RESILIENCE/MASWE-0055.md) | Malware Detection Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0056](../maswe/MASVS-RESILIENCE/MASWE-0056.md) | App Attestation Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0057](../maswe/MASVS-RESILIENCE/MASWE-0057.md) | App Resources Integrity Not Verified | android, ios | R, EUDIW | new |
| [MASWE-0058](../maswe/MASVS-RESILIENCE/MASWE-0058.md) | Runtime Code Integrity Not Verified | android, ios | R, EUDIW | new |
| [MASWE-0059](../maswe/MASVS-RESILIENCE/MASWE-0059.md) | Code Obfuscation Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0060](../maswe/MASVS-RESILIENCE/MASWE-0060.md) | Resource Obfuscation Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0061](../maswe/MASVS-RESILIENCE/MASWE-0061.md) | Debug Artifacts Not Removed | android, ios | R, EUDIW | new |
| [MASWE-0062](../maswe/MASVS-RESILIENCE/MASWE-0062.md) | No Application-Level Payload Encryption | android, ios | R, EUDIW | new |
| [MASWE-0063](../maswe/MASVS-RESILIENCE/MASWE-0063.md) | Debug Mechanisms Not Disabled | android, ios | R, EUDIW | new |
| [MASWE-0064](../maswe/MASVS-RESILIENCE/MASWE-0064.md) | Debugger Detection Not Implemented | android, ios | R, EUDIW | new |
| [MASWE-0065](../maswe/MASVS-RESILIENCE/MASWE-0065.md) | Dynamic Analysis Tools Detection Not Implemented | android, ios | R, EUDIW | new |

## MASVS-PRIVACY

| ID | Weakness | Platform | Profiles | Status |
|---|---|---|---|---|
| [MASWE-0066](../maswe/MASVS-PRIVACY/MASWE-0066.md) | Inadequate Permission Management | android, ios | P, EUDIW | new |
| [MASWE-0067](../maswe/MASVS-PRIVACY/MASWE-0067.md) | Lack of Anonymization or Pseudonymisation Measures | android, ios | P, EUDIW | new |
| [MASWE-0068](../maswe/MASVS-PRIVACY/MASWE-0068.md) | Incorrect Use of Identifiers for User Tracking | android, ios | P, EUDIW | new |
| [MASWE-0069](../maswe/MASVS-PRIVACY/MASWE-0069.md) | Usage of Non-Privacy-Preserving Functionality | android, ios | P, EUDIW | new |
| [MASWE-0070](../maswe/MASVS-PRIVACY/MASWE-0070.md) | Inadequate Awareness for Privacy Relevant Actions | android, ios | P, EUDIW | new |
| [MASWE-0071](../maswe/MASVS-PRIVACY/MASWE-0071.md) | Inadequate Defaults for Privacy Relevant Actions | android, ios | P, EUDIW | new |
| [MASWE-0072](../maswe/MASVS-PRIVACY/MASWE-0072.md) | Inadequate Privacy Policy | android, ios | P, EUDIW | new |
| [MASWE-0073](../maswe/MASVS-PRIVACY/MASWE-0073.md) | Inadequate Data Collection Declarations | android, ios | P, EUDIW | new |
| [MASWE-0074](../maswe/MASVS-PRIVACY/MASWE-0074.md) | Inadequate Tracking Domains Declarations | android, ios | P, EUDIW | new |
| [MASWE-0075](../maswe/MASVS-PRIVACY/MASWE-0075.md) | Non-Reproducible Builds | android, ios | P | new |
| [MASWE-0076](../maswe/MASVS-PRIVACY/MASWE-0076.md) | Lack of Proper Data Management Controls | android, ios | P, EUDIW | new |
| [MASWE-0077](../maswe/MASVS-PRIVACY/MASWE-0077.md) | Inadequate Data Visibility Controls | android, ios | P, EUDIW | new |
| [MASWE-0078](../maswe/MASVS-PRIVACY/MASWE-0078.md) | Inadequate or Ambiguous User Consent Mechanisms | android, ios | P, EUDIW | new |
