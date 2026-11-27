# MASTG-DEMO-0065: Uses of Logging APIs with r2

- **platform:** ios
- **test:** MASTG-TEST-0297
- **code:** swift

## Sample

The code snippet below shows sample code that insecurely logs a sensitive token:

**`MastgTest.swift`**

```swift
import SwiftUI
import os
import Darwin

struct MastgTest {
  private static let logger = Logger(
    subsystem: Bundle.main.bundleIdentifier ?? "org.owasp.mas.MastgTest",
    category: "MastgTest"
  )

  static func mastgTest(completion: @escaping (String) -> Void) {
    let token = "TOKEN=123"

    print("print: Leaking \(token) from print")
    debugPrint("debugPrint: Leaking \(token) from debugPrint")
    dump(token, name: "dump: Leaking token from dump")
    NSLog("NSLog: Leaking \(token) from NSLog")
    os_log("os_log: Leaking %{public}@ from os_log",
           log: .default, type: .info, token)
    
    logger.debug("logger.debug: Leaking \(token)")
    logger.debug("logger.debug (privacy: .public): Leaking \(token, privacy: .public)")
    logger.debug("logger.debug (privacy: .private): Leaking \(token, privacy: .private)")
    logger.debug("logger.debug (privacy: .sensitive): Leaking \(token, privacy: .sensitive)")
    
    
    logger.info("logger.info: Leaking \(token)")
    logger.info("logger.info (privacy: .public): Leaking \(token, privacy: .public)")
    logger.info("logger.info (privacy: .private): Leaking \(token, privacy: .private)")
    logger.info("logger.info (privacy: .sensitive): Leaking \(token, privacy: .sensitive)")
    
    logger.warning("logger.warning: Leaking \(token)")
    logger.warning("logger.warning (privacy: .public): Leaking \(token, privacy: .public)")
    logger.warning("logger.warning (privacy: .private): Leaking \(token, privacy: .private)")
    logger.warning("logger.warning (privacy: .sensitive): Leaking \(token, privacy: .sensitive)")
    
    logger.error("logger.error: Leaking \(token)")
    logger.error("logger.error (privacy: .public): Leaking \(token, privacy: .public)")
    logger.error("logger.error (privacy: .private): Leaking \(token, privacy: .private)")
    logger.error("logger.error (privacy: .sensitive): Leaking \(token, privacy: .sensitive)")
    
    logger.fault("logger.fault: Leaking \(token)")
    logger.fault("logger.fault (privacy: .public): Leaking \(token, privacy: .public)")
    logger.fault("logger.fault (privacy: .private): Leaking \(token, privacy: .private)")
    logger.fault("logger.fault (privacy: .sensitive): Leaking \(token, privacy: .sensitive)")
    

    fputs("fputs: Leaking \(token) from fputs\n", stderr)
    _ = swiftVfprintf(
      stream: stderr,
      format: "vfprintf: Leaking %s from vfprintf\n",
      token
    )
    _ = swiftVdprintf(
      filedes: fileno(stderr),
      format: "vdprintf: Leaking %s from vdprintf\n",
      token
    )
    swiftVsyslog(
      priority: LOG_USER | LOG_INFO,
      format: "vsyslog: Leaking %s from vsyslog\n",
      token
    )

    // To enable ASL logging, add <asl.h> to your bridging header
    // and uncomment the following:
    /*
    let ASL_LEVEL_NOTICE: Int32 = 5
    swiftVaslLog(
      client: nil,
      msg: nil,
      level: ASL_LEVEL_NOTICE,
      format: "asl_vlog: Leaking %s from asl_vlog\n",
      token
    )
    */

    if let data = "FileHandle.standardError: Leaking \(token) from FileHandle.standardError\n"
                  .data(using: .utf8) {
      FileHandle.standardError.write(data)
    }

    completion("Successfully logged a token: \(token)")
  }

  @discardableResult
  static func swiftVfprintf(
    stream: UnsafeMutablePointer<FILE>!,
    format: String,
    _ args: CVarArg...
  ) -> Int32 {
    return withVaList(args) { vfprintf(stream, format, $0) }
  }

  @discardableResult
  static func swiftVdprintf(
    filedes: Int32,
    format: String,
    _ args: CVarArg...
  ) -> Int32 {
    return withVaList(args) { vdprintf(filedes, format, $0) }
  }

  static func swiftVsyslog(
    priority: Int32,
    format: String,
    _ args: CVarArg...
  ) {
    _ = withVaList(args) { vsyslog(priority, format, $0) }
  }

  // ASL logging wrapper (requires <asl.h> in bridging header)
  /*
  static func swiftVaslLog(
    client: aslclient?,
    msg: aslmsg?,
    level: Int32,
    format: String,
    _ args: CVarArg...
  ) {
    _ = withVaList(args) { asl_vlog(client, msg, level, format, $0) }
  }
  */
}
```

## Steps

1. Unzip the app package and locate the main binary file ([MASTG-TECH-0058: Exploring the App Package](../../../techniques/ios/MASTG-TECH-0058.md)), which in this case is `./Payload/MASTestApp.app/MASTestApp`.
2. Run `run.sh` to find all occurrences of `NSLog`.
3. Update `loggingApis.r2` to also detect other logging APIs, such as `print`.

**`loggingApis.r2`**

```
e asm.bytes = false
e scr.color=false
e asm.var=false

!printf "Uses of NSLog:\n"
afl~NSLog

!printf "\n"

!printf "xrefs to NSLog:\n"
axt @ 0x10000d780

!printf "\n"
!printf "Invocation of NSLog:\n"

pd-- 5 @ 0x1000088ec

pdf @ 0x1000088ec > function.asm
```

**`run.sh`**

```bash
#!/bin/bash
r2 -q -i loggingApis.r2 -A MASTestApp > output.asm
```

## Observation

The output contains the location of `NSLog` usage in the binary.

**`output.asm`**

