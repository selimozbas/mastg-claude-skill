# MASTG Best Practices

Mitigations (MASTG-BEST) that tests point to for remediation.

## android

| ID | Title | Status |
|---|---|---|
| [MASTG-BEST-0001](../best-practices/MASTG-BEST-0001.md) | Use Secure Random Number Generator APIs |  |
| [MASTG-BEST-0002](../best-practices/MASTG-BEST-0002.md) | Remove Logging Code |  |
| [MASTG-BEST-0003](../best-practices/MASTG-BEST-0003.md) | Comply with Privacy Regulations and Best Practices |  |
| [MASTG-BEST-0004](../best-practices/MASTG-BEST-0004.md) | Exclude Sensitive Data from Backups |  |
| [MASTG-BEST-0005](../best-practices/MASTG-BEST-0005.md) | Use Secure Encryption Modes |  |
| [MASTG-BEST-0006](../best-practices/MASTG-BEST-0006.md) | Use Up-to-Date APK Signing Schemes |  |
| [MASTG-BEST-0007](../best-practices/MASTG-BEST-0007.md) | Debuggable Flag Disabled in the AndroidManifest |  |
| [MASTG-BEST-0008](../best-practices/MASTG-BEST-0008.md) | Debugging Disabled for WebViews |  |
| [MASTG-BEST-0009](../best-practices/MASTG-BEST-0009.md) | Use Secure Encryption Algorithms |  |
| [MASTG-BEST-0010](../best-practices/MASTG-BEST-0010.md) | Use Up-to-Date minSdkVersion |  |
| [MASTG-BEST-0011](../best-practices/MASTG-BEST-0011.md) | Securely Load File Content in a WebView |  |
| [MASTG-BEST-0012](../best-practices/MASTG-BEST-0012.md) | Disable JavaScript in WebViews |  |
| [MASTG-BEST-0013](../best-practices/MASTG-BEST-0013.md) | Disable Content Provider Access in WebViews |  |
| [MASTG-BEST-0014](../best-practices/MASTG-BEST-0014.md) | Preventing Screenshots and Screen Recording |  |
| [MASTG-BEST-0015](../best-practices/MASTG-BEST-0015.md) | Use `setRecentsScreenshotEnabled` to Prevent Screenshots When Backgrounded | placeholder |
| [MASTG-BEST-0016](../best-practices/MASTG-BEST-0016.md) | Use `SECURE_FLAG` to Prevent Screenshots and Screen Recording | placeholder |
| [MASTG-BEST-0017](../best-practices/MASTG-BEST-0017.md) | Use `setSecure` to Prevent Screenshots in SurfaceViews | placeholder |
| [MASTG-BEST-0018](../best-practices/MASTG-BEST-0018.md) | Use `SecureFlagPolicy.SecureOn` to Prevent Screenshots in Compose Components | placeholder |
| [MASTG-BEST-0019](../best-practices/MASTG-BEST-0019.md) | Use Non-Caching Input Types for Sensitive Fields | placeholder |
| [MASTG-BEST-0020](../best-practices/MASTG-BEST-0020.md) | Update the GMS Security Provider |  |
| [MASTG-BEST-0021](../best-practices/MASTG-BEST-0021.md) | Ensure Proper Error and Exception Handling |  |
| [MASTG-BEST-0027](../best-practices/MASTG-BEST-0027.md) | Preventing Sensitive Data Exposure in Notifications | placeholder |
| [MASTG-BEST-0028](../best-practices/MASTG-BEST-0028.md) | WebViews Cache Cleanup |  |
| [MASTG-BEST-0031](../best-practices/MASTG-BEST-0031.md) | Enforce Strong Biometrics for Sensitive Operations |  |
| [MASTG-BEST-0035](../best-practices/MASTG-BEST-0035.md) | Prefer Origin Scoped Messaging Over Legacy JavaScript Bridges |  |
| [MASTG-BEST-0036](../best-practices/MASTG-BEST-0036.md) | Use Cryptographic Binding for Biometric Authentication |  |
| [MASTG-BEST-0037](../best-practices/MASTG-BEST-0037.md) | Invalidate Biometric Keys on Enrollment Changes |  |
| [MASTG-BEST-0038](../best-practices/MASTG-BEST-0038.md) | Require Explicit User Confirmation for Biometric Authentication |  |
| [MASTG-BEST-0039](../best-practices/MASTG-BEST-0039.md) | Prevent SQL Injection in ContentProviders |  |
| [MASTG-BEST-0040](../best-practices/MASTG-BEST-0040.md) | Preventing Overlay Attacks |  |
| [MASTG-BEST-0041](../best-practices/MASTG-BEST-0041.md) | Hardening Against Runtime Hooking |  |
| [MASTG-BEST-0046](../best-practices/MASTG-BEST-0046.md) | Hardening Against Emulation |  |
| [MASTG-BEST-0047](../best-practices/MASTG-BEST-0047.md) | Continuous Anti-Debugging Checks |  |
| [MASTG-BEST-0049](../best-practices/MASTG-BEST-0049.md) | Restrict and Validate Access to Exported Content Providers |  |
| [MASTG-BEST-0050](../best-practices/MASTG-BEST-0050.md) | Store Data Encrypted in App Sandbox Directory |  |
| [MASTG-BEST-0052](../best-practices/MASTG-BEST-0052.md) | Restrict Access to Android App Components |  |
| [MASTG-BEST-0056](../best-practices/MASTG-BEST-0056.md) | Use Explicit Intents for Internal IPC |  |
| [MASTG-BEST-0057](../best-practices/MASTG-BEST-0057.md) | Sanitize Data Coming from External Components |  |
| [MASTG-BEST-0063](../best-practices/MASTG-BEST-0063.md) | Use Immutable PendingIntents with Explicit Intents |  |
| [MASTG-BEST-0066](../best-practices/MASTG-BEST-0066.md) | Implementing Storage Integrity Checks on Android |  |
| [MASTG-BEST-0070](../best-practices/MASTG-BEST-0070.md) | Verify Android App Links with autoVerify and Digital Asset Links |  |
| [MASTG-BEST-0071](../best-practices/MASTG-BEST-0071.md) | Validate Input Parameters in Deep Link and Custom URL Scheme Handlers |  |
| [MASTG-BEST-0075](../best-practices/MASTG-BEST-0075.md) | Restricting Accessibility Service Access to Sensitive Views |  |

