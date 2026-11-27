# MASTG-TEST-0238: Runtime Use of Network APIs Transmitting Cleartext Traffic

- **platform:** android
- **type:** dynamic, hooks
- **maswe:** MASWE-0026
- **status:** placeholder

> **Placeholder test.** Upstream has not written this test yet; only the intent below exists.
>
> Using Frida, you can trace all traffic of the app, mitigating the limitation of the dynamic analysis that you do not know which app, or which location is responsible for the traffic. Using Frida (and `.backtrace()`), you can be sure this is from the analyzed app, and know the exact location. A new limitation is then that all relevant networking APIs need to be instrumented.
