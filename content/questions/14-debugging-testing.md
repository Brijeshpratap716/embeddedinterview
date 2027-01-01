---
slug: debugging-testing
title: Debugging, Testing & Tools
icon: 🐞
level: Intermediate
order: 16
desc: Debugging intermittent bugs, HardFault analysis, JTAG/SWD, GDB, breakpoints and watchpoints, printf vs trace (ITM/SWO/RTT), memory corruption, unit testing and mocking, HIL and CI, coverage, static analysis, build systems, map files, code size and git bisect.
---
Interviewers often finish with "tell me about the hardest bug you fixed". These questions give you the vocabulary and the toolbox to answer well. Each answer gives the short version first, then the details and follow-ups.

### How do you debug firmware that crashes only occasionally? {M}
Intermittent crashes require preserving evidence rather than repeatedly restarting the target.

#### Workflow
1. Record firmware build, board revision, workload, temperature and reset cause.
2. Capture timestamped events in a bounded RAM ring buffer or persistent crash record.
3. On failure save PC, LR, SP, fault registers, task identity and relevant peripheral state.
4. Resolve addresses against the exact ELF; examine the failing instruction and call stack.
5. Stress the suspected race, stack boundary, DMA transfer or power condition independently.

Use hardware watchpoints for corrupted addresses and trace when halting affects timing. Enable assertions, stack guards and host-side sanitizers where possible.

**Interview takeaway:** Distinguish the instruction that crashes from the earlier operation that caused corruption. Preserve reproducible evidence.

### How do you analyse a HardFault on a Cortex-M? {H}
On Cortex-M, HardFault indicates a fault that is directly routed or escalated to the HardFault handler. On cores that implement configurable faults, inspect their status registers to identify the original exception.

#### 1. Capture the exception frame
```text
Stacked frame: R0 R1 R2 R3 R12 LR PC xPSR
                   ^
      MSP or PSP selected by EXC_RETURN
```

Capture EXC_RETURN before a compiler prologue changes context. Account for extended floating-point frames and stack alignment where applicable.

#### 2. Decode the cause
Read HFSR and CFSR on supporting cores. MMFAR and BFAR are meaningful only if their corresponding valid bits are set. FORCED in HFSR indicates escalation. A precise bus fault may identify the exact instruction; an imprecise fault may not.

#### 3. Debug
```bash
arm-none-eabi-addr2line -e firmware.elf -f -C 0x08001234
arm-none-eabi-objdump -d firmware.elf
```
Replace the address with the captured PC. Validate stack memory before dereferencing it.

**Interview takeaway:** A fault during exception stacking may invalidate the saved frame. Capture the evidence and use a controlled recovery policy rather than blindly returning.

### What is the difference between JTAG and SWD, and what can a debug probe do? {E}
JTAG and SWD are hardware debug transports. A debug probe bridges the host debugger to the target's debug access infrastructure.

| JTAG | SWD |
|---|---|
| TCK, TMS, TDI, TDO (+ optional reset) | SWCLK and bidirectional SWDIO |
| Can support multiple TAPs and boundary scan | Compact Arm debug connection |
| More pins | Fewer pins |

Both can support halting, stepping, register/memory access and flash programming when the target and probe support them. SWO is an optional trace output, not required for SWD.

**Interview takeaway:** Debug access may be locked by security configuration or power domains. Do not confuse JTAG boundary scan with CPU instruction debugging.

### What is the difference between a breakpoint and a watchpoint? {E}
A breakpoint stops execution at an instruction address. A watchpoint stops on access to a selected data address.

```text
(gdb) break process_packet
(gdb) watch state
(gdb) awatch *0x20001000
```

Hardware breakpoints compare instruction addresses; software breakpoints replace instructions with a trap where permitted. Hardware watchpoints use limited data-address comparators and may have alignment/size restrictions.

#### Example
When a variable is corrupted unexpectedly, watch its address rather than breaking wherever it is read. The debugger can identify the CPU instruction responsible.

**Interview takeaway:** CPU watchpoints do not necessarily detect writes from DMA or other bus masters. Check hardware support and comparator limits.

### What are the essential GDB commands for embedded debugging? {E}
GDB lets you inspect a halted target using symbols from the matching ELF file.

