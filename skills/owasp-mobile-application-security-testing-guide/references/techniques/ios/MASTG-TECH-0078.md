# MASTG-TECH-0078: Automated Static Analysis

- **platform:** ios

Several automated tools for analyzing iOS apps are available; most are commercial. The free and open-source tools [MASTG-TOOL-0035: MobSF](../../tools/generic/MASTG-TOOL-0035.md) and [MASTG-TOOL-0038: objection](../../tools/generic/MASTG-TOOL-0038.md) provide static and dynamic analysis functionality. Additional tools are on the ["Testing Tools"](../../index/tools.md) page.

Don't shy away from using automated scanners for your analysis - they help you pick low-hanging fruit and allow you to focus on the more interesting aspects of analysis, such as the business logic. Keep in mind that static analyzers may produce false positives and false negatives; always review the findings carefully.
