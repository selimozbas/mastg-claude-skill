# MASTG-TOOL-0129: rabin2

- **platform:** generic
- **source:** https://github.com/radareorg/radare2

rabin2 is a command-line utility within the Radare2 framework ([MASTG-TOOL-0073: radare2 (iOS)](../ios/MASTG-TOOL-0073.md), [MASTG-TOOL-0028: radare2 for Android](../android/MASTG-TOOL-0028.md)) designed for extracting and presenting detailed information from binary files. It supports various file formats, including Java CLASS, ELF, PE, Mach-O, and others through plugins. Rabin2 can retrieve data such as symbol imports/exports, library dependencies, data section strings, cross-references, entry point addresses, sections, and architecture types. The extracted information can be output in multiple formats compatible with other tools, including Radare2 itself.