```gdb
target remote localhost:3333
monitor reset halt
break main
continue
next
step
finish
bt
info registers
print variable
x/16wx 0x20000000
disassemble /m main
watch variable
```

The remote server and monitor commands depend on the probe/server implementation. Use backtrace, registers and disassembly together when optimized code makes source-level stepping confusing.

**Interview takeaway:** Compile with debug information and keep the exact ELF for every deployed firmware build. Symbols do not require disabling all optimization.

### Why can printf debugging change program behaviour? {M}
Printf debugging can change the behavior of timing-sensitive firmware. Formatting, locking, buffering and UART transmission consume CPU time and may change scheduling or interrupt timing.

#### Example
At 115200 baud with 8N1 framing, transmitting 100 bytes takes approximately 8.7 ms on the wire. A blocking logging call can delay a task with a 1 ms deadline.

#### Alternatives
Use a bounded non-blocking ring buffer, hardware trace, GPIO timing pulses or deferred logging. Avoid heavy formatting in ISRs and record dropped-message counts.

**Interview takeaway:** A bug that disappears after adding logging is not necessarily fixed. The instrumentation may have changed the race or timing.

### What are ITM, SWO, ETM and RTT, and when do you use trace? {M}
Trace provides observability without stopping the CPU, subject to bandwidth and hardware limits.

| Mechanism | Purpose |
|---|---|
| ITM | Software instrumentation and supported hardware events |
| SWO | Serial trace output path, where available |
| ETM | Hardware instruction trace on supported cores |
| RTT | RAM-buffer communication read through a debug probe |

#### Selection
Use ITM/SWO or RTT for low-overhead events and timestamps. Use ETM when the execution history before a fault is required and suitable trace capture is available.

**Interview takeaway:** Trace is not infinitely fast. Check buffer overflow, timestamp accuracy, target support and whether the implementation can block.

### How do you find memory corruption and stack overflows in firmware? {M}
Memory corruption occurs when code writes outside an object's valid storage, uses freed memory or exceeds a stack boundary.

#### Investigation
- Enable compiler warnings, AddressSanitizer and UndefinedBehaviorSanitizer in host tests.
- Add canaries, guard regions or MPU stack protection where supported.
- Fill unused stack with a known pattern and measure the high-water mark.
- Set a hardware watchpoint on a damaged location.
- Verify DMA buffer size, ownership, alignment and cache maintenance.

#### Example
A task with a 512-byte stack declares a 600-byte local buffer. Increase or redesign the stack only after inspecting the actual call chain and worst-case nesting.

**Interview takeaway:** Stack watermarking estimates observed usage, not a mathematical worst-case guarantee. Test interrupt nesting and fault paths as well.

### How do you unit test embedded C code? {M}
Unit testing verifies small software components in isolation with repeatable inputs and expected outputs.

#### Separate logic from hardware
```c
bool temperature_alarm(int value, int limit)
{
    return value >= limit;
}
```
Test below, at and above the threshold on the host. For hardware-dependent code, inject an interface and replace register/bus operations with fakes or mocks.

#### Workflow
Use frameworks such as Unity/Ceedling or a project-specific test harness. Check success, errors, boundaries, timeouts and state transitions. Run with sanitizers on the host and add target tests for real hardware behavior.

**Interview takeaway:** Unit tests do not prove electrical timing or register side effects; complement them with integration and hardware tests.

### What is hardware-in-the-loop (HIL) testing, and how do you set up CI for firmware? {M}
Hardware-in-the-loop testing runs production or representative firmware on physical hardware while a test system supplies controlled inputs and checks outputs.

```text
CI runner -> flash DUT -> stimulus generator
                |            |
                +-> UART / GPIO / bus capture -> assertions
```

#### Pipeline
1. Build and run host unit tests.
2. Reserve a board and flash the artifact.
3. Reset/power-cycle through a fixture.
4. Inject protocol traffic, timing events or sensor stimuli.
5. Assert response, latency and recovery; upload logs and waveforms.

Provide timeouts, fixture health checks and exclusive board ownership. Separate flaky infrastructure from product defects.

**Interview takeaway:** HIL verifies real integration and timing; keep tests repeatable and retain the exact binary and board revision.

