# MASTG-DEMO-0081: Sensitive User Data Sent to Firebase Analytics with Frida

- **platform:** android
- **test:** MASTG-TEST-0319
- **code:** kotlin

## Sample

This sample collects the following [sensitive user data](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en#types&zippy=%2Cdata-types) and sends it to Firebase Analytics using the `logEvent` method:

- User ID (**Data type:** User IDs, **Category:** Personal info)
- Blood type (**Data type:** Health info, **Category:** Health and fitness)

For the sake of this demo, we pretend that the app is published on Google Play and that the data types collected are not disclosed in the [Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en#types&zippy=%2Cdata-types).

**`MainActivity.kt`**

```kotlin
package org.owasp.mastestapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonArray
import kotlinx.serialization.json.decodeFromJsonElement

const val MASTG_TEXT_TAG = "mastgTestText"

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            MainScreen()
        }
    }
}

fun UpdateDisplayString(
    defaultMessage: String,
    result: String
): AnnotatedString {
    return buildAnnotatedString {
        append(defaultMessage)
        try {
            val jsonArrayFromString = Json.parseToJsonElement(result) as JsonArray
            val demoResults = jsonArrayFromString.map { Json.decodeFromJsonElement<DemoResult>(it) }

            for (demoResult in demoResults) {
                when (demoResult.status) {
                    Status.PASS -> {
                        withStyle(style = SpanStyle(color = Color.Green)) {
                            append("MASTG-DEMO-${demoResult.demoId} demonstrated a successful test:\n${demoResult.message}\n\n")
                        }
                    }

                    Status.FAIL -> {
                        withStyle(style = SpanStyle(color = Color(0xFFFF9800))) {
                            append("MASTG-DEMO-${demoResult.demoId} demonstrated a failed test:\n${demoResult.message}\n\n")
                        }
                    }

                    Status.ERROR -> {
                        withStyle(style = SpanStyle(color = Color.Red)) {
                            append("MASTG-DEMO-${demoResult.demoId} failed:\n${demoResult.message}\n\n")
                        }
                    }
                }
            }
        } catch (_: Exception) {
            // not a valid set of DemoResult, so print the result without any parsing
            append(result)
        }
    }

}

@Preview
@Composable
fun MainScreen() {
    val defaultMessage = "Click \"Start\" to send the data.\n\n"
    var displayString by remember { mutableStateOf(buildAnnotatedString { append(defaultMessage) }) }
    var selectedBloodType by remember { mutableStateOf("") }
    val context = LocalContext.current
    val mastgTestClass = MastgTest(context)
    // By default run the test in a separate thread, this ensures that network tests such as those using SSLSocket work properly.
    // However, some tests which interact with UI elements need to run on the main thread.
    // You can set shouldRunInMainThread = true in MastgTest.kt for those tests.
    val runInMainThread = MastgTest::class.members
        .find { it.name == "shouldRunInMainThread" }
        ?.call(mastgTestClass) as? Boolean ?: false

    BaseScreen(
        onStartClick = {
            if (runInMainThread) {
                val result = mastgTestClass.mastgTest(selectedBloodType)
                displayString = UpdateDisplayString(defaultMessage, result)
            } else {
                Thread {
                    val result = mastgTestClass.mastgTest(selectedBloodType)
                    android.os.Handler(android.os.Looper.getMainLooper()).post {
                        displayString = UpdateDisplayString(defaultMessage, result)
                    }
                }.start()
            }
        }
    ) {
        Column(modifier = Modifier.padding(16.dp)) {
            // Normal visible selection UI: list of radio buttons for blood types
            val bloodTypes = listOf("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")

            var expanded by remember { mutableStateOf(false) }

            Button(onClick = { expanded = !expanded }) {
                Text("Select Blood Type")
            }
            DropdownMenu(
                expanded = expanded,
                onDismissRequest = { expanded = false }
            ) {
                bloodTypes.forEach {
                    DropdownMenuItem(
                        text = { Text(it) },
                        onClick = {
                            selectedBloodType = it
                            expanded = false
                        }
                    )
                }
            }

            if (selectedBloodType.isNotEmpty()) {
                Text(
                    modifier = Modifier.padding(vertical = 16.dp),
                    color = Color.White,
                    text = "Selected Blood Type: $selectedBloodType"
                )
            }

            Text(
                modifier = Modifier
                    .padding(top = 8.dp)
                    .testTag(MASTG_TEXT_TAG),
                text = displayString,
                color = Color.White,
                fontSize = 16.sp,
                fontFamily = FontFamily.Monospace
            )
        }
    }
}
```

**`MastgTest.kt`**

```kotlin
package org.owasp.mastestapp

import android.content.Context
import com.google.firebase.analytics.FirebaseAnalytics
import com.google.firebase.analytics.logEvent
import kotlin.random.Random

class MastgTest(context: Context) {

    val analytics = FirebaseAnalytics.getInstance(context)

    // Random arbitrary number for the sake of the demo
    val userId: String = (1..8).map { Random.nextInt(0, 10) }.joinToString("")

    fun mastgTest(bloodType: String): String {
        analytics.logEvent("user_blood_type") {
            param("user_id", userId)
            param("blood_type", bloodType)
        }

        return """
            'user_blood_type' event was sent to Firebase Analytics.

            User id: $userId
            Blood type: $bloodType
        """.trimIndent()
    }
}
```

*[Binary file `build.gradle.kts.libs` omitted]*

## Steps

1. Install the app on a device ([MASTG-TECH-0005: Installing Apps](../../../techniques/android/MASTG-TECH-0005.md))
2. Make sure you have [MASTG-TOOL-0145: Frooky](../../../tools/generic/MASTG-TOOL-0145.md) installed on your machine and the frida-server running on the device
3. Run `run.sh` to spawn the app with Frida
4. Select a blood type from the dropdown
5. Click the **Start** button
6. Stop the script by pressing `Ctrl+C` and/or `q` to quit the Frida CLI

**`hooks.json`**

```json
{
  "category": "PRIVACY",
  "hooks": [
    {
      "class": "com.google.firebase.analytics.FirebaseAnalytics",
      "method": "logEvent"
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

The output shows all instances of `logEvent` calls to the Firebase Analytics SDK found at runtime, along with the parameters sent. A backtrace is also provided to help identify the location in the code.

**`output.json`**

```json
{
  "type": "summary",
  "hooks": [
    {
      "class": "com.google.firebase.analytics.FirebaseAnalytics",
      "method": "logEvent",
      "overloads": [
        {
          "args": [
            "java.lang.String",
            "android.os.Bundle"
          ]
        }
      ]
    }
  ],
  "totalHooks": 1,
  "errors": [],
  "totalErrors": 0
}
{
  "id": "c6b211de-9e7f-442b-952b-bddddf4b7baa",
  "type": "hook",
  "category": "PRIVACY",
  "time": "2026-01-23T10:45:21.192Z",
  "class": "com.google.firebase.analytics.FirebaseAnalytics",
  "method": "logEvent",
  "instanceId": 18729008,
  "stackTrace": [
    "com.google.firebase.analytics.FirebaseAnalytics.logEvent(Native Method)",
    "org.owasp.mastestapp.MastgTest.mastgTest(MastgTest.kt:35)",
    "org.owasp.mastestapp.MainActivityKt.MainScreen$lambda$15$lambda$14(MainActivity.kt:107)",
    "org.owasp.mastestapp.MainActivityKt.$r8$lambda$REihytfpbfdEl1cb3dLDlSFXk5M(Unknown Source:0)",
    "org.owasp.mastestapp.MainActivityKt$$ExternalSyntheticLambda2.run(D8$$SyntheticClass:0)",
    "java.lang.Thread.run(Thread.java:1119)"
  ],
  "inputParameters": [
    {
      "declaredType": "java.lang.String",
      "value": "user_blood_type"
    },
    {
      "declaredType": "android.os.Bundle",
      "value": "<instance: android.os.Bundle>",
      "runtimeType": "android.os.Bundle",
      "instanceId": "30215337",
      "instanceToString": "Bundle[{blood_type=A+, user_id=90600554}]"
    }
  ],
  "returnValue": [
    {
      "declaredType": "void",
      "value": "void"
    }
  ]
}
```

## Evaluation

This test **fails** because sensitive data (`blood_type` parameter) is being sent to Firebase Analytics via the `logEvent` method for a particular user (`user_id` parameter) and this data collection is not disclosed in the Data safety section on Google Play (as we indicated in the sample description).
