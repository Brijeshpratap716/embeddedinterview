---
slug: microcontrollers-arm
title: Microcontrollers & ARM Cortex-M
icon: 🔌
level: Intermediate
order: 5
desc: Arm architecture (RISC, Cortex-M vs A vs R, Cortex-A53), the Cortex-M core, NVIC, faults, MPU, TrustZone, caches, clocks, GPIO, timers, ADC/DAC, DMA, low power and debug.
---
Most firmware jobs today mean Arm. These questions test whether you understand the core and the peripherals beyond the vendor HAL, plus the Cortex-A side that matters for Linux and multi-core SoCs (several are based on the topics of Arm's *Operating Systems Foundations* textbook, answered in our own words). Each answer gives the short version first, then the explanation and follow-ups.

### What is the difference between a microcontroller and a microprocessor? {E}
A microcontroller (MCU) typically integrates CPU, program memory, RAM and peripherals for dedicated control tasks. A microprocessor (MPU) generally targets more complex computing and often relies on external DRAM and storage. Modern SoCs blur this distinction.

#### 1. Typical architecture

```text
MCU                        MPU-based system
+-------------------+      +----------------------+
| CPU | Flash | RAM |      | CPU cores | Cache    |
| Timers | UART/SPI |      | MMU | DDR controller |
| GPIO | ADC | DMA  |      +----------+-----------+
+-------------------+                 |
                              External DRAM/storage
```

#### 2. Comparison

| Feature | MCU | MPU-based system |
|---|---|---|
| Memory | Usually substantial on-chip memory | Often external DRAM |
| Software | Bare metal or RTOS common | Linux/Android common |
| Power | Often low-power control | Often higher-performance computing |
| Timing | Often designed for predictable control | Depends on caches, OS and platform |

An STM32 Cortex-M4 can run a motor-control loop directly from flash. An i.MX8 Cortex-A system can run Linux with virtual memory, graphics and multiple processes.

**Interview takeaway:** Choose based on memory, performance, timing, power and software requirements. Integration alone is not a strict distinction: some MPUs contain extensive on-chip peripherals and memory.

### What is the difference between Harvard and von Neumann architecture? {E}
Harvard architecture separates instruction and data storage or access paths. Von Neumann architecture uses a unified instruction/data memory model.

#### 1. Conceptual comparison

```text
Harvard:
Instruction memory <-- instruction bus --> CPU
Data memory        <-- data bus        --> CPU

Von Neumann:
Combined code/data memory <--> shared path <--> CPU
```

Separate paths can allow simultaneous instruction fetch and data access. A shared path may create contention, although real processors use many techniques to improve throughput.

#### 2. Modified Harvard architecture

Many modern Arm cores have separate L1 instruction and data caches but a unified address space and shared lower-level memory. They can fetch instructions and access data concurrently without having strictly separate programmer-visible memory spaces.

#### 3. Firmware example

A Cortex-M implementation may use separate instruction and data bus interfaces while exposing flash and RAM through one address map. An AArch64 application may execute instructions from memory that was previously written as data, subject to execute permissions and required instruction-cache synchronization.

**Interview takeaway:** Distinguish physical bus/cache organization from the programmer-visible memory model. Modern architectures often combine features of both models.

### What is RISC, how does it differ from CISC, and why did Arm succeed? {E}
RISC (Reduced Instruction Set Computer) emphasizes regular instruction encodings and efficient register-based operations. CISC (Complex Instruction Set Computer) supports richer instruction forms, often including operations directly on memory.

#### 1. Example

A64 typically loads operands before arithmetic:

```asm
LDR W0, [X1]
ADD W0, W0, #1
STR W0, [X1]
```

An x86 instruction can express an increment of a memory operand, though the underlying processor may decode it into multiple internal operations.

#### 2. Comparison

| Feature | Typical A64 RISC | Typical x86 CISC |
|---|---|---|
| Encoding | Fixed 32-bit instructions | Variable instruction length |
| Arithmetic | Usually register operands | Register or memory operands |
| Implementation | May be simple or superscalar | Often decoded into internal operations |

Instruction-set design does not by itself determine speed, power or complexity. Modern high-performance processors use sophisticated pipelines regardless of ISA.

#### 3. Why Arm gained adoption

Arm's licensing model, broad silicon partner ecosystem, energy-efficient implementations and scalable profiles helped it become widely used in mobile, embedded and increasingly server systems. The ecosystem and implementation choices matter as much as RISC principles.

**Interview takeaway:** RISC and CISC describe ISA design tendencies, not a universal performance ranking. A64, Thumb and x86 have different encoding and execution characteristics.

### What are the Cortex-M profiles and how do they differ? {E}
Cortex-M is Arm's microcontroller processor family. Different cores implement different M-profile architecture versions and trade performance, cost, security and deterministic control features.

#### 1. Representative cores

| Core | Typical purpose |
|---|---|
| M0/M0+ | Small, low-power control |
| M3 | General-purpose embedded control |
| M4 | DSP-oriented control; optional FPU |
| M7 | Higher performance, often cache and TCM |
| M23 | Small Armv8-M devices with optional security features |
| M33 | General Armv8-M control, optional DSP/FPU and TrustZone |
| M55/M85 | Newer high-performance DSP/ML-oriented M-profile designs |

Exact MPU, FPU, cache, security and debug capabilities depend on the implemented core configuration and SoC.

#### 2. Example selection

A low-cost button controller may need only M0+. A motor-control design may benefit from M4 DSP instructions. A signal-processing or ML workload may need a more capable core and accelerator.

#### 3. Common characteristics

Cortex-M uses Thumb instruction encodings, an NVIC-based exception model, and hardware exception stacking. It commonly runs bare-metal firmware or an RTOS.

**Interview takeaway:** Cortex-M is a processor family, not a single set of optional peripherals. Confirm capabilities from the actual core and device reference manuals.

### What are the differences between Cortex-M, Cortex-R and Cortex-A, and why can't a Cortex-M0+ run Linux? {M}
Cortex-A targets application computing, Cortex-R targets real-time and safety-oriented processing, and Cortex-M targets microcontrollers.

| Profile | Typical use | Memory protection / translation |
|---|---|---|
| Cortex-A | Linux, Android, application workloads | MMU common |
| Cortex-R | Storage, automotive, deterministic control | MPU or MMU depending on core |
| Cortex-M | Bare metal, RTOS, low-power control | MPU on supported implementations |

#### 1. Why ordinary Linux needs more than Cortex-M0+

Conventional Linux distributions expect features such as virtual memory, protected processes, sufficient RAM, a supported architecture/exception model and platform drivers. Cortex-M0+ has no full virtual-memory MMU and is designed around a different exception and memory model. Typical M0+ devices also have very limited RAM.

Linux has no-MMU configurations on supported architectures/platforms, so absence of an MMU alone does not make all Linux variants impossible. It does not mean an arbitrary Cortex-M0+ can boot standard Linux.

#### 2. Practical examples

- Cortex-A53: embedded Linux and Android.
- Cortex-R: timing-sensitive storage or control processing.
- Cortex-M4: sensor acquisition, motor control or RTOS tasks.

**Interview takeaway:** Select a profile based on workload and timing requirements. Don't equate all Cortex-M cores or all Cortex-R cores with one memory-protection configuration.

### What are the Cortex-M core registers? {M}
Cortex-M exposes general-purpose registers, stack pointers, program control registers and exception-mask registers.

#### 1. Core register groups

| Register | Purpose |
|---|---|
| R0–R12 | General-purpose values and addresses |
| R13 (SP) | Current stack pointer |
| R14 (LR) | Link register / exception-return information |
| R15 (PC) | Program counter |
| xPSR | Application flags, exception number and execution state |
| MSP / PSP | Main and Process Stack Pointer |
| CONTROL | Thread privilege and stack selection, as supported |
| PRIMASK / BASEPRI / FAULTMASK | Exception masking, depending on core |

#### 2. Function-call example

```asm
MOVS R0, #5
MOVS R1, #7
BL   add
// R0 contains result
```

AAPCS32 commonly uses R0–R3 for initial integer arguments and R0 for a simple integer return. Callee-saved registers must be preserved according to the ABI.

#### 3. Exception behavior

On standard Cortex-M exception entry, hardware stacks R0–R3, R12, LR, PC and xPSR, with additional state possible. The handler uses LR's EXC_RETURN encoding to initiate architectural exception return.

**Interview takeaway:** R0–R12 hold untyped bits; the instruction determines whether they represent data or addresses. Optional registers and features vary between Cortex-M cores.

### Explain STM32 startup file in brief {M}

#### STM32 Startup File

The STM32 startup file (`startup_stm32xxxx.s`) is usually written in assembly and contains the initial code executed by the ARM Cortex-M processor after reset.

Its main purpose is to initialize the execution environment before calling `main()`.

#### 1. Startup sequence

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 330" role="img" aria-label="Power ON / Reset then Load MSP from vector table then Execute Reset_Handler then Initialize .data and .bss sections then SystemInit() / C runtime initialization then main()" style="display:block;width:100%;height:auto"><rect x="20" y="3" width="300" height="37" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="25.5" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Power ON / Reset</text><path d="M170 40 v17 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="20" y="60" width="300" height="37" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="82.5" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Load MSP from vector table</text><path d="M170 97 v17 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="20" y="117" width="300" height="37" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="139.5" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Execute Reset_Handler</text><path d="M170 154 v17 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="20" y="174" width="300" height="37" rx="6" fill="#d97706" fill-opacity=".13" stroke="#d97706"/><text x="170" y="196.5" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Initialize .data and .bss sections</text><path d="M170 211 v17 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="20" y="231" width="300" height="37" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="170" y="253.5" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">SystemInit() / C runtime initialization</text><path d="M170 268 v17 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="20" y="288" width="300" height="37" rx="6" fill="#18865d" fill-opacity=".13" stroke="#18865d"/><text x="170" y="310.5" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">main()</text></svg></div>

The exact order of `SystemInit()` and memory initialization can vary depending on the startup file and toolchain.

#### 2. Main components

| Component | Purpose |
|---|---|
| Vector table | Contains initial stack pointer and exception/interrupt handler addresses |
| Reset_Handler | Executes immediately after reset |
| `.data` initialization | Copies initialized global and static variables from Flash to RAM |
| `.bss` initialization | Initializes uninitialized global and static variables to zero |
| SystemInit() | Performs early system initialization |
| Default_Handler | Handles interrupts without a defined handler |
| `__libc_init_array()` | Initializes C/C++ runtime, including constructors |

#### 3. Interrupt vector table

```asm
.word _estack
.word Reset_Handler
.word NMI_Handler
.word HardFault_Handler
.word MemManage_Handler
.word BusFault_Handler
.word UsageFault_Handler
```

- First entry: Initial Main Stack Pointer (MSP).
- Second entry: Address of `Reset_Handler`.
- Remaining entries: Exception and interrupt handler addresses.

The processor automatically loads the MSP and reset handler address upon reset.

#### 4. Why initialize `.data` and `.bss`?

```c
int a = 10;       // .data
int b;            // .bss
const int c = 20; // typically .rodata
```

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 160" role="img" aria-label="Flash and RAM memory initialization" style="display:block;width:100%;height:auto"><text x="66" y="18" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Flash</text><text x="264" y="18" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">RAM</text><rect x="8" y="28" width="116" height="43" rx="4" fill="#3b82f6" fill-opacity=".13" stroke="#3b82f6"/><text x="66" y="54" font-size="12" font-weight="normal" text-anchor="middle" fill="currentColor">.data (a = 10)</text><rect x="8" y="80" width="116" height="43" rx="4" fill="#3b82f6" fill-opacity=".13" stroke="#3b82f6"/><text x="66" y="106" font-size="12" font-weight="normal" text-anchor="middle" fill="currentColor">.rodata (c = 20)</text><rect x="206" y="28" width="116" height="43" rx="4" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="264" y="54" font-size="12" font-weight="normal" text-anchor="middle" fill="currentColor">.data (a = 10)</text><rect x="206" y="80" width="116" height="43" rx="4" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="264" y="106" font-size="12" font-weight="normal" text-anchor="middle" fill="currentColor">.bss (b = 0)</text><path d="M126 50 H201 l-7 -4 m7 4 l-7 4" fill="none" stroke="#3b82f6" stroke-width="1.8"/><text x="165" y="43" font-size="10" font-weight="normal" text-anchor="middle" fill="currentColor">Copy</text><text x="264" y="141" font-size="10" font-weight="normal" text-anchor="middle" fill="currentColor">Zero initialization</text></svg></div>

#### 5. Startup file vs linker script

- **Startup file:** Performs memory initialization and transfers control to `main()`.
- **Linker script (`.ld`):** Defines Flash and RAM memory layout, section addresses, stack location and symbols used by the startup file.

#### 6. Weak interrupt handlers

```asm
.weak USART1_IRQHandler
.thumb_set USART1_IRQHandler, Default_Handler
```

The weak handler can be overridden by defining your own interrupt handler in C:

```c
void USART1_IRQHandler(void)
{
    // Handle UART interrupt
}
```

**Interview answer:** The STM32 startup file defines the interrupt vector table, provides the reset handler, initializes RAM sections and the runtime environment, and finally transfers execution to `main()`.

### Write STM32 startup file code with explanation {M}

#### STM32 Startup File with Code and Explanation

Let's take the **STM32F411 (ARM Cortex-M4)** using the GNU ARM GCC toolchain.

The startup file performs four major operations:

1. Defines the interrupt vector table.
2. Copies the `.data` section from Flash to RAM.
3. Initializes the `.bss` section to zero.
4. Initializes the system and calls `main()`.

#### 1. Startup execution flow

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 390" role="img" aria-label="Power ON / Reset then MSP = Vector Table[0] then PC = Vector Table[1] then Reset_Handler() then Copy .data: Flash → RAM then Initialize .bss = 0 then SystemInit() then __libc_init_array() then main()" style="display:block;width:100%;height:auto"><rect x="50" y="3" width="240" height="30" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="22" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Power ON / Reset</text><path d="M170 33 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="46" width="240" height="30" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="65" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">MSP = Vector Table[0]</text><path d="M170 76 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="89" width="240" height="30" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="108" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">PC = Vector Table[1]</text><path d="M170 119 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="132" width="240" height="30" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="170" y="151" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Reset_Handler()</text><path d="M170 162 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="175" width="240" height="30" rx="6" fill="#d97706" fill-opacity=".13" stroke="#d97706"/><text x="170" y="194" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Copy .data: Flash → RAM</text><path d="M170 205 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="218" width="240" height="30" rx="6" fill="#d97706" fill-opacity=".13" stroke="#d97706"/><text x="170" y="237" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Initialize .bss = 0</text><path d="M170 248 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="261" width="240" height="30" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="170" y="280" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">SystemInit()</text><path d="M170 291 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="304" width="240" height="30" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="170" y="323" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">__libc_init_array()</text><path d="M170 334 v10 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="50" y="347" width="240" height="30" rx="6" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="170" y="366" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">main()</text></svg></div>

#### 2. Startup file code

`startup_stm32f411.s`

Below is a simplified educational startup file supporting the core exceptions and providing USART2 as an example peripheral interrupt.

```asm
.syntax unified
.cpu cortex-m4
.thumb

.global Reset_Handler
.global g_pfnVectors

.extern SystemInit
.extern __libc_init_array
.extern main

/* =====================================
 * 1. Interrupt Vector Table
 * ===================================== */

.section .isr_vector, "a", %progbits
.balign 512

g_pfnVectors:
    .word _estack
    .word Reset_Handler
    .word NMI_Handler
    .word HardFault_Handler
    .word MemManage_Handler
    .word BusFault_Handler
    .word UsageFault_Handler

    .word 0, 0, 0, 0

    .word SVC_Handler
    .word DebugMon_Handler
    .word 0
    .word PendSV_Handler
    .word SysTick_Handler

    /* External IRQs 0-37 */
    .rept 38
        .word Default_Handler
    .endr

    /* External IRQ 38 */
    .word USART2_IRQHandler

    /* External IRQs 39-85 */
    .rept 47
        .word Default_Handler
    .endr

/* =====================================
 * 2. Reset Handler
 * ===================================== */

.section .text.Reset_Handler, "ax"
.thumb_func
Reset_Handler:

    /* Copy .data from Flash to RAM */

    ldr r0, =_sidata
    ldr r1, =_sdata
    ldr r2, =_edata

copy_data:
    cmp r1, r2
    bhs init_bss

    ldrb r3, [r0], #1
    strb r3, [r1], #1

    b copy_data

    /* Initialize .bss to zero */

init_bss:
    ldr r0, =_sbss
    ldr r1, =_ebss
    movs r2, #0

clear_bss:
    cmp r0, r1
    bhs system_init

    strb r2, [r0], #1
    b clear_bss

    /* System and runtime initialization */

system_init:
    bl SystemInit
    bl __libc_init_array

    /* Call application */

    bl main

    /* If main returns, stay here */

stop:
    b stop

/* =====================================
 * 3. Default Interrupt Handler
 * ===================================== */

.section .text.Default_Handler, "ax"
.thumb_func
Default_Handler:
    b Default_Handler

/* =====================================
 * 4. Weak Interrupt Handlers
 * ===================================== */

.macro weak_handler name
    .weak \name
    .thumb_set \name, Default_Handler
.endm

weak_handler NMI_Handler
weak_handler HardFault_Handler
weak_handler MemManage_Handler
weak_handler BusFault_Handler
weak_handler UsageFault_Handler
weak_handler SVC_Handler
weak_handler DebugMon_Handler
weak_handler PendSV_Handler
weak_handler SysTick_Handler
weak_handler USART2_IRQHandler
```

#### 3. Code explanation

##### A. Interrupt vector table

```asm
.word _estack
.word Reset_Handler
.word NMI_Handler
.word HardFault_Handler
```

When the processor comes out of reset, hardware automatically loads the first vector into the MSP and obtains the reset handler address from the second vector. [Arm reference](https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/decoding-the-startup-file-for-arm-cortex-m4)

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 205" role="img" aria-label="Vector table loads MSP and PC" style="display:block;width:100%;height:auto"><text x="90" y="14" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Vector table</text><rect x="2" y="25" width="182" height="34" rx="0" fill="#3b82f6" fill-opacity=".13" stroke="#3b82f6"/><text x="9" y="46" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">0x00000000</text><text x="81" y="46" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">_estack</text><rect x="2" y="59" width="182" height="34" rx="0" fill="#3b82f6" fill-opacity=".13" stroke="#3b82f6"/><text x="9" y="80" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">0x00000004</text><text x="81" y="80" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">Reset_Handler</text><rect x="2" y="93" width="182" height="34" rx="0" fill="#94a3b8" fill-opacity=".13" stroke="#94a3b8"/><text x="9" y="114" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">0x00000008</text><text x="81" y="114" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">NMI_Handler</text><rect x="2" y="127" width="182" height="34" rx="0" fill="#94a3b8" fill-opacity=".13" stroke="#94a3b8"/><text x="9" y="148" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">0x0000000C</text><text x="81" y="148" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">HardFault_Handler</text><rect x="2" y="161" width="182" height="34" rx="0" fill="#94a3b8" fill-opacity=".13" stroke="#94a3b8"/><text x="9" y="182" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">...</text><text x="81" y="182" font-size="10" font-weight="normal" text-anchor="start" fill="currentColor">...</text><path d="M184 42 H249 l-5 -4 m5 4 l-5 4" fill="none" stroke="#2563eb" stroke-width="1.5"/><rect x="252" y="28" width="90" height="28" rx="4" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="297" y="46" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">MSP</text><path d="M184 76 H249 l-5 -4 m5 4 l-5 4" fill="none" stroke="#2563eb" stroke-width="1.5"/><rect x="252" y="62" width="90" height="28" rx="4" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="297" y="80" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">PC</text></svg></div>

For normal STM32 Flash boot, Flash starts at `0x08000000` and is aliased to `0x00000000` at reset.

**Important:** The processor sets MSP automatically. Software does not need to initialize it again during a normal hardware reset.

##### B. Copy `.data` section

Consider:

```c
int count = 10;
```

The initial value is stored in Flash, but the variable must reside in RAM because it is writable.

```asm
ldr r0, =_sidata   /* Flash source */
ldr r1, =_sdata    /* RAM destination */
ldr r2, =_edata    /* RAM end address */
```

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 130" role="img" aria-label="Copy initial data from Flash to RAM" style="display:block;width:100%;height:auto"><text x="62" y="16" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Flash</text><text x="275" y="16" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">RAM</text><rect x="5" y="31" width="115" height="70" rx="4" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="62" y="51" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">_sidata</text><text x="62" y="78" font-size="14" font-weight="normal" text-anchor="middle" fill="currentColor">10</text><rect x="218" y="31" width="115" height="70" rx="4" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="275" y="51" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">_sdata</text><text x="275" y="78" font-size="14" font-weight="normal" text-anchor="middle" fill="currentColor">count = 10</text><path d="M122 66 H214 l-7 -5 m7 5 l-7 5" fill="none" stroke="#2563eb" stroke-width="2"/><text x="168" y="55" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Copy</text></svg></div>

The following instructions copy one byte at a time and increment the source and destination addresses.

```asm
ldrb r3, [r0], #1
strb r3, [r1], #1
```

Equivalent C code:

```c
while (dest < end)
{
    *dest++ = *src++;
}
```

##### C. Initialize `.bss` section

Consider:

```c
int counter;
static int status;
```

These variables must be initialized to zero before `main()` executes.

```asm
ldr r0, =_sbss
ldr r1, =_ebss
movs r2, #0

clear_bss:
    cmp r0, r1
    bhs system_init
    strb r2, [r0], #1
    b clear_bss
```

Equivalent C code:

```c
while (bss_start < bss_end)
{
    *bss_start++ = 0;
}
```

The initial zero values do not need to occupy storage in the Flash image.

##### D. System initialization

```asm
bl SystemInit
```

`SystemInit()` is generally defined in `system_stm32f4xx.c`.

Depending on its implementation, it handles:

- FPU initialization.
- Early clock configuration.
- Vector table relocation.
- External memory initialization, where applicable.

In STM32Cube projects, application-specific clock configuration is commonly performed later by `SystemClock_Config()`.

##### E. C/C++ runtime initialization

```asm
bl __libc_init_array
```

This executes runtime initialization functions, including C++ global object constructors, before entering `main()`.

##### F. Call main

```asm
bl main
```

`BL` means Branch with Link. It stores the return address in the LR register and transfers execution to `main()`.

#### 4. How interrupt handlers work

The startup file declares handlers as weak symbols.

```asm
.weak USART2_IRQHandler
.thumb_set USART2_IRQHandler, Default_Handler
```

If you define the same handler in your application:

```c
void USART2_IRQHandler(void)
{
    // Handle USART2 interrupt
}
```

The linker selects your strong definition instead of the weak definition.

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" role="img" aria-label="USART2 Interrupt then NVIC then Interrupt Vector Table then USART2_IRQHandler()" style="display:block;width:100%;height:auto"><rect x="40" y="3" width="240" height="32" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="160" y="23" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">USART2 Interrupt</text><path d="M160 35 v13 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="40" y="51" width="240" height="32" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="160" y="71" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">NVIC</text><path d="M160 83 v13 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="40" y="99" width="240" height="32" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="160" y="119" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">Interrupt Vector Table</text><path d="M160 131 v13 m-4 -4 l4 4 4 -4" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="40" y="147" width="240" height="32" rx="6" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="160" y="167" font-size="12" font-weight="500" text-anchor="middle" fill="currentColor">USART2_IRQHandler()</text></svg></div>

#### 5. Where do `_sdata`, `_estack` and other symbols come from?

These symbols are defined in the **linker script (`.ld`)**, not in the startup file.

| Symbol | Meaning |
|---|---|
| `_estack` | Initial stack top address |
| `_sidata` | Load address of `.data` in Flash |
| `_sdata` | Start of `.data` in RAM |
| `_edata` | End of `.data` in RAM |
| `_sbss` | Start of `.bss` in RAM |
| `_ebss` | End of `.bss` in RAM |

Example linker script fragment:

```ld
_estack = ORIGIN(RAM) + LENGTH(RAM);

SECTIONS
{
    .isr_vector :
    {
        KEEP(*(.isr_vector))
    } > FLASH

    .data :
    {
        _sdata = .;
        *(.data*)
        _edata = .;
    } > RAM AT> FLASH

    .bss (NOLOAD) :
    {
        _sbss = .;
        *(.bss*)
        *(COMMON)
        _ebss = .;
    } > RAM
}
```

#### 6. Important interview questions

| Question | Answer |
|---|---|
| Who initializes MSP? | Processor hardware |
| Who calls `Reset_Handler`? | Processor hardware using the reset vector |
| Who calls `main()`? | Startup code |
| Who initializes global variables? | Startup code and runtime |
| Where is the vector table located? | Normally at the beginning of application Flash |
| Who decides memory layout? | Linker script |
| Can the vector table be relocated? | Yes, using the SCB VTOR register on Cortex-M4 |
| Can startup code be written in C? | Yes, with appropriate compiler and runtime precautions |
| What happens if an interrupt handler is not defined? | Typically, `Default_Handler` executes |

**Note:** This is an educational implementation, not a hardware-tested production startup file. I have intentionally simplified the peripheral interrupt table and linker script. For a production STM32F411 project, use the complete device-specific vector table from the [official STMicroelectronics startup file](https://github.com/STMicroelectronics/STM32CubeF4/blob/master/Projects/STM32F411RE-Nucleo/Examples_LL/TIM/TIM_OnePulse/STM32CubeIDE/Example/Startup/startup_stm32f411retx.s).

### Explain linker script in brief for STM32 {M}

#### STM32 Linker Script

A linker script (`.ld`) defines how the program's code, global variables, stack and heap are arranged in the microcontroller's Flash and RAM.

It also provides memory address symbols used by the startup file.

#### 1. STM32F411 Memory Layout

For an STM32F411xE with 512 KB Flash and 128 KB RAM:

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 280" role="img" aria-label="Illustrative STM32F411 Flash and RAM memory layout" style="display:block;width:100%;height:auto"><text x="84" y="14" font-size="13" font-weight="bold" text-anchor="middle" fill="currentColor">Flash (512 KB)</text><text x="258" y="14" font-size="13" font-weight="bold" text-anchor="middle" fill="currentColor">RAM (128 KB)</text><text x="84" y="33" font-size="10" font-weight="normal" text-anchor="middle" fill="currentColor">0x08000000</text><text x="258" y="33" font-size="10" font-weight="normal" text-anchor="middle" fill="currentColor">0x20000000</text><rect x="7" y="42" width="154" height="35" rx="0" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="84" y="63.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">.isr_vector</text><rect x="7" y="77" width="154" height="80" rx="0" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><text x="84" y="121" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">.text (Code)</text><rect x="7" y="157" width="154" height="45" rx="0" fill="#7c3aed" fill-opacity=".13" stroke="#7c3aed"/><text x="84" y="183.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">.rodata</text><rect x="7" y="202" width="154" height="40" rx="0" fill="#d97706" fill-opacity=".13" stroke="#d97706"/><text x="84" y="226" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">.data (Initial values)</text><rect x="181" y="42" width="153" height="40" rx="0" fill="#d97706" fill-opacity=".13" stroke="#d97706"/><text x="257" y="66" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">.data</text><rect x="181" y="82" width="153" height="40" rx="0" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="257" y="106" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">.bss</text><rect x="181" y="122" width="153" height="40" rx="0" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="257" y="146" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Heap ↓</text><rect x="181" y="162" width="153" height="40" rx="0" fill="#94a3b8" fill-opacity=".13" stroke="#94a3b8"/><text x="257" y="186" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Free RAM</text><rect x="181" y="202" width="153" height="40" rx="0" fill="#dc2626" fill-opacity=".13" stroke="#dc2626"/><text x="257" y="226" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Stack ↑</text><text x="84" y="259" font-size="10" font-weight="normal" text-anchor="middle" fill="currentColor">0x0807FFFF</text><text x="258" y="259" font-size="10" font-weight="normal" text-anchor="middle" fill="currentColor">0x2001FFFF</text><text x="170" y="277" font-size="10" font-weight="normal" text-anchor="middle" fill="#64748b">Addresses increase from top to bottom</text></svg></div>

#### 2. Linker script code

`STM32F411_FLASH.ld`

```ld
ENTRY(Reset_Handler)

/* Define physical memory */

MEMORY
{
    FLASH (rx)  : ORIGIN = 0x08000000, LENGTH = 512K
    RAM   (rwx) : ORIGIN = 0x20000000, LENGTH = 128K
}

/* Initial stack pointer */

_estack = ORIGIN(RAM) + LENGTH(RAM);

SECTIONS
{
    /* Interrupt vector table */
    .isr_vector :
    {
        KEEP(*(.isr_vector))
    } > FLASH

    /* Executable code */
    .text :
    {
        *(.text*)
        *(.rodata*)
    } > FLASH

    /* Initialized global variables */
    .data :
    {
        _sdata = .;
        *(.data*)
        _edata = .;
    } > RAM AT> FLASH

    _sidata = LOADADDR(.data);

    /* Zero-initialized global variables */
    .bss (NOLOAD) :
    {
        _sbss = .;
        *(.bss*)
        *(COMMON)
        _ebss = .;
    } > RAM
}
```

#### 3. Understanding each section

| Section | Memory | Example |
|---|---|---|
| `.isr_vector` | Flash | Interrupt handler addresses |
| `.text` | Flash | Executable instructions |
| `.rodata` | Flash | Read-only constants |
| `.data` | RAM, initial values in Flash | `int x = 10;` |
| `.bss` | RAM | `int x;` |
| Heap | RAM | `malloc()` allocations |
| Stack | RAM | Local variables, function calls |

#### 4. Important linker script keywords

##### MEMORY

Defines the physical memory regions, their starting addresses and sizes.

##### SECTIONS

Defines where the input sections from compiled object files are placed.

##### KEEP()

```ld
KEEP(*(.isr_vector))
```

Prevents the linker from removing the interrupt vector table during unused-section elimination.

##### AT>

```ld
.data : { ... } > RAM AT> FLASH
```

Defines two different addresses:

- **VMA (Virtual Memory Address):** RAM address where the variable is accessed during execution.
- **LMA (Load Memory Address):** Flash address where its initial value is stored.

##### Dot operator (.)

```ld
_sdata = .;
```

Represents the current linker location counter.

##### LOADADDR()

```ld
_sidata = LOADADDR(.data);
```

Returns the Flash load address of the `.data` section.

#### 5. How the linker script and startup file work together

<div style="max-width:550px;margin:1rem auto;border:1px solid #94a3b8;border-radius:8px;padding:12px"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 180" role="img" aria-label="Linker script provides initialization symbols to the startup file" style="display:block;width:100%;height:auto"><rect x="4" y="12" width="145" height="146" rx="6" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><rect x="191" y="12" width="145" height="146" rx="6" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/><text x="76" y="33" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Linker Script</text><text x="263" y="33" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Startup File</text><text x="76" y="60" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">_estack</text><path d="M150 56 H188 l-5 -4 m5 4 l-5 4" fill="none" stroke="currentColor" stroke-width="1.3"/><text x="263" y="60" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Initial MSP</text><text x="76" y="87" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">_sidata</text><path d="M150 83 H188 l-5 -4 m5 4 l-5 4" fill="none" stroke="currentColor" stroke-width="1.3"/><text x="263" y="87" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Flash source</text><text x="76" y="114" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">_sdata, _edata</text><path d="M150 110 H188 l-5 -4 m5 4 l-5 4" fill="none" stroke="currentColor" stroke-width="1.3"/><text x="263" y="114" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Copy .data</text><text x="76" y="141" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">_sbss, _ebss</text><path d="M150 137 H188 l-5 -4 m5 4 l-5 4" fill="none" stroke="currentColor" stroke-width="1.3"/><text x="263" y="141" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Clear .bss</text></svg></div>

The linker script **defines the addresses**, and the startup file **uses those addresses to initialize memory**.

#### 6. Important interview questions

- **What happens if Flash or RAM overflows?** The linker generally reports a memory-region overflow error for statically allocated sections.
- **Who decides the address of `main()`?** The linker.
- **Does the linker script execute at runtime?** No, it is processed during the linking stage.
- **Where can you verify the memory allocation?** The generated `.map` file.
- **Which file contains the linked sections and symbols?** The `.elf` file.

**Note:** This is a simplified linker script for learning. A production STM32 linker script also includes alignment, heap and stack reservation, ARM exception tables and C/C++ runtime initialization sections.


### What are MSP and PSP and why are there two stack pointers? {M}
Cortex-M provides two stack pointers: the Main Stack Pointer (MSP) and the Process Stack Pointer (PSP). They allow firmware or an RTOS to separate handler stack usage from thread stack usage.

#### 1. Execution modes

| Mode | Stack selection |
|---|---|
| Reset / initial Thread mode | Normally MSP |
| Thread mode | MSP or PSP, selected by CONTROL.SPSEL |
| Handler mode | MSP |

#### 2. RTOS example

```text
Task A --> PSP points to task A stack
Task B --> PSP points to task B stack
Interrupt handlers --> MSP points to handler stack
```

When an interrupt occurs during a task using PSP, hardware saves the task's basic exception frame on the interrupted stack (PSP). The handler itself then executes using MSP. The scheduler may save remaining context and select another task's PSP.

#### 3. Why separate stacks?

Each task can have its own bounded stack while interrupt handlers share a separate main stack. This helps context switching and resource accounting. Correct sizing must include hardware exception stacking and possible floating-point state.

#### 4. CMSIS inspection

```c
uint32_t msp = __get_MSP();
uint32_t psp = __get_PSP();
```

These intrinsics read the respective stack pointers on supporting targets.

**Interview takeaway:** MSP is used in Handler mode; PSP is commonly used by RTOS tasks. Exception entry stacks onto the interrupted context's selected stack, not always MSP.

### What happens in hardware when an exception is taken on Cortex-M? {M}
When Cortex-M accepts an exception, hardware saves part of the interrupted context and fetches the handler address from the vector table. This reduces the amount of software required for interrupt entry.

#### 1. Basic exception stack frame

<div style="max-width:580px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 219" width="100%" role="img" aria-label="Basic Cortex-M exception frame, xPSR at high address and R0 at stack pointer">
<rect x="100" y="8" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="24" font-size="12" text-anchor="middle" fill="currentColor">xPSR</text><rect x="100" y="33" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="49" font-size="12" text-anchor="middle" fill="currentColor">PC</text><rect x="100" y="58" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="74" font-size="12" text-anchor="middle" fill="currentColor">LR</text><rect x="100" y="83" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="99" font-size="12" text-anchor="middle" fill="currentColor">R12</text><rect x="100" y="108" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="124" font-size="12" text-anchor="middle" fill="currentColor">R3</text><rect x="100" y="133" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="149" font-size="12" text-anchor="middle" fill="currentColor">R2</text><rect x="100" y="158" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="174" font-size="12" text-anchor="middle" fill="currentColor">R1</text><rect x="100" y="183" width="140" height="25" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="199" font-size="12" text-anchor="middle" fill="currentColor">R0</text><text x="90" y="20" font-size="10" text-anchor="end" fill="currentColor">High address</text><text x="90" y="198" font-size="10" text-anchor="end" fill="currentColor">SP →</text><path d="M258 10 V200 m-4-5 4 5 4-5" stroke="currentColor" fill="none"/><text x="265" y="106" font-size="10" fill="currentColor">Growth</text></svg></div>

The basic frame is eight words. Alignment padding, floating-point state and security extensions can add information.

#### 2. Entry sequence

1. Exception priority and masking determine acceptance.
2. Hardware saves the basic frame on the current selected stack.
3. It obtains the handler address from the vector table and sets exception state.
4. Handler mode executes using MSP; LR contains EXC_RETURN.
5. Exception return restores the saved context according to EXC_RETURN.

Software saves other registers when necessary, for example during an RTOS context switch.

**Interview takeaway:** Cortex-M hardware stacks a basic context automatically, not every register. EXC_RETURN encodes the return mode and stack/frame information.

### What is the NVIC? {E}
NVIC stands for Nested Vectored Interrupt Controller. It is part of the Cortex-M interrupt subsystem and controls external interrupt enabling, pending state, prioritization and delivery.

#### 1. Interrupt flow

```text
Peripheral event --> IRQ pending in NVIC
                    |
               Priority / mask check
                    |
               Cortex-M exception entry
                    |
               ISR services peripheral
```

Multiple interrupts may be pending simultaneously. The processor can preempt a lower-priority handler when a higher-urgency interrupt becomes eligible.

#### 2. CMSIS configuration example

```c
NVIC_SetPriority(USART1_IRQn, 3);
NVIC_ClearPendingIRQ(USART1_IRQn);
NVIC_EnableIRQ(USART1_IRQn);
```

Configure and clear the peripheral's interrupt condition separately before enabling the source as appropriate. Clearing NVIC pending does not necessarily clear the device's own interrupt flag.

#### 3. Priority convention

Lower numerical priority means higher urgency. Only a target-specific number of priority bits are implemented. Priority grouping, when supported, determines the preemption/subpriority split.

**Interview takeaway:** NVIC controls processor interrupt delivery, not peripheral event generation. Configure both the device and interrupt controller correctly.

#### 4. Main NVIC registers and interrupt states

| Register | Purpose |
|---|---|
| ISER / ICER | Enable / disable external IRQs |
| ISPR / ICPR | Set / clear pending IRQs |
| IABR (where implemented) | Read active status |
| IPR | Set configurable IRQ priorities |

An IRQ can be inactive, pending, active, or active and pending. An interrupt cannot preempt itself; a new request can become pending during the ISR, but pending state is not an event counter.

#### 5. Complete interrupt handling sequence

```text
Peripheral event -> NVIC pending -> priority/mask arbitration
 -> CPU stacks R0-R3, R12, LR, PC, xPSR
 -> CPU fetches handler from vector table
 -> Handler mode / ISR -> acknowledge peripheral
 -> exception return / restore context (or tail-chain)
```

The CPU performs exception entry, vector fetch and context restoration; NVIC arbitrates IRQs. Tail-chaining skips unnecessary unstacking and restacking when another eligible exception follows. Higher preemption priority can interrupt an active lower-priority handler.

Cortex-M3/M4 can support up to 240 external IRQs, but the actual count varies by implementation and other Cortex-M cores have different limits. Vector slot 0 is the initial MSP, not a system interrupt. Reset is a special exception; SysTick and SCB are separate core-system components, and not all system exceptions are enabled using NVIC_EnableIRQ().

Reference: [Arm CMSIS NVIC documentation](https://arm-software.github.io/CMSIS_6/latest/Core/group__NVIC__gr.html).

### What are tail-chaining and late arrival? {H}
Tail-chaining and late arrival are Cortex-M exception mechanisms that reduce interrupt handling overhead.

#### 1. Tail-chaining

Without tail-chaining, finishing one ISR before accepting a pending interrupt could require restoring the original context and immediately stacking it again.

```text
Ordinary transition:
ISR A -> unstack -> stack -> ISR B

Tail-chained transition:
ISR A -> ISR B (reuse existing stacked context)
```

If another eligible exception can be serviced at exception return, hardware can transition directly without unnecessary stack-frame restoration and recreation.

#### 2. Late arrival

If a higher-urgency interrupt arrives while hardware is entering a lower-urgency exception, the processor may service the higher-urgency interrupt first. The lower-priority request remains pending for later service, subject to the architectural rules.

#### 3. Why useful?

Both mechanisms reduce unnecessary entry/exit overhead and improve interrupt responsiveness. Exact cycle counts depend on the core, memory wait states, bus conditions and exception configuration; they are not universal.

**Interview takeaway:** Tail-chaining optimizes ISR-to-ISR transitions. Late arrival allows a higher-priority request to take precedence during exception entry.

### How do interrupt priorities work on Cortex-M? Lower number means? {M}
On Cortex-M, a lower numerical interrupt-priority value represents higher urgency. Priority determines which eligible interrupt is serviced first and which handlers can preempt others.

#### 1. Example

| Interrupt | Configured priority | Urgency |
|---|---:|---|
| Timer | 1 | Highest of these |
| UART | 3 | Medium |
| GPIO | 5 | Lowest of these |

If GPIO is running and Timer becomes pending, Timer can preempt it if their preemption priorities differ and masking permits it.

#### 2. Priority grouping

On implementations supporting priority grouping, priority bits may be split into preemption priority and subpriority. Preemption priority determines nesting; subpriority helps select between pending exceptions that have equal preemption priority.

#### 3. CMSIS usage

```c
NVIC_SetPriority(TIM2_IRQn, 1);
NVIC_SetPriority(USART1_IRQn, 3);
NVIC_EnableIRQ(TIM2_IRQn);
NVIC_EnableIRQ(USART1_IRQn);
```

These values assume the device implements enough priority levels. CMSIS handles the priority-bit positioning; do not manually shift values passed to NVIC_SetPriority.

#### 4. RTOS requirement

FreeRTOS ports may prohibit high-urgency interrupts from using RTOS APIs above a configured syscall priority threshold. Follow the port's priority encoding and configuration rules.

**Interview takeaway:** Lower number means higher urgency, but preemption grouping, interrupt masks and RTOS constraints determine whether an interrupt can actually preempt another.

### What is the difference between PRIMASK, FAULTMASK and BASEPRI? {H}
PRIMASK, BASEPRI and FAULTMASK are Cortex-M special registers that control exception masking. Their availability varies by architecture; BASEPRI and FAULTMASK are absent on Cortex-M0/M0+.

| Register | Effect |
|---|---|
| PRIMASK = 1 | Masks configurable-priority exceptions |
| BASEPRI nonzero | Masks configurable exceptions at or below the specified urgency threshold |
| FAULTMASK = 1 | Masks all exceptions except NMI |

NMI and HardFault are not masked by PRIMASK or BASEPRI. BASEPRI = 0 disables BASEPRI-based masking.

#### 1. PRIMASK example

```c
uint32_t saved = __get_PRIMASK();
__disable_irq();
// Short shared-state update
__set_PRIMASK(saved);
```

This restores the prior state rather than enabling interrupts unconditionally.

#### 2. BASEPRI use

An RTOS may mask lower-urgency interrupts while allowing time-critical higher-urgency interrupts to execute. The hardware threshold uses the implemented priority field encoding, not necessarily the unshifted logical number passed to NVIC_SetPriority.

#### 3. FAULTMASK use

FAULTMASK is a specialized mechanism for carefully controlled fault-handling or recovery paths. It is not an ordinary critical-section mechanism and can prevent normal fault handling.

**Interview takeaway:** PRIMASK masks most configurable interrupts, BASEPRI selectively masks by urgency, and FAULTMASK masks nearly all exceptions. Use the platform's established synchronization APIs.

### What causes a HardFault and how do you debug one? {M}
HardFault is a Cortex-M exception that can indicate an escalation of another fault or a processor fault that cannot be handled by an enabled configurable fault handler.

#### 1. Common causes

- Invalid or forbidden memory access.
- Invalid instruction, execution state or exception return.
- Fault during exception entry or stacking.
- Stack corruption or invalid function pointer.
- Escalated MemManage, BusFault or UsageFault, where supported.

#### 2. Debugging workflow

1. Halt in HardFault_Handler using a debugger.
2. Determine which stack and frame type EXC_RETURN describes.
3. Inspect the saved PC, LR and xPSR.
4. Examine HFSR and, where implemented, CFSR and valid fault address registers.
5. Resolve the faulting instruction using the ELF and disassembly.

```sh
arm-none-eabi-addr2line -e firmware.elf -f 0x08001234
```

The address is an illustrative saved PC. Some bus faults are imprecise, so the stacked PC may not identify the exact faulting instruction.

#### 3. Basic handler strategy

Capture the fault registers and stack-frame information into a dedicated diagnostic area, if safe. Avoid ordinary logging routines that might depend on damaged stack, locks or hardware. Recover or reset according to the system's defined policy.

**Interview takeaway:** Do not simply clear HardFault and resume. Inspect the architectural fault evidence, the saved context and memory map; available registers differ across Cortex-M profiles.

### What are SVC and PendSV used for? {H}
SVC (Supervisor Call) and PendSV (Pendable Service Call) are Cortex-M exceptions commonly used by operating systems.

#### 1. SVC

```asm
SVC #0
```

SVC requests a synchronous exception. An RTOS can use it to enter a privileged service or start the first task. The handler interprets the request according to the RTOS's ABI and validates any untrusted arguments.

#### 2. PendSV

PendSV is a software-pended exception. An RTOS commonly gives it the lowest configurable urgency so that a requested context switch occurs after higher-urgency interrupt work.

```c
SCB->ICSR = SCB_ICSR_PENDSVSET_Msk;
```

Use the architecture-appropriate register and barriers through the RTOS port.

#### 3. Typical context switch

```text
SysTick / ISR / task requests reschedule
                 |
              PendSV
                 |
Save remaining outgoing task registers
Save PSP; select next task; restore PSP
                 |
Restore incoming context and exception return
```

Hardware already saves the basic exception frame. The port handles other registers, floating-point state and security requirements when applicable.

**Interview takeaway:** SVC is synchronous service entry; PendSV is deferred exception processing commonly used for task switching. SysTick may trigger scheduling but need not perform the entire switch itself.

### What is the MPU and how is it used? {M}
An MPU (Memory Protection Unit) enforces access permissions and memory attributes for configured address regions. Unlike a conventional MMU, an MPU does not provide general virtual-to-physical page translation.

#### 1. Example region configuration

| Region | Typical permissions |
|---|---|
| Firmware flash | Read/execute |
| RAM data | Read/write, execute-never |
| Peripheral MMIO | Device memory, appropriate access |
| Task stack guard | No access |

Actual regions depend on the MPU version, alignment/granularity rules and privileged background mapping configuration.

#### 2. How it works

When the CPU fetches an instruction or accesses data, the MPU checks the relevant region attributes and permissions. A prohibited access generates a fault according to the processor configuration. Correctly configured execute-never regions can prevent execution from data buffers.

#### 3. RTOS application

An MPU-aware RTOS may reprogram task-specific regions during a context switch, restricting unprivileged tasks to their own stack, buffers and approved peripherals. The OS must validate requests to privileged services.

#### 4. MPU vs MMU

| MPU | MMU |
|---|---|
| Region-based protection | Page-based translation and protection common |
| No general address translation | Virtual-to-physical mapping |
| Common in MCU systems | Common in rich OS systems |

**Interview takeaway:** An MPU can improve isolation and fault detection, but its protection is only as good as the configured regions and privilege model. It does not automatically isolate DMA masters.

### What is TrustZone for Cortex-M? {H}
Arm TrustZone for Cortex-M, introduced with Armv8-M security extensions, divides execution and resources into Secure and Non-secure security states on supporting implementations.

#### 1. Architecture

```text
Non-secure application
        |
Non-secure callable gateway (SG)
        |
Secure service --> protected memory / peripherals
        |
Return to non-secure caller
```

The Security Attribution Unit (SAU), implementation-defined attribution and platform security controllers determine which address regions and resources belong to each security state.

#### 2. Example

A non-secure application requests an operation using a protected cryptographic key. A secure service validates the request, performs the operation and returns the result without exposing the key.

#### 3. Secure gateway

Non-secure code enters approved Secure services through correctly defined Non-secure Callable regions and gateway veneers. Secure software must validate non-secure pointers, sizes and permissions before accessing caller-supplied buffers.

#### 4. Difference from Cortex-A

M-profile uses its own security state and exception architecture. Cortex-A systems commonly use a secure monitor and different exception levels; do not assume EL3 or the A-profile SMC flow exists on Cortex-M.

**Interview takeaway:** TrustZone provides hardware security attribution and controlled transitions. It is not encryption by itself and does not eliminate the need for secure firmware, validation and correct peripheral configuration.

### What is the Cortex-A53, and what are its key architectural features? {M}
Cortex-A53 is a 64-bit-capable Arm application processor implementing Armv8-A. It is designed for power-efficient application workloads and is widely used in embedded Linux SoCs.

#### 1. Key features

- Supports AArch64 and AArch32 execution states.
- In-order, dual-issue-oriented microarchitecture.
- MMU, TLB and instruction/data caches.
- Multicore configurations with cache coherency support.
- Architectural support for virtualization and security extensions, subject to implementation and platform configuration.

#### 2. Example: i.MX8 system

```text
Cortex-A53 cores
   | L1 caches
   | Shared cache / coherent interconnect
   | DDR controller --> DRAM
   | MMIO peripherals
```

Linux uses the MMU for process address spaces, exception levels for privilege, and interrupt/timer facilities for scheduling. Device DMA may use a separate IOMMU depending on the SoC.

#### 3. Contrast with Cortex-M

Cortex-A53 supports virtual memory and rich OS workloads. Cortex-M processors commonly prioritize low-cost, low-power deterministic embedded control with a different exception model.

**Interview takeaway:** Cortex-A53 is a particular Armv8-A core implementation, not the architecture itself. Cache sizes, memory interfaces and optional platform features depend on the actual SoC.

### What is a CPU cache, and how do you write cache-friendly code? {M}
A CPU cache is fast memory that stores copies of recently accessed or nearby instructions/data. It reduces accesses to slower memory by exploiting temporal and spatial locality.

#### 1. Typical hierarchy

```text
CPU --> L1 cache --> L2 / shared cache --> DRAM
         fastest        larger           slower
```

Data is commonly transferred in cache lines, not individual bytes. A miss may be satisfied by another cache or by memory.

#### 2. Cache-friendly array traversal

For a conventional C row-major array:

```c
for (size_t r = 0; r < rows; r++)
    for (size_t c = 0; c < cols; c++)
        sum += matrix[r][c];
```

Adjacent columns are contiguous in memory. Reversing the loop order can create large strides and reduce locality, especially for large matrices.

#### 3. Practical optimizations

Use contiguous data where appropriate, avoid unnecessary pointer chasing, reuse working data before eviction, and consider loop blocking for large matrices. Separate frequently modified per-core counters to avoid false sharing when measurements justify the extra padding.

#### 4. Firmware caveat

Cache sizes, line sizes and policies vary. MMIO and DMA buffers need appropriate memory attributes and cache/ownership handling; ordinary cache-friendly code does not solve device coherency.

**Interview takeaway:** Optimize memory locality and measure cache misses. The cache is transparent for ordinary coherent CPU memory but is not automatically transparent to every DMA device.

### What is the Arm memory map, and what are "DRAM holes"? {H}
The Arm system memory map describes which physical address ranges correspond to RAM, peripheral registers, ROM or other resources. The architecture defines certain address and memory-type rules; the SoC supplies the actual physical map.

#### 1. Illustrative system map

```text
0x00000000 ... boot ROM / platform regions
0x40000000 ... MMIO peripheral window
0x80000000 ... DRAM bank 0
               reserved gap / inaccessible range
               DRAM bank 1
```

These addresses are examples, not an i.MX8 or universal Arm memory map.

#### 2. What is a DRAM hole?

A DRAM hole is an address interval not usable as ordinary RAM between or within described memory banks. Causes include peripheral address windows, reserved firmware memory, secure regions, memory-controller layout and hardware address decoding.

A reserved region may physically contain DRAM but still be unavailable to the normal OS allocator.

#### 3. Linux representation

The device tree's memory nodes describe usable physical memory banks. Reserved-memory nodes describe carveouts such as firmware, secure buffers or device-specific regions. The kernel also discovers and reserves memory through its platform boot mechanisms.

```sh
cat /proc/iomem
```

This can show RAM and reserved/resource ranges, subject to permissions and kernel configuration.

**Interview takeaway:** Physical addresses are not necessarily a contiguous range of installed DRAM. Drivers must use OS-managed resources and DMA mappings instead of inventing addresses.

### How do Arm systems keep DMA and CPU caches coherent (ACP, I/O coherency)? {H}
Arm SoCs can provide hardware I/O coherency so a DMA-capable device participates in the CPU cache-coherency system. Non-coherent devices require software-managed cache synchronization.

#### 1. Non-coherent DMA

```text
CPU cache (dirty data)     DMA device
          |                    |
          +----- RAM ----------+
```

The DMA device may read stale memory if the CPU's newer data remains dirty in cache. Conversely, CPU cache lines can become stale after DMA writes.

#### 2. Coherent DMA

A coherent interconnect can issue snoop transactions or otherwise ensure that participating agents observe coherent data. Some SoCs expose coherent ports such as an Accelerator Coherency Port (ACP) or ACE/CHI-based interfaces. Exact behavior depends on the port, attributes and platform configuration.

#### 3. Linux driver usage

```c
dma_addr_t dma;
void *cpu = dma_alloc_coherent(dev, size, &dma, GFP_KERNEL);

if (!cpu)
    return -ENOMEM;
```

The allocation gives a CPU-accessible pointer and a device-visible DMA address. Free it with the matching API when hardware no longer accesses it. Coherent visibility does not eliminate required ordering barriers for descriptors or synchronization of ownership.

For streaming buffers, use dma_map_single and matching sync/unmap operations rather than guessing whether explicit cache maintenance is needed.

**Interview takeaway:** Hardware I/O coherency is a property of the device's path and configuration, not merely the CPU architecture. Use the DMA API even on platforms believed to be coherent.

### What are memory types and shareability domains in the Arm architecture? {H}
Arm memory attributes describe how a memory region can be accessed, cached and shared among observers. Correct attributes are essential for normal RAM and MMIO.

#### 1. Normal versus Device memory

| Normal memory | Device memory |
|---|---|
| Ordinary RAM and code | Peripheral control/status registers |
| May be cacheable or non-cacheable | Not treated as ordinary cacheable RAM |
| May permit speculative accesses | Stricter access and ordering rules |

In AArch64, page-table attributes select a memory type through MAIR_EL1. Device subtypes nGnRnE, nGnRE, nGRE and GRE describe whether gathering, reordering and early write acknowledgement are permitted.

#### 2. Shareability domains

Non-shareable, Inner Shareable and Outer Shareable attributes describe which domain of observers is relevant for certain memory-ordering and coherency rules. The exact domain topology is platform-specific.

#### 3. Example

Linux maps a framebuffer as suitable normal memory and a display-controller register range using device MMIO attributes. The CPU can cache pixel data when the mapping and DMA protocol permit it, but register reads must follow MMIO semantics.

#### 4. Barriers

DMB ISH orders appropriate accesses within the inner-shareable domain; other scopes exist for different observer sets. Choose barriers through the operating system or architecture APIs instead of assuming that one instruction applies to all device communication.

**Interview takeaway:** Memory type controls access behavior; shareability describes relevant observer domains. Neither automatically makes arbitrary DMA devices coherent.

### How do Arm multi-core processors support parallel programming? {M}
Arm multicore systems run multiple instruction streams simultaneously. Shared-memory communication depends on hardware cache coherency and software synchronization.

#### 1. Typical arrangement

```text
Core 0 / L1       Core 1 / L1
      |                 |
      +-- coherent interconnect -- shared cache / RAM
```

A coherency protocol coordinates cached copies of shared memory. It does not make every multi-instruction operation atomic.

#### 2. Parallel programming example

```c
#include <stdatomic.h>

static atomic_uint completed;

void worker_finished(void)
{
    atomic_fetch_add_explicit(&completed, 1,
                              memory_order_relaxed);
}
```

Multiple workers can update this standalone statistic without lost increments. If a counter also publishes other data, stronger synchronization may be required.

#### 3. Operating system support

The scheduler distributes runnable threads across CPU cores. Interprocessor interrupts can request rescheduling or translation invalidation. Locks, atomics, memory barriers and per-CPU data protect shared state.

#### 4. Performance consideration

False sharing occurs when cores modify distinct objects that share a cache line, causing unnecessary coherency traffic. Use per-core data and measured cache-line-aware layout when useful.

**Interview takeaway:** Hardware coherency keeps participating caches consistent, while software synchronization establishes ordering and atomicity. Parallelism also introduces contention and communication overhead.

### How is the system clock configured on an MCU? {M}
An MCU system clock is configured by selecting a clock source and setting clock-tree dividers and multipliers. The resulting clocks must satisfy CPU, memory and peripheral limits.

#### 1. Typical clock tree

```text
Internal RC / external crystal
              |
             PLL
              |
          SYSCLK
              |
     AHB / core prescaler
              |
          APB buses --> peripheral clocks
```

Actual bus topology and clock names depend on the MCU.

#### 2. Example calculation

Assume an 8 MHz crystal, PLL input divider 2, multiplication factor 40 and output divider 2.

PLL output = (8 MHz / 2) × 40 / 2 = 80 MHz.

If the APB divider is 2, its bus clock is 40 MHz. Some timer clocks use additional multipliers when the bus prescaler is not one; check the reference manual.

#### 3. Safe initialization

Enable the source and wait for stability. Configure voltage scaling and flash wait states as required before increasing frequency. Set PLL parameters, wait for lock, switch the clock source and configure peripheral gates/prescalers. Handle timeout or oscillator failure.

**Interview takeaway:** Clock configuration includes more than selecting a PLL frequency. Respect voltage, flash timing, oscillator limits and actual peripheral clock rates.

### How does dynamic voltage and frequency scaling (DVFS) save power? {M}
Dynamic Voltage and Frequency Scaling (DVFS) reduces power by adjusting operating voltage and clock frequency according to workload.

#### 1. Dynamic-power relationship

A simplified CMOS model is:

```text
P_dynamic ≈ activity × capacitance × voltage² × frequency
```

Lowering voltage has a quadratic effect on this component of power; reducing frequency also reduces dynamic power. Leakage and other system components are not included in this simplified equation.

#### 2. Example

A system can run at a high operating point during demanding computation and use a lower validated voltage/frequency pair during idle or light work. Lower frequency may increase completion time, so energy savings depend on the workload and idle behavior.

#### 3. Safe transition ordering

When increasing frequency, raise voltage first if required. When reducing voltage, lower frequency first. Respect clock stabilization, regulator ramp times and validated operating points.

#### 4. Linux implementation

Linux commonly uses the cpufreq subsystem with governors and an operating-point table supplied by platform firmware or device tree. Thermal management can restrict the available frequencies.

**Interview takeaway:** DVFS selects safe voltage/frequency pairs, not arbitrary values. Optimize energy and deadlines together; lower instantaneous power does not always mean lower total energy.

### What are the GPIO modes, and what are drive strength and slew rate? {E}
A GPIO pin can be configured for different electrical and functional roles. The available settings depend on the microcontroller's pin controller.

#### 1. Common modes

| Mode | Use |
|---|---|
| Input | Read a digital signal |
| Output | Drive a digital level |
| Alternate function | Connect pin to UART, SPI, timer or other peripheral |
| Analog | Route analog signal or disable digital circuitry where supported |

Inputs may use pull-up or pull-down resistors to avoid floating levels.

#### 2. Drive strength and slew rate

Drive strength controls output capability and electrical behavior. Slew rate controls how quickly the voltage transitions between levels. Faster edges may improve timing but increase electromagnetic emissions, ringing and switching noise.

#### 3. Example: SPI clock

A fast SPI signal may need an appropriate drive/slew setting for its load and frequency. A slow LED or button signal usually does not need the fastest edge setting.

#### 4. Firmware configuration

Configure pin multiplexing, direction, output type, pulls and electrical settings before enabling the peripheral. Set output initial levels safely to avoid unintended pulses during initialization.

**Interview takeaway:** GPIO configuration involves both logical function and electrical characteristics. Choose settings based on circuit load, timing and signal integrity rather than always maximizing drive strength.

### What is the difference between open-drain and push-pull outputs? {E}
Push-pull outputs actively drive both high and low levels. Open-drain outputs actively pull the line low and release it for the high state, normally using a pull-up resistor.

#### 1. Electrical behavior

<div style="max-width:650px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 190" width="100%" role="img" aria-label="Push-pull actively connects output to supply or ground; open-drain releases high through pull-up">
<text x="85" y="15" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Push-pull</text><text x="255" y="15" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Open-drain</text>
<g stroke="currentColor" stroke-width="1.5" fill="none"><path d="M85 29 V47 M85 75 V97 M85 97 H145 M85 97 V119 M85 147 V166 M65 166 H105 M72 172 H98 M79 178 H91"/><path d="M255 29 V40 l-6 5 12 6-12 6 12 6-6 5 V97 H325 M255 97 V119 M255 147 V166 M235 166 H275 M242 172 H268 M249 178 H261"/></g>
<rect x="58" y="47" width="54" height="28" rx="3" fill="#3b82f6" fill-opacity=".14" stroke="#3b82f6"/><text x="85" y="64" text-anchor="middle" font-size="10" fill="currentColor">High driver</text><rect x="58" y="119" width="54" height="28" rx="3" fill="#3b82f6" fill-opacity=".14" stroke="#3b82f6"/><text x="85" y="136" text-anchor="middle" font-size="10" fill="currentColor">Low driver</text><rect x="228" y="119" width="54" height="28" rx="3" fill="#16a34a" fill-opacity=".14" stroke="#16a34a"/><text x="255" y="136" text-anchor="middle" font-size="10" fill="currentColor">Low driver</text><g fill="currentColor" font-size="10"><text x="85" y="27" text-anchor="middle">VDD</text><text x="255" y="27" text-anchor="middle">VDD</text><text x="268" y="53">Pull-up</text><text x="145" y="91" text-anchor="end">OUT</text><text x="325" y="91" text-anchor="end">OUT</text></g></svg></div>

#### 2. Comparison

| Push-pull | Open-drain |
|---|---|
| Active high and low | Active low, released high |
| Typically fast edges | Rising edge depends on pull-up and capacitance |
| Cannot safely tie conflicting outputs | Multiple compatible outputs can share a line |

#### 3. I2C example

SDA and SCL use open-drain/open-collector-style signaling in conventional I2C. Any device can pull a line low, while the pull-up returns it high when all devices release it. This supports arbitration and clock stretching.

**Interview takeaway:** Open-drain makes shared low-dominant signaling possible. Choose pull-ups according to voltage, bus capacitance, sink current and rise-time requirements.

### How do timers generate PWM? {M}
Pulse Width Modulation (PWM) controls the fraction of a periodic signal spent high. A hardware timer generates PWM using a counter, period register and compare register.

#### 1. Duty cycle

```text
Duty cycle = high time / period × 100%
```

A 1 ms period with a 250 microsecond high pulse has 25% duty cycle.

#### 2. Timer configuration

For a typical edge-aligned up-counter with prescaler PSC and auto-reload ARR:

```text
f_PWM = f_timer / ((PSC + 1) × (ARR + 1))
```

If the output is active while counter < CCR, duty is approximately CCR/(ARR+1). Exact behavior at 0% and 100%, and center-aligned modes, depends on the peripheral.

#### 3. Example

For an 80 MHz timer clock, PSC = 79 gives a 1 MHz counter. ARR = 999 gives 1 kHz PWM. CCR = 250 gives 25% duty.

<div style="max-width:650px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 117" width="100%" role="img" aria-label="One kilohertz PWM with 25 percent high pulse in each period">
<path d="M10 72 V27 H85 V72 H310 V27 H330" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M10 82 H310 M10 77 V87 M310 77 V87 M10 19 H85 M10 15 V23 M85 15 V23" stroke="currentColor" fill="none"/><text x="47.5" y="13" font-size="10" text-anchor="middle" fill="currentColor">250 µs</text><text x="160" y="99" font-size="11" text-anchor="middle" fill="currentColor">Period = 1 ms</text><text x="330" y="113" font-size="10" text-anchor="end" fill="currentColor">Time →</text></svg></div>

#### 4. Applications

LED brightness, motor speed, power conversion and servo control. For power stages, use required complementary outputs, dead time and fault protection.

**Interview takeaway:** PWM frequency is controlled by the timer period; duty cycle by the compare threshold. Always calculate using the actual timer clock.

### What is input capture and how do you measure a frequency with it? {M}
Input capture records a timer counter value when a selected external signal edge occurs. The difference between captures gives elapsed time without relying on ISR entry timing.

#### 1. Frequency measurement

Suppose the timer runs at 1 MHz, giving one count per microsecond. Two consecutive rising edges capture 1200 and 2200.

```text
delta = 2200 - 1200 = 1000 counts
period = 1000 / 1000000 = 1 ms
frequency = 1000 Hz
```

#### 2. C example for a free-running 16-bit timer

```c
uint16_t delta = (uint16_t)(capture2 - capture1);
if (delta != 0)
    frequency = timer_hz / delta;
```

This works across one modulo-65536 wrap when the elapsed interval is less than a full counter period. A timer using a different reload value requires different wrap handling.

#### 3. Measure pulse width

Capture both rising and falling edges. Their difference gives high time; consecutive rising edges give period. Duty cycle is high time divided by period.

#### 4. Important limitations

Account for counter overflow, capture overrun, timer resolution, input filtering and very low or high input frequencies. Average several periods when appropriate.

**Interview takeaway:** Input capture timestamps the signal in hardware, reducing software latency error. Counter frequency, overflow handling and edge selection determine the measurement accuracy.

### How does an ADC work and what are its key parameters? {M}
An Analog-to-Digital Converter (ADC) converts an analog input voltage into a digital code. A common MCU ADC uses successive approximation (SAR): sample the input, compare it against internal reference levels and produce an N-bit result.

#### 1. Resolution

An ideal N-bit ADC has 2^N possible codes. For a 12-bit ADC and 3.3 V reference:

```text
Codes = 0 to 4095
Ideal LSB size = 3.3 / 4096 ≈ 0.806 mV
```

The exact transfer function and endpoint behavior depend on the ADC.

#### 2. Convert a sample

```c
float voltage = (float)code * 3.3f / 4096.0f;
```

This is an ideal approximation for a unipolar straight-binary 12-bit converter. Apply calibration and the documented transfer function when needed.

#### 3. Key parameters

| Parameter | Meaning |
|---|---|
| Resolution | Number of output bits |
| Sample rate | Samples per second |
| Reference voltage | Defines input conversion range |
| ENOB | Effective resolution including noise/distortion |
| INL/DNL | Deviation from ideal transfer behavior |
| Acquisition time | Time for sample capacitor to settle |

#### 4. Firmware example

Configure reference, channel, sampling time and trigger; start conversion; collect the result by polling, interrupt or DMA. Timer-triggered DMA is useful for regular sample streams.

**Interview takeaway:** Resolution is not accuracy. Reference stability, analog source impedance, sampling time, noise, calibration and anti-alias filtering all affect measurement quality.

### How does a DAC work, and how do you generate a waveform with it? {M}
A Digital-to-Analog Converter (DAC) converts a digital code into an analog voltage or current. MCU DACs commonly generate reference voltages, audio or low-frequency waveforms.

#### 1. Ideal conversion

For a 12-bit voltage DAC with 3.3 V reference:

```text
Vout ≈ code × 3.3 / 4096
code = 2048 gives approximately 1.65 V
```

Use the actual DAC transfer function, output buffer limits and calibration for accurate results.

#### 2. Generate a sine wave

```text
Timer trigger --> DMA reads next sample from LUT
                           |
                          DAC --> analog output
```

Create a lookup table containing one period of a scaled sine wave, use a timer as a regular trigger, and configure circular DMA to feed the DAC.

#### 3. Frequency example

A 100-sample table played at 20,000 samples/second produces a 200 Hz waveform.

```text
waveform frequency = sample rate / samples per period
```

For an arbitrary waveform, sample values must remain within the DAC's legal code range.

#### 4. Hardware considerations

Settling time, output impedance, load, reference noise, quantization and reconstruction filtering limit waveform quality.

**Interview takeaway:** Timer-triggered DAC plus DMA provides consistent sample timing without per-sample CPU interrupts. The sample rate and table length determine the generated frequency.

### What is DMA and how is it configured? {M}
DMA (Direct Memory Access) allows a hardware engine to transfer data without the CPU executing a load and store for each item. The CPU configures the transfer and handles completion or errors.

#### 1. Transfer configuration

```text
Peripheral request --> DMA channel / request multiplexer
                       | source address
                       | destination address
                       | transfer count and width
                       v
                System bus / interconnect
                       |
                 Memory or peripheral
```

Common settings include direction, increment/fixed addresses, width, burst size, priority, normal/circular mode and completion interrupts.

#### 2. UART receive example

Configure the UART RX data-register address as a fixed source and the receive buffer as an incrementing destination. Configure the correct request line and byte width, set the transfer count, enable DMA and the UART DMA request. On completion or error, stop or rearm the transfer according to the driver design.

#### 3. Circular DMA

A circular buffer can support a continuous stream. Half-transfer and transfer-complete events identify regions that software can process. The CPU must not process a region while the device is overwriting it; handle overrun and producer/consumer tracking.

#### 4. Cache and address considerations

On cached systems, use DMA-accessible memory and the required cache synchronization. The device-visible address may differ from the CPU pointer. Some MCU RAM regions are not accessible to every DMA controller.

**Interview takeaway:** DMA saves CPU work for bulk transfers, but software remains responsible for setup, synchronization, ownership, error recovery and completion.

### What low-power modes do MCUs have? {M}
Low-power modes reduce energy consumption by disabling or slowing parts of a microcontroller. Their exact names, retention and wake sources depend on the device.

| Typical mode | Behavior |
|---|---|
| Sleep | CPU stops executing; selected peripherals remain active |
| Deep sleep / Stop | More clocks and domains may stop; selected state retained |
| Standby / shutdown | Minimal power; most runtime state may be lost |

#### 1. Entering sleep

On Cortex-M, WFI is commonly used after configuring wake sources and relevant power-control registers.

```c
// Platform-specific: configure allowed wake sources first.
__DSB();
__WFI();
```

Deep-sleep behavior may depend on the SLEEPDEEP bit and MCU power-control configuration. Follow the vendor's recommended sequence.

#### 2. Example

A sensor node wakes periodically from an RTC alarm, powers its sensor, collects data, transmits a packet and returns to sleep. Before entering a deeper mode, it must ensure DMA and communication operations have finished.

#### 3. Trade-offs

Deeper modes reduce idle power but may increase wake latency and initialization cost. Check RAM retention, oscillator startup, RTC behavior and pin leakage. An RTOS may coordinate tickless idle with platform power management.

**Interview takeaway:** Select the deepest mode that still meets wake-latency, state-retention and peripheral requirements. Measure actual current, not just datasheet mode labels.

### What is the difference between WFI and WFE? {H}
WFI (Wait For Interrupt) and WFE (Wait For Event) are Arm architectural hints used to reduce active waiting. They differ primarily in their wake conditions.

#### 1. WFI

WFI commonly waits until an interrupt or another architecturally permitted wake condition occurs. Operating systems and firmware use it in idle paths.

```asm
WFI
```

It does not guarantee a particular low-power state or sleep duration.

#### 2. WFE

WFE checks the processor's event state and may wait for an event. An already-recorded event can cause immediate return. SEV signals an event to relevant processors.

```asm
WFE
SEV
```

They are separate operations used in platform-defined waiting and notification protocols; the example does not imply a required pairing in one thread.

#### 3. Waiting for shared state

A lock waiter may use WFE within a carefully designed loop that rechecks the lock state. The corresponding unlock path uses the required atomic release operation and event notification when applicable. WFE itself does not provide acquire semantics.

| WFI | WFE |
|---|---|
| Common in idle/interrupt-driven waits | Common in event-based waits |
| Wake conditions include qualifying interrupts | Wake conditions include events |
| May return without prolonged sleep | May return immediately if event state is set |

**Interview takeaway:** Both are hints, not synchronization primitives. Always recheck the condition after waking and follow the architecture's event/interrupt protocol.

### What is the difference between flash and EEPROM, and what is wear levelling? {M}
Flash and EEPROM are nonvolatile memory technologies. Flash typically programs words or pages and erases larger sectors or blocks; EEPROM commonly supports finer-grained updates. Actual granularity and endurance depend on the device.

#### 1. Comparison

| Flash | EEPROM |
|---|---|
| Large capacity for firmware/storage | Often smaller configuration storage |
| Erase before changing programmed bits as required | Finer write/erase granularity common |
| Limited erase/program endurance | Also limited endurance |

Many MCUs emulate EEPROM using dedicated flash pages.

#### 2. Wear levelling

Repeatedly writing a configuration value at the same physical location can wear out that location. Wear levelling distributes updates across available blocks or records.

```text
Update 1 -> record A
Update 2 -> record B
Update 3 -> record C
After reclaim: reuse erased storage
```

A journal-style scheme can store sequence numbers and checksums, select the latest valid committed record at boot, and reclaim pages when safe.

#### 3. Power-loss handling

Do not erase the last valid copy before committing its replacement. Use an update protocol that tolerates interrupted writes and erase operations. Observe the flash controller's voltage, alignment and timing requirements.

**Interview takeaway:** Nonvolatile memory has finite endurance. Wear levelling spreads wear; transactional update design protects data integrity during resets or power loss.

### What is an RTC and how is backup domain power used? {E}
An RTC (Real-Time Clock) maintains calendar time or a continuously running time counter, often from a low-frequency oscillator such as 32.768 kHz.

#### 1. Backup power

Some MCUs have a backup domain supplied by a battery or separate power input. When the main supply is removed, the RTC and selected backup registers can continue operating if configured correctly.

```text
Main supply --> CPU and peripherals
Backup supply --> RTC / retained backup registers
                      |
                32.768 kHz oscillator
```

The exact retained components depend on the device.

#### 2. Use cases

Calendar timestamps, periodic wake from low-power modes, alarms, event logging and preserving selected state across resets.

#### 3. Initialization

Check whether backup-domain state is already valid before reinitializing it. Configure the clock source, prescalers, calendar and alarms according to the hardware. Resetting the backup domain may erase retained information.

#### 4. Accuracy

Crystal tolerance, temperature, aging and calibration affect RTC accuracy. An RTC can drift over time and is not the same as a precision monotonic timer used for short execution measurements.

**Interview takeaway:** RTC keeps time across selected low-power or power-off conditions only when its backup supply, oscillator and domain configuration support retention.

### What is JTAG and SWD? {E}
JTAG and SWD are hardware debug access interfaces used for programming, inspecting and controlling embedded processors.

#### 1. JTAG

A conventional JTAG interface uses TCK, TMS, TDI and TDO, with optional reset signals. It supports scan chains and boundary scan as well as debug access through appropriate target logic.

#### 2. SWD

Serial Wire Debug is Arm's two-signal debug transport using SWCLK and bidirectional SWDIO. Optional SWO can provide trace output on supported targets.

| Feature | JTAG | SWD |
|---|---|---|
| Main signal count | Four | Two |
| Boundary scan | Common JTAG capability | Not its primary purpose |
| MCU debug | Supported by many targets | Common on Arm MCUs |

Both also require appropriate ground, voltage reference and sometimes reset connections.

#### 3. Practical debugging

A supported probe and debugger can halt the CPU, inspect registers and memory, set breakpoints, single-step and program flash using device-specific algorithms. Hardware watchpoints can identify an unexpected memory write.

Debug access can be restricted by production security configuration. Debugger reads of MMIO registers may have side effects, and halting a CPU does not necessarily halt timers or DMA.

**Interview takeaway:** SWD saves pins; JTAG supports broader scan-chain functions. Debug capability depends on the target's debug architecture and access permissions.

### Do ARM64 registers X0, X1 and X2 contain data or memory addresses? {E}
ARM64 general-purpose registers X0, X1 and X2 contain 64-bit bit patterns. They have no inherent C data type: the instruction decides whether a value is interpreted as data or an address.

#### 1. Register used for data

```asm
MOV X0, #10
MOV X1, #20
ADD X2, X0, X1
```

X2 now contains the integer value 30.

#### 2. Register used as address

```asm
// X1 already contains a valid readable address.
LDR X0, [X1]
```

X1 holds the effective base address; the CPU reads eight bytes using the applicable memory translation and attributes, placing the loaded value in X0.

```text
X1 = 0x1000 --> memory at 0x1000 contains 50
                  LDR X0, [X1]
X0 = 50
```

The address in a normal Linux process is virtual and must be mapped with suitable permissions.

#### 3. W-register relationship

W0 names the low 32 bits of X0. Writing W0 clears the upper 32 bits of X0. LDR W0 loads a 32-bit value; LDR X0 loads a 64-bit value.

**Interview takeaway:** Registers can hold integers, addresses, masks or other bit patterns. The instruction and software convention determine interpretation.

### What is cache coherency in a multicore ARM system? {M}
Cache coherency ensures that participating CPU cores observe consistent values for a shared memory location according to the hardware coherency protocol.

#### 1. Example

Two cores initially cache the same line containing x = 10. Core 0 obtains permission to write and changes x to 20. The protocol may invalidate Core 1's stale copy. After the required software synchronization, Core 1's next read obtains the updated value from the appropriate cache or memory.

<div style="max-width:650px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 171" width="100%" role="img" aria-label="Core zero writes a coherent cache line, coherence fabric invalidates the stale copy at core one">
<rect x="8" y="8" width="140" height="55" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="78" y="27" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Core 0</text><text x="78" y="45" font-size="10" text-anchor="middle" fill="currentColor">Cache line: x = 20</text><rect x="192" y="8" width="140" height="55" rx="5" fill="#dc2626" fill-opacity=".12" stroke="#dc2626"/><text x="262" y="27" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Core 1</text><text x="262" y="45" font-size="10" text-anchor="middle" fill="currentColor">Old x = 10 invalidated</text><path d="M78 63 V85 M262 63 V85" stroke="currentColor" fill="none"/><rect x="8" y="85" width="324" height="35" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="107" font-size="12" text-anchor="middle" fill="currentColor">Coherent interconnect / cache hierarchy</text><path d="M170 120 V133" stroke="currentColor"/><rect x="105" y="133" width="130" height="30" rx="4" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="152" font-size="11" text-anchor="middle" fill="currentColor">DRAM / memory</text></svg></div>

A modified cache line need not have reached DRAM for another coherent core to obtain its current value.

#### 2. Coherency vs consistency

Coherency concerns the ordering and visibility of accesses to the same memory location. The memory consistency model governs allowed ordering relationships across locations. A flag/data publication pattern still requires appropriate acquire/release or other synchronization.

#### 3. False sharing

Different variables in the same cache line can cause unnecessary invalidations when different cores modify them. Data layout and per-core storage can reduce this contention.

**Interview takeaway:** Cache coherency does not make count++ atomic, replace memory barriers, or guarantee that every DMA device participates in the same coherence domain.

### Explain the microcontroller boot sequence (ARM Cortex-M). {M}

When a microcontroller powers on or resets, it executes a startup sequence before reaching the application's `main()` function.

1. **Reset:** The processor enters its initial reset state.
2. **Initialize MSP:** The CPU loads the initial Main Stack Pointer from vector table address `0x00000000`.
3. **Load Reset Handler:** The CPU loads the reset handler address from `0x00000004` into the Program Counter (PC).
4. **Initialize .data:** Copy initialized global and static variables from flash to RAM.
5. **Initialize .bss:** Zero-initialize uninitialized global and static variables in RAM.
6. **System initialization:** Configure clocks, FPU (if available) and other required hardware, typically through `SystemInit()`.
7. **C/C++ runtime initialization:** Execute required runtime setup and global C++ constructors, if applicable.
8. **Call main():** Transfer control to the application.

```text
Power ON / Reset
        |
Load MSP from 0x00000000
        |
Load PC from 0x00000004
        |
Reset_Handler()
        |
Copy .data and zero .bss
        |
System and runtime initialization
        |
main()
        |
Application / Super Loop
```

**Note:** The startup file contains the vector table and reset handler. The linker script defines the memory layout and section addresses. The addresses shown assume the reset vector table is mapped at zero. The exact initialization order depends on the MCU and toolchain; a device-specific ROM bootloader may also execute before the application startup code. Interrupt masking and enabling are startup-policy dependent. The .bss section is zeroed in RAM, not copied from flash.


