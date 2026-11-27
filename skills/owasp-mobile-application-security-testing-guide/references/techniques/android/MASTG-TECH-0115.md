# MASTG-TECH-0115: Obtaining Compiler-Provided Security Features

- **platform:** android

Run [MASTG-TOOL-0129: rabin2](../../tools/generic/MASTG-TOOL-0129.md) on the target binary, for example a shared library and grep for the keywords you'd like to check for.

```sh
rabin2 -I lib/x86_64/libnative-lib.so | grep -E "canary|pic"
canary   false
```