```asm
Uses of NSLog:
0x10000d780    1     12 sym.imp.Foundation.NSLogCVarArg...dtF

xrefs to NSLog:
sym.func.1000086f4 0x1000088ec [CALL:--x] bl sym.imp.Foundation.NSLogCVarArg...dtF

Invocation of NSLog:
│           0x1000088d8      orr x1, x8, 0x8000000000000000
│           0x1000088dc      adrp x2, reloc.Foundation.Data._bridgeToObjectiveC.NSData...F ; 0x100014000
│           0x1000088e0      ldr x2, [x2, 0x4f8]                       ; [0x1000144f8:4]=158
│                                                                      ; reloc._swiftEmptyArrayStorage
│           0x1000088e4      mov x0, 0x23                              ; '#'
│           0x1000088e8      movk x0, 0xd000, lsl 48
│           0x1000088ec      bl sym Foundation.NSLogCVarArg...dtF      ; sym.imp.Foundation.NSLogCVarArg...dtF
│           0x1000088f0      mov x0, 0
│           0x1000088f4      bl sym.func.100009d30
│           0x1000088f8      mov x20, x0
│           0x1000088fc      bl sym OS_os_log.allocator...0E7defaultABvgZ ; sym.imp.OS_os_log.allocator...0E7defaultABvgZ
```

**`function.asm`**