## generic

| ID | Title | Status |
|---|---|---|
| [MASTG-BEST-0029](../best-practices/MASTG-BEST-0029.md) | Implementing Resilience and RASP Signals | placeholder |
| [MASTG-BEST-0030](../best-practices/MASTG-BEST-0030.md) | Implementing Root Detection |  |

## ios

| ID | Title | Status |
|---|---|---|
| [MASTG-BEST-0022](../best-practices/MASTG-BEST-0022.md) | Disable Verbose and Debug Logging in Production Builds |  |
| [MASTG-BEST-0023](../best-practices/MASTG-BEST-0023.md) | Exclude Sensitive Information from Backups |  |
| [MASTG-BEST-0024](../best-practices/MASTG-BEST-0024.md) | Store Data Encrypted in App Sandbox Directory |  |
| [MASTG-BEST-0025](../best-practices/MASTG-BEST-0025.md) | Use Secure Random Number Generator APIs |  |
| [MASTG-BEST-0026](../best-practices/MASTG-BEST-0026.md) | Preventing Keyboard Caching for Sensitive Text Inputs | placeholder |
| [MASTG-BEST-0032](../best-practices/MASTG-BEST-0032.md) | Migrate from UIWebView to WKWebView |  |
| [MASTG-BEST-0033](../best-practices/MASTG-BEST-0033.md) | Securely Load File Content in a WebView |  |
| [MASTG-BEST-0034](../best-practices/MASTG-BEST-0034.md) | Validate WebView Input |  |
| [MASTG-BEST-0042](../best-practices/MASTG-BEST-0042.md) | Use Strong TLS Settings in ATS Configuration |  |
| [MASTG-BEST-0043](../best-practices/MASTG-BEST-0043.md) | Enforce Strong TLS Settings When ATS Doesn't Apply |  |
| [MASTG-BEST-0044](../best-practices/MASTG-BEST-0044.md) | Mask Sensitive Data in Text Input Fields |  |
| [MASTG-BEST-0045](../best-practices/MASTG-BEST-0045.md) | Limit Sensitive Data Exposure Through iOS IPC Channels |  |
| [MASTG-BEST-0048](../best-practices/MASTG-BEST-0048.md) | Hardening Against Reverse Engineering Tools |  |
| [MASTG-BEST-0051](../best-practices/MASTG-BEST-0051.md) | Minimize iOS Permissions and Entitlements |  |
| [MASTG-BEST-0053](../best-practices/MASTG-BEST-0053.md) | Hardening Against Virtual Devices |  |
| [MASTG-BEST-0054](../best-practices/MASTG-BEST-0054.md) | Validate Input Parameters in Custom URL Scheme Handlers |  |
| [MASTG-BEST-0055](../best-practices/MASTG-BEST-0055.md) | Validate Source Application in Custom URL Scheme Handlers |  |
| [MASTG-BEST-0058](../best-practices/MASTG-BEST-0058.md) | Restrict Native Functionality Exposed Through WebView Bridges |  |
| [MASTG-BEST-0059](../best-practices/MASTG-BEST-0059.md) | Render Sensitive UI as Native Views Over the WebView |  |
| [MASTG-BEST-0060](../best-practices/MASTG-BEST-0060.md) | Use Native Views for Sensitive Text Entry Over a WebView |  |
| [MASTG-BEST-0061](../best-practices/MASTG-BEST-0061.md) | Use WKContentWorld Isolation for DOM Inspection Scripts |  |
| [MASTG-BEST-0062](../best-practices/MASTG-BEST-0062.md) | Use WKScriptMessageHandlerWithReply to Return Data to JavaScript |  |
| [MASTG-BEST-0064](../best-practices/MASTG-BEST-0064.md) | Use Safe APIs for Object Deserialization |  |
| [MASTG-BEST-0065](../best-practices/MASTG-BEST-0065.md) | Implementing Storage Integrity Checks on iOS |  |
| [MASTG-BEST-0067](../best-practices/MASTG-BEST-0067.md) | Implementing Source Code Integrity Checks on iOS |  |
| [MASTG-BEST-0068](../best-practices/MASTG-BEST-0068.md) | Secure Data Sharing Between App Extensions and Containing Apps |  |
| [MASTG-BEST-0069](../best-practices/MASTG-BEST-0069.md) | Keep Sensitive Input on the System Keyboard |  |
| [MASTG-BEST-0072](../best-practices/MASTG-BEST-0072.md) | Validate Input Parameters in Universal Link Handlers |  |
| [MASTG-BEST-0073](../best-practices/MASTG-BEST-0073.md) | Properly Validate Server Trust in URLSessionDelegate and WKNavigationDelegate |  |
| [MASTG-BEST-0074](../best-practices/MASTG-BEST-0074.md) | Implementing Anti-Debugging Checks on iOS |  |
