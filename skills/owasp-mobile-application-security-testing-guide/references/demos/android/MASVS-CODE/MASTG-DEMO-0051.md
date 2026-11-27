# MASTG-DEMO-0051: Identifying Insecure Dependencies through SBOM Creation

- **platform:** android
- **test:** MASTG-TEST-0272

## Steps

Execute `cdxgen` in the root directory of the Android Studio project.

**`run.sh`**

```bash
cdxgen -t java -o sbom.json
```

This will create a SBOM file that can be uploaded to [MASTG-TOOL-0132: dependency-track](../../../tools/generic/MASTG-TOOL-0132.md) by following [MASTG-TECH-0130: Software Composition Analysis (SCA) of Android Dependencies by Creating a SBOM](../../../techniques/android/MASTG-TECH-0130.md).

## Observation

In the project of [MASTG-TOOL-0132: dependency-track](../../../tools/generic/MASTG-TOOL-0132.md), where the SBOM has been uploaded, the scan should have identified over 200 unique dependencies (components) with 7 vulnerable dependencies and 7 vulnerabilities (as more vulnerabilities might be found over time this number might increase).

**`sbom.json`**

```json
{
    "bomFormat": "CycloneDX",
    "specVersion": "1.5",
    "serialNumber": "urn:uuid:08260d88-3747-4adf-8364-e8d75174bf8e",
    "version": 1,
    "metadata": {
        "timestamp": "2024-10-20T17:18:51Z",
        "tools": {
            "components": [
                {
                    "group": "@cyclonedx",
                    "name": "cdxgen",
                    "version": "10.10.5",
                    "purl": "pkg:npm/%40cyclonedx/cdxgen@10.10.5",
                    "type": "application",
                    "bom-ref": "pkg:npm/@cyclonedx/cdxgen@10.10.5",
                    "author": "OWASP Foundation",
                    "publisher": "OWASP Foundation"
                }
            ]
        },
        "authors": [
            {
                "name": "OWASP Foundation"
            }
        ],
        "lifecycles": [
            {
                "phase": "build"
            }
        ],
        "component": {
            "name": "MASTestApp",
            "type": "application",
            "group": "",
            "version": "latest",
            "properties": [
                {
                    "name": "GradleModule",
                    "value": "MASTestApp"
                },
                {
                    "name": "buildFile",
                    "value": "/Users/sushi2k/Documents/mastg-apps/MASTestApp-Android-MASWE-0076/build.gradle.kts"
                },
                {
                    "name": "projectDir",
                    "value": "/Users/sushi2k/Documents/mastg-apps/MASTestApp-Android-MASWE-0076"
                },
                {
                    "name": "rootDir",
                    "value": "/Users/sushi2k/Documents/mastg-apps/MASTestApp-Android-MASWE-0076"
                }
            ],
            "purl": "pkg:maven/MASTestApp@latest?type=jar",
            "bom-ref": "pkg:maven/MASTestApp@latest?type=jar",
            "components": [
                {
                    "group": "MASTestApp",
                    "name": "app",
                    "version": "latest",
                    "purl": "pkg:maven/MASTestApp/app@latest?type=jar",
                    "type": "application",
                    "bom-ref": "pkg:maven/MASTestApp/app@latest?type=jar",
                    "properties": [
                        {
                            "name": "GradleModule",
                            "value": ":app"
                        },
                        {
                            "name": "buildFile",
                            "value": "/Users/sushi2k/Documents/mastg-apps/MASTestApp-Android-MASWE-0076/app/build.gradle.kts"
                        },
                        {
                            "name": "projectDir",
                            "value": "/Users/sushi2k/Documents/mastg-apps/MASTestApp-Android-MASWE-0076/app"
                        },
                        {
                            "name": "rootDir",
                            "value": "/Users/sushi2k/Documents/mastg-apps/MASTestApp-Android-MASWE-0076"
                        }
                    ]
                }
            ]
        },
        "properties": [
            {
                "name": "cdx:bom:componentTypes",
                "value": "maven"
            },
            {
                "name": "cdx:bom:componentNamespaces",
                "value": "androidx.activity\\nandroidx.annotation\\nandroidx.arch.core\\nandroidx.autofill\\nandroidx.collection\\nandroidx.compose\\nandroidx.compose.animation\\nandroidx.compose.compiler\\nandroidx.compose.foundation\\nandroidx.compose.material\\nandroidx.compose.material3\\nandroidx.compose.runtime\\nandroidx.compose.ui\\nandroidx.concurrent\\nandroidx.core\\nandroidx.customview\\nandroidx.emoji2\\nandroidx.interpolator\\nandroidx.lifecycle\\nandroidx.profileinstaller\\nandroidx.savedstate\\nandroidx.startup\\nandroidx.test\\nandroidx.test.espresso\\nandroidx.test.ext\\nandroidx.test.services\\nandroidx.tracing\\nandroidx.versionedparcelable\\ncom.android.tools\\ncom.android.tools.ddms\\ncom.android.tools.emulator\\ncom.android.tools.utp\\ncom.google.android\\ncom.google.api.grpc\\ncom.google.code.findbugs\\ncom.google.code.gson\\ncom.google.crypto.tink\\ncom.google.errorprone\\ncom.google.guava\\ncom.google.j2objc\\ncom.google.protobuf\\ncom.google.testing.platform\\ncom.squareup\\ncom.squareup.okhttp3\\ncom.squareup.okio\\ncommons-io\\nio.grpc\\nio.netty\\nio.perfmark\\njavax.annotation\\njavax.inject\\njunit\\nnet.java.dev.jna\\nnet.sf.kxml\\norg.checkerframework\\norg.codehaus.mojo\\norg.hamcrest\\norg.jetbrains\\norg.jetbrains.intellij.deps\\norg.jetbrains.kotlin\\norg.jetbrains.kotlinx"
            }
        ]
    },
    "components": [
        {
            "group": "com.android.tools.utp",
            "name": "android-device-provider-ddmlib",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-device-provider-ddmlib@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-device-provider-ddmlib@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.android.tools",
            "name": "common",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools/common@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools/common@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.android.tools",
            "name": "annotations",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools/annotations@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools/annotations@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.guava",
            "name": "guava",
            "version": "32.0.1-jre",
            "scope": "optional",
            "purl": "pkg:maven/com.google.guava/guava@32.0.1-jre?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.guava/guava@32.0.1-jre?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.guava",
            "name": "failureaccess",
            "version": "1.0.1",
            "scope": "optional",
            "purl": "pkg:maven/com.google.guava/failureaccess@1.0.1?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.guava/failureaccess@1.0.1?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.guava",
            "name": "listenablefuture",
            "version": "9999.0-empty-to-avoid-conflict-with-guava",
            "scope": "optional",
            "purl": "pkg:maven/com.google.guava/listenablefuture@9999.0-empty-to-avoid-conflict-with-guava?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.guava/listenablefuture@9999.0-empty-to-avoid-conflict-with-guava?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.code.findbugs",
            "name": "jsr305",
            "version": "3.0.2",
            "scope": "optional",
            "purl": "pkg:maven/com.google.code.findbugs/jsr305@3.0.2?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.code.findbugs/jsr305@3.0.2?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.checkerframework",
            "name": "checker-qual",
            "version": "3.33.0",
            "scope": "optional",
            "purl": "pkg:maven/org.checkerframework/checker-qual@3.33.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.checkerframework/checker-qual@3.33.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.errorprone",
            "name": "error_prone_annotations",
            "version": "2.18.0",
            "scope": "optional",
            "purl": "pkg:maven/com.google.errorprone/error_prone_annotations@2.18.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.errorprone/error_prone_annotations@2.18.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.j2objc",
            "name": "j2objc-annotations",
            "version": "2.8",
            "scope": "optional",
            "purl": "pkg:maven/com.google.j2objc/j2objc-annotations@2.8?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.j2objc/j2objc-annotations@2.8?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "net.java.dev.jna",
            "name": "jna-platform",
            "version": "5.6.0",
            "scope": "optional",
            "purl": "pkg:maven/net.java.dev.jna/jna-platform@5.6.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/net.java.dev.jna/jna-platform@5.6.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "net.java.dev.jna",
            "name": "jna",
            "version": "5.6.0",
            "scope": "optional",
            "purl": "pkg:maven/net.java.dev.jna/jna@5.6.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/net.java.dev.jna/jna@5.6.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlin",
            "name": "kotlin-stdlib-jdk8",
            "version": "1.9.20",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib-jdk8@1.9.20?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib-jdk8@1.9.20?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlin",
            "name": "kotlin-stdlib",
            "version": "1.9.20",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib@1.9.20?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib@1.9.20?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains",
            "name": "annotations",
            "version": "23.0.0",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains/annotations@23.0.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains/annotations@23.0.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlin",
            "name": "kotlin-stdlib-jdk7",
            "version": "1.9.20",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib-jdk7@1.9.20?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib-jdk7@1.9.20?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlin",
            "name": "kotlin-stdlib-common",
            "version": "1.9.20",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib-common@1.9.20?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlin/kotlin-stdlib-common@1.9.20?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.android.tools.ddms",
            "name": "ddmlib",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.ddms/ddmlib@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.ddms/ddmlib@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.protobuf",
            "name": "protobuf-java",
            "version": "3.22.3",
            "scope": "optional",
            "purl": "pkg:maven/com.google.protobuf/protobuf-java@3.22.3?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.protobuf/protobuf-java@3.22.3?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "net.sf.kxml",
            "name": "kxml2",
            "version": "2.3.0",
            "scope": "optional",
            "purl": "pkg:maven/net.sf.kxml/kxml2@2.3.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/net.sf.kxml/kxml2@2.3.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-device-provider-ddmlib-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-device-provider-ddmlib-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-device-provider-ddmlib-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlinx",
            "name": "kotlinx-coroutines-core",
            "version": "1.6.4",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlinx/kotlinx-coroutines-core@1.6.4?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlinx/kotlinx-coroutines-core@1.6.4?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlinx",
            "name": "kotlinx-coroutines-core-jvm",
            "version": "1.6.4",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlinx/kotlinx-coroutines-core-jvm@1.6.4?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlinx/kotlinx-coroutines-core-jvm@1.6.4?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "org.jetbrains.kotlinx",
            "name": "kotlinx-coroutines-bom",
            "version": "1.6.4",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains.kotlinx/kotlinx-coroutines-bom@1.6.4?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains.kotlinx/kotlinx-coroutines-bom@1.6.4?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.testing.platform",
            "name": "core-proto",
            "version": "0.0.9-alpha02",
            "scope": "optional",
            "purl": "pkg:maven/com.google.testing.platform/core-proto@0.0.9-alpha02?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.testing.platform/core-proto@0.0.9-alpha02?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.google.testing.platform",
            "name": "android-device-provider-local",
            "version": "0.0.9-alpha02",
            "scope": "optional",
            "purl": "pkg:maven/com.google.testing.platform/android-device-provider-local@0.0.9-alpha02?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.testing.platform/android-device-provider-local@0.0.9-alpha02?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-ddmlib"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-device-provider-gradle",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-device-provider-gradle@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-device-provider-gradle@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-gradle"
                }
            ]
        },
        {
            "group": "org.jetbrains",
            "name": "annotations",
            "version": "13.0",
            "scope": "optional",
            "purl": "pkg:maven/org.jetbrains/annotations@13.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.jetbrains/annotations@13.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-gradle"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-device-provider-gradle-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-device-provider-gradle-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-device-provider-gradle-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-device-provider-gradle"
                }
            ]
        },
        {
            "group": "com.google.testing.platform",
            "name": "android-driver-instrumentation",
            "version": "0.0.9-alpha02",
            "scope": "optional",
            "purl": "pkg:maven/com.google.testing.platform/android-driver-instrumentation@0.0.9-alpha02?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.testing.platform/android-driver-instrumentation@0.0.9-alpha02?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-driver-instrumentation"
                }
            ]
        },
        {
            "group": "com.google.testing.platform",
            "name": "android-test-plugin",
            "version": "0.0.9-alpha02",
            "scope": "optional",
            "purl": "pkg:maven/com.google.testing.platform/android-test-plugin@0.0.9-alpha02?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.testing.platform/android-test-plugin@0.0.9-alpha02?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-additional-test-output",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-additional-test-output@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-additional-test-output@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-additional-test-output"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "utp-common",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/utp-common@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/utp-common@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-additional-test-output"
                }
            ]
        },
        {
            "group": "com.google.testing.platform",
            "name": "launcher",
            "version": "0.0.9-alpha02",
            "scope": "optional",
            "purl": "pkg:maven/com.google.testing.platform/launcher@0.0.9-alpha02?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.testing.platform/launcher@0.0.9-alpha02?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-additional-test-output"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-additional-test-output-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-additional-test-output-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-additional-test-output-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-additional-test-output"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-apk-installer",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-apk-installer@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-apk-installer@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-apk-installer"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-apk-installer-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-apk-installer-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-apk-installer-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-apk-installer"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-coverage",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-coverage@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-coverage@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-coverage"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-coverage-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-coverage-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-coverage-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-coverage"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-device-info",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-device-info@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-device-info@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-device-info"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-device-info-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-device-info-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-device-info-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-device-info"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-emulator-control",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-emulator-control@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-emulator-control@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "commons-io",
            "name": "commons-io",
            "version": "2.13.0",
            "scope": "optional",
            "purl": "pkg:maven/commons-io/commons-io@2.13.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/commons-io/commons-io@2.13.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "com.google.code.gson",
            "name": "gson",
            "version": "2.10.1",
            "scope": "optional",
            "purl": "pkg:maven/com.google.code.gson/gson@2.10.1?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.code.gson/gson@2.10.1?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "com.android.tools.utp",
            "name": "android-test-plugin-host-emulator-control-proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.utp/android-test-plugin-host-emulator-control-proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.utp/android-test-plugin-host-emulator-control-proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "com.android.tools.emulator",
            "name": "proto",
            "version": "31.4.0",
            "scope": "optional",
            "purl": "pkg:maven/com.android.tools.emulator/proto@31.4.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.android.tools.emulator/proto@31.4.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.grpc",
            "name": "grpc-core",
            "version": "1.57.0",
            "scope": "optional",
            "purl": "pkg:maven/io.grpc/grpc-core@1.57.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/io.grpc/grpc-core@1.57.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.grpc",
            "name": "grpc-api",
            "version": "1.57.0",
            "scope": "optional",
            "purl": "pkg:maven/io.grpc/grpc-api@1.57.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/io.grpc/grpc-api@1.57.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "com.google.android",
            "name": "annotations",
            "version": "4.1.1.4",
            "scope": "optional",
            "purl": "pkg:maven/com.google.android/annotations@4.1.1.4?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/com.google.android/annotations@4.1.1.4?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "org.codehaus.mojo",
            "name": "animal-sniffer-annotations",
            "version": "1.23",
            "scope": "optional",
            "purl": "pkg:maven/org.codehaus.mojo/animal-sniffer-annotations@1.23?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/org.codehaus.mojo/animal-sniffer-annotations@1.23?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.perfmark",
            "name": "perfmark-api",
            "version": "0.26.0",
            "scope": "optional",
            "purl": "pkg:maven/io.perfmark/perfmark-api@0.26.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/io.perfmark/perfmark-api@0.26.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.grpc",
            "name": "grpc-context",
            "version": "1.57.0",
            "scope": "optional",
            "purl": "pkg:maven/io.grpc/grpc-context@1.57.0?type=jar",
            "type": "library",
            "bom-ref": "pkg:maven/io.grpc/grpc-context@1.57.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.grpc",
            "name": "grpc-netty",
            "version": "1.57.0",
            "scope": "optional",
            "purl": "pkg:maven/io.grpc/grpc-netty@1.57.0?type=jar",
            "type": "framework",
            "bom-ref": "pkg:maven/io.grpc/grpc-netty@1.57.0?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.netty",
            "name": "netty-codec-http2",
            "version": "4.1.93.Final",
            "scope": "optional",
            "purl": "pkg:maven/io.netty/netty-codec-http2@4.1.93.Final?type=jar",
            "type": "framework",
            "bom-ref": "pkg:maven/io.netty/netty-codec-http2@4.1.93.Final?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.netty",
            "name": "netty-common",
            "version": "4.1.93.Final",
            "scope": "optional",
            "purl": "pkg:maven/io.netty/netty-common@4.1.93.Final?type=jar",
            "type": "framework",
            "bom-ref": "pkg:maven/io.netty/netty-common@4.1.93.Final?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.netty",
            "name": "netty-buffer",
            "version": "4.1.93.Final",
            "scope": "optional",
            "purl": "pkg:maven/io.netty/netty-buffer@4.1.93.Final?type=jar",
            "type": "framework",
            "bom-ref": "pkg:maven/io.netty/netty-buffer@4.1.93.Final?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.netty",
            "name": "netty-transport",
            "version": "4.1.93.Final",
            "scope": "optional",
            "purl": "pkg:maven/io.netty/netty-transport@4.1.93.Final?type=jar",
            "type": "framework",
            "bom-ref": "pkg:maven/io.netty/netty-transport@4.1.93.Final?type=jar",
            "properties": [
                {
                    "name": "GradleProfileName",
                    "value": "_internal-unified-test-platform-android-test-plugin-host-emulator-control"
                }
            ]
        },
        {
            "group": "io.netty",
            "name": "netty-resolver",
            "version": "4.1.93.Final",
            "scope": "optiona
```
*[`sbom.json` truncated at 40 KB; see upstream]*

## Evaluation

Review each of the reported instances. The dependency `okhttp` has 2 known vulnerabilities and `okio` has 1 known vulnerability and they should all be updated to the latest version.

**`output.json`**

```json
[
    {
        "group": "com.squareup.okhttp3",
        "name": "okhttp",
        "version": "4.8.0",
        "scope": "optional",
        "purl": "pkg:maven/com.squareup.okhttp3/okhttp@4.8.0?type=jar",
        "type": "library",
        "bom-ref": "pkg:maven/com.squareup.okhttp3/okhttp@4.8.0?type=jar",
        "properties": [
            {
                "name": "GradleProfileName",
                "value": "debugAndroidTestCompileClasspath"
            }
        ]
    },
    {
        "group": "com.squareup.okio",
        "name": "okio",
        "version": "2.7.0",
        "scope": "optional",
        "purl": "pkg:maven/com.squareup.okio/okio@2.7.0?type=jar",
        "type": "library",
        "bom-ref": "pkg:maven/com.squareup.okio/okio@2.7.0?type=jar",
        "properties": [
            {
                "name": "GradleProfileName",
                "value": "debugAndroidTestCompileClasspath"
            }
        ]
    }
]
```