```asm
            ; CALL XREF from sym.func.10000ad8c @ 0x10000adc4(x)
┌ 5628: sym.func.1000086f4 (int64_t arg1, int64_t arg2, int64_t arg3, int64_t arg_10h, int64_t arg_20h, int64_t arg_30h, int64_t arg_40h, int64_t arg_50h);
│           0x1000086f4      stp x28, x27, [sp, -0x60]!
│           0x1000086f8      stp x26, x25, [var_0hx10]
│           0x1000086fc      stp x24, x23, [var_0hx20]
│           0x100008700      stp x22, x21, [var_0hx30]
│           0x100008704      stp x20, x19, [var_0hx40]
│           0x100008708      stp x29, x30, [var_0hx50]
│           0x10000870c      add x29, sp, 0x50
│           0x100008710      sub sp, sp, 0x160
│           0x100008714      mov x19, sp
│           0x100008718      stp x1, x2, [x19, 0x30]                   ; arg3
│           0x10000871c      str x0, [x19, 0x28]                       ; arg1
│           0x100008720      mov x26, 0x33                             ; '3'
│           0x100008724      movk x26, 0xe900, lsl 48
│           0x100008728      mov x24, 0x23                             ; '#'
│           0x10000872c      movk x24, 0xd000, lsl 48
│           0x100008730      mov x25, 0x4f54                           ; 'TO'
│           0x100008734      movk x25, 0x454b, lsl 16                  ; 'KE'
│           0x100008738      movk x25, 0x3d4e, lsl 32                  ; 'N='
│           0x10000873c      movk x25, 0x3231, lsl 48                  ; '12'
│           0x100008740      mov x0, 0
│           0x100008744      bl sym Foundation...8EncodingVMa          ; sym.imp.Foundation...8EncodingVMa
│           0x100008748      ldur x8, [x0, -8]
│           0x10000874c      stp x8, x0, [x19, 0x18]
│           0x100008750      ldr x8, [x8, 0x40]
│           0x100008754      mov x9, x8
│           0x100008758      adrp x16, reloc.Foundation.Data._bridgeToObjectiveC.NSData...F ; 0x100014000
│           0x10000875c      ldr x16, [x16, 0x4e8]                     ; [0x1000144e8:4]=156
│                                                                      ; reloc.__chkstk_darwin
│           0x100008760      blr x16
│           0x100008764      mov x9, sp
│           0x100008768      add x8, x8, 0xf
│           0x10000876c      and x8, x8, 0xfffffffffffffff0
│           0x100008770      sub x8, x9, x8
│           0x100008774      str x8, [x19, 0x10]
│           0x100008778      mov sp, x8
│           0x10000877c      adrp x0, segment.__DATA                   ; 0x100018000
│           0x100008780      add x0, x0, 0xd8                          ; int64_t arg1
│           0x100008784      bl sym.func.100009cf0
│           0x100008788      mov x21, x0
│           0x10000878c      mov w1, 0x40                              ; '@'
│           0x100008790      mov w2, 7
│           0x100008794      bl sym.imp.swift_allocObject
│           0x100008798      mov x22, x0
│           0x10000879c      adrp x8, 0x10000d000
│           0x1000087a0      ldr q0, [x8, 0xdf0]                       ; [0x10000ddf0:4]=1
│                                                                      ; section.2.__TEXT.__const
│                                                                      [02] -r-x section size 436 named 2.__TEXT.__const
│           0x1000087a4      str q0, [x19, 0x40]
│           0x1000087a8      str q0, [x0, 0x10]
│           0x1000087ac      mov x23, -0x2000000000000000
│           0x1000087b0      stp xzr, x23, [x19, 0x58]
│           0x1000087b4      add x20, x19, 0x58
│           0x1000087b8      mov w0, 0x1c
│           0x1000087bc      bl sym _StringGuts.grow...SiF             ; sym.imp._StringGuts.grow...SiF
│           0x1000087c0      ldr x0, [x19, 0x60]                       ; void *arg0
│           0x1000087c4      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x1000087c8      adrp x28, reloc.Foundation.Data._bridgeToObjectiveC.NSData...F ; 0x100014000
│           0x1000087cc      ldr x28, [x28, 0x400]                     ; [0x100014400:4]=127
│                                                                      ; reloc....SSN
│           0x1000087d0      str x28, [x22, 0x38]
│           0x1000087d4      adrp x8, 0x10000e000
│           0x1000087d8      add x8, x8, 0x8f0                         ; 0x10000e8f0 ; "print: Leaking TOKEN=123 from print"
│           0x1000087dc      sub x8, x8, 0x20
│           0x1000087e0      orr x8, x8, 0x8000000000000000
│           0x1000087e4      stp x24, x8, [x22, 0x20]
│           0x1000087e8      mov x0, x22
│           0x1000087ec      mov w1, 0x20
│           0x1000087f0      mov x2, -0x1f00000000000000
│           0x1000087f4      mov w3, 0xa
│           0x1000087f8      mov x4, -0x1f00000000000000
│           0x1000087fc      bl sym print.separator.terminator...2StF  ; sym.imp.print.separator.terminator...2StF
│           0x100008800      mov x0, x22                               ; void *arg0
│           0x100008804      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x100008808      mov x0, x21
│           0x10000880c      mov w1, 0x40                              ; '@'
│           0x100008810      mov w2, 7
│           0x100008814      bl sym.imp.swift_allocObject
│           0x100008818      mov x21, x0
│           0x10000881c      ldr q0, [x19, 0x40]
│           0x100008820      str q0, [x0, 0x10]
│           0x100008824      stp xzr, x23, [x19, 0x58]
│           0x100008828      add x20, x19, 0x58
│           0x10000882c      mov w0, 0x26                              ; '&'
│           0x100008830      bl sym _StringGuts.grow...SiF             ; sym.imp._StringGuts.grow...SiF
│           0x100008834      ldr x0, [x19, 0x60]                       ; void *arg0
│           0x100008838      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x10000883c      str x28, [x21, 0x38]
│           0x100008840      add x8, x24, 0xa
│           0x100008844      adrp x9, 0x10000e000
│           0x100008848      add x9, x9, 0x920                         ; 0x10000e920 ; "debugPrint: Leaking TOKEN=123 from debugPrint"
│           0x10000884c      sub x9, x9, 0x20
│           0x100008850      orr x9, x9, 0x8000000000000000
│           0x100008854      stp x8, x9, [x21, 0x20]
│           0x100008858      mov x0, x21
│           0x10000885c      mov w1, 0x20
│           0x100008860      mov x2, -0x1f00000000000000
│           0x100008864      mov w3, 0xa
│           0x100008868      mov x4, -0x1f00000000000000
│           0x10000886c      bl sym debugPrint.separator.terminator...2StF ; sym.imp.debugPrint.separator.terminator...2StF
│           0x100008870      mov x0, x21                               ; void *arg0
│           0x100008874      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x100008878      stp x25, x26, [x29, -0x68]
│           0x10000887c      sub x1, x24, 6
│           0x100008880      adrp x8, 0x10000e000
│           0x100008884      add x8, x8, 0x950                         ; 0x10000e950 ; "dump: Leaking token from dump"
│           0x100008888      sub x8, x8, 0x20
│           0x10000888c      orr x2, x8, 0x8000000000000000
│           0x100008890      add x8, x19, 0x58
│           0x100008894      sub x0, x29, 0x68
│           0x100008898      mov x3, 0
│           0x10000889c      mov x4, 0x7fffffffffffffff
│           0x1000088a0      mov x5, 0x7fffffffffffffff
│           0x1000088a4      mov x6, x28
│           0x1000088a8      bl sym dump.name.indent__String...SgS3itlF ; sym.imp.dump.name.indent__String...SgS3itlF
│           0x1000088ac      ldr x0, [x19, 0x60]                       ; void *arg0
│           0x1000088b0      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x1000088b4      stp xzr, x23, [x19, 0x58]
│           0x1000088b8      add x20, x19, 0x58
│           0x1000088bc      mov w0, 0x1c
│           0x1000088c0      bl sym _StringGuts.grow...SiF             ; sym.imp._StringGuts.grow...SiF
│           0x1000088c4      ldr x0, [x19, 0x60]                       ; void *arg0
│           0x1000088c8      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x1000088cc      adrp x8, 0x10000e000
│           0x1000088d0      add x8, x8, 0x970                         ; 0x10000e970 ; "NSLog: Leaking TOKEN=123 from NSLog"
│           0x1000088d4      sub x8, x8, 0x20
│           0x1000088d8      orr x1, x8, 0x8000000000000000
│           0x1000088dc      adrp x2, reloc.Foundation.Data._bridgeToObjectiveC.NSData...F ; 0x100014000
│           0x1000088e0      ldr x2, [x2, 0x4f8]                       ; [0x1000144f8:4]=158
│                                                                      ; reloc._swiftEmptyArrayStorage
│           0x1000088e4      mov x0, 0x23                              ; '#'
│           0x1000088e8      movk x0, 0xd000, lsl 48
│           0x1000088ec      bl sym Foundation.NSLogCVarArg...dtF      ; sym.imp.Foundation.NSLogCVarArg...dtF
│           0x1000088f0      mov x0, 0
│           0x1000088f4      bl sym.func.100009d30
│           0x1000088f8      mov x20, x0
│           0x1000088fc      bl sym OS_os_log.allocator...0E7defaultABvgZ ; sym.imp.OS_os_log.allocator...0E7defaultABvgZ
│           0x100008900      mov x20, x0
│           0x100008904      bl sym os_log_type_t...0A0E4infoABvgZ     ; sym.imp.os_log_type_t...0A0E4infoABvgZ
│           0x100008908      mov x21, x0
│           0x10000890c      adrp x0, segment.__DATA                   ; 0x100018000
│           0x100008910      add x0, x0, 0xe8                          ; int64_t arg1
│           0x100008914      bl sym.func.100009cf0
│           0x100008918      str x0, [x19]
│           0x10000891c      mov w1, 0x48                              ; 'H'
│           0x100008920      mov w2, 7
│           0x100008924      bl sym.imp.swift_allocObject
│           0x100008928      mov x22, x0
│           0x10000892c      ldr q0, [x19, 0x40]
│           0x100008930      str q0, [x0, 0x10]
│           0x100008934      str x28, [x0, 0x38]
│           0x100008938      bl sym.func.100009d6c
│           0x10000893c      str x0, [x19, 8]
│           0x100008940      str x0, [x22, 0x40]
│           0x100008944      stp x25, x26, [x22, 0x20]
│           0x100008948      adrp x0, 0x10000e000
│           0x10000894c      add x0, x0, 0x9a0                         ; 0x10000e9a0 ; "os_log: Leaking %{public}@ from os_log"
│           0x100008950      adrp x3, sym.__mh_execute_header          ; 0x100000000
│           0x100008954      add x3, x3, 0
│           0x100008958      mov w1, 0x26                              ; '&'
│           0x10000895c      mov w2, 2
│           0x100008960      mov x4, x20
│           0x100008964      mov x5, x21
│           0x100008968      mov x6, x22
│           0x10000896c      bl sym osbool...dtF                       ; sym.imp.osbool...dtF
│           0x100008970      bl sym.imp.objc_release_x20
│           0x100008974      mov x0, x22                               ; void *arg0
│           0x100008978      bl sym.imp.swift_bridgeObjectRelease      ; void swift_bridgeObjectRelease(void *arg0)
│           0x10000897c      adrp x8, segment.__DATA                   ; 0x100018000
│           0x100008980      ldr x8, [x8, 0xb8]                        ; [0x1000180b8:4]=0
│                                                                      ; section.22.__DATA.__data
│                                                                      [22] -rw- section size 776 named 22.__DATA.__data
│           0x100008984      cmn x8, 1
│       ┌─< 0x100008988      b.ne 0x100009cd8
│       │   ; CODE XREF from sym.func.1000086f4 @ 0x100009cec(x)
│      ┌──> 0x10000898c      mov x0, 0
│      ╎│   0x100008990      bl sym os.Logger...VMa                    ; sym.imp.os.Logger...VMa
│      ╎│   0x100008994      adrp x1, segment.__DATA                   ; 0x100018000
│      ╎│   0x100008998      add x1, x1, 0xc0                          ; int64_t arg2
│      ╎│   0x10000899c      bl sym.func.100009db0
│      ╎│   0x1000089a0      mov x20, x0
│      ╎│   0x1000089a4      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x1000089a8      mov x21, x0
│      ╎│   0x1000089ac      bl sym os_log_type_t...0A0E5debugABvgZ    ; sym.imp.os_log_type_t...0A0E5debugABvgZ
│      ╎│   0x1000089b0      and w22, w0, 0xff
│      ╎│   0x1000089b4      mov x0, x21
│      ╎│   0x1000089b8      mov x1, x22
│      ╎│   0x1000089bc      bl sym.imp.os_log_type_enabled
│      ╎│   0x1000089c0      adrp x28, 0x10000d000
│      ╎│   0x1000089c4      adrp x26, reloc.Foundation.Data._bridgeToObjectiveC.NSData...F ; 0x100014000
│      ╎│   0x1000089c8      ldr x26, [x26, 0x4c0]                     ; [0x1000144c0:4]=151
│      ╎│                                                              ; reloc....ypN
│     ┌───< 0x1000089cc      cbz w0, 0x100008a74
│     │╎│   0x1000089d0      mov w0, 0xc
│     │╎│   0x1000089d4      mov x1, -1
│     │╎│   0x1000089d8      bl sym.imp.swift_slowAlloc
│     │╎│   0x1000089dc      mov x23, x0
│     │╎│   0x1000089e0      mov w0, 0x20
│     │╎│   0x1000089e4      mov x1, -1
│     │╎│   0x1000089e8      bl sym.imp.swift_slowAlloc
│     │╎│   0x1000089ec      mov x24, x0
│     │╎│   0x1000089f0      str x0, [x19, 0x58]
│     │╎│   0x1000089f4      ldr d0, [x28, 0xe00]
│     │╎│   0x1000089f8      str s0, [x23]
│     │╎│   0x1000089fc      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008a00      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008a04      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008a08      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008a0c      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008a10      mov x1, 0x33                              ; '3'
│     │╎│   0x100008a14      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008a18      bl sym.func.10000d18c
│     │╎│   0x100008a1c      stur x0, [x23, 4]
│     │╎│   0x100008a20      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008a24      add x0, x0, 0
│     │╎│   0x100008a28      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008a2c      add x3, x3, 0x440
│     │╎│   0x100008a30      mov x1, x21
│     │╎│   0x100008a34      mov x2, x22
│     │╎│   0x100008a38      mov x4, x23
│     │╎│   0x100008a3c      mov w5, 0xc
│     │╎│   0x100008a40      bl sym.imp._os_log_impl
│     │╎│   0x100008a44      add x2, x26, 8
│     │╎│   0x100008a48      mov x0, x24
│     │╎│   0x100008a4c      mov w1, 1
│     │╎│   0x100008a50      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008a54      mov x0, x24
│     │╎│   0x100008a58      mov x1, -1
│     │╎│   0x100008a5c      mov x2, -1
│     │╎│   0x100008a60      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008a64      mov x0, x23
│     │╎│   0x100008a68      mov x1, -1
│     │╎│   0x100008a6c      mov x2, -1
│     │╎│   0x100008a70      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x1000089cc(x)
│     └───> 0x100008a74      bl sym.imp.objc_release_x21
│      ╎│   0x100008a78      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008a7c      mov x21, x0
│      ╎│   0x100008a80      bl sym os_log_type_t...0A0E5debugABvgZ    ; sym.imp.os_log_type_t...0A0E5debugABvgZ
│      ╎│   0x100008a84      and w22, w0, 0xff
│      ╎│   0x100008a88      mov x0, x21
│      ╎│   0x100008a8c      mov x1, x22
│      ╎│   0x100008a90      bl sym.imp.os_log_type_enabled
│      ╎│   0x100008a94      adrp x25, 0x10000d000
│     ┌───< 0x100008a98      cbz w0, 0x100008b40
│     │╎│   0x100008a9c      mov w0, 0xc
│     │╎│   0x100008aa0      mov x1, -1
│     │╎│   0x100008aa4      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008aa8      mov x23, x0
│     │╎│   0x100008aac      mov w0, 0x20
│     │╎│   0x100008ab0      mov x1, -1
│     │╎│   0x100008ab4      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008ab8      mov x24, x0
│     │╎│   0x100008abc      str x0, [x19, 0x58]
│     │╎│   0x100008ac0      ldr d0, [x25, 0xe08]
│     │╎│   0x100008ac4      str s0, [x23]
│     │╎│   0x100008ac8      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008acc      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008ad0      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008ad4      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008ad8      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008adc      mov x1, 0x33                              ; '3'
│     │╎│   0x100008ae0      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008ae4      bl sym.func.10000d18c
│     │╎│   0x100008ae8      stur x0, [x23, 4]
│     │╎│   0x100008aec      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008af0      add x0, x0, 0
│     │╎│   0x100008af4      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008af8      add x3, x3, 0x400
│     │╎│   0x100008afc      mov x1, x21
│     │╎│   0x100008b00      mov x2, x22
│     │╎│   0x100008b04      mov x4, x23
│     │╎│   0x100008b08      mov w5, 0xc
│     │╎│   0x100008b0c      bl sym.imp._os_log_impl
│     │╎│   0x100008b10      add x2, x26, 8
│     │╎│   0x100008b14      mov x0, x24
│     │╎│   0x100008b18      mov w1, 1
│     │╎│   0x100008b1c      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008b20      mov x0, x24
│     │╎│   0x100008b24      mov x1, -1
│     │╎│   0x100008b28      mov x2, -1
│     │╎│   0x100008b2c      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008b30      mov x0, x23
│     │╎│   0x100008b34      mov x1, -1
│     │╎│   0x100008b38      mov x2, -1
│     │╎│   0x100008b3c      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008a98(x)
│     └───> 0x100008b40      bl sym.imp.objc_release_x21
│      ╎│   0x100008b44      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008b48      mov x21, x0
│      ╎│   0x100008b4c      bl sym os_log_type_t...0A0E5debugABvgZ    ; sym.imp.os_log_type_t...0A0E5debugABvgZ
│      ╎│   0x100008b50      and w22, w0, 0xff
│      ╎│   0x100008b54      mov x0, x21
│      ╎│   0x100008b58      mov x1, x22
│      ╎│   0x100008b5c      bl sym.imp.os_log_type_enabled
│      ╎│   0x100008b60      adrp x27, 0x10000d000
│     ┌───< 0x100008b64      cbz w0, 0x100008c0c
│     │╎│   0x100008b68      mov w0, 0xc
│     │╎│   0x100008b6c      mov x1, -1
│     │╎│   0x100008b70      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008b74      mov x23, x0
│     │╎│   0x100008b78      mov w0, 0x20
│     │╎│   0x100008b7c      mov x1, -1
│     │╎│   0x100008b80      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008b84      mov x24, x0
│     │╎│   0x100008b88      str x0, [x19, 0x58]
│     │╎│   0x100008b8c      ldr d0, [x27, 0xe10]
│     │╎│   0x100008b90      str s0, [x23]
│     │╎│   0x100008b94      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008b98      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008b9c      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008ba0      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008ba4      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008ba8      mov x1, 0x33                              ; '3'
│     │╎│   0x100008bac      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008bb0      bl sym.func.10000d18c
│     │╎│   0x100008bb4      stur x0, [x23, 4]
│     │╎│   0x100008bb8      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008bbc      add x0, x0, 0
│     │╎│   0x100008bc0      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008bc4      add x3, x3, 0x3c0
│     │╎│   0x100008bc8      mov x1, x21
│     │╎│   0x100008bcc      mov x2, x22
│     │╎│   0x100008bd0      mov x4, x23
│     │╎│   0x100008bd4      mov w5, 0xc
│     │╎│   0x100008bd8      bl sym.imp._os_log_impl
│     │╎│   0x100008bdc      add x2, x26, 8
│     │╎│   0x100008be0      mov x0, x24
│     │╎│   0x100008be4      mov w1, 1
│     │╎│   0x100008be8      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008bec      mov x0, x24
│     │╎│   0x100008bf0      mov x1, -1
│     │╎│   0x100008bf4      mov x2, -1
│     │╎│   0x100008bf8      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008bfc      mov x0, x23
│     │╎│   0x100008c00      mov x1, -1
│     │╎│   0x100008c04      mov x2, -1
│     │╎│   0x100008c08      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008b64(x)
│     └───> 0x100008c0c      bl sym.imp.objc_release_x21
│      ╎│   0x100008c10      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008c14      mov x21, x0
│      ╎│   0x100008c18      bl sym os_log_type_t...0A0E5debugABvgZ    ; sym.imp.os_log_type_t...0A0E5debugABvgZ
│      ╎│   0x100008c1c      and w22, w0, 0xff
│      ╎│   0x100008c20      mov x0, x21
│      ╎│   0x100008c24      mov x1, x22
│      ╎│   0x100008c28      bl sym.imp.os_log_type_enabled
│      ╎│   0x100008c2c      adrp x23, 0x10000d000
│     ┌───< 0x100008c30      cbz w0, 0x100008cf4
│     │╎│   0x100008c34      mov w0, 0xc
│     │╎│   0x100008c38      mov x1, -1
│     │╎│   0x100008c3c      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008c40      mov x25, x26
│     │╎│   0x100008c44      mov x26, x27
│     │╎│   0x100008c48      mov x27, x28
│     │╎│   0x100008c4c      mov x28, x23
│     │╎│   0x100008c50      mov x23, x0
│     │╎│   0x100008c54      mov w0, 0x20
│     │╎│   0x100008c58      mov x1, -1
│     │╎│   0x100008c5c      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008c60      mov x24, x0
│     │╎│   0x100008c64      str x0, [x19, 0x58]
│     │╎│   0x100008c68      ldr d0, [x28, 0xe18]
│     │╎│   0x100008c6c      mov x28, x27
│     │╎│   0x100008c70      mov x27, x26
│     │╎│   0x100008c74      mov x26, x25
│     │╎│   0x100008c78      str s0, [x23]
│     │╎│   0x100008c7c      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008c80      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008c84      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008c88      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008c8c      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008c90      mov x1, 0x33                              ; '3'
│     │╎│   0x100008c94      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008c98      bl sym.func.10000d18c
│     │╎│   0x100008c9c      stur x0, [x23, 4]
│     │╎│   0x100008ca0      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008ca4      add x0, x0, 0
│     │╎│   0x100008ca8      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008cac      add x3, x3, 0x380
│     │╎│   0x100008cb0      mov x1, x21
│     │╎│   0x100008cb4      mov x2, x22
│     │╎│   0x100008cb8      mov x4, x23
│     │╎│   0x100008cbc      mov w5, 0xc
│     │╎│   0x100008cc0      bl sym.imp._os_log_impl
│     │╎│   0x100008cc4      add x2, x25, 8
│     │╎│   0x100008cc8      mov x0, x24
│     │╎│   0x100008ccc      mov w1, 1
│     │╎│   0x100008cd0      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008cd4      mov x0, x24
│     │╎│   0x100008cd8      mov x1, -1
│     │╎│   0x100008cdc      mov x2, -1
│     │╎│   0x100008ce0      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008ce4      mov x0, x23
│     │╎│   0x100008ce8      mov x1, -1
│     │╎│   0x100008cec      mov x2, -1
│     │╎│   0x100008cf0      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008c30(x)
│     └───> 0x100008cf4      bl sym.imp.objc_release_x21
│      ╎│   0x100008cf8      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008cfc      mov x21, x0
│      ╎│   0x100008d00      bl sym os_log_type_t...0A0E4infoABvgZ     ; sym.imp.os_log_type_t...0A0E4infoABvgZ
│      ╎│   0x100008d04      and w22, w0, 0xff
│      ╎│   0x100008d08      mov x0, x21
│      ╎│   0x100008d0c      mov x1, x22
│      ╎│   0x100008d10      bl sym.imp.os_log_type_enabled
│     ┌───< 0x100008d14      cbz w0, 0x100008dbc
│     │╎│   0x100008d18      mov w0, 0xc
│     │╎│   0x100008d1c      mov x1, -1
│     │╎│   0x100008d20      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008d24      mov x23, x0
│     │╎│   0x100008d28      mov w0, 0x20
│     │╎│   0x100008d2c      mov x1, -1
│     │╎│   0x100008d30      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008d34      mov x24, x0
│     │╎│   0x100008d38      str x0, [x19, 0x58]
│     │╎│   0x100008d3c      ldr d0, [x28, 0xe00]
│     │╎│   0x100008d40      str s0, [x23]
│     │╎│   0x100008d44      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008d48      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008d4c      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008d50      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008d54      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008d58      mov x1, 0x33                              ; '3'
│     │╎│   0x100008d5c      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008d60      bl sym.func.10000d18c
│     │╎│   0x100008d64      stur x0, [x23, 4]
│     │╎│   0x100008d68      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008d6c      add x0, x0, 0
│     │╎│   0x100008d70      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008d74      add x3, x3, 0x360
│     │╎│   0x100008d78      mov x1, x21
│     │╎│   0x100008d7c      mov x2, x22
│     │╎│   0x100008d80      mov x4, x23
│     │╎│   0x100008d84      mov w5, 0xc
│     │╎│   0x100008d88      bl sym.imp._os_log_impl
│     │╎│   0x100008d8c      add x2, x26, 8
│     │╎│   0x100008d90      mov x0, x24
│     │╎│   0x100008d94      mov w1, 1
│     │╎│   0x100008d98      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008d9c      mov x0, x24
│     │╎│   0x100008da0      mov x1, -1
│     │╎│   0x100008da4      mov x2, -1
│     │╎│   0x100008da8      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008dac      mov x0, x23
│     │╎│   0x100008db0      mov x1, -1
│     │╎│   0x100008db4      mov x2, -1
│     │╎│   0x100008db8      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008d14(x)
│     └───> 0x100008dbc      bl sym.imp.objc_release_x21
│      ╎│   0x100008dc0      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008dc4      mov x21, x0
│      ╎│   0x100008dc8      bl sym os_log_type_t...0A0E4infoABvgZ     ; sym.imp.os_log_type_t...0A0E4infoABvgZ
│      ╎│   0x100008dcc      and w22, w0, 0xff
│      ╎│   0x100008dd0      mov x0, x21
│      ╎│   0x100008dd4      mov x1, x22
│      ╎│   0x100008dd8      bl sym.imp.os_log_type_enabled
│     ┌───< 0x100008ddc      cbz w0, 0x100008e88
│     │╎│   0x100008de0      mov w0, 0xc
│     │╎│   0x100008de4      mov x1, -1
│     │╎│   0x100008de8      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008dec      mov x23, x0
│     │╎│   0x100008df0      mov w0, 0x20
│     │╎│   0x100008df4      mov x1, -1
│     │╎│   0x100008df8      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008dfc      mov x24, x0
│     │╎│   0x100008e00      str x0, [x19, 0x58]
│     │╎│   0x100008e04      adrp x8, 0x10000d000
│     │╎│   0x100008e08      ldr d0, [x8, 0xe08]
│     │╎│   0x100008e0c      str s0, [x23]
│     │╎│   0x100008e10      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008e14      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008e18      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008e1c      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008e20      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008e24      mov x1, 0x33                              ; '3'
│     │╎│   0x100008e28      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008e2c      bl sym.func.10000d18c
│     │╎│   0x100008e30      stur x0, [x23, 4]
│     │╎│   0x100008e34      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008e38      add x0, x0, 0
│     │╎│   0x100008e3c      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008e40      add x3, x3, 0x320
│     │╎│   0x100008e44      mov x1, x21
│     │╎│   0x100008e48      mov x2, x22
│     │╎│   0x100008e4c      mov x4, x23
│     │╎│   0x100008e50      mov w5, 0xc
│     │╎│   0x100008e54      bl sym.imp._os_log_impl
│     │╎│   0x100008e58      add x2, x26, 8
│     │╎│   0x100008e5c      mov x0, x24
│     │╎│   0x100008e60      mov w1, 1
│     │╎│   0x100008e64      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008e68      mov x0, x24
│     │╎│   0x100008e6c      mov x1, -1
│     │╎│   0x100008e70      mov x2, -1
│     │╎│   0x100008e74      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008e78      mov x0, x23
│     │╎│   0x100008e7c      mov x1, -1
│     │╎│   0x100008e80      mov x2, -1
│     │╎│   0x100008e84      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008ddc(x)
│     └───> 0x100008e88      bl sym.imp.objc_release_x21
│      ╎│   0x100008e8c      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008e90      mov x21, x0
│      ╎│   0x100008e94      bl sym os_log_type_t...0A0E4infoABvgZ     ; sym.imp.os_log_type_t...0A0E4infoABvgZ
│      ╎│   0x100008e98      and w22, w0, 0xff
│      ╎│   0x100008e9c      mov x0, x21
│      ╎│   0x100008ea0      mov x1, x22
│      ╎│   0x100008ea4      bl sym.imp.os_log_type_enabled
│     ┌───< 0x100008ea8      cbz w0, 0x100008f50
│     │╎│   0x100008eac      mov w0, 0xc
│     │╎│   0x100008eb0      mov x1, -1
│     │╎│   0x100008eb4      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008eb8      mov x23, x0
│     │╎│   0x100008ebc      mov w0, 0x20
│     │╎│   0x100008ec0      mov x1, -1
│     │╎│   0x100008ec4      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008ec8      mov x24, x0
│     │╎│   0x100008ecc      str x0, [x19, 0x58]
│     │╎│   0x100008ed0      ldr d0, [x27, 0xe10]
│     │╎│   0x100008ed4      str s0, [x23]
│     │╎│   0x100008ed8      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008edc      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008ee0      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008ee4      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008ee8      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008eec      mov x1, 0x33                              ; '3'
│     │╎│   0x100008ef0      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008ef4      bl sym.func.10000d18c
│     │╎│   0x100008ef8      stur x0, [x23, 4]
│     │╎│   0x100008efc      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008f00      add x0, x0, 0
│     │╎│   0x100008f04      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008f08      add x3, x3, 0x2e0
│     │╎│   0x100008f0c      mov x1, x21
│     │╎│   0x100008f10      mov x2, x22
│     │╎│   0x100008f14      mov x4, x23
│     │╎│   0x100008f18      mov w5, 0xc
│     │╎│   0x100008f1c      bl sym.imp._os_log_impl
│     │╎│   0x100008f20      add x2, x26, 8
│     │╎│   0x100008f24      mov x0, x24
│     │╎│   0x100008f28      mov w1, 1
│     │╎│   0x100008f2c      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008f30      mov x0, x24
│     │╎│   0x100008f34      mov x1, -1
│     │╎│   0x100008f38      mov x2, -1
│     │╎│   0x100008f3c      bl sym.imp.swift_slowDealloc
│     │╎│   0x100008f40      mov x0, x23
│     │╎│   0x100008f44      mov x1, -1
│     │╎│   0x100008f48      mov x2, -1
│     │╎│   0x100008f4c      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008ea8(x)
│     └───> 0x100008f50      bl sym.imp.objc_release_x21
│      ╎│   0x100008f54      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100008f58      mov x21, x0
│      ╎│   0x100008f5c      bl sym os_log_type_t...0A0E4infoABvgZ     ; sym.imp.os_log_type_t...0A0E4infoABvgZ
│      ╎│   0x100008f60      and w22, w0, 0xff
│      ╎│   0x100008f64      mov x0, x21
│      ╎│   0x100008f68      mov x1, x22
│      ╎│   0x100008f6c      bl sym.imp.os_log_type_enabled
│     ┌───< 0x100008f70      cbz w0, 0x10000901c
│     │╎│   0x100008f74      mov w0, 0xc
│     │╎│   0x100008f78      mov x1, -1
│     │╎│   0x100008f7c      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008f80      mov x23, x0
│     │╎│   0x100008f84      mov w0, 0x20
│     │╎│   0x100008f88      mov x1, -1
│     │╎│   0x100008f8c      bl sym.imp.swift_slowAlloc
│     │╎│   0x100008f90      mov x24, x0
│     │╎│   0x100008f94      str x0, [x19, 0x58]
│     │╎│   0x100008f98      adrp x8, 0x10000d000
│     │╎│   0x100008f9c      ldr d0, [x8, 0xe18]
│     │╎│   0x100008fa0      str s0, [x23]
│     │╎│   0x100008fa4      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100008fa8      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100008fac      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100008fb0      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100008fb4      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100008fb8      mov x1, 0x33                              ; '3'
│     │╎│   0x100008fbc      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100008fc0      bl sym.func.10000d18c
│     │╎│   0x100008fc4      stur x0, [x23, 4]
│     │╎│   0x100008fc8      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100008fcc      add x0, x0, 0
│     │╎│   0x100008fd0      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x100008fd4      add x3, x3, 0x2a0
│     │╎│   0x100008fd8      mov x1, x21
│     │╎│   0x100008fdc      mov x2, x22
│     │╎│   0x100008fe0      mov x4, x23
│     │╎│   0x100008fe4      mov w5, 0xc
│     │╎│   0x100008fe8      bl sym.imp._os_log_impl
│     │╎│   0x100008fec      add x2, x26, 8
│     │╎│   0x100008ff0      mov x0, x24
│     │╎│   0x100008ff4      mov w1, 1
│     │╎│   0x100008ff8      bl sym.imp.swift_arrayDestroy
│     │╎│   0x100008ffc      mov x0, x24
│     │╎│   0x100009000      mov x1, -1
│     │╎│   0x100009004      mov x2, -1
│     │╎│   0x100009008      bl sym.imp.swift_slowDealloc
│     │╎│   0x10000900c      mov x0, x23
│     │╎│   0x100009010      mov x1, -1
│     │╎│   0x100009014      mov x2, -1
│     │╎│   0x100009018      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x100008f70(x)
│     └───> 0x10000901c      bl sym.imp.objc_release_x21
│      ╎│   0x100009020      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x100009024      mov x21, x0
│      ╎│   0x100009028      bl sym os_log_type_t...0A0E5errorABvgZ    ; sym.imp.os_log_type_t...0A0E5errorABvgZ
│      ╎│   0x10000902c      and w22, w0, 0xff
│      ╎│   0x100009030      mov x0, x21
│      ╎│   0x100009034      mov x1, x22
│      ╎│   0x100009038      bl sym.imp.os_log_type_enabled
│     ┌───< 0x10000903c      cbz w0, 0x1000090e4
│     │╎│   0x100009040      mov w0, 0xc
│     │╎│   0x100009044      mov x1, -1
│     │╎│   0x100009048      bl sym.imp.swift_slowAlloc
│     │╎│   0x10000904c      mov x23, x0
│     │╎│   0x100009050      mov w0, 0x20
│     │╎│   0x100009054      mov x1, -1
│     │╎│   0x100009058      bl sym.imp.swift_slowAlloc
│     │╎│   0x10000905c      mov x24, x0
│     │╎│   0x100009060      str x0, [x19, 0x58]
│     │╎│   0x100009064      ldr d0, [x28, 0xe00]
│     │╎│   0x100009068      str s0, [x23]
│     │╎│   0x10000906c      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x100009070      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100009074      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100009078      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x10000907c      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x100009080      mov x1, 0x33                              ; '3'
│     │╎│   0x100009084      movk x1, 0xe900, lsl 48                   ; int64_t arg2
│     │╎│   0x100009088      bl sym.func.10000d18c
│     │╎│   0x10000908c      stur x0, [x23, 4]
│     │╎│   0x100009090      adrp x0, sym.__mh_execute_header          ; 0x100000000
│     │╎│   0x100009094      add x0, x0, 0
│     │╎│   0x100009098      adrp x3, section.15.__TEXT.__oslogstring  ; 0x100010000
│     │╎│   0x10000909c      add x3, x3, 0x280
│     │╎│   0x1000090a0      mov x1, x21
│     │╎│   0x1000090a4      mov x2, x22
│     │╎│   0x1000090a8      mov x4, x23
│     │╎│   0x1000090ac      mov w5, 0xc
│     │╎│   0x1000090b0      bl sym.imp._os_log_impl
│     │╎│   0x1000090b4      add x2, x26, 8
│     │╎│   0x1000090b8      mov x0, x24
│     │╎│   0x1000090bc      mov w1, 1
│     │╎│   0x1000090c0      bl sym.imp.swift_arrayDestroy
│     │╎│   0x1000090c4      mov x0, x24
│     │╎│   0x1000090c8      mov x1, -1
│     │╎│   0x1000090cc      mov x2, -1
│     │╎│   0x1000090d0      bl sym.imp.swift_slowDealloc
│     │╎│   0x1000090d4      mov x0, x23
│     │╎│   0x1000090d8      mov x1, -1
│     │╎│   0x1000090dc      mov x2, -1
│     │╎│   0x1000090e0      bl sym.imp.swift_slowDealloc
│     │╎│   ; CODE XREF from sym.func.1000086f4 @ 0x10000903c(x)
│     └───> 0x1000090e4      bl sym.imp.objc_release_x21
│      ╎│   0x1000090e8      bl sym os.Logger.logObject.OS_._...C0Cvg  ; sym.imp.os.Logger.logObject.OS_._...C0Cvg
│      ╎│   0x1000090ec      mov x21, x0
│      ╎│   0x1000090f0      bl sym os_log_type_t...0A0E5errorABvgZ    ; sym.imp.os_log_type_t...0A0E5errorABvgZ
│      ╎│   0x1000090f4      and w22, w0, 0xff
│      ╎│   0x1000090f8      mov x0, x21
│      ╎│   0x1000090fc      mov x1, x22
│      ╎│   0x100009100      bl sym.imp.os_log_type_enabled
│     ┌───< 0x100009104      cbz w0, 0x1000091b0
│     │╎│   0x100009108      mov w0, 0xc
│     │╎│   0x10000910c      mov x1, -1
│     │╎│   0x100009110      bl sym.imp.swift_slowAlloc
│     │╎│   0x100009114      mov x23, x0
│     │╎│   0x100009118      mov w0, 0x20
│     │╎│   0x10000911c      mov x1, -1
│     │╎│   0x100009120      bl sym.imp.swift_slowAlloc
│     │╎│   0x100009124      mov x24, x0
│     │╎│   0x100009128      str x0, [x19, 0x58]
│     │╎│   0x10000912c      adrp x8, 0x10000d000
│     │╎│   0x100009130      ldr d0, [x8, 0xe08]
│     │╎│   0x100009134      str s0, [x23]
│     │╎│   0x100009138      add x2, x19, 0x58                         ; int64_t arg3
│     │╎│   0x10000913c      mov x0, 0x4f54                            ; 'TO'
│     │╎│   0x100009140      movk x0, 0x454b, lsl 16                   ; 'KE'
│     │╎│   0x100009144      movk x0, 0x3d4e, lsl 32                   ; 'N='
│     │╎│   0x100009148      movk x0, 0x3231, lsl 48                   ; '12' ; int64_t arg1
│     │╎│   0x10000914c      mov x1, 0x33
```
*[`function.asm` truncated at 40 KB; see upstream]*

Reading `output.asm` doesn't clearly show what arguments are passed to `NSLog`, so you can also make use of `function.asm` for a better overview.

## Evaluation

The test fails because the app calls `NSLog` with a secret token as an argument.