### What is code coverage, and what coverage levels do safety standards require? {M}
Code coverage measures what parts of a program were exercised by tests, not whether the tests were correct.

| Metric | Measures |
|---|---|
| Statement | Executed statements |
| Branch/decision | Outcomes of decisions |
| Condition | Individual Boolean conditions |
| MC/DC | Each condition's independent effect on a decision |

#### Safety context
Requirements depend on the applicable standard, edition, assurance/integrity level and approved verification plan. For example, DO-178C uses structural coverage objectives of statement for Level C, decision for Level B and MC/DC for Level A. ISO 26262 has its own methods and ASIL-dependent recommendations.

**Interview takeaway:** Coverage is evidence of test completeness relative to code structure, not proof of correctness. Investigate uncovered code and trace tests to requirements.

### What is static analysis and which tools are used? {E}
Static analysis examines source or compiled representations without executing the firmware to detect defects and rule violations.

#### Examples
Compiler warnings, clang-tidy, Cppcheck, Coverity and commercial MISRA checkers can identify issues such as uninitialized values, null dereferences, suspicious conversions and unreachable code.

```bash
gcc -Wall -Wextra -Wconversion -Wshadow -c module.c
```

Configure the analyzer with the actual target defines, include paths and compilation commands. Triage false positives, document justified deviations and integrate checks into CI.

**Interview takeaway:** Static analysis complements tests and review. It cannot generally prove the absence of all runtime, concurrency or hardware faults.

### What is the difference between Make and CMake? {E}
Make executes build rules describing targets and dependencies. CMake generates build-system files for tools such as Make or Ninja.

```cmake
cmake_minimum_required(VERSION 3.16)
project(firmware C)
add_executable(firmware main.c driver.c)
```
```bash
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=arm-toolchain.cmake
cmake --build build
```

For cross-compilation, the toolchain file selects target compilers and relevant platform settings. Linker script, startup objects and CPU flags must still be supplied appropriately.

**Interview takeaway:** CMake is not a compiler; it describes and generates the build. Make can be used directly or as a generated backend.

### What does a map file tell you? {M}
A linker map records output sections, addresses, sizes and contributing object files/symbols.

#### Example
```text
.text    0x08000000  0x4000
.rodata  0x08004000  0x0800
.data    0x20000000  0x0100  (load image in flash)
.bss     0x20000100  0x1000
```

Use it to locate unexpectedly large functions, alignment padding, memory-region overflow, discarded sections and symbol placement. Initialized data generally consumes RAM plus a flash initialization image; BSS consumes RAM but normally no corresponding initialized bytes.

```bash
arm-none-eabi-gcc ... -Wl,-Map=firmware.map
```

**Interview takeaway:** Map files connect linker-script intent to actual memory usage; inspect both load and run addresses.

### How do you reduce firmware code size? {M}
Reduce firmware size using measurement rather than deleting arbitrary code.

#### Steps
1. Inspect section sizes and largest symbols with size, nm and the map file.
2. Compile with size-oriented optimization such as -Os.
3. Use -ffunction-sections -fdata-sections and link with --gc-sections, retaining required vectors and startup sections via KEEP.
4. Evaluate link-time optimization, lightweight formatting libraries and removal of unused features.
5. Compare flash/RAM usage and rerun tests.

```bash
arm-none-eabi-nm --size-sort -S firmware.elf
arm-none-eabi-size firmware.elf
```

**Interview takeaway:** Debug information in the ELF is not usually part of the flashed image. Code-size optimization can change timing, so validate deadlines and correctness.

### What is git bisect and how does it help? {E}
Git bisect identifies a regression-introducing commit by binary search between known good and bad versions.

```bash
git bisect start
git bisect bad
git bisect good <known-good-sha>
# Build and test each selected commit
git bisect good   # or git bisect bad
git bisect reset
```

Automate repeatable tests using git bisect run. The script should return 0 for good, 1–127 (except 125) for bad, and 125 for an untestable commit.

**Interview takeaway:** Bisect works best with a reliable test and reproducible environment. The identified commit is a starting point for root-cause analysis, not necessarily the entire cause.

