# MASTG-TEST-0206: Undeclared PII in Network Traffic Capture

- **platform:** android
- **type:** dynamic, network
- **maswe:** MASWE-0073
- **prerequisites:** identify-sensitive-data, privacy-policy, app-store-privacy-declarations

## Overview

Attackers may capture network traffic from Android devices using an intercepting proxy, such as [MASTG-TOOL-0079: ZAP (Zed Attack Proxy)](../../../tools/network/MASTG-TOOL-0079.md), [MASTG-TOOL-0077: Burp Suite](../../../tools/network/MASTG-TOOL-0077.md), or [MASTG-TOOL-0097: mitmproxy](../../../tools/network/MASTG-TOOL-0097.md), to analyze the data being transmitted by the app. This works even if the app uses HTTPS, as the attacker can install a custom root certificate on the Android device to decrypt the traffic. Inspecting traffic that is not encrypted with HTTPS is even easier and can be done without installing a custom root certificate for example by using [MASTG-TOOL-0081: Wireshark](../../../tools/network/MASTG-TOOL-0081.md).

The goal of this test is to verify that sensitive data, specifically PII, is not being sent over the network, even if the traffic is encrypted. This test is especially important for apps that handle sensitive data, such as financial or health data, and should be performed in conjunction with a review of the app's privacy policy and the app's marketplace privacy declarations (e.g., Data Safety section in Google Play).

## Steps

1. Use [MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md) to install the app.
2. Use [MASTG-TECH-0100: Logging Sensitive Data from Network Traffic](../../../techniques/android/MASTG-TECH-0100.md) to capture and log the app's network traffic.
3. Launch and use the app going through the various workflows while inputting sensitive data wherever you can. Especially, places where you know that will trigger network traffic.

## Observation

The output should contain a network traffic log that includes the decrypted HTTPS traffic.

## Evaluation

The test case fails if you can find the PII you entered in the app that is not declared in the app's marketplace privacy declarations (e.g., Data Safety section in Google Play) and/or in its privacy policy.

Note that this test does not provide any code locations where the sensitive data is being sent over the network. In order to identify the code locations you can use [MASTG-TECH-0014: Static Analysis on Android](../../../techniques/android/MASTG-TECH-0014.md) or [MASTG-TECH-0015: Dynamic Analysis on Android](../../../techniques/android/MASTG-TECH-0015.md). Consult [MASTG-TEST-0318: References to SDK APIs Known to Handle Sensitive User Data](MASTG-TEST-0318.md) and [MASTG-TEST-0319: Runtime Use of SDK APIs Known to Handle Sensitive User Data](MASTG-TEST-0319.md), respectively, for more details.
