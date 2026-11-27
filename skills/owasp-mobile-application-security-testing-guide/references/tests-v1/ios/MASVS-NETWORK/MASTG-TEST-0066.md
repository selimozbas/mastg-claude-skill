# MASTG-TEST-0066: Testing the TLS Settings

- **platform:** ios
- **profiles:** L1, L2
- **masvs_v2_id:** MASVS-NETWORK-1
- **masvs_v1_id:** MSTG-NETWORK-2
- **status:** deprecated

> **Deprecated (MASTG v1 test).** Covered by: [MASTG-TEST-0342: References to Weak ATS TLS Policy Exceptions in Info.plist](../../../tests/ios/MASVS-NETWORK/MASTG-TEST-0342.md), [MASTG-TEST-0343: URLSession TLS Protocol Configuration](../../../tests/ios/MASVS-NETWORK/MASTG-TEST-0343.md), [MASTG-TEST-0344: Network.framework TLS Protocol Configuration](../../../tests/ios/MASVS-NETWORK/MASTG-TEST-0344.md), [MASTG-TEST-0345: Embedded or Third-party TLS Stack Configuration](../../../tests/ios/MASVS-NETWORK/MASTG-TEST-0345.md), [MASTG-TEST-0348: Insecure TLS Protocols in Network Traffic](../../../tests/ios/MASVS-NETWORK/MASTG-TEST-0348.md). New version available in MASTG V2

## Overview

Remember to [inspect the corresponding justifications](https://developer.apple.com/documentation/security/preventing_insecure_network_connections#3138036) to discard that it might be part of the app intended purpose.

It is possible to verify which ATS settings can be used when communicating to a certain endpoint. On macOS the command line utility `nscurl` can be used. A permutation of different settings will be executed and verified against the specified endpoint. If the default ATS secure connection test is passing, ATS can be used in its default secure configuration. If there are any fails in the nscurl output, please change the server side configuration of TLS to make the server side more secure, rather than weakening the configuration in ATS on the client. See the article "Identifying the Source of Blocked Connections" in the [Apple Developer Documentation](https://developer.apple.com/documentation/security/preventing_insecure_network_connections/identifying_the_source_of_blocked_connections) for more details.

Refer to section "Verifying the TLS Settings" in chapter [Testing Network Communication](../../../guide/0x04f-Testing-Network-Communication.md#verifying-the-tls-settings) for details.