### What is a logic analyser and when do you use it instead of an oscilloscope? {E}
A logic analyzer records digital states over time and can decode bus protocols. An oscilloscope displays analog voltage waveforms.

| Logic analyzer | Oscilloscope |
|---|---|
| Many digital channels | Analog voltage and timing |
| Long protocol captures | Rise/fall time, noise, overshoot |
| I²C/SPI/UART decoding | Power integrity and signal quality |

For I²C communication failure, first check START, address and ACK with a logic analyzer. If the decode is inconsistent, inspect SCL/SDA voltage levels and rise times with a scope.

**Interview takeaway:** A clean digital decode does not establish electrical margin. Select sample rate, thresholds, bandwidth and probes for the signal.

### How do you design logging and diagnostics for devices in the field? {M}
Field diagnostics should preserve useful failure evidence without exhausting memory, storage, bandwidth or power.

#### Design
Use severity levels, monotonic timestamps, component IDs and compact event records. Buffer logs with explicit overflow policy; rate-limit repeated errors. Persist reset cause, build ID and a small crash snapshot using a power-loss-tolerant strategy. Avoid writing flash on every event.

#### Recovery
Expose version, health counters and recent failures through an authenticated diagnostic interface. Correlate events with watchdog resets and provide controlled rollback for failed updates.

**Interview takeaway:** Do not log secrets or personal data unnecessarily. Make collection opt-in where appropriate, bound overhead and preserve the exact build identity for symbolication.

### What are top, ps, vmstat and iostat used for? {M}

top shows live task usage; ps lists processes; vmstat reports memory and CPU activity; iostat reports device I/O statistics.


### What are perf, ftrace and trace-cmd used for? {M}

perf profiles performance events; ftrace traces kernel functions and events; trace-cmd records and reports tracing data.


### What are dmesg, strace and ltrace used for? {M}

dmesg reads kernel messages; strace traces system calls and signals; ltrace traces supported dynamic library calls.


### How do you debug high CPU usage in Linux? {M}

Identify the process or thread using top or ps, then use perf and stack traces to locate hot code.


### How do you debug high memory usage in Linux? {M}

Inspect free, /proc/meminfo, process smaps and slabtop to distinguish process memory, caches and kernel allocations.


### How do you debug a Linux memory leak? {M}

Track allocation growth over time; use sanitizers or Valgrind in userspace and kmemleak or allocation tracing in the kernel.


### How do you debug a deadlock or race condition? {M}

Inspect blocked stacks and lock ordering; use lockdep for kernel locking issues and KCSAN or ThreadSanitizer for supported race detection.

### How do you debug a board when UART produces no output? {H}

**Expert-level interview answer**

When UART produces no output during board bring-up, my first objective is to determine whether the CPU is executing instructions and whether the UART peripheral is functioning correctly.

I would debug it systematically in the following order.

#### Step 1. Verify hardware connections

- Check board power supply and voltage rails.
- Verify UART TX and RX connections.
- Ensure common ground between the board and USB-to-UART converter.
- Verify UART voltage levels (1.8 V or 3.3 V).
- Perform a USB-to-UART loopback test.
- Check terminal configuration (typically `115200 8N1`, no flow control).

#### Step 2. Check UART TX using an oscilloscope

Probe the UART TX pin during power-on.

|Observation|Possible issue|
|---|---|
|TX permanently HIGH|No transmission or UART not initialized|
|TX permanently LOW|Pin configuration, reset or electrical issue|
|Pulses visible but no output|Connection, adapter or terminal configuration|
|Garbage characters|Incorrect baud rate or UART clock|
|Repeated transmission pattern|Possible watchdog reset or boot loop|

At 115200 baud, the expected bit duration is approximately **8.68 µs**.

#### Step 3. Connect JTAG/Trace32

If there is no UART activity, I would connect Trace32 and halt the CPU to inspect its execution state.

```text
SYStem.Mode Attach
Break
Register.view
Data.List
```

Check the following registers.

|Register|Purpose|
|---|---|
|`PC`|Current execution address|
|`SP`|Stack initialization|
|`X30`|Link register / return address|
|`CurrentEL`|Current exception level|
|`ESR_ELx`|Exception cause|
|`FAR_ELx`|Faulting address, when valid|
|`ELR_ELx`|Exception return address|
|`VBAR_ELx`|Exception vector base address|

Using the PC and ELF symbols, identify where execution is stuck.

|PC location|Possible issue|
|---|---|
|Boot ROM|Boot device or image authentication failure|
|SPL|Early initialization failure|
|DDR initialization|DDR training failure|
|Exception handler|Invalid memory access or instruction|
|UART polling loop|Clock, reset or register configuration|
|`relocate_code()`|DDR or relocation issue|

#### Step 4. Verify UART hardware registers

Using JTAG, inspect the memory-mapped peripheral registers.

- UART clock enable.
- Peripheral reset deassertion.
- GPIO pin multiplexing.
- Baud rate divisor.
- UART transmitter enable.
- FIFO status.
- UART base address.
- Peripheral access permissions.

For example, simplified register initialization:

```c
void uart_init(void)
{
    enable_uart_clock();
    deassert_uart_reset();
    configure_uart_pinmux();
    set_baudrate(115200);
    enable_uart_tx();
}
```

#### Step 5. Enable early UART in U-Boot

Normal `printf()` may not work before console initialization.

Enable U-Boot debug UART support.

```text
CONFIG_DEBUG_UART=y
CONFIG_DEBUG_UART_BASE=<UART_BASE>
CONFIG_DEBUG_UART_CLOCK=<UART_CLOCK>
CONFIG_BAUDRATE=115200
```

Select the appropriate SoC-specific debug UART driver as well.

```c
#include <debug_uart.h>

void board_init_f(ulong dummy)
{
    debug_uart_init();

    printascii("Entered board_init_f\n");

    printascii("Before DDR init\n");

    ddr_init();

    printascii("After DDR init\n");
}
```

Debug UART allows early logging before the normal driver model and serial console are available.

#### Step 6. Use GPIO toggling

If UART and JTAG are unavailable, I would use an accessible GPIO pin and monitor it using an oscilloscope or logic analyzer.

```c
gpio_set_value(DEBUG_PIN, 1);

ddr_init();

gpio_set_value(DEBUG_PIN, 0);
```

Assuming GPIO initialization is complete, if the pin goes HIGH but never returns LOW, execution may be stuck inside `ddr_init()`.

#### Step 7. Use SRAM-based debugging

Another effective technique is storing execution markers in a reserved, accessible SRAM location.

```c
#define DEBUG_ADDR (*(volatile uint32_t *)0x0010F000)

DEBUG_ADDR = 0x1111;
clock_init();

DEBUG_ADDR = 0x2222;
uart_init();

DEBUG_ADDR = 0x3333;
ddr_init();

DEBUG_ADDR = 0x4444;
```

Read the SRAM address using Trace32.

|Value|Interpretation|
|---|---|
|`0x1111`|Entered clock initialization|
|`0x2222`|Entered UART initialization|
|`0x3333`|Entered DDR initialization|
|`0x4444`|DDR initialization returned|

The address is illustrative and must be reserved outside the stack, firmware and other active memory regions.

#### Complete debugging flow

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/how-do-you-debug-a-board-when-uart-produces-no-output-1.svg" alt="No UART Output · Check Power, Reset and Connections, Probe UART TX, Signal Present?, Check Baud Rate and Adapter, Connect JTAG / Trace32, CPU Executing?, Check Power, Clock and Reset, Inspect PC and Exception Registers, Check UART Clock and Pinmux, Enable Early Debug UART, GPIO or SRAM Markers"></div>

#### Interview-ready answer (30 seconds)

First, I would verify the power supply, reset, UART connections, voltage levels and baud rate. Then I would probe the TX pin using an oscilloscope to check for transmission. If there is no activity, I would connect Trace32, halt the CPU and inspect the PC, stack pointer and exception registers to identify the failing boot stage. I would then verify UART clock gating, pinmux, reset and baud rate registers. For early boot debugging, I would enable U-Boot debug UART or use GPIO toggling and SRAM-based execution markers.

**Important senior-level point:** Absence of UART output does not necessarily mean the CPU is dead. The processor could be executing normally with an incorrectly configured UART, or it could be stuck before reaching console initialization.
