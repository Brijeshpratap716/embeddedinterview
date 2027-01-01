---
slug: arm-architecture
title: ARM Architecture
icon: 🧩
level: Intermediate
order: 24
desc: AArch64 registers, instructions, exception levels, MMU, TLB, cache coherency, barriers, interrupts, TrustZone, virtualization and boot flow.
---
Quick ARM architecture interview revision for embedded Linux, BSP, firmware and systems engineers. Each question includes a short answer, step-by-step explanations, visual diagrams, code examples and interview takeaways. Assembly examples target AArch64; privileged examples require the appropriate exception level and platform configuration.

### What is ARM architecture and how do Cortex-A, R and M differ? {E}

ARM divides its processor architectures into three profiles based on application requirements.

- **Cortex-A (Application)** — High-performance computing.
- **Cortex-M (Microcontroller)** — Low-power embedded systems.
- **Cortex-R (Real-time)** — High-performance, deterministic real-time systems.

#### 1. Comparison table

| Feature | Cortex-A | Cortex-M | Cortex-R |
|---|---|---|---|
| Primary focus | Performance | Power and cost | Determinism |
| Architecture | ARMv7-A, v8-A, v9-A | ARMv6-M, v7-M, v8-M | ARMv7-R, v8-R |
| CPU width | 32/64-bit | 32-bit | 32/64-bit |
| Memory management | MMU | Optional MPU | MPU, optional MMU on some cores |
| Virtual memory | Yes | No | Generally no |
| Operating system | Linux, Android | Bare-metal, FreeRTOS, Zephyr | Bare-metal, RTOS |
| Interrupt controller | Typically GIC | NVIC | Typically GIC or platform-specific |
| Interrupt latency | More variable | Low | Low and predictable |
| Cache | L1, L2, often L3 | Optional | Common |
| TCM | Uncommon | Available on some cores | Common |
| Power consumption | Higher | Very low | Moderate |
| Lockstep support | Implementation-dependent | Implementation-dependent | Common in safety systems |
| Examples | A53, A72, A78 | M0, M3, M4, M7, M33 | R5, R52, R82 |
| Applications | Smartphones, SBCs | Sensors, IoT, MCU | Automotive, aerospace, SSD |

These are typical characteristics. [Cortex-R82](https://www.arm.com/products/silicon-ip-cpu/cortex-r/cortex-r82), for example, supports an optional MMU and can run Linux.

#### 2. Cortex-A (Application)

Designed for high-performance applications running complex operating systems.

- Supports virtual memory through MMU.
- Supports multicore processing and virtualization on many cores.
- Uses caches, branch prediction and advanced pipelines.
- Supports TrustZone on many implementations.

**Typical boot flow**

Boot ROM → TF-A → U-Boot → Linux → Applications

**Examples:** Qualcomm Snapdragon, NXP i.MX8, Raspberry Pi.

#### 3. Cortex-M (Microcontroller)

Designed for low-power, low-cost embedded applications.

- Integrated NVIC for interrupt handling.
- Hardware automatically stacks registers during exception entry.
- Usually executes firmware directly from Flash.
- Supports bare-metal and RTOS applications.
- Uses MPU for memory protection where implemented.

**Typical boot flow**

Reset → Reset_Handler → SystemInit() → C runtime initialization → main()

**Examples:** STM32F4, STM32F7, Nordic nRF52.

#### 4. Cortex-R (Real-time)

Designed for systems where missing a deadline can cause critical failures.

- Predictable interrupt latency.
- Tightly Coupled Memory (TCM).
- Error Correcting Code (ECC) support.
- Dual-core lockstep support on selected implementations.
- Commonly used in functional safety applications.

**Typical boot flow**

Reset → Startup code → TCM/ECC initialization → MPU configuration → RTOS → Application

**Examples:** Automotive braking systems, aerospace controllers, SSD controllers.

#### 5. Why is Cortex-R more deterministic than Cortex-A?

Cortex-A execution time can vary due to:

- Cache misses
- TLB misses
- Page faults
- Branch misprediction
- Memory contention
- OS scheduling

Cortex-R provides features such as **TCM**, allowing critical code and data to reside in dedicated memory with predictable access latency.

For example, consider a braking algorithm that must execute within 100 µs.

| Execution | Cortex-A | Cortex-R |
|---|---:|---:|
| First | 40 µs | 60 µs |
| Second | 35 µs | 61 µs |
| Third | 130 µs | 60 µs |
| Deadline missed | Yes | No |

*Illustrative timings only.*

Cortex-A may provide better average performance, while Cortex-R is designed to make worst-case execution time more predictable.

#### 6. Real-world example — Automotive system

| Processor | Responsibility |
|---|---|
| Cortex-A | Android infotainment, navigation |
| Cortex-M | Window control, lighting, sensors |
| Cortex-R | Braking, steering, engine control |

#### Interview answer

**Cortex-A** is optimized for high-performance computing with MMU support and complex operating systems such as Linux and Android.

**Cortex-M** is optimized for low-power, low-cost microcontroller applications with fast interrupt handling through NVIC.

**Cortex-R** is optimized for deterministic real-time and safety-critical applications using features such as TCM, ECC and lockstep execution.

**Remember — A for performance, M for efficiency, R for predictability.**

### What is AArch64 versus AArch32? {E}

AArch32 and AArch64 are two execution states introduced in ARMv8-A architecture.

- **AArch32** — 32-bit execution state, providing backward compatibility with ARMv7-A.
- **AArch64** — 64-bit execution state with a new instruction set, more registers and larger addressing capability.

#### 1. Comparison table

| Feature | AArch32 | AArch64 |
|---|---|---|
| Execution width | 32-bit | 64-bit |
| Instruction set | A32 and T32 | A64 |
| Instruction size | 16 or 32 bits | Fixed 32 bits |
| Registers | R0–R15 | X0–X30 |
| Register width | 32-bit | 64-bit |
| Stack pointer | R13 | SP |
| Link register | R14 | X30 |
| Frame pointer | R11 or R7 by convention | X29 |
| Program counter | R15 | Separate PC |
| Status register | CPSR | PSTATE |
| Function arguments (integer) | R0–R3 | X0–X7 |
| Function return value (integer) | R0 | X0 or W0 |
| Stack alignment at public interfaces | 8 bytes | 16 bytes |
| System register access | MRC/MCR | MRS/MSR |
| Exception return | SUBS, MOVS, RFE, ERET in Hyp | ERET |
| Pointer size (typical Linux ABI) | 4 bytes | 8 bytes |
| Linux architecture | arm | arm64 |

#### 2. Register differences

##### AArch32

```asm
R0 - R3     // Function arguments
R4 - R11    // Generally callee-saved
R12         // Scratch register
R13         // Stack Pointer (SP)
R14         // Link Register (LR)
R15         // Program Counter (PC)
CPSR        // Current Program Status Register
```

##### AArch64

```asm
X0 - X7     // Function arguments and results
X8          // Indirect result location
X9 - X15    // Temporary registers
X16 - X17   // Intra-procedure scratch registers
X18         // Platform-specific register
X19 - X28   // Callee-saved registers
X29         // Frame Pointer (FP)
X30         // Link Register (LR)
SP          // Stack Pointer
PC          // Program Counter
PSTATE      // Processor state
```

These register usages follow [Arm's standard procedure calling conventions](https://github.com/ARM-software/abi-aa).

#### 3. Difference between X and W registers

In AArch64, each general-purpose register can be accessed in two ways.

- `X0` — Full 64-bit register.
- `W0` — Lower 32 bits of X0.

Suppose:

```asm
X0 = 0x12345678ABCDEF12
W0 = 0xABCDEF12
```

If we execute:

```asm
MOV W0, #10
```

The result becomes:

```asm
X0 = 0x000000000000000A
```

**Writing to a W register automatically clears the upper 32 bits of the corresponding X register.**

#### 4. Assembly code comparison

Consider the following C function.

```c
int add(int a, int b)
{
    return a + b;
}
```

##### AArch32

```asm
add:
    ADD R0, R0, R1
    BX  LR
```

##### AArch64

```asm
add:
    ADD W0, W0, W1
    RET
```

For a 64-bit addition in AArch64:

```asm
ADD X0, X0, X1
```

#### 5. Function call and stack handling

##### AArch32

```asm
func:
    PUSH {R11, LR}        // Save previous FP and return address
    MOV  R11, SP          // Create current frame pointer

    BL   another_func     // Call another function

    POP  {R11, PC}        // Restore FP and return
```

##### AArch64

```asm
func:
    STP X29, X30, [SP, #-16]!  // Save previous FP and LR
    MOV X29, SP                // Set current frame pointer

    BL  another_func           // Call another function

    LDP X29, X30, [SP], #16    // Restore FP and LR
    RET                        // Return using X30
```

Suppose initially:

```asm
SP  = 0x1010
X29 = 0x1050
X30 = 0x8004
```

After executing:

```asm
STP X29, X30, [SP, #-16]!
MOV X29, SP
```

Stack contents become:

| Memory address | Stored value | Meaning |
|---|---|---|
| 0x1008 | 0x8004 | Saved return address |
| 0x1000 | 0x1050 | Previous frame pointer |

Current registers:

```asm
SP  = 0x1000
X29 = 0x1000
X30 = 0x8004
```

**This is where X29 gets its value of 0x1000.** It comes from SP through the `MOV X29, SP` instruction.

`BL` updates X30 automatically. The function's prologue sets up X29 when a frame pointer is used.

#### 6. System register access

##### AArch32

```asm
MRC p15, 0, r0, c1, c0, 0  // Read SCTLR
MCR p15, 0, r0, c1, c0, 0  // Write SCTLR
```

##### AArch64

```asm
MRS X0, SCTLR_EL1          // Read SCTLR
MSR SCTLR_EL1, X0          // Write SCTLR
ISB
```

#### 7. Can AArch64 switch to AArch32?

Yes, provided the processor supports both execution states at the required exception levels.

For example:

| Exception level | Software | Execution state |
|---|---|---|
| EL3 | TF-A BL31 | AArch64 |
| EL2 | Hypervisor | AArch64 |
| EL1 | Linux kernel | AArch64 |
| EL0 | Legacy 32-bit application | AArch32 |

Important registers controlling execution state include:

- `SCR_EL3.RW` — Controls the execution state of the next lower exception level.
- `HCR_EL2.RW` — Controls EL1 execution state when applicable.
- `SPSR_ELx` — Specifies the return execution state and processor state.
- `ERET` — Performs the exception return.

An ordinary `BL` instruction cannot switch between AArch32 and AArch64.

#### 8. Is AArch64 instruction size 64 bits?

**No. This is a common interview trick question.**

AArch64 uses fixed **32-bit instruction encoding**, even though its general-purpose registers are 64 bits wide.

```asm
ADD X0, X1, X2
```

- Instruction size — 32 bits.
- Operand size — 64 bits.
- Result size — 64 bits.

#### Interview answer

AArch32 is the 32-bit execution state supporting A32 and T32 instruction sets. AArch64 is the 64-bit execution state supporting the A64 instruction set, 31 general-purpose 64-bit registers, larger virtual address spaces and a simplified exception-handling model. Both execution states can coexist on supported ARMv8-A processors.

### Explain ARM Registers in brief. {E}

In ARMv8-A (AArch64), general-purpose registers are used for data processing, while system registers are used to control and monitor processor behaviour.

#### 1. General-Purpose Registers (GPR)

AArch64 provides **31 general-purpose registers (X0–X30)**, each 64 bits wide.

According to the standard ARM calling convention:

| Register | Purpose |
|---|---|
| X0–X7 | Function arguments and return values |
| X8 | Indirect result location |
| X9–X15 | Temporary registers |
| X16–X17 | Scratch registers |
| X18 | Platform-specific register |
| X19–X28 | Callee-saved registers |
| X29 | Frame Pointer (FP) |
| X30 | Link Register (LR), stores return address |

##### Example

```asm
MOV X0, #10
MOV X1, #20
ADD X2, X0, X1    // X2 = 30
```

Each register has two accessible widths.

- `X0` — 64-bit register.
- `W0` — Lower 32 bits of X0.

Writing to W0 clears the upper 32 bits of X0.

#### 2. Special-purpose registers and processor state

| Register | Purpose |
|---|---|
| SP | Holds the current stack pointer |
| PC | Holds the current instruction address |
| PSTATE | Represents the current processor state |
| XZR | 64-bit zero register |
| WZR | 32-bit zero register |
| SP_EL0–SP_EL3 | Stack pointers associated with exception levels |

#### 3. System Registers

System registers control processor configuration, memory management, exception handling, security and virtualization.

##### A. Processor control registers

| Register | Purpose |
|---|---|
| `SCTLR_EL1` | Controls MMU, caches and alignment checks |
| `CurrentEL` | Identifies current exception level |
| `MIDR_EL1` | Identifies processor model and revision |
| `MPIDR_EL1` | Identifies CPU affinity and cluster hierarchy |

##### B. Memory management registers

| Register | Purpose |
|---|---|
| `TTBR0_EL1` | Lower virtual address range page table base, typically user space |
| `TTBR1_EL1` | Upper virtual address range page table base, typically kernel space |
| `TCR_EL1` | Controls address translation configuration and page granule |
| `MAIR_EL1` | Defines memory attributes, such as Device and Normal memory |
| `FAR_EL1` | Stores faulting virtual address for applicable exceptions |

##### C. Exception handling registers

| Register | Purpose |
|---|---|
| `VBAR_EL1` | Exception vector table base address |
| `ELR_EL1` | Exception return address |
| `SPSR_EL1` | Saved processor state |
| `ESR_EL1` | Provides exception cause and syndrome |
| `DAIF` | Interrupt and exception mask bits |

##### D. Security and virtualization registers

| Register | Purpose |
|---|---|
| `SCR_EL3` | Controls security state and exception routing |
| `HCR_EL2` | Controls virtualization and guest execution |
| `VTTBR_EL2` | Stage-2 translation table base address |
| `VTCR_EL2` | Stage-2 address translation configuration |

#### 4. How to access system registers?

ARM provides [two important instructions](https://documentation-service.arm.com/static/656f49c7130be919349bb533#page=15).

##### MRS — Read system register

```asm
MRS X0, SCTLR_EL1
```

Copies the contents of SCTLR_EL1 into X0.

##### MSR — Write system register

```asm
MSR SCTLR_EL1, X0
ISB
```

Writes the contents of X0 into SCTLR_EL1 and synchronizes subsequent instruction execution.

#### 5. Practical example — Check current exception level

```asm
MRS X0, CurrentEL
LSR X0, X0, #2
```

CurrentEL stores the exception level in bits `[3:2]`.

| CurrentEL value | After right shift | Exception level |
|---|---:|---|
| 0x0 | 0 | EL0 |
| 0x4 | 1 | EL1 |
| 0x8 | 2 | EL2 |
| 0xC | 3 | EL3 |

Directly reading `CurrentEL` is normally unavailable at EL0.

#### 6. Practical example — Enable MMU

Assuming translation tables and memory attributes are already configured:

```asm
MRS X0, SCTLR_EL1    // Read control register
ORR X0, X0, #1       // Set bit 0
MSR SCTLR_EL1, X0    // Enable MMU
ISB                   // Synchronize instructions
```

Important SCTLR_EL1 bits:

| Bit | Name | Purpose |
|---|---|---|
| 0 | M | MMU enable |
| 1 | A | Alignment check enable |
| 2 | C | Data cache enable |
| 12 | I | Instruction cache enable |

#### Interview answer

General-purpose registers store data, addresses, function arguments and intermediate results. System registers control CPU behaviour, including MMU, cache, exception handling, security and virtualization. In AArch64, system registers are accessed using `MRS` and `MSR` instructions, subject to privilege-level restrictions.

### Do ARM64 registers contain data or addresses? {E}
**Short answer:** Both. X0–X30 hold 64-bit values; instructions determine whether those bits represent data or an address. Writing Wn zeroes the upper 32 bits of Xn.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="X1: 0x1000 to Memory: [0x1000] = 50 to X2: 50" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">X1</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">0x1000</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">Memory</text><text x="330" y="56" font-size="11" fill="#334155">[0x1000] = 50</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">X2</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">50</text></svg></div>

```asm
MOV X1, #0x1000
LDR X2, [X1] // assuming valid readable address
ADD X3, X2, #1
```

**1. Actual data:** MOV X1, #10 puts the number 10 directly in X1. ADD operates on register values without reading data memory.

**2. Address:** LDR X2, [X1] interprets X1 as an address and loads eight bytes. If the MMU is enabled, the address is translated before accessing memory.

```c
long a = 50;
long *p = &a;
long b = *p;
```

Conceptually X1 holds p and X2 holds b on typical ARM64 Linux.

| Instruction | Meaning |
|---|---|
| MOV X2, X1 | Copy bits |
| LDR X2, [X1] | Read pointed-to memory |
| STR X2, [X1] | Write pointed-to memory |

**Interview takeaway:** Registers are not inherently typed as pointers or integers; the instruction decides how to use their bits.

#### Trace the values through a real load and store

Assume X1 contains the valid mapped virtual address 0x1000 and an eight-byte value 50 is stored there.

```asm
LDR X2, [X1]      // X2 becomes 50
ADD X2, X2, #5   // X2 becomes 55
STR X2, [X1]      // memory at that address becomes 55
```

X1 remains 0x1000 throughout. The instruction's addressing mode determines the effective address, and its operand width determines the number of bytes read or written. LDR W2 reads four bytes and zero-extends into X2; LDRSW X2 reads a signed 32-bit value and sign-extends it. For an invalid or forbidden address, LDR may generate an exception rather than return a value. With an enabled MMU, X1 usually contains a virtual address, not a DRAM physical address. A compiler can keep a C object entirely in registers, so the C example does not guarantee actual loads and stores in optimized machine code.

### What are SP, PC, LR and PSTATE? {E}
**Short answer:** SP is the stack pointer, PC tracks instruction execution, X30 is the conventional link register, and PSTATE holds execution state including NZCV flags and interrupt masks. PC is not an ordinary general-purpose register in A64.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="BL: Function call to X30: Return address to RET: Return" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">BL</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Function call</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">X30</text><text x="330" y="56" font-size="11" fill="#334155">Return address</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">RET</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Return</text></svg></div>

```asm
BL function
// ...
function:
    RET
```

**1. Special register roles**

| Register | Purpose |
|---|---|
| SP | Current stack location |
| PC | Address associated with instruction execution |
| X30 / LR | Return address after BL |
| PSTATE | Flags, interrupt masks and execution state |

**2. Function call:** BL places the next instruction address in X30 and branches to the function. RET normally branches to X30. A nested call overwrites LR, so a non-leaf function generally saves it if it needs it later.

**3. Practical note:** AArch64 does not expose PC as an ordinary general-purpose register. ADR and ADRP can compute PC-relative addresses.

**Interview takeaway:** SP manages stack storage, LR supports returns, PC controls execution and PSTATE records processor state.

#### Function call versus exception return

```asm
BL  function       // X30 receives address of next instruction
// execution continues here after RET
function:
    ADD X0, X0, #1
    RET            // normally branches to X30
```

A non-leaf function generally preserves its incoming return address before executing another BL. SP points into the active stack; the normal AAPCS64 stack alignment at public interfaces is 16 bytes. PC is not a general-purpose X register, but PC-relative instructions such as ADR and ADRP construct addresses relative to instruction execution.

An exception uses a separate mechanism: hardware writes ELR_ELx and SPSR_ELx for the target exception level, and ERET restores the saved return state. X30 is not the exception return register. PSTATE contains flags and execution controls (such as NZCV and exception masks); selected fields are accessed using architectural system-register interfaces, not as one ordinary writable GPR.

### What is a load-store architecture? {E}
**Short answer:** Arithmetic normally uses registers; explicit loads and stores transfer data between registers and memory.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Memory: Load to Registers: ALU operation to Memory: Store" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">Memory</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Load</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">Registers</text><text x="330" y="56" font-size="11" fill="#334155">ALU operation</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">Memory</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Store</text></svg></div>

```asm
LDR W0, [X1]
ADD W0, W0, #1
STR W0, [X1]
```

**1. How an increment works:** Assume X1 points to a 32-bit integer containing 10. LDR reads 10 into W0; ADD produces 11; STR writes 11 back. The arithmetic instruction does not directly modify RAM.

```c
(*p)++;
```

**2. Access size:** LDRB reads one byte, LDRH two bytes, LDR Wn four bytes and LDR Xn eight bytes. Stores have corresponding variants.

**3. Concurrency:** A load, add and store sequence is not atomic. Two cores can read the same old value and lose one update. Use an atomic operation when required.

**Interview takeaway:** Explicit load/store instructions move data between memory and registers, while the ALU normally operates on registers.

#### Example: increment a memory-mapped value

```asm
LDR W0, [X1]       // load 32-bit value into register
ADD W0, W0, #1    // arithmetic on register
STR W0, [X1]       // store 32-bit result
```

The ADD does not access the addressed memory; it uses register operands. This design keeps common arithmetic separate from data-transfer instructions. Instructions such as LDP/STP transfer pairs, and atomic memory instructions are additional architectural operations rather than evidence that all arithmetic directly accesses memory.

The three-instruction increment is not atomic. Two cores could load the same old value before either stores a result. For shared RAM use suitable atomics or a lock. For MMIO, an apparently simple load/add/store can be wrong if a register has read-to-clear or write-one-to-clear semantics. Use documented register operations and OS accessors.

### What are ARM exception levels EL0 to EL3? {M}

ARMv8-A defines four **Exception Levels (ELs)** to provide privilege separation, security, virtualization and controlled access to hardware resources.

EL0 has the lowest privilege, and EL3 has the highest privilege.

|Exception level|Privilege|Purpose|Example|
|---|---|---|---|
|EL0|Lowest|User applications|Android apps, user processes|
|EL1|Privileged|Operating system|Linux kernel, OP-TEE (Secure EL1)|
|EL2|Higher|Virtualization|KVM, Xen, hypervisor|
|EL3|Highest|Secure monitor|TF-A BL31|

#### ARMv8-A architecture

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/what-are-arm-exception-levels-el0-to-el3-1.svg" alt="EL3 — Secure Monitor (TF-A BL31) · Non-secure EL2 — Hypervisor, Secure EL1 — OP-TEE, Non-secure EL1 — Linux Kernel, Non-secure EL0 — Applications, Secure EL0 — Trusted Applications"></div>

#### 1. EL0 — User Application Level

- Executes unprivileged applications.
- Cannot directly access privileged system registers.
- Must request kernel services through system calls.
- Memory access is restricted by MMU permissions.

**Example:** An application calls `read()`.

```c
read(fd, buffer, 100);
```

The system call wrapper executes:

```asm
svc #0
```

The CPU transitions from EL0 to EL1 in a conventional Linux configuration.

#### 2. EL1 — Operating System Level

- Executes the operating system kernel.
- Manages memory, processes and scheduling.
- Handles device drivers and interrupts.
- Configures stage-1 address translation.

**Important registers**

|Register|Purpose|
|---|---|
|`SCTLR_EL1`|MMU and cache control|
|`TTBR0_EL1`|Lower virtual address translation table|
|`TTBR1_EL1`|Upper virtual address translation table|
|`VBAR_EL1`|Exception vector base address|
|`ESR_EL1`|Exception syndrome|
|`FAR_EL1`|Fault address|

Linux normally runs at Non-secure EL1, while OP-TEE typically runs at Secure EL1.

#### 3. EL2 — Hypervisor Level

- Provides hardware-assisted virtualization.
- Manages and isolates virtual machines.
- Configures stage-2 address translation.
- Traps selected guest privileged operations.
- Supports virtual interrupt handling.

**Important registers**

|Register|Purpose|
|---|---|
|`HCR_EL2`|Hypervisor configuration and trapping|
|`VTTBR_EL2`|Stage-2 translation table base|
|`VTCR_EL2`|Stage-2 translation configuration|
|`VBAR_EL2`|Hypervisor exception vector|

**Example:** A guest OS requests a hypervisor service.

```asm
hvc #0
```

Typical transition: EL1 → EL2.

In virtualization, memory translation happens in two stages.

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/what-are-arm-exception-levels-el0-to-el3-2.svg" alt="Guest Virtual Address – VA · Intermediate Physical Address – IPA, Physical Address – PA"></div>

#### 4. EL3 — Secure Monitor Level

- Executes secure monitor firmware such as TF-A BL31.
- Manages transitions between Secure and Non-secure worlds.
- Handles Secure Monitor Calls (SMCs).
- Provides PSCI services for CPU power management.
- Controls security configuration and exception routing.

**Important registers**

|Register|Purpose|
|---|---|
|`SCR_EL3`|Security state and exception routing|
|`SPSR_EL3`|Saved processor state|
|`ELR_EL3`|Exception return address|
|`VBAR_EL3`|EL3 exception vector base address|
|`RVBAR_EL3`|Reset vector base address|

**Example:** Linux requests a secure service from OP-TEE through TF-A.

```asm
smc #0
```

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/what-are-arm-exception-levels-el0-to-el3-3.svg" alt="Linux EL1 · TF-A EL3, OP-TEE S-EL1, TF-A EL3, Linux EL1"></div>

#### 5. How does the CPU switch between exception levels?

|Instruction|Full form|Typical transition|
|---|---|---|
|`SVC`|Supervisor Call|EL0 → EL1|
|`HVC`|Hypervisor Call|EL1 → EL2|
|`SMC`|Secure Monitor Call|EL1/EL2 → EL3|
|`ERET`|Exception Return|Return to the saved execution context|

Actual routing depends on architecture configuration and trapping controls.

#### 6. How to check the current exception level?

```asm
mrs x0, CurrentEL
lsr x0, x0, #2
```

Or in C, from privileged firmware:

```c
unsigned int get_current_el(void)
{
    unsigned long el;

    asm volatile("mrs %0, CurrentEL" : "=r"(el));

    return (el >> 2) & 0x3;
}
```

|`CurrentEL` raw value|Exception level|
|---|---|
|`0x0`|EL0 (encoding only)|
|`0x4`|EL1|
|`0x8`|EL2|
|`0xC`|EL3|

Directly reading `CurrentEL` from EL0 is generally prohibited.

#### 7. Important interview follow-up questions

**Q. Can EL0 directly call EL3 using SMC?**

No. EL0 must normally request a kernel service using `SVC`, and the kernel can then issue `SMC`.

**Q. Can EL1 directly jump to EL3 using a branch instruction?**

No. A normal branch does not change privilege levels. An appropriate exception mechanism such as SMC is required.

**Q. Can Linux run at EL2?**

Yes. With Virtualization Host Extensions (VHE), the Linux host kernel can run at EL2.

**Q. Are EL2 and EL3 mandatory?**

No. EL0 and EL1 are mandatory in ARMv8-A, while EL2 and EL3 are optional.

**Q. Is EL2 more secure than Secure EL1?**

Not necessarily. Exception level and security state are separate concepts. A Non-secure EL2 hypervisor cannot ordinarily access Secure EL1 protected memory.

#### Interview-ready answer

ARMv8-A provides four exception levels for privilege separation. EL0 executes user applications, EL1 runs operating systems and device drivers, EL2 provides hardware-assisted virtualization and stage-2 memory translation, and EL3 executes secure monitor firmware responsible for TrustZone world switching and secure services. Transitions between these levels are performed through exceptions such as SVC, HVC and SMC, while ERET restores the previous execution context.

### How does a system call work on ARM64 Linux? {M}
**Short answer:** Userspace puts the syscall number in X8 and arguments in X0–X5, then executes SVC. The kernel handles the synchronous exception and returns a result in X0.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="EL0: SVC #0 to EL1: Syscall handler to EL0: ERET / result" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">EL0</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">SVC #0</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">EL1</text><text x="330" y="56" font-size="11" fill="#334155">Syscall handler</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">EL0</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">ERET / result</text></svg></div>

```asm
MOV X8, #172 // Linux arm64 getpid
SVC #0       // X0 = result
```

**1. Userspace preparation:** libc follows the Linux AArch64 syscall ABI: X8 contains the syscall number, X0–X5 contain up to six arguments.

**2. Kernel entry:** SVC raises a synchronous exception. Hardware saves return state; the kernel entry code saves registers and dispatches the syscall.

**3. Return:** The kernel places a result in X0 and restores userspace execution. Raw Linux syscall failures are negative error numbers; libc typically converts these into -1 and sets errno.

```c
#include <unistd.h>
pid_t pid = getpid();
```

**Interview takeaway:** A syscall is a controlled privilege transition, not an ordinary function call into kernel memory.

#### Complete example: write(fd, buf, len)

For a raw AArch64 Linux write syscall (number 64 in the standard arm64 ABI):

```asm
// X0 = fd, X1 = user buffer address, X2 = byte count
MOV X8, #64
SVC #0
// X0 = bytes written or raw negative errno
```

At a typical EL0-to-EL1 entry, the CPU selects the lower-EL AArch64 synchronous exception vector. Linux entry code saves the userspace register state, checks the syscall number and invokes the relevant implementation. For write, the VFS resolves the file descriptor to a file and dispatches through the appropriate file operations. The kernel validates user-provided ranges and uses appropriate user-access helpers when copying data. A syscall can block and the scheduler may run another task before it returns. It can return fewer bytes than requested, so userspace handles partial writes.

A raw negative errno is not the same as the libc return convention. The C library generally returns -1 and sets thread-local errno for this interface. Exact Linux function names and entry paths vary by kernel release.

### What happens when an ARM64 exception occurs? {M}
**Short answer:** Hardware saves the return address and prior PSTATE in ELR_ELx and SPSR_ELx, selects a vector using VBAR_ELx, and transfers control. Software saves needed general registers; ERET restores the saved execution state.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Exception: Hardware state save to Vector: VBAR_ELx to Handler: Save GPRs to ERET: Resume" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="80.625" y="36" font-size="13" font-weight="600" fill="#172554">Exception</text><text x="80.625" y="56" font-size="11" fill="#334155">Hardware state save</text><path d="M154.25 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="176.25" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="246.875" y="36" font-size="13" font-weight="600" fill="#172554">Vector</text><text x="246.875" y="56" font-size="11" fill="#334155">VBAR_ELx</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="413.125" y="36" font-size="13" font-weight="600" fill="#172554">Handler</text><text x="413.125" y="56" font-size="11" fill="#334155">Save GPRs</text><path d="M486.75 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="508.75" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="579.375" y="36" font-size="13" font-weight="600" fill="#172554">ERET</text><text x="579.375" y="56" font-size="11" fill="#334155">Resume</text></svg></div>

```asm
MRS X0, ESR_EL1 // exception syndrome
MRS X1, ELR_EL1 // exception return address
```

**1. Exception types:** Synchronous exceptions include system calls and faults. IRQ and FIQ are interrupt classes; SError reports certain asynchronous errors.

**2. Hardware entry:** The target EL's ELR and SPSR save return address and prior processor state. VBAR identifies the vector table, with the slot determined by exception type and origin.

**3. Software handler:** Kernel entry code saves general registers as required. ESR describes synchronous fault causes; FAR may contain the faulting address when valid.

**4. Return:** ERET restores execution state using ELR and SPSR. Depending on the cause, software may retry, resume elsewhere or terminate the process.

**Interview takeaway:** Hardware saves essential exception state, but software is responsible for preserving general-purpose registers as needed.

#### Vector-table selection and saved registers

AArch64 vector tables have 16 slots, each 128 bytes, grouped by exception origin (current EL with SP0, current EL with SPx, lower EL in AArch64, lower EL in AArch32) and type (synchronous, IRQ, FIQ, SError). The table base is aligned as required by the architecture.

For a normal AArch64 EL0 synchronous fault handled at EL1, the vector starts at VBAR_EL1+0x400. A data abort can provide an exception class and syndrome in ESR_EL1, and the faulting virtual address in FAR_EL1 when valid. ELR_EL1 identifies the architectural return address. Linux examines the cause and decides whether to repair the mapping, send a signal or report a kernel fault.

An asynchronous IRQ follows a different vector slot and uses the interrupt-controller interface to identify/acknowledge the source. Unlike Cortex-M's basic automatic register stack frame, AArch64 exception-entry software explicitly saves the general registers needed for the handler and return.

### What is the MMU? {M}
**Short answer:** The MMU translates virtual addresses into physical addresses using translation tables and enforces access permissions and memory attributes.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="CPU: Virtual address to MMU / TLB: Translation to Memory: Physical address" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">CPU</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Virtual address</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">MMU / TLB</text><text x="330" y="56" font-size="11" fill="#334155">Translation</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">Memory</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Physical address</text></svg></div>

```asm
MRS X0, TTBR0_EL1 // privileged: table base
```

**1. Why translation is needed:** Two processes can use the same virtual address while mapping to different physical pages. The MMU also enforces user/kernel access, read/write and execute permissions.

**2. Example:** With a 4 KiB page, virtual address 0x1234 has offset 0x234. If its virtual page maps to physical base 0x8000, the resulting physical address is 0x8234.

| System register | Role at EL1 |
|---|---|
| TTBR0_EL1 / TTBR1_EL1 | Translation table bases |
| TCR_EL1 | Translation configuration |
| MAIR_EL1 | Memory attribute encodings |
| SCTLR_EL1 | Controls including MMU enable |

**3. Failure:** An invalid mapping or permission violation raises a fault. Linux may resolve a valid demand-page fault or signal the process.

**Interview takeaway:** The MMU provides translation, isolation and memory attributes; the TLB accelerates translation.

#### Worked four-level page-table example

Assume 48-bit virtual addressing, 4 KiB granules and eight-byte translation descriptors.

```text
VA [47:39] [38:30] [29:21] [20:12] [11:0]
       L0      L1      L2      L3     offset
```

Each level uses a nine-bit index (512 entries). TTBR0_EL1 or TTBR1_EL1 selects the applicable root. A table descriptor supplies the base of the next table; a valid terminal page descriptor supplies the physical page base and attributes. Supported block descriptors can terminate the walk at a higher level. The low 12-bit offset is combined with the page base for a 4 KiB page.

Attributes control read/write privilege, executable permission, cacheability and shareability. An invalid descriptor can cause a translation fault; a valid mapping with insufficient permission can cause a permission fault. TLB entries cache the result, so the hardware need not repeat the complete walk for each load. The granule and address width determine the actual table layout; 4 KiB and four levels are examples, not universal ARM64 requirements.

### What is a TLB and what happens on a TLB miss? {M}

#### 1. What is TLB?

**TLB (Translation Lookaside Buffer)** is a small, high-speed hardware cache inside the MMU that stores recently used virtual-to-physical address translations.

Its purpose is to avoid repeated page table walks.

Without a TLB, accessing memory using a four-level page table could require:

- Four memory accesses for page table traversal.
- One memory access for actual data.

With a TLB hit, the MMU can directly obtain the physical page address without walking the page tables.

#### 2. What does a TLB store?

A simplified TLB entry looks like this:

| Virtual page | Physical page | ASID | Permission |
|---|---|---|---|
| 0x40001000 | 0x80005000 | 1 | RW |
| 0x50002000 | 0x90006000 | 1 | RO |
| 0x40001000 | 0x70003000 | 2 | RW |

A TLB entry typically contains:

- Virtual page number.
- Physical page number.
- ASID (Address Space Identifier).
- Access permissions.
- Memory attributes.
- Page size.
- VMID when virtualization applies.

#### 3. How does TLB work?

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU generates virtual address</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Check TLB</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Hit → Get physical page address</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Miss → Hardware page table walk<br>Valid mapping? → No → Translation fault<br>Yes → Update TLB → Get physical page address</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Check permissions</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Allowed → Access memory</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Denied → Permission fault</div></div></div>

##### First memory access — TLB miss

```asm
LDR X0, [X1]
```

Suppose:

```c
X1 = 0x40001234;
```

The MMU performs a page table walk and obtains:

```c
VA = 0x40001234;
PA = 0x80005234;
```

It caches the page translation in the TLB.

##### Second memory access — TLB hit

```c
VA = 0x40001238;
```

This address belongs to the same 4 KB page.

The MMU uses the cached translation:

```c
Physical page = 0x80005000;
Offset        = 0x238;

PA = 0x80005238;
```

No page table walk is required.

#### 4. What data structure does TLB use?

TLBs typically use **fully associative or set-associative hardware caches**, depending on the processor implementation.

Unlike multilevel page tables, the TLB does not require tree traversal.

| Feature | TLB | Page table |
|---|---|---|
| Location | CPU/MMU hardware | Main memory |
| Structure | Associative cache | Multilevel radix tree |
| Speed | Very fast | Relatively slower |
| Capacity | Limited | Much larger |
| Management | Primarily hardware | OS or firmware |
| Purpose | Cache translations | Maintain mappings |

#### 5. What is TLB invalidation?

**TLB invalidation is the process of removing cached address translations so that the CPU no longer uses outdated mappings or permissions.**

##### Why is it required?

Suppose initially:

| Virtual address | Physical address |
|---|---|
| 0x40001000 | 0x80005000 |

Both the page table and TLB contain this mapping.

Now the OS wants to change the mapping:

```c
Old PA = 0x80005000;
New PA = 0x90006000;
```

If the page table changes without proper TLB maintenance, the following inconsistency can occur.

| Component | VA | PA |
|---|---|---|
| Page table | 0x40001000 | 0x90006000 |
| TLB | 0x40001000 | 0x80005000 |

The CPU may continue accessing the old physical page.

This is called a **stale TLB entry**.

After invalidation, the next access obtains the updated translation through a page table walk.

#### 6. When is TLB invalidation required?

- Unmapping virtual memory.
- Changing a physical page mapping.
- Changing page access permissions.
- Changing relevant memory attributes.
- Reusing an ASID.
- Modifying virtualization stage-2 mappings.

#### 7. How to invalidate TLB in ARMv8-A?

ARM provides the `TLBI` (TLB Invalidate) instruction.

##### Invalidate all EL1/EL0 translations for the current VMID

```asm
DSB ISHST
TLBI VMALLE1IS
DSB ISH
ISB
```

##### Invalidate a specific virtual address

Assuming a 4 KB page and a low virtual address:

```asm
LDR X0, =0x40001000

LSR X0, X0, #12    // Remove page offset

DSB ISHST
TLBI VAAE1IS, X0   // Invalidate VA across ASIDs
DSB ISH
ISB
```

##### Why are barriers required?

| Instruction | Purpose |
|---|---|
| `DSB ISHST` | Ensure preceding page table writes are visible before invalidation |
| `TLBI` | Invalidate cached translations |
| `DSB ISH` | Wait for invalidation completion |
| `ISB` | Synchronize subsequent instruction execution on the current CPU |

Arm requires appropriate synchronization around [TLB maintenance operations](https://documentation-service.arm.com/static/670e4dc89fbc7343d3e4cee1#page=29).

**Important:** When replacing certain valid mappings, such as changing the physical output address, ARM generally requires a **Break-Before-Make (BBM)** sequence.

1. Mark the old page table entry invalid.
2. Execute the required barriers and TLB invalidation.
3. Install the new valid page table entry.
4. Synchronize the new mapping before use.

#### 8. Different TLBI instructions

| Instruction | Purpose |
|---|---|
| `TLBI VMALLE1` | Invalidate EL1/EL0 translations locally for current VMID |
| `TLBI VMALLE1IS` | Same operation across the Inner Shareable domain |
| `TLBI VAE1IS, X0` | Invalidate by virtual address and ASID |
| `TLBI VAAE1IS, X0` | Invalidate by virtual address across all ASIDs |
| `TLBI ASIDE1IS, X0` | Invalidate non-global translations for an ASID |
| `TLBI ALLE2IS` | Invalidate EL2 translations |
| `TLBI ALLE3IS` | Invalidate EL3 translations |
| `TLBI VMALLS12E1IS` | Invalidate stage-1 and stage-2 translations for current VMID |

`IS` means **Inner Shareable**.

#### 9. What is ASID? Why is it required?

ASID stands for **Address Space Identifier**.

It allows translations belonging to different processes to coexist in the TLB.

| Process | ASID | VA | PA |
|---|---:|---|---|
| Process A | 1 | 0x4000 | 0x8000 |
| Process B | 2 | 0x4000 | 0x9000 |

When the CPU switches from Process A to Process B, the MMU uses the appropriate ASID to distinguish their non-global translations.

**Therefore, a complete TLB flush is not required during every process context switch.**

#### 10. What is TLB shootdown?

In a multicore system, multiple CPU cores may cache the same translation.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU0 changes page mapping</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Broadcast TLB invalidation</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU0 TLB</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU1 TLB</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU2 TLB</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU3 TLB</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Old translation invalidated</div></div></div>

Removing stale translations from other CPU cores is called **TLB shootdown**.

ARM supports hardware-broadcast TLB invalidation using instructions such as `TLBI VAAE1IS`.

#### 11. TLB vs Data Cache

| Feature | TLB | Data Cache |
|---|---|---|
| Stores | Address translations | Actual memory data |
| Purpose | Faster address translation | Faster data access |
| Miss handling | Page table walk | Fetch from lower cache or memory |
| Maintenance | `TLBI` | `DC` instructions |

**Invalidating the TLB does not automatically invalidate the data cache.**

#### Interview answer

A TLB is a hardware cache inside the MMU that stores recently used virtual-to-physical address translations to avoid repeated page table walks. TLB invalidation removes stale translations when mappings or permissions change. ARM provides `TLBI` instructions along with `DSB` and `ISB` barriers to ensure correct synchronization across processors.

### How does a memory access travel from CPU to DRAM? {M}
When a user-space process accesses memory, the CPU generates a **virtual address**, which is translated into a **physical address** by the MMU. The CPU then checks the cache hierarchy before accessing DRAM.

#### 1. Complete memory access flow

<figure style="max-width:480px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 530" width="100%" role="img" aria-label="Memory access flow" font-family="system-ui,sans-serif"><defs><marker id="dram-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#64748b"/></marker></defs><rect x="20" y="8" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="26" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">User-space process</text><text x="133" y="42" font-size="10" fill="#334155" text-anchor="middle">int x = *ptr;</text><path d="M133 54 V67" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="69" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="87" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">CPU / Load Store Unit</text><text x="133" y="103" font-size="10" fill="#334155" text-anchor="middle">Generates virtual address</text><path d="M133 115 V128" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="130" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="148" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">MMU / TLB</text><text x="133" y="164" font-size="10" fill="#334155" text-anchor="middle">Virtual → Physical address</text><path d="M133 176 V189" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="191" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="209" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">L1 Data Cache</text><text x="133" y="225" font-size="10" fill="#334155" text-anchor="middle">Fastest data cache</text><path d="M133 237 V250" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="252" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="270" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">L2 Cache</text><text x="133" y="286" font-size="10" fill="#334155" text-anchor="middle">Larger, slower cache</text><path d="M133 298 V311" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="313" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="331" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">L3 / Last Level Cache</text><text x="133" y="347" font-size="10" fill="#334155" text-anchor="middle">Often shared across cores</text><path d="M133 359 V372" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="374" width="226" height="46" rx="7" fill="#e0f2fe" stroke="#64748b"/><text x="133" y="392" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">Memory Controller</text><text x="133" y="408" font-size="10" fill="#334155" text-anchor="middle">Schedules DRAM commands</text><path d="M133 420 V443" stroke="#64748b" fill="none" marker-end="url(#dram-arrow)"/><rect x="20" y="445" width="226" height="46" rx="7" fill="#dcfce7" stroke="#16a34a"/><text x="133" y="463" font-size="12" font-weight="600" fill="#0f172a" text-anchor="middle">DRAM / DDR RAM</text><text x="133" y="479" font-size="9" fill="#334155" text-anchor="middle">Channel → Rank → Bank → Row → Column</text><path d="M246 153 H264 V181 H246" stroke="#d97706" fill="none" stroke-dasharray="4 2" marker-end="url(#dram-arrow)"/><g font-size="10" fill="#b45309"><text x="270" y="150">TLB miss</text><text x="270" y="163">Page table</text><text x="270" y="176">walk</text></g><g font-size="9" fill="#64748b"><text x="143" y="247">Miss</text><text x="143" y="308">Miss</text><text x="143" y="369">Miss</text></g><path d="M20 468 H8 V92 H18" stroke="#16a34a" stroke-width="1.5" fill="none" marker-end="url(#dram-arrow)"/><text x="133" y="514" text-anchor="middle" font-size="11" fill="#15803d">Requested data returns to CPU</text></svg><figcaption>Simplified read path for a typical modern CPU. Address translation and cache lookup may overlap.</figcaption></figure>

#### 2. Step-by-step explanation

**Step 1: User process generates a memory request**

```c
int a = 10;
int *ptr = &a;
int x = *ptr;
```

Assuming the compiler generates an actual load instruction, the CPU executes it to read memory.

For ARM64:

```asm
LDR W0, [X1]
```

Here, `X1` contains the virtual address.

**Step 2: MMU checks the TLB**

The Memory Management Unit (MMU) checks the Translation Lookaside Buffer (TLB).

- **TLB hit:** Physical page address is obtained directly.
- **TLB miss:** Hardware performs a page table walk on modern ARM64 and x86 processors.

The TLB caches address translations, not actual application data.

**Step 3: Page table walk**

For a typical Linux ARM64 system using four-level page tables:

```text
PGD → PUD → PMD → PTE
```

The MMU uses the page table base register (`TTBR0_EL1` on ARM64 for user-space addresses) to locate the page tables.

The page table entry contains information such as the physical page frame, access permissions and memory attributes.

**Step 4: Virtual-to-physical address translation**

For a 4 KB page:

<figure style="max-width:480px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 138" width="100%" role="img" aria-label="Virtual to physical address translation" font-family="system-ui,sans-serif" text-anchor="middle"><g fill="#dbeafe" stroke="#3b82f6"><rect x="4" y="5" width="208" height="37" rx="4"/><rect x="4" y="90" width="208" height="37" rx="4"/></g><g fill="#dcfce7" stroke="#16a34a"><rect x="214" y="5" width="102" height="37" rx="4"/><rect x="214" y="90" width="102" height="37" rx="4"/></g><g fill="#0f172a" font-size="11"><text x="108" y="20">Virtual page number</text><text x="108" y="34">0x12345</text><text x="265" y="20">Page offset</text><text x="265" y="34">0x678</text><text x="108" y="105">Physical page number</text><text x="108" y="119">0xABCDE</text><text x="265" y="105">Same offset</text><text x="265" y="119">0x678</text></g><path d="M108 42 V87" stroke="#3b82f6" stroke-width="1.5"/><path d="M103 81 L108 88 L113 81" fill="#3b82f6"/><rect x="56" y="52" width="104" height="24" rx="4" fill="#64748b"/><text x="108" y="68" font-size="11" fill="white">MMU translation</text><path d="M265 42 V88" stroke="#16a34a" stroke-dasharray="3 2"/></svg><figcaption>Virtual address — example</figcaption></figure>

Virtual address: `0x12345678`

Physical address: `0xABCDE678`

The page number changes, but the page offset remains the same.

**Step 5: Page fault handling (if required)**

If the page is not mapped or access permissions are violated, the CPU generates a synchronous exception.

The Linux kernel page fault handler may allocate a physical page, load data from a file or swap, update the page table and retry the instruction.

If the access is invalid and cannot be resolved, Linux typically sends `SIGSEGV` to the process.

**Step 6: CPU checks the cache hierarchy**

Once the address translation and permission checks are resolved, the CPU obtains data through the cache hierarchy.

| Memory level | Approximate latency |
|---|---:|
| L1 cache | 1 ns |
| L2 cache | 3–5 ns |
| L3 cache | 10–30 ns |
| DRAM | 60–120 ns |

These are illustrative values and vary by processor.

If data is available in a cache, DRAM access is unnecessary. Data may also be obtained from another CPU core's cache through the cache-coherency mechanism.

**Step 7: SoC interconnect and memory controller**

If the cache hierarchy cannot supply the data, the request travels through the system interconnect to the memory controller.

On ARM-based SoCs, this may involve an AXI or coherent interconnect.

The memory controller translates the system physical address into DRAM-specific addressing:

- Channel
- Rank
- Bank
- Row
- Column

**Step 8: DRAM access**

The memory controller issues DDR commands:

| Command | Purpose |
|---|---|
| `ACTIVATE` | Opens a row into the row buffer |
| `READ` | Reads the requested column data |
| `WRITE` | Writes data into the selected location |
| `PRECHARGE` | Closes the active row |

If the required row is already open, the controller can avoid another activation.

**Step 9: Data returns to CPU**

The requested data returns through the memory controller and interconnect. It typically fills the appropriate caches as a cache line (commonly 64 bytes), and the requested value is delivered to the CPU register.

The instruction completes.

#### 3. What happens during a memory write?

For a typical write-back, write-allocate cache:

```c
*ptr = 20;
```

```text
CPU → Store Buffer → L1 Cache
                         ↓
                    Dirty cache line
                         ↓
                 Eventual write-back
                         ↓
                  Memory Controller
                         ↓
                        DRAM
```

A CPU write does not necessarily update DRAM immediately.

#### 4. Important interview follow-up questions

| Question | Answer |
|---|---|
| Does every memory access enter kernel mode? | No, only when an exception or another kernel entry is required. |
| Does every TLB miss cause a page fault? | No, a valid page table entry can resolve it. |
| Does every cache miss access DRAM? | No, another cache level or core may supply data. |
| Where are page tables stored? | Physical memory; their entries can also be cached. |
| Who configures page tables? | The OS kernel. |
| Who translates virtual addresses? | MMU hardware. |
| Who manages DDR timing? | Memory controller. |
| Does `volatile` bypass CPU cache? | No. |

**Interview-ready answer:** A user-space memory access generates a virtual address. The MMU translates it using the TLB or a page table walk and verifies access permissions. The CPU checks its cache hierarchy. If the data cannot be supplied by caches, the request travels through the system interconnect to the memory controller, which issues DDR commands to retrieve data from DRAM. The data returns to the CPU, completing the instruction.


### What happens when malloc(4 KB) is called on ARM64 Linux? {M}
**Short answer:** The allocator may reuse a free chunk or obtain virtual memory via brk/mmap. A first write to an unbacked anonymous page can fault, causing Linux to allocate a physical page and update the mapping. Allocation is not necessarily page-aligned.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="malloc: Allocator to brk / mmap: If needed to Page fault: If unbacked to Physical page: Retry" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="80.625" y="36" font-size="13" font-weight="600" fill="#172554">malloc</text><text x="80.625" y="56" font-size="11" fill="#334155">Allocator</text><path d="M154.25 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="176.25" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="246.875" y="36" font-size="13" font-weight="600" fill="#172554">brk / mmap</text><text x="246.875" y="56" font-size="11" fill="#334155">If needed</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="413.125" y="36" font-size="13" font-weight="600" fill="#172554">Page fault</text><text x="413.125" y="56" font-size="11" fill="#334155">If unbacked</text><path d="M486.75 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="508.75" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="579.375" y="36" font-size="13" font-weight="600" fill="#172554">Physical page</text><text x="579.375" y="56" font-size="11" fill="#334155">Retry</text></svg></div>

```c
char *p = malloc(4096);
if (p) { p[0] = 'A'; free(p); }
```

**1. Allocator:** malloc is a libc function, not a syscall. It checks existing free chunks and may return a pointer without entering the kernel.

**2. Virtual memory:** If needed, glibc obtains more space through brk or mmap. The kernel creates or extends virtual mappings.

**3. First write:** A store to an unbacked anonymous page can trigger a page fault. Linux checks the VMA, allocates and zeroes physical memory as needed, updates page tables and retries the instruction.

```asm
MOV X0, #4096
BL malloc
CBZ X0, failed
MOV W1, #65
STRB W1, [X0]
failed:
```

**4. Important details:** ARM64 Linux may use 4, 16 or 64 KiB base pages. A 4096-byte allocation need not be page-aligned, and allocator metadata can touch pages before the application does. free may retain memory in the allocator.

**Interview takeaway:** Virtual allocation and physical backing are separate; demand paging often defers physical allocation until access.

#### Why a 4096-byte allocation does not equal one physical page

Suppose malloc returns virtual address 0x40001020. The requested interval of 4096 bytes ends just before 0x40002020. With 4 KiB pages, it spans two pages because the starting offset is 0x20. The allocator may already have mapped and touched either page. An initial write can generate a minor fault for anonymous demand allocation; later accesses usually reuse the established mapping.

On a Linux system, compare virtual versus resident usage using /proc/PID/maps and /proc/PID/smaps or smaps_rollup. Use getconf PAGESIZE to check the configured page size. The allocator can reuse freed chunks without returning them to the kernel immediately; a large mapping may instead be unmapped, depending on allocator behavior.

Virtual memory overcommit means a successful allocation does not universally guarantee that every future page touch can be backed under memory pressure. Also, physically contiguous backing is not guaranteed. For DMA in a Linux driver, allocate/map using the kernel DMA API, rather than treating a malloc pointer as a bus address.

### What is cache coherency? {M}
**Short answer:** Hardware keeps coherent copies of a cache line consistent across cores. A writer typically obtains ownership and invalidates other copies; a later coherent reader obtains the updated value. DRAM need not be updated immediately.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Core 0: a = 20 to Coherency fabric: Invalidate to Core 1: Reload = 20" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">Core 0</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">a = 20</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">Coherency fabric</text><text x="330" y="56" font-size="11" fill="#334155">Invalidate</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">Core 1</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Reload = 20</text></svg></div>

```c
/* Use proper synchronization for shared data. */
smp_store_release(&flag, 1);
/* Other CPU: smp_load_acquire(&flag) */
```

**1. Without coherency:** Core 0 and Core 1 both cache a = 10. Core 0 writes 20; without coordination, Core 1 could keep reading stale 10.

**2. With coherency:** Core 0 requests write ownership, other copies are invalidated, and a later coherent read obtains 20 from the appropriate cache or memory. This works at cache-line granularity.

| MESI state | Meaning |
|---|---|
| M | Modified, dirty and exclusive |
| E | Exclusive and clean |
| S | Shared and clean |
| I | Invalid |

MESI is an illustrative protocol; real Arm implementations vary.

**3. CPU vs DMA:** Non-coherent DMA may require cleaning before a device reads CPU-written buffers and invalidating stale CPU copies before reading device-written data. Linux DMA APIs manage these transitions.

**4. Limitation:** Coherency does not make a++ atomic or enforce ordering between different addresses.

**Interview takeaway:** Coherency keeps cached copies consistent; synchronization and memory barriers solve separate ordering and atomicity problems.

#### Cache-line ownership: practical multicore example

Assume an illustrative 64-byte cache line contains two variables. Initially both cores cache the line in shared state. Core 0 writes one variable; the coherency protocol obtains exclusive write ownership and invalidates other copies. Core 1's next read of a variable on that line requests a valid copy. The line may be supplied directly by another cache even while DRAM still contains the old value.

If the cores continuously update different variables in the same cache line, ownership can repeatedly move between cores: this is false sharing. Separating hot per-core variables into different cache lines can improve throughput, at the cost of extra memory. Verify actual line size and measure the effect.

Coherence of a location does not impose every desired ordering relationship across locations. Publishing a flag and associated data still requires release/acquire or another synchronization protocol. A C data race remains undefined even on coherent hardware. Non-coherent devices require a separate DMA ownership/cache-maintenance strategy.

### How does the `volatile` keyword affect ARM load and store instructions, and why is it insufficient for synchronization? {M}

The `volatile` keyword in C tells the compiler that a variable may change unexpectedly, so accesses to that variable must not be optimized away.

In ARM processors, `volatile` affects how the compiler generates **LDR (Load Register)** and **STR (Store Register)** instructions. However, it does not guarantee atomicity, memory ordering or multicore synchronization.

#### 1. Without volatile

Consider a memory-mapped hardware status register:

```c
#define STATUS_REG (*(uint32_t *)0x40001000U)

while ((STATUS_REG & 1) == 0)
{
}
```

The compiler may assume that `STATUS_REG` does not change inside the loop.

Possible optimized ARM assembly:

```asm
LDR R0, =0x40001000
LDR R1, [R0]

LOOP:
    TST R1, #1
    BEQ LOOP
```

Here, `LDR` executes only once.

Even if the hardware changes the register value, the CPU continues checking the old value stored in R1. This could result in an infinite loop.

#### 2. With volatile

```c
#define STATUS_REG (*(volatile uint32_t *)0x40001000U)

while ((STATUS_REG & 1) == 0)
{
}
```

Possible ARM assembly:

```asm
LDR R0, =0x40001000

LOOP:
    LDR R1, [R0]
    TST R1, #1
    BEQ LOOP
```

Now, `LDR` executes during every iteration.

<figure style="max-width:600px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 260" width="100%" role="img" aria-label="Without volatile, the loop checks the old value. With volatile, the loop loads the register every iteration." font-family="system-ui,sans-serif" text-anchor="middle"><g font-size="16" font-weight="600" fill="currentColor"><text x="150" y="22">Without volatile</text><text x="450" y="22">With volatile</text></g><g fill="#fee2e2" stroke="#dc2626"><rect x="35" y="40" width="230" height="45" rx="6"/><rect x="35" y="112" width="230" height="35" rx="6"/><rect x="35" y="172" width="230" height="35" rx="6"/></g><g fill="#dcfce7" stroke="#15803d"><rect x="335" y="40" width="230" height="45" rx="6"/><rect x="335" y="112" width="230" height="35" rx="6"/><rect x="335" y="172" width="230" height="35" rx="6"/></g><g font-size="14" fill="#172554"><text x="150" y="58">LDR R1, [R0]</text><text x="150" y="75" font-size="11">Read only once</text><text x="150" y="134">TST R1, #1</text><text x="150" y="194">BEQ LOOP</text><text x="450" y="67">LDR R1, [R0]</text><text x="450" y="134">TST R1, #1</text><text x="450" y="194">BEQ LOOP</text></g><g stroke="#64748b" stroke-width="2" fill="none"><path d="M150 85v27m-5-6 5 6 5-6 M150 147v25m-5-6 5 6 5-6 M450 85v27m-5-6 5 6 5-6 M450 147v25m-5-6 5 6 5-6"/></g><path d="M265 190H287V100H150V112m-5-6 5 6 5-6" fill="none" stroke="#dc2626" stroke-width="2"/><path d="M565 190H587V32H450V40m-5-6 5 6 5-6" fill="none" stroke="#15803d" stroke-width="2"/><text x="150" y="240" fill="#dc2626" font-size="14">Checks old value</text><text x="450" y="240" fill="#15803d" font-size="14">Reads every iteration</text></svg></figure>

Assuming the hardware register is mapped with appropriate Device memory attributes, each load reads the memory-mapped peripheral register.

#### 3. Effect of volatile on STR instructions

Without volatile:

```c
uint32_t *reg = (uint32_t *)0x40001000U;

*reg = 10;
*reg = 20;
```

The compiler may eliminate the first write because it is overwritten immediately.

```asm
MOV R1, #20
STR R1, [R0]
```

With volatile:

```c
volatile uint32_t *reg =
    (volatile uint32_t *)0x40001000U;

*reg = 10;
*reg = 20;
```

Possible assembly:

```asm
MOV R1, #10
STR R1, [R0]

MOV R1, #20
STR R1, [R0]
```

Both write operations are preserved. This is important for hardware registers where each write may trigger a different hardware operation.

#### 4. Why volatile does not guarantee atomicity

Consider two CPU cores incrementing the same variable.

```c
volatile int count = 0;

count++;
```

Equivalent ARM assembly:

```asm
LDR R1, [R0]      // Read count
ADD R1, R1, #1    // Increment count
STR R1, [R0]      // Write count
```

Although `count++` is a single C statement, it involves three operations.

**Race condition between two CPU cores**

| CPU Core 0 | CPU Core 1 | Memory |
|---|---|---|
| LDR → 0 | — | 0 |
| — | LDR → 0 | 0 |
| ADD → 1 | — | 0 |
| — | ADD → 1 | 0 |
| STR → 1 | — | 1 |
| — | STR → 1 | 1 |

**Expected count:** 2

**Actual count:** 1

One increment is lost. This is called a **race condition**.

**Solution: Atomic operations**

ARM64 provides exclusive load and store instructions:

```asm
RETRY:
    LDXR W1, [X0]
    ADD  W1, W1, #1
    STXR W2, W1, [X0]
    CBNZ W2, RETRY
```

- `LDXR`: Load exclusive and establish an exclusive reservation.
- `ADD`: Increment the value.
- `STXR`: Attempt an exclusive store.
- `CBNZ`: Retry if the exclusive store fails.

Processors supporting ARM LSE also provide atomic instructions such as `LDADD`.

These instructions provide atomic read-modify-write operations. Additional ordering semantics may be required depending on the synchronization protocol.

#### 5. Why volatile does not guarantee memory ordering

Consider two CPU cores sharing the following variables:

```c
volatile int data = 0;
volatile int flag = 0;

// CPU Core 0
data = 100;
flag = 1;

// CPU Core 1
if (flag == 1)
    value = data;
```

The compiler may generate:

```asm
// CPU Core 0
STR W0, [X1]      // data = 100
STR W2, [X3]      // flag = 1

// CPU Core 1
LDR W4, [X3]      // Read flag
CBZ W4, END
LDR W5, [X1]      // Read data

END:
```

Despite using volatile, ARM's weak memory ordering can allow Core 1 to observe `flag = 1` before observing `data = 100`.

This can occur because of CPU and memory-system mechanisms such as:

- Store buffers.
- Load/store scheduling.
- Speculative execution.
- Memory transaction ordering.

Also, volatile variables do not make this example valid thread synchronization under the standard C memory model.

**Solution: Acquire and release semantics**

```asm
// CPU Core 0
STR  W0, [X1]     // data = 100
STLR W2, [X3]     // Release store flag = 1

// CPU Core 1
LDAR W4, [X3]     // Acquire load flag
CBZ  W4, END
LDR  W5, [X1]     // Read data = 100

END:
```

`STLR` and `LDAR` enforce the required memory ordering when the acquire load observes the release store.

In Linux kernel code:

```c
// CPU Core 0
WRITE_ONCE(data, 100);
smp_store_release(&flag, 1);

// CPU Core 1
if (smp_load_acquire(&flag) == 1)
    value = READ_ONCE(data);
```

In portable userspace C, use C11 atomics or appropriate synchronization primitives.

#### 6. Does volatile bypass the CPU cache?

**No.** Volatile is a compiler-level mechanism.

<figure style="max-width:600px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 322" width="100%" role="img" aria-label="Volatile C code reaches the compiler, load/store unit and memory attributes, which determine normal memory or device memory." font-family="system-ui,sans-serif" text-anchor="middle"><g fill="#e2e8f0" stroke="#64748b"><rect x="145" y="5" width="310" height="38" rx="6"/><rect x="145" y="123" width="310" height="38" rx="6"/><rect x="145" y="183" width="310" height="38" rx="6"/><rect x="15" y="263" width="260" height="54" rx="6"/><rect x="325" y="263" width="260" height="54" rx="6"/></g><rect x="145" y="63" width="310" height="40" rx="6" fill="#dbeafe" stroke="#2563eb"/><g font-size="14" fill="#172554"><text x="300" y="29">C code with volatile</text><text x="300" y="79" font-weight="600">Compiler</text><text x="300" y="95" font-size="12">Preserves required LDR/STR accesses</text><text x="300" y="147">CPU Load/Store Unit</text><text x="300" y="207">MMU / Memory attributes</text><text x="145" y="284" font-weight="600">Normal memory</text><text x="145" y="302">CPU cache / RAM</text><text x="455" y="284" font-weight="600">Device memory</text><text x="455" y="302">MMIO peripheral</text></g><g stroke="#64748b" stroke-width="2" fill="none"><path d="M300 43v20m-5-6 5 6 5-6 M300 103v20m-5-6 5 6 5-6 M300 161v22m-5-6 5 6 5-6 M300 221v20H145v22m-5-6 5 6 5-6 M300 241H455v22m-5-6 5 6 5-6"/></g></svg></figure>

Whether an access is cacheable depends on the memory attributes configured through the MMU or MPU, not on the volatile keyword.

#### 7. Where is volatile used in embedded systems?

| Use case | Why volatile is used |
|---|---|
| Memory-mapped registers | Hardware can change register values |
| Hardware status polling | Forces repeated register reads |
| Peripheral control registers | Preserves required writes |
| ISR-shared flags in bare-metal code | Prevents compiler from caching the flag in a register |
| Hardware timer registers | Values change independently of software |

ISR-shared variables may additionally require atomic operations, interrupt masking or memory barriers depending on their size, access pattern and platform.

In Linux device drivers, prefer `readl()`, `writel()` and other appropriate MMIO accessors instead of directly dereferencing volatile pointers.

#### 8. Volatile vs atomic vs memory barrier

| Feature | Volatile | Atomic operations | Memory barrier |
|---|---|---|---|
| Prevents elimination of required accesses | Yes | Yes | Not by itself |
| Atomic read-modify-write | No | Yes, with appropriate operation | No |
| CPU memory ordering | No | Depends on ordering semantics | Yes |
| Flushes CPU cache | No | No | No |
| Multicore synchronization | Insufficient | Yes, with correct semantics | Part of synchronization |
| Typical ARM instructions | LDR, STR | LDXR, STXR, LDADD | DMB, DSB |

#### 9. Important interview points

- `volatile` primarily affects compiler optimization.
- It does not disable CPU out-of-order or speculative execution.
- It does not bypass or flush the CPU cache.
- It does not make `count++` atomic.
- It does not automatically generate `DMB`, `DSB`, `LDAR` or `STLR` instructions.
- It does not prevent race conditions.

**Interview key point:** Volatile tells the compiler not to optimize away required memory accesses, but it does not tell the CPU how to order those accesses. For synchronization, use atomic operations, memory barriers, acquire-release semantics or locks as appropriate.

### Explain memory barrier in brief. {M}

**Explain DMB, DSB and ISB in ARM64.**

ARM processors support **out-of-order execution, speculative execution and memory access reordering** to improve performance. Memory barriers are used to enforce the required ordering and synchronization.

|Instruction|Full form|Purpose|
|---|---|---|
|`DMB`|Data Memory Barrier|Ensures memory access ordering|
|`DSB`|Data Synchronization Barrier|Ensures completion of preceding memory operations|
|`ISB`|Instruction Synchronization Barrier|Ensures subsequent instructions execute with the updated processor context|

#### 1. DMB — Data Memory Barrier

DMB ensures that memory accesses before the barrier are observed in the required order relative to memory accesses after the barrier.

It does not necessarily wait for all previous memory operations to complete before executing unrelated instructions.

#### Example — Multicore synchronization

Suppose CPU0 writes data and informs CPU1 through a flag.

```c
// CPU0
data = 100;
flag = 1;
```

Due to memory reordering, CPU1 might observe `flag = 1` before observing the updated data.

**Solution using DMB**

```c
// CPU0
data = 100;

asm volatile("dmb ish" ::: "memory");

flag = 1;
```

```c
// CPU1
if (flag == 1) {
    asm volatile("dmb ish" ::: "memory");

    value = data;
}
```

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/explain-memory-barrier-in-brief-1.svg" alt="Write data = 100 → DMB → Write flag = 1 → CPU1 observes flag → DMB → CPU1 reads updated data"></div>

These snippets illustrate hardware ordering. Production C code should use atomics or appropriate kernel synchronization primitives to avoid data races.

**Use cases**

- Multicore communication.
- Shared memory synchronization.
- DMA descriptor ordering.
- Producer-consumer synchronization.

#### 2. DSB — Data Synchronization Barrier

DSB ensures that preceding memory accesses and relevant maintenance operations covered by the barrier complete before subsequent instructions execute.

DSB provides stronger synchronization than DMB.

#### Example — Cache maintenance

```asm
dc cvac, x0       // Clean cache line to point of coherency
dsb sy            // Wait for completion
```

Here, DSB ensures that the cache clean operation completes before execution continues.

#### Example — Before entering low-power mode

```asm
str w0, [x1]      // Write configuration register
dsb sy            // Ensure required accesses complete
wfi               // Wait for interrupt
```

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/explain-memory-barrier-in-brief-2.svg" alt="Memory Write → DSB → Wait for Completion → Execute Next Instruction"></div>

**Use cases**

- Cache maintenance.
- TLB invalidation.
- MMU configuration sequences.
- Before entering low-power states.
- Hardware register synchronization where required.

A DSB does not guarantee that a peripheral has finished its internal operation. A status register check may still be required.

#### 3. ISB — Instruction Synchronization Barrier

ISB synchronizes the instruction stream so that subsequent instructions are fetched and executed using the updated processor context.

It is commonly described as flushing the instruction pipeline.

#### Example — Enabling MMU

```asm
mrs x0, SCTLR_EL1
orr x0, x0, #1
msr SCTLR_EL1, x0
isb
```

|Instruction|Functionality|
|---|---|
|`mrs`|Read system control register|
|`orr`|Set MMU enable bit|
|`msr`|Update system control register|
|`isb`|Ensure subsequent instructions use the updated configuration|

This assumes page tables and other required MMU settings are already configured and synchronized.

#### Example — Updating exception vector table

```asm
ldr x0, =vector_table
msr VBAR_EL1, x0
isb
```

**Use cases**

- Enabling or disabling MMU.
- Changing system registers.
- Updating exception vector base address.
- Instruction cache maintenance.
- Context synchronization after TLB maintenance.

#### 4. Real-world example — TLB invalidation

This is an important example for kernel and BSP interviews.

```asm
dsb ishst
tlbi vmalle1is
dsb ish
isb
```

|Instruction|Purpose|
|---|---|
|`dsb ishst`|Ensure preceding page table writes complete|
|`tlbi vmalle1is`|Invalidate relevant EL1 stage-1 TLB entries across the inner-shareable domain|
|`dsb ish`|Wait for TLB invalidation to complete|
|`isb`|Synchronize subsequent instruction execution on the current CPU|

#### 5. What are SY, ISH, OSH and ST?

These specify barrier scope or access type.

|Option|Meaning|
|---|---|
|`SY`|Full system, loads and stores|
|`ISH`|Inner shareable domain|
|`OSH`|Outer shareable domain|
|`NSH`|Non-shareable domain|
|`ST`|Store-only barrier|
|`LD`|Load barrier|

Examples:

```asm
dmb ish     // Inner-shareable memory ordering
dmb oshst   // Outer-shareable store ordering
dsb sy      // Full-system synchronization
isb         // Instruction synchronization
```

#### 6. DMB vs DSB vs ISB

|Feature|DMB|DSB|ISB|
|---|---|---|---|
|Memory access ordering|Yes|Yes|No|
|Waits for covered memory operations to complete|No, in general|Yes|No|
|Synchronizes instruction stream|No|No|Yes|
|Used in shared memory synchronization|Yes|Possible|No|
|Used in cache maintenance|Limited|Yes|Yes, for instruction synchronization|
|Used in MMU configuration|Sometimes|Yes|Yes|

#### Interview-ready answer (30 seconds)

DMB, DSB and ISB are ARM barrier instructions. DMB ensures ordering between memory accesses and is commonly used for multicore synchronization. DSB ensures completion of preceding memory and maintenance operations before subsequent instructions execute, making it useful for cache and TLB maintenance. ISB synchronizes the instruction pipeline so subsequent instructions execute with updated processor settings, such as after changing MMU configuration or system registers.

**Easy way to remember:**

- **DMB → Ordering**
- **DSB → Completion**
- **ISB → Instruction synchronization**

### What is acquire and release ordering? {M}
**Short answer:** Release orders earlier accesses before publication; acquire orders later accesses after observing publication. Together they support safe producer-consumer communication.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Producer: Write data to Release / Acquire: Publish flag to Consumer: Read data" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">Producer</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Write data</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">Release / Acquire</text><text x="330" y="56" font-size="11" fill="#334155">Publish flag</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">Consumer</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Read data</text></svg></div>

```asm
STLR W0, [X1] // release store
LDAR W2, [X1] // acquire load
```

**1. Producer:** Write the payload first, then publish the flag with release ordering.

**2. Consumer:** Load the flag with acquire ordering. If it observes the release publication, subsequent reads can safely access the payload in this one-time publication pattern.

```c
// Linux kernel; initially flag = 0
WRITE_ONCE(data, 100);
smp_store_release(&flag, 1);

// Other CPU
if (smp_load_acquire(&flag))
    value = READ_ONCE(data);
```

**3. Difference from full barriers:** Release primarily orders preceding accesses before publication; acquire orders following accesses after observation. A full barrier is stronger in other ordering directions.

**Interview takeaway:** Acquire/release is a common efficient building block for locks, queues and producer-consumer synchronization.

#### C11 example and ARM64 lowering

```c
#include <stdatomic.h>
static int payload;
static atomic_int published;

void send_once(void)
{
    payload = 42;
    atomic_store_explicit(&published, 1, memory_order_release);
}

int receive(void)
{
    if (atomic_load_explicit(&published, memory_order_acquire))
        return payload;
    return -1;
}
```

When the acquire load reads the release publication, the payload write happens-before the consumer's payload read. On AArch64, a suitable compiler may implement the release store with STLR and the acquire load with LDAR or an equivalent instruction sequence.

For a standalone statistics counter, relaxed atomics can be sufficient because no other data is published. For a lock, acquisition uses acquire semantics and unlock uses release so protected writes become visible to the next owner. Sequentially consistent atomics impose additional ordering requirements. Acquire/release is directional rather than a full fence in both directions. The example is one-time publication: reuse of payload requires acknowledgment or another ownership protocol.

### How do LDAXR and STLXR implement atomic operations? {H}
**Short answer:** An exclusive load establishes a reservation. An exclusive store succeeds only if the reservation remains valid; otherwise retry. Acquire/release forms provide ordering.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="LDAXR: Read / reserve to ADD: Modify to STLXR: Try store to Retry: On failure" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="80.625" y="36" font-size="13" font-weight="600" fill="#172554">LDAXR</text><text x="80.625" y="56" font-size="11" fill="#334155">Read / reserve</text><path d="M154.25 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="176.25" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="246.875" y="36" font-size="13" font-weight="600" fill="#172554">ADD</text><text x="246.875" y="56" font-size="11" fill="#334155">Modify</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="413.125" y="36" font-size="13" font-weight="600" fill="#172554">STLXR</text><text x="413.125" y="56" font-size="11" fill="#334155">Try store</text><path d="M486.75 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="508.75" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="579.375" y="36" font-size="13" font-weight="600" fill="#172554">Retry</text><text x="579.375" y="56" font-size="11" fill="#334155">On failure</text></svg></div>

```asm
1: LDAXR W0, [X1]
   ADD W0, W0, #1
   STLXR W2, W0, [X1]
   CBNZ W2, 1b
```

**1. Why normal increment fails:** Two cores can both load 10, add 1 and store 11, losing an increment.

**2. Exclusive sequence:** LDAXR reads and establishes an exclusive reservation. STLXR attempts the write and returns zero on success or nonzero on failure. Interference or other events can invalidate the reservation.

**3. Retry:** CBNZ repeats the sequence until a store succeeds. LDAXR has acquire semantics and STLXR release semantics.

```c
// Linux kernel alternative
atomic_inc(&counter);
```

**4. Modern ARM:** LSE-capable cores also support single-instruction atomic read-modify-write operations, such as LDADD.

**Interview takeaway:** Exclusives make the update conditional on reservation validity; ordering semantics and atomicity are distinct.

#### Two-core exclusive retry trace

| Step | Core 0 | Core 1 |
|---|---|---|
| Initial | counter=10 | counter=10 |
| Load-exclusive | reads 10, reserves | reads 10, reserves |
| Add | computes 11 | computes 11 |
| Store-exclusive | succeeds, status 0 | fails if reservation invalidated |
| Retry | done | reloads 11, computes 12, stores successfully |

The exclusive monitor tracks the relevant reservation granule; interference, context changes and other permitted conditions can cause failure, not just an explicit write to the exact C object. Code must handle failure by retrying. A store-exclusive status value is not the stored data. Use the architecture's width, alignment and memory-type restrictions, and keep the exclusive sequence short.

For pure counter increments, LDXR/STXR can provide relaxed atomicity; LDAXR/STLXR add ordering. LSE instructions such as LDADD and ordering variants can avoid an explicit software retry loop when supported. In C or Linux, prefer compiler atomic or kernel atomic APIs to handwritten inline assembly unless the low-level implementation itself is the subject. A retry loop is not a bounded-time guarantee under contention.

### What is the difference between normal and device memory? {M}

ARMv8-A defines two main memory types based on how the CPU is allowed to access a memory region.

- **Normal Memory** — Used for RAM, program code, stack, heap and data buffers.
- **Device Memory** — Used for memory-mapped peripheral registers such as UART, GPIO, SPI and I2C.

#### 1. Normal Memory

Normal memory allows the CPU to perform optimizations to improve performance.

- Caching.
- Speculative reads.
- Memory access reordering.
- Combining multiple memory accesses.
- Prefetching.
- Unaligned access, subject to instruction and configuration.

##### Example

```c
int a = 10;
int b = 20;
int c = a + b;
```

The CPU may cache these values, prefetch surrounding memory or reorder independent accesses while preserving architectural correctness.

Normal memory can be configured as:

- Write-back cacheable.
- Write-through cacheable.
- Non-cacheable.

#### 2. Device Memory

Device memory is used for hardware registers where reading or writing an address can cause hardware side effects.

##### Example

```c
#define UART_DR (*(volatile uint32_t *)0x40000000)

UART_DR = 'A';
UART_DR = 'B';
```

Each write is intended to transmit a character.

If the CPU combines these writes into a single transaction, one character could be lost.

Therefore, peripheral registers are typically mapped using Device memory with gathering and reordering disabled.

Device memory characteristics include:

- Non-cacheable.
- No speculative data accesses.
- No unaligned accesses.
- Controlled access reordering.
- Controlled write acknowledgement.

#### 3. Comparison table

| Feature | Normal Memory | Device Memory |
|---|---|---|
| Purpose | RAM and application data | Peripheral registers |
| Cacheable | Configurable | No |
| Speculative data access | Allowed | Not allowed |
| Prefetching | Allowed | Not allowed for speculative data reads |
| Access reordering | Allowed within architectural rules | Depends on subtype |
| Access combining | Allowed | Depends on subtype |
| Unaligned access | Generally supported | Not supported |
| Hardware side effects | Generally absent | Possible |
| Examples | DDR, SRAM, stack, heap | UART, GPIO, GIC, SPI |
| Primary objective | Performance | Correct hardware interaction |

#### 4. Types of Device Memory

ARMv8-A defines four Device memory subtypes.

| Memory type | Gathering | Reordering | Early write acknowledgement |
|---|---|---|---|
| **Device-nGnRnE** | No | No | No |
| **Device-nGnRE** | No | No | Yes |
| **Device-nGRE** | No | Yes | Yes |
| **Device-GRE** | Yes | Yes | Yes |

##### A. Gathering (G)

Allows multiple memory accesses to be combined into fewer transactions.

```c
REG = 10;
REG = 20;
```

- **G** — Combining accesses is permitted.
- **nG** — Accesses must remain separate.

##### B. Reordering (R)

Allows the memory system to change the order of accesses within applicable architectural constraints.

```c
REG_DATA = 100;
REG_START = 1;
```

- **R** — Reordering is permitted.
- **nR** — The required ordering is preserved for accesses to the same peripheral.

##### C. Early Write Acknowledgement (E)

Determines whether an intermediate component can acknowledge a write before it reaches the destination peripheral.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Write Buffer</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Interconnect</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Peripheral</div></div></div>

- **E** — An intermediate component can acknowledge the write.
- **nE** — Write acknowledgement must come from the endpoint.

[These attributes](https://support.arm.com/documentation/102376/0200/Device-memory/Sub-types-of-Device) control how memory transactions are handled by the processor and interconnect.

#### 5. Why should UART registers not be mapped as Normal Memory?

Consider a UART receive FIFO register.

```c
uint32_t data = UART_RX_REG;
```

Reading this register removes one character from the FIFO.

If mapped as Normal Memory:

- Speculative reads could consume characters unexpectedly.
- Cached reads could return stale data.
- Combined accesses could change peripheral behaviour.

Device memory prevents speculative data reads and provides the required transaction controls.

#### 6. How does ARM configure memory types?

ARMv8-A uses the **MAIR_EL1 (Memory Attribute Indirection Register)** together with page table descriptors.

MAIR_EL1 contains eight memory attribute entries, each 8 bits wide.

Example configuration:

| MAIR index | Attribute value | Memory type |
|---|---|---|
| 0 | `0x00` | Device-nGnRnE |
| 1 | `0x04` | Device-nGnRE |
| 2 | `0x44` | Normal Non-cacheable |
| 3 | `0xFF` | Normal Write-Back, Read/Write Allocate |

The page table descriptor contains a three-bit field called `AttrIndx`, which selects one of these entries.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU Virtual Address</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">MMU Page Table Lookup</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Page Table Descriptor</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">AttrIndx</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">MAIR_EL1</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Index 1 → Device-nGnRE</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Index 3 → Normal Write-Back</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Peripheral Registers</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DDR Memory</div></div></div>

Example assembly:

```asm
LDR X0, =0xFF440400
MSR MAIR_EL1, X0
ISB
```

This configures the four attribute entries shown above.

#### 7. How is Device Memory accessed in Linux?

Linux drivers typically use `ioremap()` to map peripheral registers into the kernel virtual address space.

```c
void __iomem *base;

base = ioremap(0x40000000, 0x1000);

if (!base)
    return -ENOMEM;

writel(0x01, base + 0x04);

uint32_t status = readl(base + 0x08);

iounmap(base);
```

On ARM64, standard `ioremap()` typically uses Device-nGnRE attributes.

#### 8. Normal Non-cacheable vs Device Memory

This is an important interview question.

| Feature | Normal Non-cacheable | Device Memory |
|---|---|---|
| Caching | Disabled | Disabled |
| Speculative reads | Allowed | Prohibited |
| Unaligned access | Generally allowed | Prohibited |
| Access combining | Allowed | Subtype-dependent |
| Typical usage | Non-cacheable RAM buffers | Hardware registers |

**Disabling caching alone is insufficient for peripheral registers because speculative accesses can still occur with Normal Non-cacheable memory.**

Also, `volatile` controls compiler behaviour. It cannot configure MMU memory attributes or prevent CPU-level speculative accesses by itself.

#### Interview answer

Normal memory is used for RAM and supports performance optimizations such as caching, speculation and reordering. Device memory is used for memory-mapped peripherals where accesses can have hardware side effects. It prohibits speculative data accesses and caching, while gathering, reordering and early write acknowledgement are controlled through Device memory subtypes.

### How does DMA interact with CPU caches? {M}

DMA cache coherency means ensuring that the CPU and DMA controller observe the correct and latest data when accessing a shared memory buffer.

A coherency problem occurs when the CPU accesses data through its cache while a non-coherent DMA controller accesses memory independently.

#### 1. Why does DMA cache coherency become an issue?

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU → L1 / L2 Data Cache</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">UART / SPI / Display ↔ DMA Controller</div></div><div style="font-weight:600;padding:3px">↕ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Main Memory - RAM</div></div></div>

In a non-coherent system, DMA transactions do not automatically update or check CPU caches.

There are two common problems:

- DMA reads stale data from RAM.
- CPU reads stale data from cache.

#### 2. Case 1 — CPU to DMA (Transmit)

Suppose the CPU prepares a transmit buffer using write-back cache.

```c
uint8_t buffer[64];

buffer[0] = 100;

start_dma_tx(buffer, 64);
```

Initially, both cache and RAM contain 10.

After the CPU writes 100:

| Location | Value |
|---|---:|
| CPU cache | 100 |
| RAM | 10 |
| DMA reads | 10 |
| Expected value | 100 |

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU writes 100</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Cache = 100, Dirty</div></div><div style="font-weight:600;padding:3px">↓ Write-back pending</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">RAM = 10</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DMA reads 10</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Incorrect transmission</div></div></div>

##### Solution — Clean the cache before DMA

Cache cleaning writes modified cache lines back to the required point of coherency.

```c
SCB_CleanDCache_by_Addr(
    (uint32_t *)buffer, 64);

__DSB();

start_dma_tx(buffer, 64);
```

Assuming a properly aligned Cortex-M7 DMA buffer.

| Location | Before clean | After clean |
|---|---:|---:|
| CPU cache | 100 | 100 |
| RAM | 10 | 100 |
| DMA reads | 10 | 100 |

#### 3. Case 2 — DMA to CPU (Receive)

Suppose DMA receives data from a peripheral and writes it into RAM.

Initially, the CPU cache contains an older value of 10.

```c
start_dma_rx(buffer, 64);

wait_for_dma_completion();

uint8_t data = buffer[0];
```

| Location | Value |
|---|---:|
| CPU cache | 10 |
| RAM after DMA | 100 |
| CPU reads | 10 |
| Expected value | 100 |

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Peripheral sends 100<br>↓<br>DMA Controller<br>↓<br>RAM = 100</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU<br>↓<br>Cache = 10<br>↓<br>CPU reads stale value 10</div></div></div>

##### Solution — Invalidate the cache

Cache invalidation removes the stale cached copy so that the CPU obtains updated data.

For a dedicated, cache-line-aligned Cortex-M7 receive buffer:

```c
// Before DMA
SCB_CleanInvalidateDCache_by_Addr(
    (uint32_t *)buffer, 64);

__DSB();

start_dma_rx(buffer, 64);

wait_for_dma_completion();

// After DMA
SCB_InvalidateDCache_by_Addr(
    (uint32_t *)buffer, 64);

__DSB();

uint8_t data = buffer[0];
```

Now the CPU reads 100.

##### Why invalidate before and after DMA?

- **Before DMA:** Prevent dirty cache lines from later overwriting DMA-produced data.
- **After DMA:** Remove stale cache lines that may have been loaded during the transfer, including through speculative accesses.

The CPU must not access the buffer while DMA owns it.

#### 4. Cache clean vs invalidate vs clean and invalidate

| Operation | Action | Dirty data |
|---|---|---|
| Clean | Write modified data back and retain cached copy | Preserved |
| Invalidate | Discard cached copy | May be lost |
| Clean and invalidate | Write modified data back and discard cached copy | Preserved |

##### Example

Initially:

```text
Cache = 100 (Dirty)
RAM   = 10
```

| Operation | Cache after operation | RAM |
|---|---|---|
| Clean | 100, clean | 100 |
| Invalidate only | Invalid | 10, if dirty data discarded |
| Clean and invalidate | Invalid | 100 |

**Important:** Cleaning a stale dirty cache line after DMA reception can overwrite newly received data.

#### 5. ARMv8-A cache maintenance instructions

| Instruction | Purpose |
|---|---|
| `DC CVAC, X0` | Clean by virtual address to Point of Coherency |
| `DC IVAC, X0` | Invalidate by virtual address to Point of Coherency |
| `DC CIVAC, X0` | Clean and invalidate by virtual address |
| `DSB SY` | Wait for maintenance operations to complete |

##### Before DMA transmission

```asm
DC CVAC, X0
DSB SY
```

##### After DMA reception

```asm
DC IVAC, X0
DSB SY
```

These instructions operate on individual cache lines. For larger buffers, software must cover every relevant cache line.

#### 6. Why is DMA buffer alignment important?

Suppose the cache line size is 64 bytes.

```c
struct {
    uint32_t flag;
    uint8_t dma_buffer[32];
} data;
```

Both `flag` and `dma_buffer` may occupy the same cache line.

Invalidating the DMA buffer could accidentally discard a modified `flag` because cache maintenance operates on entire cache lines.

##### Solution

For a system with 64-byte cache lines:

```c
uint8_t dma_buffer[128]
    __attribute__((aligned(64)));
```

Ensure both the starting address and allocated size prevent cache-line sharing with unrelated data.

#### 7. Hardware-coherent vs Non-coherent DMA

| Feature | Hardware-coherent DMA | Non-coherent DMA |
|---|---|---|
| Hardware maintains coherency | Yes | No |
| Cache snooping or equivalent | Supported | Generally absent |
| Explicit software cache maintenance | Generally unnecessary | Required for cacheable buffers |
| Memory ordering barriers | Still required where applicable | Required where applicable |
| Hardware complexity | Higher | Lower |

ARM supports hardware coherency through suitable interconnects and interfaces such as ACE, ACE-Lite and CHI.

#### 8. How Linux handles DMA cache coherency

Linux provides DMA APIs so drivers do not have to implement architecture-specific cache maintenance manually.

##### A. Coherent DMA allocation

```c
dma_addr_t dma_handle;

void *buf = dma_alloc_coherent(dev,
                              4096,
                              &dma_handle,
                              GFP_KERNEL);
```

- CPU uses `buf`.
- Device uses `dma_handle`.
- Explicit cache synchronization is generally unnecessary.
- Memory ordering barriers may still be required.

Commonly used for DMA descriptors and ring buffers.

##### B. Streaming DMA mapping

```c
dma_addr_t addr;

addr = dma_map_single(dev,
                      buffer,
                      size,
                      DMA_TO_DEVICE);

if (dma_mapping_error(dev, addr))
    return -EIO;

start_dma(addr, size);

wait_for_dma_completion();

dma_unmap_single(dev,
                 addr,
                 size,
                 DMA_TO_DEVICE);
```

For persistent streaming mappings, Linux provides [synchronization APIs](https://docs.kernel.org/core-api/dma-api-howto.html) to transfer buffer ownership.

```c
dma_sync_single_for_cpu(dev, addr,
                        size, DMA_FROM_DEVICE);

// CPU processes received data

dma_sync_single_for_device(dev, addr,
                           size, DMA_FROM_DEVICE);
```

##### DMA directions

| Direction | Meaning |
|---|---|
| `DMA_TO_DEVICE` | CPU produces data, device reads |
| `DMA_FROM_DEVICE` | Device produces data, CPU reads |
| `DMA_BIDIRECTIONAL` | Both can produce data during their respective ownership periods |

#### 9. Does volatile solve DMA cache coherency?

**No.**

```c
volatile uint8_t buffer[64];
```

`volatile` controls compiler access optimizations.

It does not:

- Clean cache lines.
- Invalidate cache lines.
- Guarantee DMA coherency.
- Guarantee hardware memory ordering.

Similarly, `DMB` and `DSB` alone cannot clean dirty CPU cache lines.

#### 10. Quick revision

| DMA operation | Before DMA | After DMA |
|---|---|---|
| CPU → DMA (TX) | Clean | Generally nothing |
| DMA → CPU (RX) | Clean and invalidate, or appropriately invalidate | Invalidate |
| Bidirectional | Appropriate clean/invalidate | Invalidate before CPU consumes device-written data |

This assumes non-coherent DMA, cacheable memory and dedicated cache-line-aligned buffers.

#### Interview answer

DMA cache coherency issues occur when the CPU and DMA controller have inconsistent views of shared memory. In a write-back cache system, the CPU may update its cache without updating RAM, causing DMA to read stale data. Similarly, DMA may update RAM while the CPU continues reading stale cached data.

For non-coherent DMA, we clean the cache before transmission and appropriately invalidate the cache before and after reception. In Linux, we use the DMA mapping APIs to handle cache synchronization and buffer ownership.

**Remember: CPU writes → Clean. DMA writes → Invalidate, with proper preparation before DMA.**

### What is ARM GIC? {M}

#### 1. What is GIC?

**GIC (Generic Interrupt Controller)** is a hardware component in ARM-based systems that receives interrupts from peripherals and routes them to appropriate CPU cores based on priority, configuration and security state.

Its responsibilities include:

- Interrupt detection and distribution.
- Interrupt prioritization.
- Interrupt masking and enabling.
- Multicore interrupt routing.
- Secure and Non-secure interrupt management.

#### 2. GICv3 Architecture

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">UART</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">GPIO</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DMA</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">GIC Distributor</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Local Timer 0 → Redistributor 0</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Local Timer 1 → Redistributor 1</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Redistributor 2</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU Interface 0</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU Interface 1</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU Interface 2</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU 0</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU 1</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU 2</div></div></div>

##### A. Distributor (GICD)

Generally, one Distributor per GIC.

- Receives shared peripheral interrupts.
- Configures interrupt priority.
- Enables or disables interrupts.
- Selects the target CPU core.
- Configures interrupt security groups.

##### B. Redistributor (GICR)

One Redistributor per CPU core.

- Manages CPU-specific interrupts (SGI and PPI).
- Manages LPIs when supported.
- Handles interrupt delivery associated with CPU power states.
- Forwards interrupts toward the corresponding CPU interface.

##### C. CPU Interface (ICC)

Each CPU has its own CPU interface.

- Applies priority filtering.
- Signals IRQ or FIQ to the CPU.
- Provides the interrupt ID.
- Handles interrupt acknowledgement and completion.

In GICv3, the CPU interface is typically accessed using system registers.

##### D. Interrupt Translation Service (ITS)

An optional component that translates message-signalled interrupts into LPIs.

Commonly used by PCIe devices supporting MSI/MSI-X.

#### 3. Types of interrupts

| Type | Full form | Standard interrupt ID | Example |
|---|---|---|---|
| SGI | Software Generated Interrupt | 0–15 | Interprocessor interrupt |
| PPI | Private Peripheral Interrupt | 16–31 | CPU-local timer |
| SPI | Shared Peripheral Interrupt | 32–1019 | UART, GPIO, DMA |
| LPI | Locality-specific Peripheral Interrupt | 8192 onwards | PCIe MSI/MSI-X |

[GICv3.1](https://documentation-service.arm.com/static/68077c770887e84c5ae973da) also supports additional extended PPI and SPI ranges.

##### SGI — Software Generated Interrupt

One CPU generates an interrupt for another CPU.

```asm
MSR ICC_SGI1R_EL1, X0
```

Example — CPU0 requests CPU1 to reschedule a task.

##### PPI — Private Peripheral Interrupt

An interrupt associated with a specific CPU.

Example — CPU0's local architectural timer generates an interrupt for CPU0.

##### SPI — Shared Peripheral Interrupt

A peripheral interrupt that can be routed to a configured CPU.

Example — UART interrupt routed to CPU2.

##### LPI — Locality-specific Peripheral Interrupt

A message-signalled interrupt typically generated through memory writes.

Example — PCIe NVMe completion interrupt.

#### 4. Important GICv3 registers

##### Distributor registers

| Register | Purpose |
|---|---|
| `GICD_CTLR` | Enable Distributor and interrupt groups |
| `GICD_ISENABLERn` | Enable interrupts |
| `GICD_ICENABLERn` | Disable interrupts |
| `GICD_ISPENDRn` | Set or read pending state |
| `GICD_ICPENDRn` | Clear pending state |
| `GICD_IPRIORITYRn` | Configure interrupt priority |
| `GICD_IROUTERn` | Select target CPU affinity for SPI |
| `GICD_ICFGRn` | Configure edge or level triggering |
| `GICD_IGROUPRn` | Configure interrupt group |
| `GICD_IGRPMODRn` | Configure interrupt group modifier |

##### Redistributor registers

| Register | Purpose |
|---|---|
| `GICR_WAKER` | Manage Redistributor sleep/wake state |
| `GICR_ISENABLER0` | Enable SGIs and PPIs |
| `GICR_IPRIORITYRn` | Configure SGI/PPI priority |
| `GICR_TYPER` | Identify CPU affinity and capabilities |

##### CPU interface registers

| Register | Purpose |
|---|---|
| `ICC_SRE_EL1` | Enable system register interface |
| `ICC_PMR_EL1` | Priority mask |
| `ICC_IAR1_EL1` | Acknowledge interrupt and obtain INTID |
| `ICC_EOIR1_EL1` | Signal end of interrupt / priority drop |
| `ICC_DIR_EL1` | Explicitly deactivate interrupt |
| `ICC_IGRPEN1_EL1` | Enable Group 1 interrupts |
| `ICC_SGI1R_EL1` | Generate software interrupt |

#### 5. How interrupt routing works — UART example

Suppose:

- UART interrupt ID = 45.
- Target CPU = CPU2.
- Linux running at EL1.
- A 64-bit user application running at EL0.

##### Step 1 — Configure the Distributor

Illustrative pseudocode, assuming CPU2 has affinity value 2.

```c
GICD_IROUTER[45] = 2;          // Route to CPU2

GICD_IPRIORITYR[45] = 0x80;    // Set priority

GICD_ISENABLER[1] = (1U << 13); // Enable INTID 45
```

Why bit 13?

```c
Register_index = 45 / 32;  // 1
Bit_position   = 45 % 32;  // 13
```

##### Step 2 — UART receives data

UART asserts its interrupt line.

UART → GIC Distributor → Redistributor 2 → CPU Interface 2 → CPU2

##### Step 3 — CPU receives IRQ

Assuming the interrupt is enabled, unmasked and routed to EL1, the CPU:

- Saves the return address in `ELR_EL1`.
- Saves PSTATE in `SPSR_EL1`.
- Jumps to the IRQ vector.

```asm
PC = VBAR_EL1 + 0x480
```

The offset is `0x480` because the IRQ occurred while executing at a lower EL in AArch64.

##### Step 4 — Read interrupt ID

```asm
MRS X0, ICC_IAR1_EL1
```

Suppose:

```asm
X0 = 45
```

Linux now knows which hardware interrupt occurred.

##### Step 5 — Execute device interrupt handler

Simplified pseudocode:

```c
void irq_handler(void)
{
    uint32_t intid = read_IAR();

    switch (intid)
    {
        case 45:
            uart_isr();
            break;

        case 46:
            gpio_isr();
            break;
    }

    write_EOIR(intid);
}
```

Actual Linux uses IRQ domains and registered interrupt handlers.

The UART driver services the peripheral and clears the interrupt condition.

##### Step 6 — Signal interrupt completion

```asm
MSR ICC_EOIR1_EL1, X0
```

Depending on the configured [EOI mode](https://documentation-service.arm.com/static/68077c770887e84c5ae973da):

- **EOImode = 0** — Priority drop and deactivation.
- **EOImode = 1** — Priority drop followed by separate deactivation using `ICC_DIR_EL1`.

##### Step 7 — Return from interrupt

```asm
ERET
```

CPU restores the saved execution state and resumes execution.

#### 6. Interrupt states in GIC

| State | Meaning |
|---|---|
| Inactive | No interrupt pending or being serviced |
| Pending | Interrupt waiting for acknowledgement |
| Active | CPU has acknowledged the interrupt |
| Active and Pending | Interrupt is active and another request is pending |

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Inactive</div></div><div style="font-weight:600;padding:3px">↓ Interrupt asserted</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Pending</div></div><div style="font-weight:600;padding:3px">↓ CPU acknowledges</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Active</div></div><div style="font-weight:600;padding:3px">↓ Deactivation</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Inactive</div></div></div>

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Active</div></div><div style="font-weight:600;padding:3px">↓ New request</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Active and Pending</div></div><div style="font-weight:600;padding:3px">↓ Deactivation</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Pending</div></div></div>

#### 7. Interrupt priority and masking

In GIC, **a lower numerical priority value indicates higher priority.**

| Interrupt | Priority | Relative priority |
|---|---|---|
| Timer | 0x10 | Highest |
| UART | 0x40 | Medium |
| GPIO | 0x80 | Lowest |

Suppose:

```asm
MOV X0, #0x60
MSR ICC_PMR_EL1, X0
```

| Interrupt | Result |
|---|---|
| Timer (0x10) | Allowed |
| UART (0x40) | Allowed |
| GPIO (0x80) | Masked |

Other interrupt enable and masking conditions must also permit delivery.

#### 8. Secure and Non-secure interrupt routing

GICv3 supports three interrupt groups when operating with two security states.

| Interrupt group | Typical usage |
|---|---|
| Group 0 | Secure monitor interrupts |
| Group 1 Secure | OP-TEE interrupts |
| Group 1 Non-secure | Linux and Android interrupts |

For example, in a TrustZone-based secure touch implementation:

- Normal touch interrupts are handled by Linux.
- Secure touch interrupts can be configured for Secure World handling.
- GIC security configuration and firmware routing determine where the interrupt is delivered.

`SCR_EL3` and `HCR_EL2` also influence exception routing between exception levels.

#### 9. GICv2 vs GICv3 vs GICv4

| Feature | GICv2 | GICv3 | GICv4 |
|---|---|---|---|
| CPU targeting | Up to 8 CPU interfaces | Affinity-based | Affinity-based |
| Redistributor | No | Yes | Yes |
| CPU interface | Memory-mapped | System registers | System registers |
| SPI routing | `GICD_ITARGETSR` | `GICD_IROUTER` | `GICD_IROUTER` |
| ITS and LPI | No | Supported | Supported |
| Virtualization | Supported | Improved | Direct virtual LPI injection |

#### 10. GIC vs Exception Vector Table

| GIC | Exception Vector Table |
|---|---|
| Hardware interrupt controller | Executable code in memory |
| Decides which CPU receives an interrupt | Determines where exception execution starts |
| Manages priorities and masking | Provides exception entry points |
| Provides hardware interrupt ID | Transfers control to handler code |

#### Interview answer

GIC is ARM's hardware interrupt controller responsible for interrupt distribution, prioritization and routing across multiple CPU cores. GICv3 consists of a Distributor, per-core Redistributors, CPU interfaces and an optional ITS.

When a peripheral generates an interrupt, the GIC routes it to the configured CPU. The CPU enters the exception vector, reads the interrupt ID from `ICC_IAR1_EL1`, executes the corresponding handler, signals interrupt completion through `ICC_EOIR1_EL1` and returns using `ERET`.

### What is TrustZone? {M}

ARM TrustZone divides the system into two hardware-isolated security states.

##### 1. Secure State (Secure World)

Used to execute trusted software and protect sensitive resources.

- Runs OP-TEE, trusted applications and security firmware.
- Can access Secure and Non-secure memory, subject to permissions.
- Handles encryption keys, biometric authentication and secure storage.

##### 2. Non-secure State (Normal World)

Used to execute general-purpose software.

- Runs Linux, Android and user applications.
- Cannot directly access Secure memory or Secure peripherals.
- Requests secure services through the secure monitor.

#### 3. Exception levels and security states

| Exception level | Non-secure World | Secure World |
|---|---|---|
| EL0 | User applications | Trusted applications |
| EL1 | Linux kernel | OP-TEE OS |
| EL2 | KVM hypervisor | Secure hypervisor (optional) |
| EL3 | — | Secure Monitor (TF-A BL31) |

#### 4. Who decides Secure or Non-secure state?

The Secure Monitor running at EL3 controls the security state of lower exception levels using the **SCR_EL3 (Secure Configuration Register)**.

| SCR_EL3.NS bit | Security state |
|---|---|
| 0 | Secure |
| 1 | Non-secure |

This applies to the traditional [two-state TrustZone model](https://documentation-service.arm.com/static/6720fa78d037e313ed5ab346).

#### 5. How does world switching happen?

1. Linux (NS-EL1) executes `SMC`.
2. CPU enters TF-A BL31 at EL3.
3. BL31 saves the Non-secure context.
4. BL31 clears `SCR_EL3.NS` and restores the Secure context.
5. BL31 executes `ERET` to enter OP-TEE (S-EL1).
6. After completing the operation, the reverse process occurs.

#### 6. How is memory protected?

Hardware components enforce security isolation.

- **TZASC** — Protects memory regions.
- **TZPC** — Controls peripheral accessibility.
- **MMU** — Controls address translation and access permissions.
- **AXI security attributes** — Identify Secure and Non-secure bus transactions.

**Important interview point:** Exception levels define software privilege, whereas security states define resource isolation. Even a Non-secure EL2 hypervisor cannot directly access Secure EL1 memory.

### What is ARM virtualization at EL2? {H}
**Short answer:** EL2 lets a hypervisor control guest execution and traps. Stage-1 translation maps guest VA to IPA; stage-2 maps IPA to host PA.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Guest VA: Stage 1 to IPA: Stage 2 to Host PA: Memory" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">Guest VA</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Stage 1</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">IPA</text><text x="330" y="56" font-size="11" fill="#334155">Stage 2</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">Host PA</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Memory</text></svg></div>

```asm
MRS X0, VTTBR_EL2 // stage-2 table base
```

**1. Guest stage 1:** Guest Linux translates its virtual address using its own page tables to an intermediate physical address (IPA).

**2. Hypervisor stage 2:** EL2 controls translation from IPA to host physical address. This allows a hypervisor to restrict guest memory without modifying guest page tables.

**3. Traps:** Selected privileged operations, device accesses or faults can trap to EL2 for handling. Hardware virtualization allows many guest instructions to execute directly.

**4. Linux example:** KVM on an ARM64 host uses EL2 facilities; QEMU can provide userspace device emulation. An x86 host cannot directly execute ARM guest instructions with KVM and typically needs QEMU TCG for cross-ISA emulation.

**Interview takeaway:** Stage-2 translation and configurable traps let EL2 isolate and manage guests.

#### Worked translation and trap example

Guest Linux maps VA 0x40001234 through its stage-1 tables to IPA 0x80000234. The hypervisor maps IPA page 0x80000000 to host physical page 0xA0000000. The resulting host PA is 0xA0000234, assuming 4 KiB pages and permitted accesses.

| EL2 register | Role |
|---|---|
| HCR_EL2 | Virtualization controls and selected trap routing |
| VTTBR_EL2 | Stage-2 translation root and VMID, as configured |
| VTCR_EL2 | Stage-2 translation parameters |
| ELR_EL2 / SPSR_EL2 | Exception return state |
| ESR_EL2 | Exception syndrome where applicable |

If the guest accesses an emulated peripheral that is not backed by ordinary stage-2 RAM, the hypervisor can handle the resulting fault and emulate the register operation. In Linux KVM, some exits are handled in the kernel; selected events such as emulated MMIO can return to QEMU through KVM_RUN. QEMU services the device model and re-enters guest execution.

A combined translation can be cached in the TLB, so two-stage translation does not require two complete walks for every instruction. Guest DMA needs its own device isolation/mapping mechanism. KVM accelerates compatible-ISA guests; TCG dynamically translates guest instructions on a different host architecture.

### What is the ARM64 calling convention? {M}
**Short answer:** AAPCS64 passes ordinary integer/pointer arguments in X0–X7 and returns simple integer results in X0. X19–X28 are callee-saved; SP must be 16-byte aligned at public interfaces.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Caller: X0–X7 arguments to Function: Compute to Return: X0 result" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">Caller</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">X0–X7 arguments</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">Function</text><text x="330" y="56" font-size="11" fill="#334155">Compute</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">Return</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">X0 result</text></svg></div>

```asm
add_two:
    ADD X0, X0, X1
    RET
```

**1. Register rules (AAPCS64)**

| Registers | Role |
|---|---|
| X0–X7 | Ordinary integer/pointer arguments |
| X0 | Typical scalar result |
| X19–X28 | Callee-saved |
| X29 / X30 | Frame pointer convention / link register |
| SP | 16-byte aligned at public interfaces |

**2. Example:** Calling add_two(10, 20) passes 10 in X0 and 20 in X1. ADD leaves 30 in X0 and RET returns to the caller.

**3. Extra arguments:** Additional ordinary arguments may be passed on the stack. Floating-point and aggregate arguments follow additional ABI rules. X18 is platform-specific.

**Interview takeaway:** The ABI lets independently compiled functions agree on arguments, results and register preservation.

#### Caller-saved and callee-saved example

```asm
// long wrapper(long x) { return helper(x) + 1; }
wrapper:
    STP X29, X30, [SP, #-16]!
    MOV X29, SP
    BL helper
    ADD X0, X0, #1
    LDP X29, X30, [SP], #16
    RET
```

BL overwrites X30, so this non-leaf function preserves its original return address. Ordinary integer arguments and temporary values in caller-saved registers may be overwritten by helper. If wrapper needs a value after the call, it must save it or use a callee-saved register while preserving that register's incoming value.

AAPCS64 also defines X8 for certain indirect result locations, X16/X17 as intra-procedure-call temporaries, and X18 as platform-specific. X29 is a callee-saved register conventionally used as frame pointer. Floating-point and SIMD arguments/results typically use V0–V7, and parts of V8–V15 have preservation requirements. Aggregates and variadic functions have additional rules.

Do not confuse the C function-call ABI with the Linux syscall ABI, which uses X8 for the syscall number and X0–X5 for its arguments.

### What is a stack frame in ARM64? {M}
**Short answer:** A function may save its frame pointer X29 and link register X30 on the stack. Leaf functions may not require a frame.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="SP before: Caller to Stack frame: Saved X29 / X30 to SP after: Restore" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">SP before</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Caller</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">Stack frame</text><text x="330" y="56" font-size="11" fill="#334155">Saved X29 / X30</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">SP after</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Restore</text></svg></div>

```asm
STP X29, X30, [SP, #-16]!
MOV X29, SP
// function body
LDP X29, X30, [SP], #16
RET
```

**1. Entry:** STP with pre-index addressing subtracts 16 from SP and stores X29 and X30. MOV sets the frame pointer to the new SP.

**2. Body:** A function may reserve more aligned stack space for local variables, saved registers or outgoing arguments.

**3. Exit:** LDP restores the saved registers and increments SP by 16. RET branches to the saved return address.

| Before frame | After allocation |
|---|---|
| SP points to caller stack top | SP points to saved X29 |
| LR contains return address | Saved X30 is at SP + 8 |

**4. Optimization:** Leaf functions may omit stack frames and some platforms permit frame-pointer omission.

**Interview takeaway:** The stack frame preserves call state and local storage; the stack grows toward lower addresses in the usual AArch64 ABI.

#### Numerical stack-frame trace

Assume SP starts at 0x8000 and the function executes the following prologue:

```asm
STP X29, X30, [SP, #-16]!
MOV X29, SP
SUB SP, SP, #32
```

SP first becomes 0x7FF0. Saved X29 is at 0x7FF0 and saved X30 at 0x7FF8. X29 points to the frame record. After reserving 32 bytes, SP becomes 0x7FD0, leaving aligned local storage below the saved registers.

```text
Higher addresses
0x8000  caller's original SP
0x7FF8  saved X30 (return address)
0x7FF0  saved X29  <- frame pointer
        local storage (32 bytes)
0x7FD0  current SP
Lower addresses
```

Before returning, reverse the local allocation and restore the saved pair with LDP. The compiler may instead omit a frame pointer, combine allocations, or use different spill offsets; the ABI and unwind metadata govern the valid layout. A stack frame is not necessarily the same size as a function's C local variables, since alignment, register spills and outgoing arguments also matter.

### What is WFI versus WFE? {M}
**Short answer:** WFI waits for an interrupt or another permitted wake condition. WFE waits for an event or other permitted wake condition; SEV sends an event. Neither is a synchronization primitive by itself.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="WFI: Interrupt to WFE: Event to SEV: Signal event" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="108.33333333333333" y="36" font-size="13" font-weight="600" fill="#172554">WFI</text><text x="108.33333333333333" y="56" font-size="11" fill="#334155">Interrupt</text><path d="M209.66666666666666 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="231.66666666666666" y="12" width="196.66666666666666" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="330" y="36" font-size="13" font-weight="600" fill="#172554">WFE</text><text x="330" y="56" font-size="11" fill="#334155">Event</text><path d="M431.3333333333333 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="453.3333333333333" y="12" width="196.66666666666666" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="551.6666666666666" y="36" font-size="13" font-weight="600" fill="#172554">SEV</text><text x="551.6666666666666" y="56" font-size="11" fill="#334155">Signal event</text></svg></div>

```asm
WFI // idle hint
WFE // event wait hint
SEV // send event
```

**1. WFI:** A CPU idle loop may use Wait For Interrupt so the processor can reduce activity until a wake condition occurs.

**2. WFE:** Wait For Event can be used in a waiting loop. SEV sends an event; a previously recorded event may make WFE return immediately.

**3. Practical pattern:** Always recheck the shared condition after waking. Wakeups can be unrelated to the expected event, and ordering must be supplied separately.

| WFI | WFE |
|---|---|
| Common in idle paths | Common in event-based wait loops |
| Interrupt-related wakeup | Event or other allowed wakeup |

**Interview takeaway:** These are architectural hints, not locks or guarantees that the core sleeps for a particular duration.

#### Event waiting and lost-wakeup considerations

AArch64 maintains an event mechanism used by WFE. An event may already be recorded when WFE executes, in which case the instruction can return immediately. SEV signals an event; SEVL is a local event-setting instruction. WFI and WFE may also be treated as hints or trap under virtualization controls, depending on the architecture and configuration.

A conceptual event-based lock waiter must repeatedly check the lock with the required atomic ordering. The unlock path publishes the released state and follows the matching notification protocol. A plain load followed by WFE without a correct event protocol can miss a state change. Use the OS or architecture's established synchronization primitives rather than inventing a wait loop.

For low-power idle, configure appropriate wake sources and account for pending work, clock/power-domain behavior and wake latency. Neither WFI nor WFE specifies the SoC's eventual power state or guarantees that a particular interrupt has been serviced when execution resumes.

### What is the difference between a cache clean and invalidate? {M}
**Short answer:** Cleaning writes dirty data toward the required coherency point; invalidation discards cached copies. Incorrect invalidation can lose dirty data. Use platform APIs for DMA.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Clean: Cache → coherency point to Invalidate: Discard stale line" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="307.5" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="163.75" y="36" font-size="13" font-weight="600" fill="#172554">Clean</text><text x="163.75" y="56" font-size="11" fill="#334155">Cache → coherency point</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="307.5" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="496.25" y="36" font-size="13" font-weight="600" fill="#172554">Invalidate</text><text x="496.25" y="56" font-size="11" fill="#334155">Discard stale line</text></svg></div>

```asm
DC CVAC, X0 // clean by VA to PoC
DSB SY      // wait for completion; illustrative
```

**1. Clean:** A dirty cache line is written toward the specified coherency point, allowing required observers to obtain updated contents.

**2. Invalidate:** A cached copy is discarded so later access must obtain a valid copy again. Discarding dirty data without correct handling may lose updates.

| Operation | Typical ARM instruction |
|---|---|
| Clean by VA to PoC | DC CVAC |
| Invalidate by VA to PoC | DC IVAC |
| Clean and invalidate by VA to PoC | DC CIVAC |

**3. Practical notes:** Maintenance applies to cache lines; alignment, scope and barriers matter. PoC is the point of coherency, not necessarily DRAM. Privilege and cache configuration affect permitted instructions.

**Interview takeaway:** Clean makes dirty data available as required; invalidate removes cached copies. Prefer Linux DMA APIs in drivers.

#### Worked cache-line maintenance example

Assume a 64-byte cache line and a CPU buffer starting at 0x1020 with length 80 bytes. The range touches two complete cache lines: 0x1000–0x103F and 0x1040–0x107F. A raw per-line maintenance operation affects the whole corresponding line, not just the requested bytes. Inappropriate invalidation can discard dirty data belonging to a neighboring object. This is one reason non-coherent DMA buffers need suitable allocation/alignment and ownership rules.

Clean is useful before a non-coherent device reads data produced by the CPU; invalidate or the platform's prescribed synchronization is needed before the CPU reads data produced by a device. The DMA API may perform maintenance at mapping, synchronization and unmapping as required by the platform and direction.

PoC (point of coherency) is the point at which relevant observers are guaranteed to see a coherent copy; PoU (point of unification) concerns the point where relevant instruction and data accesses see a unified copy. Executable-code modification may require data-cache cleaning to PoU, instruction-cache invalidation and prescribed DSB/ISB operations. Use architecture-specific helpers rather than treating a data-cache invalidate as a general instruction-cache synchronization operation.

### What is endianness in ARM? {E}
**Short answer:** Endianness determines the byte order of multi-byte values in memory. AArch64 supports little-endian data and implementation-dependent big-endian support; Linux commonly uses little-endian.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Value: 0x12345678 to Low → high: 78 56 34 12" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="307.5" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="163.75" y="36" font-size="13" font-weight="600" fill="#172554">Value</text><text x="163.75" y="56" font-size="11" fill="#334155">0x12345678</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="307.5" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="496.25" y="36" font-size="13" font-weight="600" fill="#172554">Low → high</text><text x="496.25" y="56" font-size="11" fill="#334155">78 56 34 12</text></svg></div>

```asm
REV W0, W1 // reverse byte order
```

**1. Example:** Store 0x12345678 at address 0x1000.

| Address | Little endian | Big endian |
|---|---|---|
| 0x1000 | 78 | 12 |
| 0x1001 | 56 | 34 |
| 0x1002 | 34 | 56 |
| 0x1003 | 12 | 78 |

**2. C example**

```c
uint32_t x = 1;
bool little = *(unsigned char *)&x == 1;
```

**3. Drivers:** Protocols and device registers may define their own byte order. Use conversions such as cpu_to_le32 or be32_to_cpu where appropriate.

**Interview takeaway:** Endianness changes byte layout in memory, not the numerical meaning of an integer held in a register.

#### Byte order at a protocol boundary

Suppose an I2C device returns bytes 0x12 and 0x34 for a 16-bit big-endian register value.

```c
uint16_t decode_be16(const uint8_t b[2])
{
    return (uint16_t)(((uint16_t)b[0] << 8) | b[1]);
}
```

The result is 0x1234 regardless of the host CPU's byte order. Directly casting b to a uint16_t pointer can cause alignment, aliasing and endian problems. Explicit decoding or suitable OS helpers handles the protocol representation.

REV reverses all bytes of the selected register width; REV16 swaps bytes within each 16-bit group; RBIT reverses individual bits rather than bytes. These operations are distinct from the bit transmission order of a serial protocol.

A device's MMIO registers can specify their own endianness; Linux provides appropriate endian-specific accessors. Do not assume every peripheral uses the CPU's native byte order. A64 instruction encodings themselves use the architecture's fixed little-endian instruction representation, independently of supported data endianness.

### What are NZCV condition flags? {E}
**Short answer:** N is negative, Z is zero, C is carry (or no borrow for subtraction), and V is signed overflow. Flag-setting instructions and conditional branches use them.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="CMP: Set NZCV to B.EQ: Branch if Z=1" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="307.5" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="163.75" y="36" font-size="13" font-weight="600" fill="#172554">CMP</text><text x="163.75" y="56" font-size="11" fill="#334155">Set NZCV</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="307.5" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="496.25" y="36" font-size="13" font-weight="600" fill="#172554">B.EQ</text><text x="496.25" y="56" font-size="11" fill="#334155">Branch if Z=1</text></svg></div>

```asm
CMP X0, #0
B.EQ is_zero
```

**1. Flags**

| Flag | Meaning |
|---|---|
| N | Result sign bit |
| Z | Result is zero |
| C | Unsigned carry / no borrow |
| V | Signed overflow |

**2. Example:** CMP X0, #0 performs a subtraction for flags without storing the result. If X0 is zero, Z becomes 1 and B.EQ branches.

**3. Signed vs unsigned:** B.LT checks signed less-than (N differs from V); B.LO checks unsigned lower (C is clear). Choosing the wrong condition causes bugs.

```asm
CMP X0, X1
B.LO unsigned_lower
B.LT signed_lower
```

**Interview takeaway:** NZCV records arithmetic conditions and supports conditional execution and branching.

#### Signed overflow versus unsigned carry

For a 32-bit ADD instruction that updates flags:

```asm
// W0 = 0x7FFFFFFF, W1 = 1
ADDS W2, W0, W1
// W2 = 0x80000000: N=1, Z=0, C=0, V=1
```

The signed mathematical result exceeds INT32_MAX, so V is set. There is no unsigned carry out of bit 31.

If W0=0xFFFFFFFF and W1=1, the result is zero with N=0, Z=1, C=1 and V=0. Unsigned addition wraps while signed -1+1 is representable.

| Condition | Flag test | Interpretation after CMP |
|---|---|---|
| EQ | Z=1 | Equal |
| NE | Z=0 | Not equal |
| LO / CC | C=0 | Unsigned lower |
| HS / CS | C=1 | Unsigned higher or same |
| LT | N≠V | Signed less than |
| GE | N=V | Signed greater or equal |

CMP is an alias of a flag-setting subtraction whose result is discarded. Ordinary ADD does not update NZCV; ADDS does. CSEL can select one of two register values using a condition without an explicit branch. The compiler chooses such instructions when appropriate.

### What is the ARM64 boot flow? {M}
**Short answer:** Platform firmware initializes hardware and loads the next stage. A typical Linux flow is Boot ROM, platform firmware/bootloader, kernel entry, MMU setup and userspace init. Exact stages vary by SoC.

<div style="max-width:660px;margin:12px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 100" width="100%" role="img" aria-label="Boot ROM: Firmware to Bootloader: Kernel + DTB to Linux kernel: MMU / drivers to Userspace: PID 1" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="80.625" y="36" font-size="13" font-weight="600" fill="#172554">Boot ROM</text><text x="80.625" y="56" font-size="11" fill="#334155">Firmware</text><path d="M154.25 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="176.25" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="246.875" y="36" font-size="13" font-weight="600" fill="#172554">Bootloader</text><text x="246.875" y="56" font-size="11" fill="#334155">Kernel + DTB</text><path d="M320.5 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="342.5" y="12" width="141.25" height="68" rx="9" fill="#dbeafe" stroke="#2563eb"/><text x="413.125" y="36" font-size="13" font-weight="600" fill="#172554">Linux kernel</text><text x="413.125" y="56" font-size="11" fill="#334155">MMU / drivers</text><path d="M486.75 46 h18 m-6 -5 l6 5 -6 5" fill="none" stroke="#64748b" stroke-width="2"/><rect x="508.75" y="12" width="141.25" height="68" rx="9" fill="#dcfce7" stroke="#15803d"/><text x="579.375" y="36" font-size="13" font-weight="600" fill="#172554">Userspace</text><text x="579.375" y="56" font-size="11" fill="#334155">PID 1</text></svg></div>

```asm
// Linux arm64 boot protocol: X0 = DTB physical address
// X1–X3 = 0 at kernel entry
```

**1. Boot ROM:** Executes platform-defined immutable startup code and locates the next boot stage.

**2. Firmware / bootloader:** Initializes required clocks, DDR and devices, configures security state, and loads the kernel and DTB. Some platforms use TF-A, U-Boot SPL or U-Boot proper.

**3. Kernel entry:** Bootloader passes the DTB physical address in X0 according to the ARM64 Linux boot protocol. Linux performs early architecture setup, builds translation tables, enables the MMU and initializes drivers.

**4. Userspace:** The kernel mounts or prepares the root filesystem and executes the initial userspace program, typically systemd, /sbin/init or Android /init.

**Interview takeaway:** Boot flow progresses from platform firmware to kernel initialization to PID 1. Exact stages, exception levels and DDR initialization vary by SoC.

#### Detailed boot flow with typical firmware stages

```text
Reset -> Boot ROM
      -> early platform firmware / SPL
      -> DRAM and security initialization
      -> trusted firmware / bootloader, as configured
      -> Linux Image + DTB + optional initramfs
      -> early ARM64 kernel entry
      -> start_kernel()
      -> rest_init() / kernel_init()
      -> execute PID 1 userspace program
```

Boot ROM locates and verifies the next image according to platform policy, often using on-chip RAM before external DDR is available. Early firmware prepares clocks, power and DRAM. A platform may use TF-A BL31 at EL3 and a non-secure bootloader at a supported exception level. The exact chain differs by SoC; for example, i.MX8QM/QXP configurations may use system-controller firmware and platform-specific boot containers rather than the same SPL sequence as an i.MX8M board.

For direct ARM64 Linux DT boot, load the kernel image and DTB in suitable memory, supply the DTB physical address in X0, set X1–X3 to zero, establish required exception-level/interrupt/cache state, and enter with the MMU off as specified by the arm64 boot protocol. Linux then establishes its early mappings and initializes its own MMU configuration.

Early kernel assembly and architecture setup lead into start_kernel, which initializes core subsystems; initcalls initialize built-in drivers and related services. The kernel's init path prepares the root filesystem and executes an initial userspace init program. Function names and ordering details vary by kernel release.

For debugging, isolate the last successful stage using serial logs, bootloader image/address checks, earlycon, device-tree validation, initcall diagnostics and root-filesystem checks.

### Explain ARM Trusted Firmware (TF-A), including BL1, BL2, BL31, BL32 and BL33. {M}

**Trusted Firmware-A (TF-A)** is an open-source implementation of secure boot firmware and runtime firmware for Arm A-profile processors, such as Cortex-A53, Cortex-A55, Cortex-A72 and Cortex-A78.

It is responsible for:

- Secure boot and authentication of firmware images when Trusted Board Boot is enabled.
- Initializing essential hardware.
- Configuring ARM TrustZone.
- Switching between Secure and Non-secure worlds.
- Handling Secure Monitor Calls (SMC).
- Providing power management services through PSCI.

#### 1. Complete TF-A boot flow

<figure style="max-width:500px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 465" width="100%" role="img" aria-label="TF-A boot flow with optional secure payload and non-secure bootloader" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="115" y="5" width="270" height="47" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="250" y="23.5" fill="#334155" font-size="14" font-weight="600">Power ON / Reset</text><text x="250" y="41.5" fill="#334155" font-size="12" font-weight="400">CPU starts executing</text><path d="M250 52 V66 M245 60 L250 66 L255 60" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="115" y="67" width="270" height="52" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="250" y="88" fill="#334155" font-size="14" font-weight="600">BL1 — Boot ROM</text><text x="250" y="106" fill="#334155" font-size="12" font-weight="400">Secure EL3</text><path d="M250 119 V133 M245 127 L250 133 L255 127" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="115" y="134" width="270" height="52" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="250" y="155" fill="#134e4a" font-size="14" font-weight="600">BL2 — Trusted Boot Loader</text><text x="250" y="173" fill="#134e4a" font-size="12" font-weight="400">Secure EL1</text><path d="M250 186 V200 M245 194 L250 200 L255 194" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="115" y="201" width="270" height="52" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="250" y="222" fill="#134e4a" font-size="14" font-weight="600">BL31 — Runtime Firmware</text><text x="250" y="240" fill="#134e4a" font-size="12" font-weight="400">EL3 / Secure Monitor</text><path d="M250 253 V270 H125 V286 M250 270 H375 V286 M120 280 L125 286 L130 280 M370 280 L375 286 L380 280" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="10" y="287" width="230" height="66" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="125" y="306" fill="#134e4a" font-size="14" font-weight="600">BL32 (Optional)</text><text x="125" y="324" fill="#134e4a" font-size="12" font-weight="400">OP-TEE / Trusted OS</text><text x="125" y="342" fill="#134e4a" font-size="12" font-weight="400">Secure EL1</text><rect x="260" y="287" width="230" height="66" rx="7" fill="#dbeafe" stroke="#3b82f6"/><text x="375" y="306" fill="#1e3a8a" font-size="14" font-weight="600">BL33</text><text x="375" y="324" fill="#1e3a8a" font-size="12" font-weight="400">U-Boot / UEFI</text><text x="375" y="342" fill="#1e3a8a" font-size="12" font-weight="400">Non-secure EL2 / EL1</text><path d="M375 353 V370 M370 364 L375 370 L380 364" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="260" y="371" width="230" height="50" rx="7" fill="#dbeafe" stroke="#3b82f6"/><text x="375" y="391" fill="#1e3a8a" font-size="14" font-weight="600">Linux / Android</text><text x="375" y="409" fill="#1e3a8a" font-size="12" font-weight="400">Normal World</text><rect x="91" y="439" width="12" height="12" fill="#ccfbf1" stroke="#0d9488"/><text x="150" y="450" fill="#0d9488" font-size="12">Secure world</text><rect x="269" y="439" width="12" height="12" fill="#dbeafe" stroke="#3b82f6"/><text x="341" y="450" fill="#3b82f6" font-size="12">Normal world</text></svg></figure>

| Stage | Name | Typical exception level |
|---|---|---|
| BL1 | Trusted ROM Firmware | EL3 |
| BL2 | Trusted Boot Firmware | Secure EL1 |
| BL31 | EL3 Runtime Firmware | EL3 |
| BL32 | Secure Payload / Trusted OS | Secure EL1 |
| BL33 | Non-trusted Boot Firmware | Non-secure EL2/EL1 |

This is the conventional AArch64 TF-A boot architecture. Actual boot stages may differ depending on the SoC.

#### 2. BL1 – Boot Loader Stage 1

BL1 is the first trusted firmware stage in the reference TF-A boot flow. It normally resides in ROM.

**Responsibilities:**

- Execute immediately after CPU reset.
- Initialize stack, exception vectors and essential CPU registers.
- Configure initial MMU and cache settings.
- Initialize the boot storage interface.
- Load BL2 into trusted SRAM.
- Authenticate BL2 if secure boot is enabled.
- Transfer execution to BL2.

**Important source files:**

```text
bl1/aarch64/bl1_entrypoint.S
bl1/bl1_main.c
```

**Function flow:**

```text
bl1_entrypoint()
    └── bl1_main()
          └── bl1_load_bl2()
                └── load_auth_image()
```

BL1 normally transfers control from EL3 to Secure EL1 using the `ERET` instruction.

#### 3. BL2 – Trusted Boot Firmware

BL2 is responsible for loading the remaining firmware images from storage into their respective memory regions.

**Responsibilities:**

- Initialize DDR, if not already initialized by earlier firmware.
- Initialize platform-specific hardware.
- Load and authenticate BL31.
- Load and authenticate BL32, if present.
- Load and authenticate BL33.
- Prepare entry-point addresses and processor state for the next stages.

Typically, images are packaged inside a **Firmware Image Package (FIP)**.

<figure style="max-width:520px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 230" width="100%" role="img" aria-label="BL2 loads and authenticates FIP images into respective memory regions" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="6" y="8" width="154" height="214" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="83" y="27" font-weight="600" font-size="14" fill="#334155">FIP (Storage)</text><rect x="15" y="38" width="136" height="34" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="83" y="59" fill="#334155" font-size="14" font-weight="600">BL31 binary</text><rect x="15" y="81" width="136" height="34" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="83" y="102" fill="#334155" font-size="14" font-weight="600">BL32 binary</text><rect x="15" y="124" width="136" height="34" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="83" y="145" fill="#334155" font-size="14" font-weight="600">BL33 binary</text><rect x="15" y="167" width="136" height="34" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="83" y="188" fill="#334155" font-size="14" font-weight="600">Certificates</text><path d="M160 115 H188 M182 110 L188 115 L182 120" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="189" y="89" width="100" height="52" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="239" y="110" fill="#334155" font-size="14" font-weight="600">BL2</text><text x="239" y="128" fill="#334155" font-size="12" font-weight="400">Load / verify</text><path d="M289 115 H305 V40 H329 M305 115 H329 M305 115 V190 H329" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="330" y="15" width="185" height="50" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="422.5" y="35" fill="#134e4a" font-size="14" font-weight="600">BL31</text><text x="422.5" y="53" fill="#134e4a" font-size="12" font-weight="400">Trusted memory</text><rect x="330" y="90" width="185" height="50" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="422.5" y="110" fill="#134e4a" font-size="14" font-weight="600">BL32</text><text x="422.5" y="128" fill="#134e4a" font-size="12" font-weight="400">Secure memory</text><rect x="330" y="165" width="185" height="50" rx="7" fill="#dbeafe" stroke="#3b82f6"/><text x="422.5" y="185" fill="#1e3a8a" font-size="14" font-weight="600">BL33</text><text x="422.5" y="203" fill="#1e3a8a" font-size="12" font-weight="400">Non-secure memory</text></svg></figure>

**Important source files:**

```text
bl2/aarch64/bl2_entrypoint.S
bl2/bl2_main.c
bl2/bl2_image_load_v2.c
```

**Function flow:**

```text
bl2_entrypoint()
    └── bl2_main()
          ├── bl2_platform_setup()
          └── bl2_load_images()
                └── load_auth_image()
```

In the conventional Secure EL1 boot configuration, BL2 executes an `SMC` instruction to return to BL1, which then transfers control to BL31 at EL3. Some platforms execute BL2 directly at EL3 instead.

#### 4. BL31 – EL3 Runtime Firmware

BL31 is the **most important runtime component of TF-A**. Unlike the earlier boot stages, it remains available even after Linux boots.

**Responsibilities:**

- Implement the Secure Monitor.
- Manage Secure and Non-secure world transitions.
- Handle Secure Monitor Calls.
- Initialize PSCI power management services.
- Configure security-related CPU registers.
- Initialize BL32, if present.
- Transfer control to BL33.
- Handle CPU hotplug, suspend, resume and system reset.

**Important source files:**

```text
bl31/aarch64/bl31_entrypoint.S
bl31/bl31_main.c
bl31/aarch64/runtime_exceptions.S
lib/psci/
lib/el3_runtime/
```

**Function flow:**

```text
bl31_entrypoint()
    └── bl31_main()
          ├── bl31_platform_setup()
          ├── runtime_svc_init()
          └── bl31_prepare_next_image_entry()
```

Before transferring control to BL33, BL31 prepares the following ARM registers:

| Register | Purpose |
|---|---|
| `SCR_EL3` | Security state and lower-level execution configuration |
| `SPSR_EL3` | Target exception level and processor state |
| `ELR_EL3` | Target instruction address |
| `VBAR_EL3` | EL3 exception vector table address |

Finally, it executes:

```asm
ERET
```

The CPU starts executing BL33 in the Non-secure world, normally at EL2 if available, otherwise EL1.

#### 5. BL32 – Secure Payload

BL32 is an optional secure firmware image, commonly a Trusted Execution Environment (TEE), such as **OP-TEE**.

It typically executes at Secure EL1.

**Responsibilities:**

- Secure key management.
- Cryptographic operations.
- Secure storage.
- Trusted application execution.
- Protection of sensitive information.
- Secure authentication.

<figure style="max-width:500px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 246" width="100%" role="img" aria-label="Secure and normal worlds connected through EL3 Secure Monitor" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="5" y="5" width="239" height="164" rx="7" fill="#f0fdfa" stroke="#0d9488"/><rect x="256" y="5" width="239" height="164" rx="7" fill="#eff6ff" stroke="#3b82f6"/><text x="125" y="25" fill="#134e4a" font-size="14" font-weight="600">Secure World</text><text x="375" y="25" fill="#1e3a8a" font-size="14" font-weight="600">Normal World</text><rect x="15" y="34" width="219" height="50" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="124.5" y="54" fill="#134e4a" font-size="14" font-weight="600">Trusted Application</text><text x="124.5" y="72" fill="#134e4a" font-size="12" font-weight="400">Secure EL0</text><rect x="266" y="34" width="219" height="50" rx="7" fill="#dbeafe" stroke="#3b82f6"/><text x="375.5" y="54" fill="#1e3a8a" font-size="14" font-weight="600">User Application</text><text x="375.5" y="72" fill="#1e3a8a" font-size="12" font-weight="400">Non-secure EL0</text><path d="M125 84 V101 M120 95 L125 101 L130 95" fill="none" stroke="#64748b" stroke-width="1.5"/><path d="M375 84 V101 M370 95 L375 101 L380 95" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="15" y="102" width="219" height="50" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="124.5" y="122" fill="#134e4a" font-size="14" font-weight="600">OP-TEE (BL32)</text><text x="124.5" y="140" fill="#134e4a" font-size="12" font-weight="400">Secure EL1</text><rect x="266" y="102" width="219" height="50" rx="7" fill="#dbeafe" stroke="#3b82f6"/><text x="375.5" y="122" fill="#1e3a8a" font-size="14" font-weight="600">Linux Kernel</text><text x="375.5" y="140" fill="#1e3a8a" font-size="12" font-weight="400">Non-secure EL1</text><path d="M375 152 V194 M370 188 L375 194 L380 188" fill="none" stroke="#64748b" stroke-width="1.5"/><path d="M125 194 V152 M120 158 L125 152 L130 158" fill="none" stroke="#64748b" stroke-width="1.5"/><text x="405" y="182" fill="#64748b" font-size="12">SMC</text><rect x="15" y="195" width="470" height="45" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="250" y="212.5" fill="#334155" font-size="14" font-weight="600">BL31 — Secure Monitor</text><text x="250" y="230.5" fill="#334155" font-size="12" font-weight="400">EL3</text></svg></figure>

For example, when a Linux application requests a secure cryptographic operation:

```text
User application
    ↓
Linux OP-TEE driver
    ↓
SMC instruction
    ↓
BL31 Secure Monitor (EL3)
    ↓
OP-TEE (Secure EL1)
    ↓
Trusted application
    ↓
Result returned to Linux
```

BL31 initializes BL32 before starting BL33 in the conventional boot flow.

#### 6. BL33 – Non-trusted Firmware

BL33 is normally U-Boot or UEFI firmware.

Here, non-trusted means that it executes outside the TrustZone Secure world. It does not mean that its image cannot be authenticated.

**Responsibilities:**

- Initialize remaining hardware.
- Initialize storage, USB, Ethernet and other peripherals.
- Load the Linux kernel.
- Load DTB and optional initramfs.
- Pass boot arguments.
- Transfer control to the Linux kernel.

For U-Boot, a typical function flow is:

```text
_start
    └── board_init_f()
          └── Relocation
                └── board_init_r()
                      └── main_loop()
                            └── boot command
                                  └── Linux kernel
```

#### 7. How BL31 works after Linux boots

Consider Linux starting another CPU core using PSCI.

Linux issues the PSCI `CPU_ON` request using an SMC instruction when the platform uses the SMC conduit.

```asm
SMC #0
```

At the hardware level:

1. CPU takes a synchronous exception to EL3.
2. The return address is saved in `ELR_EL3`.
3. Processor state is saved in `SPSR_EL3`.
4. CPU jumps to the exception vector configured in `VBAR_EL3`.
5. BL31 saves the required register context.
6. The SMC handler identifies the requested PSCI function.
7. PSCI and platform-specific power controller code power on the requested CPU.
8. BL31 restores the caller's context.
9. `ERET` returns execution to Linux.

```text
Linux kernel
    └── PSCI CPU_ON
          └── SMC #0
                └── EL3 exception handler
                      └── psci_smc_handler()
                            └── psci_cpu_on()
                                  └── Platform power controller
```

This is why BL31 remains necessary even after the boot process completes.

#### 8. Secure boot chain of trust

When Trusted Board Boot is enabled, firmware authentication establishes a chain of trust.

<figure style="max-width:500px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 220" width="100%" role="img" aria-label="Hardware root of trust authenticates BL1 chain and subsequent firmware" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="95" y="5" width="310" height="42" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="250" y="21" fill="#334155" font-size="14" font-weight="600">Hardware Root of Trust</text><text x="250" y="39" fill="#334155" font-size="12" font-weight="400">Trusted root public key or hash</text><path d="M250 47 V60 M245 54 L250 60 L255 54" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="95" y="61" width="310" height="42" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="250" y="77" fill="#334155" font-size="14" font-weight="600">BL1</text><text x="250" y="95" fill="#334155" font-size="12" font-weight="400">Authenticates BL2</text><path d="M250 103 V116 M245 110 L250 116 L255 110" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="95" y="117" width="310" height="42" rx="7" fill="#f1f5f9" stroke="#64748b"/><text x="250" y="133" fill="#334155" font-size="14" font-weight="600">BL2</text><text x="250" y="151" fill="#334155" font-size="12" font-weight="400">Authenticates subsequent firmware</text><path d="M250 159 V172 H85 V187 M250 172 V187 M250 172 H415 V187" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="10" y="188" width="150" height="27" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="85" y="205.5" fill="#134e4a" font-size="14" font-weight="600">BL31</text><rect x="175" y="188" width="150" height="27" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="250" y="205.5" fill="#134e4a" font-size="14" font-weight="600">BL32</text><rect x="340" y="188" width="150" height="27" rx="7" fill="#ccfbf1" stroke="#0d9488"/><text x="415" y="205.5" fill="#134e4a" font-size="14" font-weight="600">BL33</text></svg></figure>

The root key or its hash may be provisioned in OTP memory or eFuse, depending on the platform.

Firmware certificates, digital signatures and cryptographic hashes are used to verify the authenticity and integrity of subsequent images. Authentication failure normally prevents the affected image from executing.

#### 9. Real-world example: NXP i.MX8

For **i.MX8 QM/QXP**, the simplified application processor boot flow is:

```text
Boot ROM / SoC boot firmware
    ↓
BL31 (ARM Trusted Firmware)
    ↓
BL33 (U-Boot)
    ↓
Linux kernel
    ↓
Root filesystem / init
    ↓
User applications
```

For **i.MX8M**, a common boot flow is:

```text
Boot ROM
    ↓
U-Boot SPL
    ↓
DDR initialization
    ↓
BL31 (ARM Trusted Firmware)
    ↓
BL33 (U-Boot)
    ↓
Linux kernel
```

Not every platform uses TF-A's own BL1 and BL2. SoC vendor firmware or U-Boot SPL can perform the equivalent responsibilities.

#### 10. Important interview points

| Question | Answer |
|---|---|
| Which stage executes first? | BL1 in the reference architecture |
| Which stage loads other firmware? | BL2 |
| Which stage implements Secure Monitor? | BL31 |
| Which stage remains active after Linux boots? | BL31 |
| Which stage implements OP-TEE? | BL32 |
| Which stage is U-Boot? | BL33 |
| Is BL32 mandatory? | No |
| Which instruction requests an EL3 secure monitor service? | `SMC` |
| Which instruction returns from EL3? | `ERET` |
| Which register controls the lower-level security state? | `SCR_EL3` |
| Which register contains the exception return address? | `ELR_EL3` |
| Which register saves the previous processor state? | `SPSR_EL3` |
| Which register holds the EL3 vector table address? | `VBAR_EL3` |
| Who handles PSCI requests? | BL31 |

**Easy way to remember:**

- **BL1:** Start and verify.
- **BL2:** Load and authenticate.
- **BL31:** Monitor and manage.
- **BL32:** Secure execution.
- **BL33:** Boot the operating system.

**Official reference:** [Trusted Firmware-A Firmware Design](https://trustedfirmware-a.readthedocs.io/en/latest/design/firmware-design.html).


### What are TTBR0_EL1, TTBR1_EL1, TCR_EL1 and MAIR_EL1? {H}
**Short answer:** These registers configure stage-1 address translation for EL1 and EL0. TTBRs select translation-table roots, TCR controls translation parameters, and MAIR describes memory attribute encodings.

<figure style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 236" width="100%" role="img" aria-label="Translation tables select the physical mapping; the attribute index selects memory properties." font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="10" width="660" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="340" y="39" fill="#0c4a6e" font-size="14" font-weight="600">Virtual address</text><rect x="10" y="82" width="320" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="170" y="111" fill="#0c4a6e" font-size="14" font-weight="600">TTBR0 / TTBR1: table root</text><rect x="350" y="82" width="320" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="510" y="111" fill="#0c4a6e" font-size="14" font-weight="600">TCR: address size and granule</text><rect x="10" y="154" width="320" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="170" y="183" fill="#0c4a6e" font-size="14" font-weight="600">Page descriptor: AttrIndx</text><rect x="350" y="154" width="320" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="510" y="183" fill="#0c4a6e" font-size="14" font-weight="600">MAIR: memory type</text></svg><figcaption>Translation tables select the physical mapping; the attribute index selects memory properties.</figcaption></figure>

| Register | Role |
|---|---|
| TTBR0_EL1 / TTBR1_EL1 | Root table address and ASID field, subject to configuration |
| TCR_EL1 | VA size, granule, table-walk cacheability and shareability |
| MAIR_EL1 | Normal or Device memory attributes selected by descriptor AttrIndx |
| SCTLR_EL1 | Controls MMU and cache enablement among other settings |

**Example:** A Linux user VA typically uses the TTBR0 range; a kernel VA uses TTBR1. A page descriptor can map normal cacheable RAM or device MMIO using different attribute indices.

```asm
MRS X0, TTBR0_EL1 // privileged diagnostic read
MRS X1, TCR_EL1
MRS X2, MAIR_EL1
```

**Interview takeaway:** Page tables alone are insufficient; the translation configuration and attributes determine how the mapping behaves. Changing them requires the architecture-defined synchronization and invalidation sequence.

#### Concrete 4 KiB translation configuration

For a typical 48-bit VA setup, TCR_EL1.T0SZ and T1SZ may be 16, since 64−16=48 address bits for the respective ranges. TG0 and TG1 select the translation granules using their architecture-defined encodings; their encodings are not necessarily identical. TCR also describes table-walk cacheability/shareability, physical address size and other translation controls.

TTBR0_EL1 commonly serves the lower virtual-address range (userspace), while TTBR1_EL1 commonly serves the upper range (kernel). TTBR fields and ASID selection depend on the active translation configuration.

MAIR_EL1 contains eight eight-bit attribute slots in the conventional setup. A page descriptor's AttrIndx selects one of those slots. For example, an attribute byte of 0xFF denotes a common Normal write-back cacheable encoding, and 0x00 denotes Device-nGnRnE. Other descriptor bits supply permissions, execute-never and shareability information. These encodings are examples, not a claim that Linux uses a particular index on every system.

SCTLR_EL1.M controls stage-1 MMU enablement for the applicable regime. A valid table structure is not sufficient if the root address, granule, VA range or memory attributes are wrong. Updating live mappings must follow the architecture's break-before-make rules where applicable, TLB invalidation and required synchronization. Use kernel architecture helpers rather than arbitrary MSR sequences.

### What are ASIDs, VMIDs and TLB shootdowns? {H}
**Short answer:** ASIDs distinguish address spaces, VMIDs distinguish virtual-machine translation contexts, and a TLB shootdown invalidates cached translations on CPUs that could still use an outdated mapping.

<figure style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 236" width="100%" role="img" aria-label="Translation tags avoid unnecessary global invalidation; they do not remove the need to invalidate changed mappings." font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="10" width="320" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="170" y="39" fill="#0c4a6e" font-size="14" font-weight="600">Process A: ASID 5</text><rect x="350" y="10" width="320" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="510" y="39" fill="#0c4a6e" font-size="14" font-weight="600">Process B: ASID 6</text><rect x="10" y="82" width="660" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="340" y="111" fill="#0c4a6e" font-size="14" font-weight="600">Same VA, different cached translations</text><rect x="10" y="154" width="660" height="48" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="340" y="183" fill="#0c4a6e" font-size="14" font-weight="600">Mapping changes: invalidate affected TLB entries</text></svg><figcaption>Translation tags avoid unnecessary global invalidation; they do not remove the need to invalidate changed mappings.</figcaption></figure>

**1. Example:** Process A and B both access VA 0x4000, but A maps it to PA 0x10000 while B maps it to PA 0x20000. Non-global translations can be tagged with different ASIDs.

**2. When a mapping changes:** The OS updates page tables and ensures affected CPUs cannot keep using obsolete entries. ARM provides TLBI instructions and shareable invalidation forms; Linux uses architecture-specific TLB flushing helpers.

**3. VMID:** A hypervisor uses a VMID to distinguish stage-2 contexts. Reusing an identifier requires appropriate invalidation.

**Interview takeaway:** ASID/VMID tags improve context switching; invalidation maintains correctness when mappings or identifiers change.

#### Why identifiers reduce context-switch overhead

```text
TLB entry A: VA 0x4000 + ASID 7 -> PA 0x10000
TLB entry B: VA 0x4000 + ASID 8 -> PA 0x20000
```

With distinct valid ASIDs, a switch from process A to B need not discard every cached non-global translation. Global mappings follow their own matching rules. ASID space is finite, so the kernel manages reuse and invalidation, often with generation-based allocation.

VMIDs similarly distinguish guest stage-2 contexts. When a hypervisor reuses a VMID or changes a guest mapping, it must invalidate relevant cached translations according to architectural rules. Combined stage-1/stage-2 entries may be affected.

A shootdown is needed, for example, when one core unmaps a page that another core may still have cached. The OS updates translation structures, ensures descriptor writes are visible as required, invalidates the affected translations, and waits for the necessary completion before reusing physical memory. ARM shareable TLBI operations can target relevant cores without necessarily requiring a separate IPI to each one. A representative architectural pattern involves ordering table writes before TLBI, then waiting for invalidation completion and performing required context synchronization; exact instructions and scope depend on the mapping change. Use Linux's TLB flush interfaces and never free backing pages while another CPU can still access an obsolete mapping.

### What is the ARM SMMU and how does it differ from the CPU MMU? {H}

#### 1. What is IOMMU?

**IOMMU (Input-Output Memory Management Unit)** is a hardware component that provides address translation and memory protection for DMA-capable devices.

**SMMU (System Memory Management Unit)** is ARM's implementation of the IOMMU architecture.

- **MMU** translates addresses generated by the CPU.
- **SMMU** translates addresses generated by peripherals such as GPU, display controller, camera, PCIe and DMA controllers.

#### 2. Why do we need SMMU?

Without an IOMMU, a DMA-capable device may directly access physical memory without the memory protection provided by the CPU MMU.

This creates several problems:

- Unauthorized access to kernel memory.
- Memory corruption due to incorrect DMA addresses.
- Difficulty allocating large physically contiguous buffers.
- Lack of device isolation in virtualization.
- Device addressing limitations.

SMMU helps solve these problems through address translation and access permissions.

#### 3. SMMU architecture

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU<br>↓ Virtual Address<br>CPU MMU</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">GPU / Display Controller / Camera / DMA Controller<br>↓<br>SMMU - IOVA Translation</div></div><div style="font-weight:600;padding:3px">↓ Physical Address</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Memory</div></div></div>

#### 4. What is IOVA?

**IOVA (Input/Output Virtual Address)** is the address used by a DMA-capable device to access memory through an IOMMU.

Suppose there is a framebuffer in RAM.

| Address type | Address | Used by |
|---|---|---|
| Virtual address (VA) | `0xFFFF800010000000` | CPU |
| I/O virtual address (IOVA) | `0x50000000` | Display controller |
| Physical address (PA) | `0x90000000` | Physical memory |

Both the CPU and display controller access the same physical buffer using different addresses.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU VA = 0xFFFF800010000000<br>↓<br>CPU MMU</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DPU IOVA = 0x50000000<br>↓<br>SMMU</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Address = 0x90000000</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Framebuffer in RAM</div></div></div>

#### 5. How does SMMU address translation work?

SMMU works similarly to a CPU MMU, using translation tables and TLBs.

Suppose a display controller generates a DMA read request:

```c
IOVA = 0x50001234;
```

The SMMU page table contains:

| IOVA page | Physical page | Permission |
|---|---|---|
| `0x50000000` | `0x80000000` | Read |
| `0x50001000` | `0x90005000` | Read |
| `0x50002000` | `0xA0000000` | Read |

##### Translation steps

1. Device generates an IOVA.
2. SMMU identifies the translation context using the Stream ID.
3. SMMU checks its TLB.
4. On a TLB miss, hardware performs a page table walk.
5. SMMU checks access permissions.
6. SMMU generates the physical address.
7. Memory transaction proceeds.

For a 4 KB page:

```c
IOVA             = 0x50001234;
IOVA page        = 0x50001000;
Page offset      = 0x234;

Physical page    = 0x90005000;

Physical address = 0x90005000 + 0x234;
                 = 0x90005234;
```

#### 6. How does SMMU provide contiguous memory?

This is particularly important in **Android DRM/KMS display drivers**.

Suppose the display controller requires a contiguous 16 KB framebuffer address range, but the available physical pages are scattered across RAM.

| Contiguous IOVA | Non-contiguous physical address |
|---|---|
| `0x50000000` | `0x80000000` |
| `0x50001000` | `0xA0000000` |
| `0x50002000` | `0x90005000` |
| `0x50003000` | `0xB0000000` |

<figure style="margin:1em auto;max-width:560px"><svg viewBox="0 0 440 202" width="100%" fill="currentColor" role="img" aria-label="Contiguous device addresses mapped to scattered physical pages"><text x="5" y="17" font-size="14">Contiguous device addresses</text><text x="290" y="17" font-size="14">Physical memory</text><text x="15" y="52">0x50000000</text><path d="M135 47 L276 47 l-8 -5 m8 5 l-8 5" stroke="#299c9c" stroke-width="2" fill="none"/><text x="290" y="52">0x80000000</text><text x="15" y="95">0x50001000</text><path d="M135 90 L276 133 l-8 -5 m8 5 l-8 5" stroke="#299c9c" stroke-width="2" fill="none"/><text x="290" y="95">0x90005000</text><text x="15" y="138">0x50002000</text><path d="M135 133 L276 90 l-8 -5 m8 5 l-8 5" stroke="#299c9c" stroke-width="2" fill="none"/><text x="290" y="138">0xA0000000</text><text x="15" y="181">0x50003000</text><path d="M135 176 L276 176 l-8 -5 m8 5 l-8 5" stroke="#299c9c" stroke-width="2" fill="none"/><text x="290" y="181">0xB0000000</text></svg></figure>

The display controller sees a contiguous address range even though the actual physical pages are scattered.

This reduces the dependency on physically contiguous memory allocation.

#### 7. What is Stream ID (SID)?

A **Stream ID** identifies an incoming stream of memory transactions to the SMMU.

It allows the SMMU to determine which translation configuration and permissions to use.

Example:

| Device | Stream ID | Translation context |
|---|---|---|
| GPU | 0x10 | GPU page tables |
| Display | 0x20 | Display page tables |
| Camera | 0x30 | Camera page tables |
| USB | 0x40 | USB page tables |

These are illustrative IDs. Actual Stream IDs depend on the SoC.

A device can also have multiple Stream IDs, and multiple streams can share a translation context.

##### Device tree example

```dts
display_controller@ae00000 {
    compatible = "vendor,display-controller";

    iommus = <&smmu 0x20>;
};
```

Here:

- `&smmu` identifies the SMMU controller.
- `0x20` represents the Stream ID, assuming a one-cell IOMMU binding.

#### 8. SMMUv2 vs SMMUv3 architecture

##### SMMUv2

Uses register-based stream mapping and context banks.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Device DMA Request</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Stream ID</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Stream Mapping Registers</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Context Bank</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Page Tables / TLB</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Memory</div></div></div>

A context bank contains translation configuration registers such as TTBR, TCR and MAIR.

##### SMMUv3

Uses memory-based stream tables and context descriptors.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Device DMA Request</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Stream ID</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Stream Table Entry - STE</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Context Descriptor - CD</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Stage 1 Page Tables</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Memory</div></div></div>

This illustrates a stage-1-only configuration. [SMMUv3](https://documentation-service.arm.com/static/6813b2bbefb0f21122c144c2#page=47) also supports stage-2 translation and combined translation.

| Feature | SMMUv2 | SMMUv3 |
|---|---|---|
| Translation configuration | Context banks | Context descriptors and STEs |
| Configuration storage | Registers | Memory-based tables |
| Stream identification | Stream ID | Stream ID and optional Substream ID |
| Commands | Register-based | Command queue |
| Fault reporting | Fault registers | Event queue |
| Scalability | Lower | Higher |
| Virtualization | Supported | Enhanced support |

#### 9. How Linux drivers use SMMU

Linux drivers generally use the [DMA mapping API](https://docs.kernel.org/core-api/dma-api-howto.html), which handles IOMMU mappings when required.

##### Example

```c
void *cpu_addr;
dma_addr_t dma_addr;

cpu_addr = kmalloc(4096, GFP_KERNEL);

if (!cpu_addr)
    return -ENOMEM;

memset(cpu_addr, 0xAA, 4096);

// Create DMA mapping
dma_addr = dma_map_single(dev,
                          cpu_addr,
                          4096,
                          DMA_TO_DEVICE);

if (dma_mapping_error(dev, dma_addr)) {
    kfree(cpu_addr);
    return -EIO;
}

// Program device with DMA address
start_dma_transfer(dma_addr);

wait_for_dma_completion();

// Remove DMA mapping
dma_unmap_single(dev,
                 dma_addr,
                 4096,
                 DMA_TO_DEVICE);

kfree(cpu_addr);
```

Here:

- `cpu_addr` is the CPU virtual address.
- `dma_addr` is the device-visible DMA address, potentially an IOVA.
- The SMMU translates the IOVA into a physical address when translation is enabled.

**Never assume that a DMA address is always a physical address.**

#### 10. SMMU in Android display drivers (DRM/KMS)

Considering your Qualcomm display driver experience, a typical framebuffer mapping flow is:

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Android Application</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Gralloc Buffer Allocation</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DMA-BUF</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DRM GEM Buffer</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Scatter-Gather Table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">SMMU Mapping</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Framebuffer IOVA</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DPU SSPP Address Registers</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">DPU Reads Framebuffer</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Display Panel</div></div></div>

The display driver programs the framebuffer's device-visible address into the DPU source pipe registers.

The DPU generates memory read transactions, and the SMMU translates them into physical memory addresses.

Relevant Linux APIs include:

| API | Purpose |
|---|---|
| `dma_buf_attach()` | Attach DMA-BUF to a device |
| `dma_buf_map_attachment()` | Obtain device-mapped scatter-gather table |
| `dma_map_sg()` | Map scatter-gather memory for DMA |
| `iommu_map()` | Create an explicit IOVA mapping |
| `iommu_unmap()` | Remove an IOVA mapping |
| `iommu_iova_to_phys()` | Look up a physical address for an IOVA |

The exact mapping flow depends on the display driver implementation.

#### 11. What is an SMMU fault?

An SMMU fault occurs when a device generates a memory transaction that cannot be translated or is not permitted.

##### Common causes

- Invalid IOVA.
- Missing page table entry.
- Incorrect Stream ID.
- Access after buffer unmapping.
- Incorrect read/write permissions.
- Incorrect framebuffer stride or size.
- Secure and Non-secure configuration mismatch.
- Stale SMMU TLB entries.

##### Example

Suppose a display driver maps:

```c
IOVA start = 0x50000000;
Size       = 0x1000;
```

Valid address range:

```c
0x50000000 - 0x50000FFF
```

If the DPU accesses:

```c
0x50001000
```

and the next page is unmapped, the SMMU generates a translation fault.

##### Example fault log

```text
arm-smmu: Unhandled context fault
FAR = 0x50001000
SID = 0x20
```

Illustrative log showing the faulting address and Stream ID.

##### How to debug

1. Identify the device using the Stream ID.
2. Check the faulting IOVA.
3. Verify the mapped buffer address and size.
4. Check framebuffer stride, format and plane offsets.
5. Verify the buffer was not unmapped before DMA completion.
6. Check translation permissions and security configuration.

#### 12. SMMU in virtualization

SMMU supports device memory isolation between virtual machines.

| Translation stage | Translation | Controlled by |
|---|---|---|
| Stage 1 | IOVA → IPA | Guest OS or assigned translation context |
| Stage 2 | IPA → PA | Hypervisor |

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Assigned Device</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">IOVA</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">SMMU Stage 1</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Intermediate Physical Address</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">SMMU Stage 2</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Host Physical Address</div></div></div>

Stage 2 can also operate independently when a device generates guest physical addresses directly.

This is important for KVM, VFIO and PCIe device passthrough.

#### 13. Does SMMU solve DMA cache coherency?

**No.** SMMU address translation alone does not guarantee cache coherency.

| Component | Responsibility |
|---|---|
| MMU | CPU address translation |
| SMMU | Device address translation and protection |
| Cache coherency interconnect | Maintaining coherent memory views |
| DMA API | DMA mapping and required cache synchronization |
| Memory barriers | Memory ordering and completion |

#### 14. MMU vs IOMMU/SMMU

| Feature | MMU | IOMMU/SMMU |
|---|---|---|
| Request generated by | CPU | DMA-capable device |
| Input address | VA | IOVA |
| Output address | PA | PA |
| Page tables | Yes | Yes |
| TLB | Yes | Yes |
| Context identification | ASID, VMID | Stream ID, Substream ID, ASID, VMID as applicable |
| Isolation | Processes and VMs | Devices and VMs |
| Fault | CPU exception | IOMMU fault reporting |
| Example | Linux process accessing RAM | DPU reading framebuffer |

#### Interview answer

An IOMMU provides address translation and memory protection for DMA-capable devices. SMMU is ARM's IOMMU architecture. It translates device-generated IOVAs into physical addresses using page tables and TLBs.

It enables device isolation, contiguous device-visible mappings over scattered physical memory, and secure device assignment in virtualization. In display drivers, SMMU allows the DPU to access fragmented framebuffer memory through a contiguous IOVA range.

### Explain complete interrupt flow in very brief for ARM. {M}

#### ARM Interrupt Flow (ARM Cortex-A)

An interrupt is a hardware or software event that temporarily stops normal CPU execution and transfers control to an Interrupt Service Routine (ISR).

In ARM Cortex-A processors, the **GIC (Generic Interrupt Controller)** manages hardware interrupts.

#### 1. Complete interrupt flow

```text
Peripheral (UART / GPIO / Timer)
Generates an interrupt
        ↓
GIC Distributor
Checks enable status, priority and CPU routing
        ↓
GIC CPU Interface
Signals an IRQ or FIQ to the CPU
        ↓
ARM CPU
Accepts interrupt and saves exception return state
        ↓
Exception Vector Table
Branches to IRQ exception handler
        ↓
Interrupt Handler
Saves registers and reads interrupt ID from GIC
        ↓
Device ISR
Services peripheral and clears interrupt source
        ↓
End of Interrupt (EOI)
Notifies GIC that interrupt handling is complete
        ↓
ERET
Restores execution of interrupted program
```

#### 2. Explanation of each step

**Step 1: Peripheral generates interrupt**

For example, UART receives data and sets an interrupt status bit. It asserts an interrupt signal to the GIC.

**Step 2: GIC processes interrupt**

The GIC checks:

- Whether the interrupt is enabled.
- Interrupt priority.
- Target CPU core.
- Priority masking and interrupt routing.

If eligible, it signals the CPU.

**Step 3: CPU saves execution state**

Assuming an ARM64 interrupt targeting EL1, the CPU automatically:

- Saves the return address in `ELR_EL1`.
- Saves processor state in `SPSR_EL1`.
- Masks further IRQ interrupts.
- Transfers execution to the exception vector.

General-purpose registers are saved by the software exception handler, not automatically by the CPU.

**Step 4: Exception vector table**

`VBAR_EL1` contains the base address of the exception vector table.

The CPU jumps to the appropriate IRQ vector based on the current exception level and execution state.

**Step 5: Identify interrupt**

The interrupt handler reads the GIC Interrupt Acknowledge Register.

```c
irq_id = read_sysreg(ICC_IAR1_EL1);
```

For GICv3, this returns the interrupt ID and acknowledges the interrupt.

**Step 6: Execute ISR**

The corresponding device ISR is executed.

```c
void uart_isr(void)
{
    data = UART_RX_REG;
    UART_INT_CLEAR = RX_INTERRUPT;
}
```

The ISR processes received data and clears the peripheral interrupt condition as required by the hardware.

**Step 7: End of interrupt**

The handler informs the GIC that interrupt processing is complete.

```c
write_sysreg(irq_id, ICC_EOIR1_EL1);
```

Depending on the GIC configuration, a separate deactivation operation may also be required.

**Step 8: Return from interrupt**

The software restores general-purpose registers and executes:

```asm
ERET
```

The CPU restores the processor state from `SPSR_EL1` and resumes execution using `ELR_EL1`.

#### 3. ARM Linux kernel interrupt flow

In a typical ARM64 Linux system with GICv3:

```text
Hardware interrupt
        ↓
GIC
        ↓
ARM64 exception vector
        ↓
el1h_64_irq_handler()  (example: interrupted EL1)
        ↓
gic_handle_irq()
        ↓
generic_handle_domain_irq()
        ↓
Linux IRQ flow handler
        ↓
Registered device ISR
        ↓
EOI / interrupt deactivation
        ↓
Restore context
        ↓
ERET
```

A Linux device driver registers its ISR using:

```c
request_irq(irq, uart_isr, 0, "uart", dev);
```

Exact internal function names and EOI placement depend on the kernel version and GIC configuration.

#### 4. Types of interrupts in ARM GIC

| Type | Full form | Example |
|---|---|---|
| SGI | Software Generated Interrupt | Inter-processor communication |
| PPI | Private Peripheral Interrupt | Per-core timer |
| SPI | Shared Peripheral Interrupt | UART, GPIO, I2C |
| LPI | Locality-specific Peripheral Interrupt | PCIe MSI |

**Interview summary:** Peripheral generates an interrupt → GIC routes it to the CPU → CPU saves exception state → exception vector handler identifies the interrupt → ISR executes → peripheral interrupt condition is cleared → GIC interrupt handling completes → CPU restores context and resumes execution.

Note: ARM Cortex-M uses an NVIC instead of a GIC and has a different hardware context-saving mechanism.

### What are L1, L2 and L3 caches? {M}

Cache is a small, high-speed memory, typically implemented using SRAM, that stores frequently or recently accessed instructions and data to reduce CPU access to slower main memory (DRAM).

#### 1. Cache hierarchy

A typical modern multicore Cortex-A architecture:

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU Core 0</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU Core 1</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L1 Instruction Cache<br>L1 Data Cache</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L1 Instruction Cache<br>L1 Data Cache</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L2 Cache</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L2 Cache</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Shared L3 Cache</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Main Memory - DRAM</div></div></div>

#### 2. L1 Cache — Level 1

L1 is the smallest and fastest cache, located closest to the CPU execution units.

Generally, each CPU core has its own L1 cache, divided into two parts:

- **L1 I-Cache** — Stores instructions.
- **L1 D-Cache** — Stores data.

##### Example

```c
int a = 10;
int b = 20;
int c = a + b;
```

- Instructions such as `LDR`, `ADD` and `STR` are fetched through the I-Cache.
- Memory-resident variable values are accessed through the D-Cache.

#### 3. L2 Cache — Level 2

L2 is larger but slower than L1.

- Usually a unified cache containing both instructions and data.
- Serves L1 cache misses.
- Can be private or shared, depending on processor architecture.
- Reduces accesses to L3 and main memory.

#### 4. L3 Cache — Level 3

L3 is generally larger and slower than L1 and L2.

- Commonly shared among multiple CPU cores.
- Stores both instructions and data.
- Reduces DRAM accesses.
- Helps support efficient data sharing between CPU cores.
- Often acts as the Last Level Cache (LLC).

Not every ARM processor implements an L3 cache.

#### 5. Comparison table

| Feature | L1 Cache | L2 Cache | L3 Cache |
|---|---|---|---|
| Speed | Fastest | Intermediate | Slower |
| Typical size | 16–128 KB per type | 128 KB–2 MB | 1–64 MB or more |
| Typical latency | 1–5 cycles | 5–20 cycles | 20–80 cycles |
| Sharing | Private | Private or shared | Generally shared |
| Organization | Separate I/D | Unified | Unified |
| Memory technology | SRAM | SRAM | Usually SRAM |
| Distance from CPU | Closest | Intermediate | Further away |

Sizes and latencies are illustrative and processor-dependent.

For example, [Cortex-A76](https://documentation-service.arm.com/static/5f562083235b3560a01e03bc#page=98) has a private L2 cache configurable as 128 KB, 256 KB or 512 KB and uses 64-byte cache lines.

#### 6. How does cache work during a memory read?

Suppose the CPU executes:

```asm
LDR X0, [X1]
```

The CPU needs to read data from the memory address held in X1.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU requests data</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L1 Cache Hit? → Yes → Return data to CPU</div></div><div style="font-weight:600;padding:3px">↓ No</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L2 Cache Hit? → Yes → Return data to CPU</div></div><div style="font-weight:600;padding:3px">↓ No</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L3 Cache Hit? → Yes → Return data to CPU</div></div><div style="font-weight:600;padding:3px">↓ No</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Fetch from DRAM or coherent source</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Fill applicable cache levels</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Return data to CPU</div></div></div>

This is a simplified conceptual lookup sequence. Actual implementations can perform operations in parallel.

- **Cache hit** — Requested data is available in the cache.
- **Cache miss** — Requested data must be obtained from another memory hierarchy level.

#### 7. What is a cache line?

A cache line is the basic unit of data transfer and storage in a cache.

Suppose the cache line size is 64 bytes.

```c
int arr[100];

int a = arr[0];
int b = arr[1];
```

Assuming `int` is 4 bytes and the array is cache-line aligned:

```c
64 / 4 = 16 integers
```

When the CPU reads `arr[0]`, it can fetch the entire cache line containing `arr[0]` through `arr[15]`.

| Access | Expected result |
|---|---|
| `arr[0]` | Cache miss |
| `arr[1]` | Cache hit |
| `arr[2]` | Cache hit |
| `arr[15]` | Cache hit |
| `arr[16]` | Potential cache miss |

This demonstrates **spatial locality**.

#### 8. What data structure is used in cache?

CPU caches commonly use **set-associative organization**.

Each cache entry typically contains:

| Field | Purpose |
|---|---|
| Valid bit | Indicates whether the entry is valid |
| Dirty bit | Indicates modified data awaiting write-back |
| Tag | Identifies the memory block |
| Data | Actual cached instructions or data |
| Coherency state | Tracks sharing and ownership |

Cache addresses are divided into:

- **Tag** — Identifies the memory block.
- **Index** — Selects the cache set.
- **Offset** — Selects the byte within the cache line.

#### 9. Cache write policies

##### Write-through

- CPU updates the cache and forwards the write to the next memory level.
- Generates more memory traffic.

##### Write-back

- CPU updates the cache.
- Cache line is marked dirty.
- Modified data is written back later, for example during eviction or cache cleaning.

Write-back is commonly used in high-performance processors.

#### 10. L1/L2/L3 Cache vs TLB

| Feature | CPU Cache | TLB |
|---|---|---|
| Stores | Instructions and data | Address translations |
| Purpose | Faster memory access | Faster address translation |
| Miss handling | Access another cache level or memory | Page table walk |
| ARM maintenance | `DC`, `IC` | `TLBI` |

**Important:** Page table levels L0–L3 and cache levels L1–L3 are completely different concepts.

#### Interview answer

L1, L2 and L3 caches form a memory hierarchy designed to reduce average memory access latency. L1 is the smallest and fastest, usually divided into instruction and data caches. L2 is larger and generally unified. L3 is typically shared among CPU cores and reduces expensive main memory accesses.

### What is a cache line? {M}

The fixed-size unit of cache allocation and coherence, commonly 64 bytes on modern CPUs.


### What is false sharing? {M}

Independent variables on the same cache line cause unnecessary coherence traffic when different cores write them.


### What is the MESI protocol? {M}

A coherence protocol with Modified, Exclusive, Shared and Invalid cache-line states.


### What is write-back versus write-through caching? {M}

Write-through and write-back are two cache policies that determine **when CPU-written data is propagated from cache to the next memory level.**

#### 1. Write-Through Cache

Whenever the CPU writes data, the cache is updated and the write is also forwarded to the next memory level.

Assume a single cache level and RAM for simplicity.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU writes 100</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Cache = 100</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">RAM = 100</div></div></div>

##### Example

```c
int a = 10;
a = 20;
a = 30;
a = 40;
```

Assuming each assignment generates a memory store and writes have completed:

| Operation | Cache | RAM |
|---|---:|---:|
| Initially | 10 | 10 |
| `a = 20` | 20 | 20 |
| `a = 30` | 30 | 30 |
| `a = 40` | 40 | 40 |

##### Advantages

- Simpler memory consistency management.
- No dirty write-back required on eviction.
- Less risk of modified data remaining exclusively in cache.

##### Disadvantages

- Higher memory traffic.
- Potentially slower write performance.
- Higher power consumption.

Write buffers may allow the CPU to continue execution before the memory write completes.

#### 2. Write-Back Cache

Whenever the CPU writes data to a cached location, it updates the cache and marks the cache line as **dirty**.

The modified data is written to the next memory level later.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU writes 100</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Cache = 100</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Dirty bit = 1</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">RAM still contains old value<br>RAM = 10</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Cache eviction or cleaning</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">RAM = 100</div></div></div>

##### Example

```c
int a = 10;
a = 20;
a = 30;
a = 40;
```

| Operation | Cache | RAM | Dirty bit |
|---|---:|---:|---:|
| Initially | 10 | 10 | 0 |
| `a = 20` | 20 | 10 | 1 |
| `a = 30` | 30 | 10 | 1 |
| `a = 40` | 40 | 10 | 1 |
| Cache clean | 40 | 40 | 0 |

Three CPU writes can result in only one write-back to RAM.

##### When is data written back?

- Dirty cache line eviction.
- Explicit cache cleaning.
- Certain cache coherency operations.

##### Advantages

- Reduced memory traffic.
- Better performance for repeated writes.
- Lower power consumption in many workloads.

##### Disadvantages

- More complex hardware management.
- Requires dirty-state tracking.
- Requires careful handling of non-coherent DMA.

#### 3. Comparison table

| Feature | Write-Through | Write-Back |
|---|---|---|
| Cache update | Immediately on write hit | Immediately on write hit |
| Next memory level update | Every write is forwarded | Deferred |
| Dirty bit | Generally unnecessary | Required or equivalent tracking |
| Memory traffic | Higher | Lower |
| Write performance | Generally slower | Generally faster |
| Eviction | No write-back needed | Dirty lines require write-back |
| Hardware complexity | Lower | Higher |
| DMA synchronization | Simpler for CPU-produced data | Requires careful cache maintenance |

[Write-back](https://support.arm.com/documentation/den0013/latest/Caches/Cache-policies/Write-policy) is commonly preferred for performance-sensitive normal memory.

#### 4. Practical example — DMA issue with write-back cache

Suppose the CPU prepares a transmit buffer.

```c
uint8_t buffer[64];

buffer[0] = 100;

start_dma_transfer(buffer, 64);
```

Assume non-coherent DMA.

| Memory location | Value |
|---|---:|
| CPU cache | 100 |
| RAM | 0 |
| DMA reads | 0 |

The CPU updated the cache, but the DMA controller reads stale data from RAM.

##### Solution — Clean the cache before DMA

Example for ARM Cortex-M7 using CMSIS, assuming an appropriately aligned buffer:

```c
SCB_CleanDCache_by_Addr(
    (uint32_t *)buffer, 64);

__DSB();

start_dma_transfer(buffer, 64);
```

For Linux drivers, use the DMA mapping API to manage synchronization.

#### 5. ARMv8-A cache maintenance instructions

| Instruction | Purpose |
|---|---|
| `DC CVAC, X0` | Clean cache line to Point of Coherency |
| `DC IVAC, X0` | Invalidate cache line to Point of Coherency |
| `DC CIVAC, X0` | Clean and invalidate cache line |
| `DSB SY` | Wait for preceding maintenance operations to complete |

#### 6. What is the dirty bit?

A dirty bit indicates that a cache line has been modified and its updated contents have not yet been written back to the backing memory level.

- **Dirty = 0:** Clean cache line.
- **Dirty = 1:** Modified cache line requiring write-back before ordinary eviction.

#### Interview answer

In write-through, every CPU write updates the cache and is forwarded to the next memory level. In write-back, the CPU updates the cache and marks the cache line dirty. Data is written back later during eviction or explicit cleaning. Write-back improves performance and reduces memory traffic but requires careful cache maintenance for non-coherent DMA.

### What is cache eviction? {M}

Replacing a cached line to make space for another; dirty lines may require writeback.


### What are spatial and temporal locality? {M}

Spatial locality means accessing nearby addresses; temporal locality means reusing recently accessed data.


### Explain AMBA, AXI, AHB and APB bus architectures. {M}

**AMBA (Advanced Microcontroller Bus Architecture)** is an open standard developed by Arm for communication between hardware components inside a System-on-Chip (SoC).

It defines how the CPU, GPU, DMA, memory controller and peripherals communicate with each other.

AMBA is a family of bus protocols, including:

- **AXI:** Advanced eXtensible Interface.
- **AHB:** Advanced High-performance Bus.
- **APB:** Advanced Peripheral Bus.
- **ACE:** AXI Coherency Extensions.
- **CHI:** Coherent Hub Interface.

#### 1. AMBA SoC architecture

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 420" width="100%" role="img" aria-label="Example AMBA SoC architecture" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="8" width="170" height="46" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="95" y="35" fill="#1e3a8a" font-size="14" font-weight="600">ARM CPU</text><path d="M95 54 V78" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="195" y="8" width="170" height="46" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="280" y="35" fill="#1e3a8a" font-size="14" font-weight="600">GPU</text><path d="M280 54 V78" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="380" y="8" width="170" height="46" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="465" y="35" fill="#1e3a8a" font-size="14" font-weight="600">DMA</text><path d="M465 54 V78" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="10" y="78" width="540" height="49" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="280" y="98" fill="#1e3a8a" font-size="14" font-weight="600">AXI Interconnect</text><text x="280" y="115" fill="#1e3a8a" font-size="12" font-weight="400">High-performance communication</text><path d="M100 127 V149 M390 127 V149" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="10" y="149" width="180" height="52" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="100" y="170.5" fill="#1e3a8a" font-size="14" font-weight="600">DDR Controller</text><text x="100" y="187.5" fill="#1e3a8a" font-size="12" font-weight="400">DRAM</text><rect x="230" y="149" width="320" height="52" rx="6" fill="#fef3c7" stroke="#d97706"/><text x="390" y="179" fill="#92400e" font-size="14" font-weight="600">AXI-to-AHB Bridge</text><path d="M390 201 V221" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="10" y="221" width="540" height="38" rx="6" fill="#fef3c7" stroke="#d97706"/><text x="280" y="244" fill="#92400e" font-size="14" font-weight="600">AHB Bus</text><path d="M100 259 V279 M390 259 V279" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="10" y="279" width="180" height="39" rx="6" fill="#fef3c7" stroke="#d97706"/><text x="100" y="302.5" fill="#92400e" font-size="14" font-weight="600">SRAM / Flash</text><rect x="230" y="279" width="320" height="39" rx="6" fill="#ccfbf1" stroke="#0d9488"/><text x="390" y="302.5" fill="#134e4a" font-size="14" font-weight="600">AHB-to-APB Bridge</text><path d="M390 318 V339" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="10" y="339" width="540" height="32" rx="6" fill="#ccfbf1" stroke="#0d9488"/><text x="280" y="359" fill="#134e4a" font-size="14" font-weight="600">APB Bus</text><path d="M55 371 V387" fill="none" stroke="#64748b" stroke-width="1.5" /><text x="55" y="404" font-size="14" fill="#334155" text-anchor="middle">UART</text><path d="M167 371 V387" fill="none" stroke="#64748b" stroke-width="1.5" /><text x="167" y="404" font-size="14" fill="#334155" text-anchor="middle">I2C</text><path d="M279 371 V387" fill="none" stroke="#64748b" stroke-width="1.5" /><text x="279" y="404" font-size="14" fill="#334155" text-anchor="middle">SPI</text><path d="M391 371 V387" fill="none" stroke="#64748b" stroke-width="1.5" /><text x="391" y="404" font-size="14" fill="#334155" text-anchor="middle">GPIO</text><path d="M503 371 V387" fill="none" stroke="#64748b" stroke-width="1.5" /><text x="503" y="404" font-size="14" fill="#334155" text-anchor="middle">Timer</text></svg><figcaption>Example SoC architecture. Actual bus connections depend on the SoC design.</figcaption></figure>

| Protocol | Performance | Typical usage |
|---|---|---|
| AXI | Very high | CPU, GPU, DMA, DDR |
| AHB | High | SRAM, Flash, microcontrollers |
| APB | Low | UART, GPIO, I2C, timers |

#### 2. AXI — Advanced eXtensible Interface

AXI is a high-performance protocol designed for high-bandwidth, low-latency communication.

It is commonly used between:

- CPU and DDR controller.
- GPU and memory.
- DMA and memory.
- Display controller and framebuffer.
- High-performance hardware accelerators.

##### AXI has five independent channels

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 275" width="100%" role="img" aria-label="AXI five independent channels and their directions" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="5" y="10" width="105" height="255" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="57.5" y="133" fill="#1e3a8a" font-size="14" font-weight="600">Master</text><text x="57.5" y="150" fill="#1e3a8a" font-size="12" font-weight="400">CPU</text><rect x="450" y="10" width="105" height="255" rx="6" fill="#ccfbf1" stroke="#0d9488"/><text x="502.5" y="133" fill="#134e4a" font-size="14" font-weight="600">Slave</text><text x="502.5" y="150" fill="#134e4a" font-size="12" font-weight="400">DDR Ctrl</text><text x="280" y="35" font-size="14" fill="#334155" text-anchor="middle">AW — Write address</text><path d="M118 45 H442 M435 40 L442 45 L435 50" fill="none" stroke="#d97706" stroke-width="1.5" /><text x="280" y="85" font-size="14" fill="#334155" text-anchor="middle">W — Write data</text><path d="M118 95 H442 M435 90 L442 95 L435 100" fill="none" stroke="#d97706" stroke-width="1.5" /><text x="280" y="135" font-size="14" fill="#334155" text-anchor="middle">B — Write response</text><path d="M118 145 H442 M125 140 L118 145 L125 150" fill="none" stroke="#d97706" stroke-width="1.5" /><text x="280" y="185" font-size="14" fill="#334155" text-anchor="middle">AR — Read address</text><path d="M118 195 H442 M435 190 L442 195 L435 200" fill="none" stroke="#3b82f6" stroke-width="1.5" /><text x="280" y="235" font-size="14" fill="#334155" text-anchor="middle">R — Read data</text><path d="M118 245 H442 M125 240 L118 245 L125 250" fill="none" stroke="#3b82f6" stroke-width="1.5" /></svg></figure>

| Channel | Purpose |
|---|---|
| AW | Write address |
| W | Write data |
| B | Write response |
| AR | Read address |
| R | Read data and response |

Each channel uses an independent `VALID` and `READY` handshake. A transfer occurs on a rising clock edge when both signals are asserted.

##### Example: CPU reads from DDR

```c
uint32_t value = *ptr;
```

ARM assembly:

```asm
LDR W0, [X1]
```

Assuming a cache miss requiring an external AXI transaction:

1. MMU translates the virtual address into a physical address.
2. CPU memory subsystem generates an AXI read request.
3. `ARADDR` contains the physical address.
4. `ARVALID` is asserted.
5. The receiving interface asserts `ARREADY`.
6. The DDR controller retrieves the requested data.
7. `RDATA` contains the returned data.
8. `RVALID` and `RREADY` complete the data transfer.
9. CPU receives the data and completes the load instruction.

##### Example: AXI burst transfer

Suppose a DMA controller reads 64 bytes using a 64-bit AXI data bus.

```text
Data bus width = 8 bytes
Burst length   = 8 transfers

ARLEN   = 7
ARSIZE  = 3
ARBURST = INCR
```

The starting address is transmitted once, followed by eight data transfers.

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 124" width="100%" role="img" aria-label="One starting address and eight AXI data beats" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="10" y="5" width="540" height="32" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="25" fill="#334155" font-size="14" font-weight="600">Starting address: 0x80000000</text><path d="M280 37 V52" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="10" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="42" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D0</text><rect x="77.5" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="109.5" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D1</text><rect x="145" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="177" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D2</text><rect x="212.5" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="244.5" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D3</text><rect x="280" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="312" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D4</text><rect x="347.5" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="379.5" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D5</text><rect x="415" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="447" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D6</text><rect x="482.5" y="53" width="64" height="38" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="514.5" y="76" fill="#1e3a8a" font-size="14" font-weight="600">D7</text><text x="280" y="112" font-size="14" fill="#334155" text-anchor="middle">8 transfers × 8 bytes = 64 bytes</text></svg></figure>

**Advantages of AXI:**

- Independent read and write channels.
- Multiple outstanding transactions.
- Burst transfers.
- Out-of-order completion where ordering rules permit.
- High bandwidth and scalability.

AXI4-Lite is a simplified AXI protocol commonly used for control register access without burst transfers.

#### 3. AHB — Advanced High-performance Bus

AHB is a high-performance pipelined bus commonly used in Cortex-M microcontrollers and embedded systems.

Typical connections include CPU, DMA, SRAM, Flash and peripheral bridges.

##### Important AHB signals

| Signal | Purpose |
|---|---|
| `HADDR` | Address |
| `HWRITE` | Read or write selection |
| `HTRANS` | Transfer type |
| `HSIZE` | Transfer size |
| `HBURST` | Burst type |
| `HWDATA` | Write data |
| `HRDATA` | Read data |
| `HREADY` | Transfer completion |
| `HRESP` | Transfer response |

##### How AHB pipelining works

AHB overlaps the address phase of the next transaction with the data phase of the current transaction.

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 155" width="100%" role="img" aria-label="AHB overlapping address and data phases in four cycles" font-family="system-ui,sans-serif" text-anchor="middle"><text x="150" y="18" font-size="13" fill="#334155" text-anchor="middle">Cycle 1</text><path d="M94 25 V145" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><text x="263" y="18" font-size="13" fill="#334155" text-anchor="middle">Cycle 2</text><path d="M207 25 V145" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><text x="376" y="18" font-size="13" fill="#334155" text-anchor="middle">Cycle 3</text><path d="M320 25 V145" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><text x="489" y="18" font-size="13" fill="#334155" text-anchor="middle">Cycle 4</text><path d="M433 25 V145" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><text x="5" y="58" font-size="13" fill="#334155" text-anchor="start">Address</text><text x="5" y="114" font-size="13" fill="#334155" text-anchor="start">Data</text><rect x="95" y="35" width="110" height="40" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="150" y="59" fill="#1e3a8a" font-size="14" font-weight="600">A1</text><rect x="208" y="91" width="110" height="40" rx="6" fill="#ccfbf1" stroke="#0d9488"/><text x="263" y="115" fill="#134e4a" font-size="14" font-weight="600">D1</text><rect x="208" y="35" width="110" height="40" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="263" y="59" fill="#1e3a8a" font-size="14" font-weight="600">A2</text><rect x="321" y="91" width="110" height="40" rx="6" fill="#ccfbf1" stroke="#0d9488"/><text x="376" y="115" fill="#134e4a" font-size="14" font-weight="600">D2</text><rect x="321" y="35" width="110" height="40" rx="6" fill="#dbeafe" stroke="#3b82f6"/><text x="376" y="59" fill="#1e3a8a" font-size="14" font-weight="600">A3</text><rect x="434" y="91" width="110" height="40" rx="6" fill="#ccfbf1" stroke="#0d9488"/><text x="489" y="115" fill="#134e4a" font-size="14" font-weight="600">D3</text></svg><figcaption>Ideal pipelined transfer without wait states.</figcaption></figure>

In cycle 2, the bus transfers data for address A1 while simultaneously transmitting address A2.

If the slave is not ready, `HREADY` is deasserted, extending the transfer.

AHB-Lite simplifies AHB by supporting a single master per bus interface.

#### 4. APB — Advanced Peripheral Bus

APB is a simple, low-power protocol designed primarily for accessing peripheral registers.

It is commonly used for:

- UART.
- I2C and SPI controllers.
- GPIO.
- Timers.
- Watchdog.
- RTC.

APB does not support pipelining or burst transactions.

##### Important APB signals

| Signal | Purpose |
|---|---|
| `PADDR` | Peripheral register address |
| `PSEL` | Peripheral selection |
| `PENABLE` | Access phase enable |
| `PWRITE` | Read/write selection |
| `PWDATA` | Write data |
| `PRDATA` | Read data |
| `PREADY` | Peripheral ready |
| `PSLVERR` | Peripheral error response |

##### APB transfer has two phases

1. **Setup phase:** `PSEL = 1`, `PENABLE = 0`.
2. **Access phase:** `PSEL = 1`, `PENABLE = 1`.

The transfer completes when `PREADY` is asserted during the access phase.

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 254" width="100%" role="img" aria-label="APB setup and access phases with signal timing" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="225" y="5" width="135" height="224" fill="#fef3c7"/><rect x="360" y="5" width="135" height="224" fill="#ccfbf1"/><text x="157" y="19" font-size="14" fill="#334155" text-anchor="middle">Idle</text><text x="292" y="19" font-size="14" fill="#334155" text-anchor="middle">Setup</text><text x="427" y="19" font-size="14" fill="#334155" text-anchor="middle">Access</text><path d="M90 27 V229" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><path d="M225 27 V229" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><path d="M360 27 V229" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><path d="M495 27 V229" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><text x="5" y="45" font-size="12" fill="#334155" text-anchor="start">PCLK</text><path d="M90 45 H157 V29 H225 V45 H292 V29 H360 V45 H427 V29 H495 V45 H550" fill="none" stroke="#0d9488" stroke-width="1.5" /><text x="5" y="84" font-size="12" fill="#334155" text-anchor="start">PSEL</text><path d="M90 86 H225 V68 H495 V86 H550" fill="none" stroke="#0d9488" stroke-width="1.5" /><text x="5" y="123" font-size="12" fill="#334155" text-anchor="start">PENABLE</text><path d="M90 125 H360 V107 H495 V125 H550" fill="none" stroke="#0d9488" stroke-width="1.5" /><text x="5" y="162" font-size="12" fill="#334155" text-anchor="start">PREADY</text><path d="M90 164 H360 V146 H495 V164 H550" fill="none" stroke="#0d9488" stroke-width="1.5" /><text x="5" y="202" font-size="12" fill="#334155" text-anchor="start">PADDR</text><path d="M90 185 H218 L232 212 H488 L502 185 H550 M90 212 H218 L232 185 H488 L502 212 H550" fill="none" stroke="#64748b" stroke-width="1.5" /><text x="360" y="203" font-size="13" fill="#334155" text-anchor="middle">Valid address</text><text x="426" y="247" font-size="12" fill="#334155" text-anchor="middle">Transfer completes at phase end</text></svg></figure>

Minimum transfer duration is two APB clock cycles. Additional wait states are possible.

#### 5. Real-world example: CPU writes to a GPIO register

Consider an embedded C program:

```c
#define GPIO_REG (*(volatile uint32_t *)0x40020014U)

GPIO_REG = 0x20;
```

Representative ARM assembly:

```asm
LDR R0, =0x40020014
MOV R1, #0x20
STR R1, [R0]
```

Assuming the GPIO is connected through an APB bridge:

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 380" width="100%" role="img" aria-label="Illustrative GPIO register write through AMBA interconnect and bridges" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="65" y="5" width="430" height="46" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="23.5" fill="#334155" font-size="14" font-weight="600">CPU executes STR</text><text x="280" y="40.5" fill="#334155" font-size="12" font-weight="400">Address = 0x40020014, Data = 0x20</text><path d="M280 51 V68 M275 62 L280 68 L285 62" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="65" y="68" width="430" height="46" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="86.5" fill="#334155" font-size="14" font-weight="600">AXI interconnect</text><text x="280" y="103.5" fill="#334155" font-size="12" font-weight="400">Address decoding and routing</text><path d="M280 114 V131 M275 125 L280 131 L285 125" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="65" y="131" width="430" height="46" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="149.5" fill="#334155" font-size="14" font-weight="600">AXI-to-AHB bridge</text><text x="280" y="166.5" fill="#334155" font-size="12" font-weight="400">Protocol conversion</text><path d="M280 177 V194 M275 188 L280 194 L285 188" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="65" y="194" width="430" height="46" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="212.5" fill="#334155" font-size="14" font-weight="600">AHB-to-APB bridge</text><text x="280" y="229.5" fill="#334155" font-size="12" font-weight="400">Generates APB control signals</text><path d="M280 240 V257 M275 251 L280 257 L285 251" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="65" y="257" width="430" height="46" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="275.5" fill="#334155" font-size="14" font-weight="600">GPIO controller</text><text x="280" y="292.5" fill="#334155" font-size="12" font-weight="400">Updates output register</text><path d="M280 303 V320 M275 314 L280 320 L285 314" fill="none" stroke="#64748b" stroke-width="1.5" /><rect x="65" y="320" width="430" height="46" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="338.5" fill="#334155" font-size="14" font-weight="600">GPIO physical pin</text><text x="280" y="355.5" fill="#334155" font-size="12" font-weight="400">Output changes according to configuration</text></svg></figure>

At the hardware level:

1. CPU executes the `STR` instruction.
2. The interconnect decodes the physical address.
3. The appropriate bridge converts the transaction into APB signals.
4. `PADDR = 0x40020014` (or the corresponding local peripheral address).
5. `PWDATA = 0x20`.
6. `PWRITE = 1`.
7. `PSEL = 1`.
8. `PENABLE = 1` in the next phase.
9. GPIO controller accepts the data.
10. `PREADY` completes the APB transaction.
11. GPIO output register is updated.

The addresses and bridge arrangement are illustrative and depend on the actual SoC memory map.

#### 6. How AMBA supports ARM TrustZone

This is particularly important in Secure Touch and Secure Display implementations.

AXI contains protection signals:

```text
ARPROT[1] — Read security attribute
AWPROT[1] — Write security attribute

0 = Secure
1 = Non-secure
```

For example, if the non-secure Linux kernel tries to access a protected I2C controller:

```c
value = readl(i2c_base + offset);
```

```asm
LDR W0, [X1]
```

The transaction flows as:

```text
Non-secure CPU
      ↓
AXI read transaction
ARPROT[1] = 1
      ↓
Hardware security controller
      ↓
Access denied to secure peripheral
```

The hardware firewall checks the security attribute and can reject unauthorized transactions.

APB4 and later also support protection attributes through `PPROT`.

**AMBA carries security attributes; the hardware access-control logic enforces security permissions.**

#### 7. AXI vs AHB vs APB

| Feature | AXI4 | AHB / AHB-Lite | APB |
|---|---|---|---|
| Performance | Very high | High | Low |
| Complexity | High | Medium | Low |
| Pipelining | Yes | Yes | No |
| Burst transfer | Yes | Yes | No |
| Independent read/write channels | Yes | No | No |
| Multiple outstanding transactions | Yes | No, AXI-style | No |
| Out-of-order completion | Supported | No | No |
| Power/area overhead | Generally higher | Moderate | Generally lower |
| Typical processor | Cortex-A | Cortex-M | Peripheral interfaces |
| Typical usage | DDR, GPU, DMA | SRAM, Flash | GPIO, UART, I2C |

#### 8. ACE and CHI

Two additional AMBA protocols are important in multicore systems.

| Protocol | Purpose |
|---|---|
| ACE | Extends AXI with hardware cache coherency support. |
| CHI | Scalable, packet-based coherent communication for complex multicore SoCs. |

Standard AXI alone does not provide full hardware cache coherency. ACE and CHI provide mechanisms for coherent transactions between processors and other participating components.

#### 9. Important interview points

- **AMBA:** Family of on-chip communication protocols.
- **AXI:** Five independent channels for high-performance communication.
- **AHB:** Overlapping address and data phases through pipelining.
- **APB:** Simple two-phase peripheral register access.
- **Bridge:** Converts one bus protocol into another.
- **Interconnect:** Performs address decoding, transaction routing and arbitration.
- **ACE/CHI:** Hardware cache coherency.

**Official reference:** [Arm AMBA Protocol Specifications](https://www.arm.com/architecture/system-architectures/amba/amba-specifications).

### Why does AArch64 use fixed 32-bit instruction encoding, even though its general-purpose registers are 64 bits wide? {M}

Because **instruction size and data size are two different things.**

An instruction tells the CPU **what operation to perform and which registers to use**. It doesn't need to contain the actual values stored in those registers.

#### 1. Example

Consider this AArch64 instruction.

```asm
ADD X0, X1, X2
```

Suppose the registers contain:

```asm
X1 = 0x123456789ABCDEF0  // 64-bit data
X2 = 0x1111111111111111  // 64-bit data
```

The CPU performs:

```asm
X0 = X1 + X2
```

However, the actual machine instruction is only 32 bits.

```asm
0x8B020020
```

#### 2. How does everything fit into 32 bits?

The binary encoding of `ADD X0, X1, X2` is:

```text
1 0001011 00 0 00010 000000 00001 00000
```

| Field | Bits | Value | Meaning |
|---|---:|---|---|
| sf | 1 | 1 | 64-bit operation |
| Opcode | 7 | 0001011 | ADD operation |
| Shift type | 2 | 00 | Logical left shift |
| Fixed bit | 1 | 0 | Encoding requirement |
| Rm | 5 | 00010 | X2 |
| Shift amount | 6 | 000000 | No shift |
| Rn | 5 | 00001 | X1 |
| Rd | 5 | 00000 | X0 |
| **Total** | **32** | | |

This follows [Arm's official ADD instruction encoding](https://support.arm.com/documentation/ddi0602/2025-06/Base-Instructions/ADD--shifted-register---Add-optionally-shifted-register-).

#### 3. Why only 5 bits for each register?

AArch64 has 31 general-purpose registers, X0–X30, plus a special encoding for register number 31.

With 5 bits, we can represent:

2<sup>5</sup> = 32

```text
00000 → X0
00001 → X1
00010 → X2
00011 → X3
...
11110 → X30
11111 → XZR (for this instruction)
```

The instruction stores the **register number**, while the register itself stores the **64-bit data**.

#### 4. How does the CPU know whether to perform 32-bit or 64-bit addition?

Just one bit, called `sf` (bit 31), determines the operand width for this instruction.

| Instruction | Machine code | sf | Operation |
|---|---|---|---|
| `ADD W0, W1, W2` | `0x0B020020` | 0 | 32-bit addition |
| `ADD X0, X1, X2` | `0x8B020020` | 1 | 64-bit addition |

Both instructions occupy exactly **4 bytes in memory**.

#### 5. Why did ARM choose fixed 32-bit instructions?

- Simpler instruction decoding.
- Predictable instruction boundaries.
- Reduced instruction memory consumption compared with 64-bit encoding.
- Better instruction cache utilization.
- Easier parallel instruction fetching and decoding.

#### 6. What if we want to load a 64-bit constant?

A single 32-bit instruction cannot directly encode every possible 64-bit constant.

For example:

```c
uint64_t value = 0x123456789ABCDEF0;
```

The compiler can generate multiple instructions.

```asm
MOVZ X0, #0xDEF0
MOVK X0, #0x9ABC, LSL #16
MOVK X0, #0x5678, LSL #32
MOVK X0, #0x1234, LSL #48
```

Each instruction occupies 4 bytes.

Final result:

```asm
X0 = 0x123456789ABCDEF0
```

**Total instruction memory consumed = 16 bytes.**

#### Interview answer

AArch64 is a 64-bit execution state because it supports 64-bit general-purpose registers and operations. Its instructions are fixed at 32 bits because they encode the operation, register identifiers and control information. The actual 64-bit operands reside inside registers.
### What is the difference between ARMv7 and ARMv8? {M}

ARMv7 and ARMv8 are different generations of ARM architecture. The biggest change in **ARMv8-A** is the introduction of 64-bit execution, a new instruction set and an exception-level-based privilege model.

#### 1. Comparison table

| Feature | ARMv7-A | ARMv8-A (AArch64) |
|---|---|---|
| Architecture | 32-bit | 64-bit |
| Instruction set | ARM (A32), Thumb (T32) | A64 |
| General-purpose registers | R0–R12, plus SP, LR, PC | X0–X30 |
| Register width | 32-bit | 64-bit |
| Virtual address space | 4 GB | Typically up to 256 TB per 48-bit region |
| Physical addressing | 32-bit, 40-bit with LPAE | Implementation-dependent, up to 52-bit with extensions |
| Privilege model | Processor modes | Exception levels |
| Status register | CPSR | PSTATE |
| System register access | MRC/MCR | MRS/MSR |
| Exception return | SUBS, MOVS, RFE, etc. | ERET |
| Virtualization | Optional extension | EL2, when implemented |
| TrustZone | Monitor mode | EL3 secure monitor |
| Linux architecture | arm | arm64 |
| Examples | Cortex-A7, A9, A15 | Cortex-A53, A72, A76 |

[ARMv8-A](https://support.arm.com/documentation/100961/1107-00/Armv8-A-Foundation-Platform-Introduction/Armv8-64-bit-architecture-overview?lang=en) also supports AArch32 execution where implemented for backward compatibility.

#### 2. Processor modes vs exception levels

##### ARMv7-A — Processor modes

| Mode | Purpose |
|---|---|
| USR | User applications |
| SVC | Operating system kernel |
| IRQ | Interrupt handling |
| FIQ | Fast interrupt handling |
| ABT | Memory access fault |
| UND | Undefined instruction |
| SYS | Privileged execution |
| MON | Secure monitor |
| HYP | Hypervisor |

MON and HYP require their respective extensions.

##### ARMv8-A — Exception levels

| Exception level | Purpose | Example |
|---|---|---|
| EL0 | User applications | Android applications |
| EL1 | OS kernel | Linux |
| EL2 | Hypervisor | KVM |
| EL3 | Secure monitor | TF-A BL31 |

OP-TEE typically executes at **Secure EL1 (S-EL1)**.

ARMv8-A handles IRQ, FIQ and other exceptions through exception vector entries instead of switching into dedicated IRQ or FIQ processor modes in AArch64.

#### 3. Register differences

##### ARMv7-A

```asm
R0 - R12    // General-purpose registers
R13         // Stack Pointer (SP)
R14         // Link Register (LR)
R15         // Program Counter (PC)
CPSR        // Current Program Status Register
```

##### ARMv8-A

```asm
X0 - X30    // 64-bit general-purpose registers
W0 - W30    // Lower 32 bits of X registers
X29         // Frame Pointer by convention
X30         // Link Register
SP          // Stack Pointer
PC          // Program Counter
PSTATE      // Processor state
```

In AArch64, PC is no longer a general-purpose register.

#### 4. Assembly instruction differences

##### Addition

**ARMv7-A**

```asm
ADD R0, R1, R2
```

**ARMv8-A**

```asm
ADD X0, X1, X2    // 64-bit addition
ADD W0, W1, W2    // 32-bit addition
```

##### Reading the System Control Register

**ARMv7-A**

```asm
MRC p15, 0, r0, c1, c0, 0
```

**ARMv8-A**

```asm
MRS X0, SCTLR_EL1
```

##### Writing the System Control Register

**ARMv7-A**

```asm
MCR p15, 0, r0, c1, c0, 0
```

**ARMv8-A**

```asm
MSR SCTLR_EL1, X0
ISB
```

#### 5. Exception handling differences

| Register purpose | ARMv7-A | ARMv8-A |
|---|---|---|
| Vector base address | VBAR | VBAR_ELx |
| Saved processor status | SPSR | SPSR_ELx |
| Exception return address | Banked LR or ELR_hyp | ELR_ELx |
| Exception syndrome | DFSR, IFSR, HSR | ESR_ELx |
| Fault address | DFAR, IFAR | FAR_ELx |
| System control | SCTLR | SCTLR_ELx |

##### ARMv7-A IRQ return

```asm
SUBS PC, LR, #4
```

##### ARMv8-A exception return

```asm
ERET
```

`ERET` restores the processor state from `SPSR_ELx` and the execution address from `ELR_ELx`.

#### 6. TrustZone differences

| Feature | ARMv7-A | ARMv8-A |
|---|---|---|
| Normal world | Non-secure modes | NS-EL0, NS-EL1, NS-EL2 |
| Secure world | Secure modes | S-EL0, S-EL1, EL3 and optional S-EL2 |
| Secure monitor | Monitor mode | EL3 |
| Secure configuration | SCR | SCR_EL3 |
| Secure monitor call | SMC | SMC |

**Typical ARMv8-A OP-TEE communication flow**

Linux Application (NS-EL0) ↓  
Linux Kernel (NS-EL1) ↓ SMC  
TF-A BL31 (EL3) ↓  
OP-TEE OS (S-EL1) ↓  
Trusted Application (S-EL0)

#### 7. Is ARMv8 always 64-bit?

**No.**

| Architecture | CPU width | Example |
|---|---|---|
| ARMv7-A | 32-bit | Cortex-A9 |
| ARMv8-A | 32/64-bit depending on implementation | Cortex-A53 |
| ARMv7-M | 32-bit | Cortex-M3 |
| ARMv8-M | 32-bit | Cortex-M33 |
| ARMv7-R | 32-bit | Cortex-R5 |
| ARMv8-R | 32/64-bit depending on implementation | Cortex-R52, R82 |

[ARMv8-M](https://www.arm.com/architecture/cpu/m-profile) remains a 32-bit architecture.

#### Interview answer

ARMv7-A is a 32-bit architecture that uses processor modes for privilege management. ARMv8-A introduces AArch64 execution, 31 general-purpose 64-bit registers, a larger address space, the A64 instruction set and four exception levels from EL0 to EL3.

It also provides a more structured privilege model for operating systems, virtualization and secure execution while supporting backward compatibility through AArch32 where implemented.

### What do SVC, HVC, SMC and ERET do in brief? {M}

#### 1. SVC — Supervisor Call

Used by user applications to request services from the OS kernel.

**Transition:** EL0 → EL1

Example — Linux `write()` system call.

```asm
MOV X8, #64    // Linux write syscall number
SVC #0         // Trigger synchronous exception
```

CPU jumps to the EL1 exception vector, where the Linux kernel handles the system call.

#### 2. HVC — Hypervisor Call

Used by a guest OS to request services from the hypervisor.

**Transition:** EL1 → EL2

```asm
HVC #0         // Call hypervisor
```

Example — A guest Linux kernel requests a virtual CPU management operation from KVM.

#### 3. SMC — Secure Monitor Call

Used to request services from secure firmware.

**Typical transition:** EL1/EL2 → EL3

```asm
SMC #0         // Call secure monitor
```

Example — Linux requests an OP-TEE service.

**Linux (EL1) → TF-A BL31 (EL3) → OP-TEE (S-EL1)**

The [secure monitor](https://documentation-service.arm.com/static/63a065c41d698c4dc521cb1c) manages the world switch.

#### 4. ERET — Exception Return

Used to return from an exception and restore the saved processor state.

```asm
ERET
```

The CPU performs two main operations:

```asm
PC     = ELR_ELx     // Restore return address
PSTATE = SPSR_ELx    // Restore processor state
```

Example — After completing a system call, Linux returns from EL1 to EL0.

**Remember:** `SVC`, `HVC` and `SMC` generate synchronous exceptions, while `ERET` returns from an exception.

### How do the stack pointer and link register work during nested ARM function calls? {M}

#### 1. Stack Pointer (SP)

The Stack Pointer holds the memory address of the current top of the stack.

The stack is used to store:

- Local variables.
- Function arguments that cannot fit into registers.
- Saved registers.
- Return addresses.

In ARM, the stack typically grows from higher to lower memory addresses.

```asm
SUB SP, SP, #32    // Allocate 32 bytes
ADD SP, SP, #32    // Release 32 bytes
```

| Operation | SP value |
|---|---|
| Initially | 0x1000 |
| Allocate 32 bytes | 0x0FE0 |
| Release 32 bytes | 0x1000 |

#### 2. Link Register (LR)

The Link Register stores the return address of a function call.

- AArch32 — R14
- AArch64 — X30

When the CPU executes `BL` (Branch with Link), it automatically stores the [next instruction's address in LR](https://github.com/ARM-software/abi-aa/blob/main/aapcs64/aapcs64.rst).

```asm
0x8000: BL  func
0x8004: MOV X0, #10

0x9000: func:
        ADD X1, X1, #1
        RET
```

After executing `BL func`:

```asm
X30 = 0x8004
PC  = 0x9000
```

When `RET` executes:

```asm
PC = X30    // 0x8004
```

#### 3. What happens during nested function calls?

Consider:

```c
void func2(void)
{
}

void func1(void)
{
    func2();
}

int main(void)
{
    func1();
    return 0;
}
```

Every `BL` overwrites X30. Therefore, `func1()` must preserve its original return address before calling `func2()`.

##### AArch64 assembly

```asm
func1:
    STP X29, X30, [SP, #-16]!  // Save FP and LR
    MOV X29, SP                // Set frame pointer

    BL  func2                  // Overwrites X30

    LDP X29, X30, [SP], #16    // Restore FP and LR
    RET                        // Return to main

func2:
    RET                        // Return to func1
```

##### Register values during execution

Assume `main()` calls `func1()` at `0x8000`, and `func1()` calls `func2()` at `0x9008`.

| Execution step | SP | X30 (LR) |
|---|---|---|
| `main()` calls `func1()` | 0x1000 | 0x8004 |
| `func1()` saves X29 and X30 | 0x0FF0 | 0x8004 |
| `func1()` calls `func2()` | 0x0FF0 | 0x900C |
| `func2()` returns | 0x0FF0 | 0x900C |
| `func1()` restores X29 and X30 | 0x1000 | 0x8004 |
| `func1()` returns to `main()` | 0x1000 | 0x8004 |

#### 4. Stack pointers in ARMv8-A

AArch64 provides separate stack pointers for different exception levels.

| Register | Typical usage |
|---|---|
| `SP_EL0` | User application stack |
| `SP_EL1` | Linux kernel stack |
| `SP_EL2` | Hypervisor stack |
| `SP_EL3` | Secure monitor stack |

At EL1 and above, `SPSel` selects the active stack pointer.

- `SPSel = 0` → Use SP_EL0.
- `SPSel = 1` → Use SP_ELx corresponding to the current EL.

#### 5. SP vs FP vs LR vs PC

| Register | What it stores |
|---|---|
| **SP** | Current top-of-stack address |
| **FP (X29)** | Current frame record address, when used |
| **LR (X30)** | Function return address |
| **PC** | Current instruction address |
| **ELR_ELx** | Exception return address |

**Important interview point:** `BL` automatically updates LR but does not automatically update SP or FP. Stack allocation and register preservation are performed explicitly by software.

### What is the difference between synchronous and asynchronous exceptions in ARMv8-A? {M}

An exception is an event that interrupts normal program execution and transfers control to an exception handler.

#### 1. Synchronous Exceptions

A synchronous exception occurs as a direct result of executing a particular instruction.

##### Examples

- Undefined instruction.
- Data Abort.
- Instruction Abort.
- Page fault.
- Alignment fault.
- `SVC`, `HVC`, `SMC` instructions.
- Breakpoint (`BRK`).

##### Example — Data Abort

```asm
MOV X0, #0
LDR X1, [X0]    // Access unmapped memory
```

Assuming address `0x0` is unmapped, the `LDR` instruction generates a synchronous exception.

The CPU can identify exactly which instruction caused the exception.

#### 2. Asynchronous Exceptions

An asynchronous exception occurs independently of the instruction currently executing.

ARMv8-A defines three types.

| Exception | Full form | Example |
|---|---|---|
| IRQ | Interrupt Request | Timer, UART, GPIO, DMA |
| FIQ | Fast Interrupt Request | High-priority interrupt |
| SError | System Error | Asynchronous memory or bus error |

##### Example — Timer interrupt

```asm
ADD X0, X1, X2
SUB X3, X4, X5
MOV X6, X7
```

A timer interrupt can arrive between these instructions. None of these instructions caused the interrupt.

Similarly, an [SError](https://documentation-service.arm.com/static/63a065c41d698c4dc521cb1c#page=24) may occur when previously modified cache data fails to write back to external memory.

#### 3. Comparison table

| Feature | Synchronous | Asynchronous |
|---|---|---|
| Cause | Instruction execution | Independent event or delayed error |
| Timing | Associated with a specific instruction | Independent of current instruction |
| Examples | Page fault, SVC, Data Abort | IRQ, FIQ, SError |
| Masking through DAIF | Generally no | Yes, subject to routing rules |
| Faulting instruction | Identifiable | May be unrelated or unknown |
| Vector entry | Synchronous vector | IRQ, FIQ or SError vector |
| Return instruction | `ERET` | `ERET` |

#### 4. What happens when an exception occurs?

Suppose an exception is taken to EL1.

1. CPU saves the return address in `ELR_EL1`.
2. CPU saves PSTATE in `SPSR_EL1`.
3. CPU records exception information in `ESR_EL1`, where applicable.
4. CPU records the fault address in `FAR_EL1`, where applicable.
5. CPU jumps to the appropriate exception vector using `VBAR_EL1 + offset`.
6. Software saves general-purpose registers and handles the exception.
7. Software restores registers and executes `ERET`.

#### 5. Exception vector table

For exceptions taken from a lower exception level executing AArch64:

| Exception | Vector address |
|---|---|
| Synchronous | `VBAR_EL1 + 0x400` |
| IRQ | `VBAR_EL1 + 0x480` |
| FIQ | `VBAR_EL1 + 0x500` |
| SError | `VBAR_EL1 + 0x580` |

#### Interview answer

A **synchronous exception** is directly caused by instruction execution, such as a page fault, undefined instruction or system call.

An **asynchronous exception** occurs independently of the currently executing instruction, such as a timer interrupt, peripheral interrupt or asynchronous hardware error.

### How does the AArch64 exception vector table work? {M}

An **Exception Vector Table** is a predefined region of memory containing instructions that the CPU executes whenever an exception or interrupt occurs.

It tells the CPU where to start executing the exception handler.

#### 1. Where is the exception vector table stored?

Each privileged exception level has its own **VBAR (Vector Base Address Register)**, which stores the base address of its exception vector table.

| Register | Used by |
|---|---|
| `VBAR_EL1` | Linux kernel / OP-TEE OS |
| `VBAR_EL2` | Hypervisor |
| `VBAR_EL3` | Secure Monitor (TF-A BL31) |

EL0 does not have its own exception vector table.

#### 2. Structure of the exception vector table

In AArch64:

- Total entries — **16**
- Each entry — **128 bytes**
- Maximum instructions per entry — **32**
- Total table size — **2048 bytes (2 KB)**
- Base address alignment — **2 KB**

The CPU selects an entry based on the [exception type, originating exception level, execution state and stack pointer selection](https://documentation-service.arm.com/static/63a065c41d698c4dc521cb1c#page=34).

##### Complete exception vector table

| Offset | Exception type | Exception origin |
|---|---|---|
| 0x000 | Synchronous | Current EL using SP_EL0 |
| 0x080 | IRQ | Current EL using SP_EL0 |
| 0x100 | FIQ | Current EL using SP_EL0 |
| 0x180 | SError | Current EL using SP_EL0 |
| 0x200 | Synchronous | Current EL using SP_ELx |
| 0x280 | IRQ | Current EL using SP_ELx |
| 0x300 | FIQ | Current EL using SP_ELx |
| 0x380 | SError | Current EL using SP_ELx |
| 0x400 | Synchronous | Lower EL using AArch64 |
| 0x480 | IRQ | Lower EL using AArch64 |
| 0x500 | FIQ | Lower EL using AArch64 |
| 0x580 | SError | Lower EL using AArch64 |
| 0x600 | Synchronous | Lower EL using AArch32 |
| 0x680 | IRQ | Lower EL using AArch32 |
| 0x700 | FIQ | Lower EL using AArch32 |
| 0x780 | SError | Lower EL using AArch32 |

#### 3. How does the CPU calculate the handler address?

```c
Vector_Address = VBAR_ELx + Exception_Offset;
```

Suppose:

```asm
VBAR_EL1 = 0x80000000
```

##### Example 1 — System call from user space

A 64-bit application running at EL0 executes:

```asm
SVC #0
```

- Exception type — Synchronous.
- Origin — Lower EL (AArch64).
- Target — EL1.
- Offset — `0x400`.

```asm
PC = 0x80000000 + 0x400
PC = 0x80000400
```

CPU starts executing instructions at `0x80000400`.

##### Example 2 — Timer interrupt during kernel execution

Suppose Linux is executing at EL1 using SP_EL1 when a timer IRQ arrives, routed to EL1.

- Exception type — IRQ.
- Origin — Current EL using SP_EL1.
- Offset — `0x280`.

```asm
PC = 0x80000000 + 0x280
PC = 0x80000280
```

#### 4. How to configure the exception vector table?

During kernel or firmware initialization:

```asm
LDR X0, =vectors       // Load vector table address
MSR VBAR_EL1, X0       // Configure vector base address
ISB                     // Synchronize execution
```

##### Example vector table implementation

```asm
.balign 2048
vectors:

    // Current EL using SP_EL0

    .balign 128
    B sync_sp0_handler       // 0x000

    .balign 128
    B irq_sp0_handler        // 0x080

    .balign 128
    B fiq_sp0_handler        // 0x100

    .balign 128
    B serror_sp0_handler     // 0x180

    // Current EL using SP_EL1

    .balign 128
    B sync_handler           // 0x200

    .balign 128
    B irq_handler            // 0x280

    .balign 128
    B fiq_handler            // 0x300

    .balign 128
    B serror_handler         // 0x380

    // Lower EL using AArch64

    .balign 128
    B el0_sync_handler       // 0x400

    .balign 128
    B el0_irq_handler        // 0x480

    .balign 128
    B el0_fiq_handler        // 0x500

    .balign 128
    B el0_serror_handler     // 0x580

    // Lower EL using AArch32

    .balign 128
    B el0_sync32_handler     // 0x600

    .balign 128
    B el0_irq32_handler      // 0x680

    .balign 128
    B el0_fiq32_handler      // 0x700

    .balign 128
    B el0_serror32_handler   // 0x780

    .balign 128
```

Here, `.balign 128` ensures each entry starts at the required 128-byte boundary.

#### 5. What happens when an exception occurs?

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Normal program execution</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Exception occurs</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU saves return address in ELR_ELx</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU saves PSTATE in SPSR_ELx</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU calculates VBAR_ELx + offset</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Execute vector entry</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Software saves general-purpose registers</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Execute exception handler</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Restore general-purpose registers</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Execute ERET</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Resume execution</div></div></div>

#### 6. How does the CPU differentiate UART and timer interrupts?

Both can enter through the same IRQ vector.

The interrupt handler reads the interrupt ID from the **GIC (Generic Interrupt Controller)**.

```asm
MRS X0, ICC_IAR1_EL1    // Read interrupt acknowledge register
```

Software then dispatches the corresponding device handler using the interrupt ID.

#### 7. Where is it implemented in Linux?

| File | Purpose |
|---|---|
| `arch/arm64/kernel/entry.S` | Exception vector table and assembly entry |
| `arch/arm64/kernel/entry-common.c` | Exception dispatch and handling |
| `drivers/irqchip/irq-gic-v3.c` | GICv3 interrupt handling |

**Important interview point:** Unlike Cortex-M, whose vector table primarily contains handler addresses, the AArch64 exception vector table contains executable instructions, typically branches to exception handlers. Reset is also handled separately in AArch64.

### How do SMC, HVC, SVC and ERET work in ARMv8-A? {M}

`SMC`, `HVC` and `SVC` generate synchronous exceptions to request services from privileged software. `ERET` returns from an exception.

| Instruction | Full form | Typical transition | Purpose |
|---|---|---|---|
| SVC | Supervisor Call | EL0 → EL1 | Request OS services |
| HVC | Hypervisor Call | EL1 → EL2 | Request hypervisor services |
| SMC | Secure Monitor Call | EL1/EL2 → EL3 | Request secure firmware services |
| ERET | Exception Return | Same or lower EL | Restore execution context |

These transitions depend on processor configuration and [exception routing](https://documentation-service.arm.com/static/63a065c41d698c4dc521cb1c).

#### 1. SVC — Supervisor Call

Used by user-space applications to request kernel services.

**Example:** `read()`, `write()`, `open()`.

```asm
MOV X0, #1         // stdout
LDR X1, =message   // Buffer address
MOV X2, #5         // Number of bytes
MOV X8, #64        // Linux write syscall number
SVC #0             // Enter kernel
```

##### What happens internally?

1. CPU saves the next instruction address in `ELR_EL1`.
2. Saves PSTATE in `SPSR_EL1`.
3. Records exception information in `ESR_EL1`.
4. Jumps to `VBAR_EL1 + 0x400` for an AArch64 EL0 call taken to EL1.
5. Linux executes the system call handler.
6. `ERET` returns to user space.

#### 2. HVC — Hypervisor Call

Used by a guest operating system to request services from a hypervisor such as KVM or Xen.

**Example:** Starting another virtual CPU using the PSCI HVC interface.

```asm
LDR X0, =0xC4000003   // PSCI CPU_ON (64-bit)
MOV X1, #1             // Target CPU affinity
LDR X2, =entry_point   // Entry address
MOV X3, #0             // Context ID
HVC #0                 // Enter hypervisor
```

##### What happens internally?

1. Guest Linux executes `HVC` at EL1.
2. CPU saves return address in `ELR_EL2`.
3. Saves PSTATE in `SPSR_EL2`.
4. Jumps to `VBAR_EL2 + 0x400`.
5. Hypervisor processes the request.
6. `ERET` returns to guest Linux.

#### 3. SMC — Secure Monitor Call

Used to communicate with secure firmware running at EL3.

**Examples:**

- OP-TEE communication.
- PSCI CPU power management.
- Secure authentication.
- Secure storage operations.

```asm
LDR X0, =0x84000000   // PSCI_VERSION
SMC #0                 // Call secure monitor
```

##### What happens internally?

Assuming the SMC is routed directly to EL3:

1. Linux executes `SMC` at EL1.
2. CPU saves return address in `ELR_EL3`.
3. Saves PSTATE in `SPSR_EL3`.
4. Jumps to `VBAR_EL3 + 0x400`.
5. TF-A BL31 identifies the requested service using X0.
6. BL31 handles the request or switches to OP-TEE.
7. Execution eventually returns to Linux using `ERET`.

##### OP-TEE communication flow

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">User Application EL0</div></div><div style="font-weight:600;padding:3px">↓ SVC</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Linux Kernel NS-EL1</div></div><div style="font-weight:600;padding:3px">↓ SMC</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">TF-A BL31 EL3</div></div><div style="font-weight:600;padding:3px">↓ ERET</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">OP-TEE OS S-EL1</div></div><div style="font-weight:600;padding:3px">↓ SMC</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">TF-A BL31 EL3</div></div><div style="font-weight:600;padding:3px">↓ ERET</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Linux Kernel NS-EL1</div></div><div style="font-weight:600;padding:3px">↓ ERET</div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">User Application EL0</div></div></div>

**Important:** `SMC` does not directly jump to OP-TEE. In this architecture, TF-A manages the Secure and Non-secure world switch.

#### 4. ERET — Exception Return

Used to restore processor state and resume execution after handling an exception.

```asm
ERET
```

Conceptually, the CPU performs:

```asm
PC     = ELR_ELx      // Restore execution address
PSTATE = SPSR_ELx     // Restore processor state
```

##### Example — Switching from EL3 to EL2 during boot

```asm
LDR X0, =uboot_entry
MSR ELR_EL3, X0       // U-Boot entry address

MOV X0, #0x3C9
MSR SPSR_EL3, X0      // EL2h, mask DAIF

ERET                   // Start executing at EL2
```

This assumes `SCR_EL3` and other required registers are already configured for Non-secure AArch64 EL2.

Here, `ERET` is used to transfer execution from TF-A to U-Boot.

#### 5. What does `#0` mean in SMC, HVC and SVC?

```asm
SVC #0
HVC #0
SMC #0
```

`#0` is a 16-bit immediate value encoded inside the instruction and recorded in the exception syndrome register.

The actual service number is commonly passed through registers.

| Instruction | Service identifier | Arguments |
|---|---|---|
| Linux SVC | X8 | X0–X5 |
| SMCCC HVC | X0 | X1 onwards |
| SMCCC SMC | X0 | X1 onwards |

#### 6. RET vs ERET

| Feature | RET | ERET |
|---|---|---|
| Purpose | Function return | Exception return |
| Return address | X30 by default | ELR_ELx |
| Restores PSTATE | No | Yes |
| Can change exception level | No | Yes |
| Typical usage | Function completion | Exception handling, boot and world switching |

**Interview answer:** SVC requests kernel services, HVC requests hypervisor services, SMC requests secure monitor services, and ERET restores the processor state and execution address using SPSR_ELx and ELR_ELx.

### How does virtual-to-physical address translation work in ARMv8-A? {M}

Virtual-to-physical address translation is performed by the **MMU (Memory Management Unit)** using page tables configured by the operating system and a hardware cache called the **TLB (Translation Lookaside Buffer)**.

The CPU generates a virtual address (VA), and the MMU translates it into a physical address (PA) before accessing physical memory.

#### 1. Complete translation flow

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/how-does-virtual-to-physical-address-translation-work-in-armv8-a-1.svg" alt="CPU generates Virtual Address · MMU checks TLB, TLB Hit?, Get cached translation, Hardware Page Table Walk, Valid Mapping?, Translation Fault, OS Page Fault Handler, Update TLB, Access Permitted?, Permission Fault, Generate Physical Address, Access Cache or Physical Memory"></div>

#### 2. Important registers involved

|Register|Functionality|
|---|---|
|`TTBR0_EL1`|Base address of translation tables typically used for userspace|
|`TTBR1_EL1`|Base address of translation tables typically used for kernel space|
|`TCR_EL1`|Configures address size, page size and translation parameters|
|`MAIR_EL1`|Defines memory attributes such as Normal and Device memory|
|`SCTLR_EL1`|Enables or disables MMU and caches|
|`FAR_EL1`|Holds the faulting virtual address when valid|
|`ESR_EL1`|Provides exception and fault information|

#### 3. How does the page table walk work?

Assume an ARM64 system with:

- 48-bit virtual addresses.
- 4 KB page size.
- Four levels of page tables.
- 8-byte page table entries.
- 512 entries per table.

A 48-bit virtual address is divided as follows.

|Bits|Size|ARM level|Linux name|Coverage per entry|
|---|---|---|---|---|
|`[47:39]`|9 bits|L0|PGD|512 GB|
|`[38:30]`|9 bits|L1|PUD|1 GB|
|`[29:21]`|9 bits|L2|PMD|2 MB|
|`[20:12]`|9 bits|L3|PTE|4 KB|
|`[11:0]`|12 bits|Offset|Page offset|4096 bytes|

**Why 9 bits per level?**

```text
Page table size = 4096 bytes
Entry size      = 8 bytes

Total entries   = 4096 / 8 = 512
Index bits      = log2(512) = 9
```

**Why 12 bits for offset?**

```text
4 KB = 4096 bytes = 2^12
```

Therefore, 12 bits are required to locate a byte within a page.

#### 4. Step-by-step address translation example

Suppose the CPU generates:

```text
Virtual Address = 0x0000123456789ABC
```

The MMU extracts the following indices.

```c
L0 = (VA >> 39) & 0x1FF;
L1 = (VA >> 30) & 0x1FF;
L2 = (VA >> 21) & 0x1FF;
L3 = (VA >> 12) & 0x1FF;

offset = VA & 0xFFF;
```

|Field|Calculated value|
|---|---|
|L0 index|36|
|L1 index|209|
|L2 index|179|
|L3 index|393|
|Page offset|`0xABC`|

#### Hardware page table walk

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/how-does-virtual-to-physical-address-translation-work-in-armv8-a-2.svg" alt="TTBR0_EL1 · L0 Page Table, L1 Page Table, L2 Page Table, L3 Page Table, Physical Page Base: 0x85000000, Add Offset: 0xABC, Physical Address: 0x85000ABC"></div>

#### Step 1 — L0 lookup

The MMU reads the page table base address from `TTBR0_EL1`.

```c
L0_entry_addr = L0_base + (36 * 8);
```

The entry provides the base address of the L1 table.

#### Step 2 — L1 lookup

```c
L1_entry_addr = L1_base + (209 * 8);
```

The entry provides the L2 table address.

#### Step 3 — L2 lookup

```c
L2_entry_addr = L2_base + (179 * 8);
```

The entry provides the L3 table address.

#### Step 4 — L3 lookup

```c
L3_entry_addr = L3_base + (393 * 8);
```

Assume the final page table entry contains the physical page base address `0x85000000`.

#### Step 5 — Generate physical address

```text
PA = Physical_Page_Base + Page_Offset;

PA = 0x85000000 + 0xABC;

PA = 0x85000ABC;
```

**Final result**

|Address type|Address|
|---|---|
|Virtual address|`0x0000123456789ABC`|
|Physical address|`0x85000ABC`|

The page offset remains unchanged during translation.

#### 5. What does a page table entry contain?

A page table entry (PTE) contains the physical page address along with access permissions and memory attributes.

|Field|Functionality|
|---|---|
|Valid|Indicates whether the descriptor is valid|
|Output Address|Physical page base address|
|AP|Read/write and privilege permissions|
|AF|Access flag|
|SH|Shareability attributes|
|AttrIndx|Selects memory attributes from MAIR|
|UXN|Prevents unprivileged execution|
|PXN|Prevents privileged execution|
|nG|Identifies non-global mappings|

#### 6. What is the role of TLB?

A four-level page table walk can require four page table memory accesses before the actual data access.

To improve performance, the MMU caches recently used translations in the TLB.

|TLB hit|TLB miss|
|---|---|
|Translation already available|Translation unavailable in TLB|
|No full page table walk required|Hardware performs a page table walk|
|Faster access|Relatively slower access|
|Permissions checked|Mapping and permissions checked|

**Important:** A TLB miss is not a page fault. A TLB miss is normally handled by hardware on ARM64. A page fault requires exception handling when translation or access cannot proceed.

#### 7. What happens if translation fails?

For example, an application accesses an unmapped virtual address.

```c
int *ptr = NULL;
*ptr = 100;
```

Assuming the compiler emits the access and the null page is unmapped:

1. MMU fails to find a valid mapping.
2. CPU generates a synchronous Data Abort.
3. CPU records fault information in `ESR_EL1` and `FAR_EL1`.
4. Linux page fault handler executes.
5. If the fault is recoverable, Linux establishes the mapping and retries the instruction.
6. Otherwise, Linux may send `SIGSEGV` to the application.

#### 8. How does translation work in virtualization?

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/how-does-virtual-to-physical-address-translation-work-in-armv8-a-3.svg" alt="Guest Virtual Address – VA → Stage 1 Translation → Intermediate Physical Address – IPA → Stage 2 Translation → Host Physical Address – PA"></div>

|Property|Stage 1|Stage 2|
|---|---|---|
|Managed by|Guest OS|Hypervisor|
|Exception level|EL1|EL2|
|Translation|VA → IPA|IPA → PA|
|Base register|`TTBR0_EL1`, `TTBR1_EL1`|`VTTBR_EL2`|
|Configuration|`TCR_EL1`|`VTCR_EL2`|
|Purpose|Process isolation|Virtual machine isolation|

#### 9. Important interview follow-up questions

**Q. Who creates page tables, hardware or software?**

Software creates and manages page tables. The ARM64 MMU walks them in hardware.

**Q. Where are page tables stored?**

Typically in physical RAM.

**Q. Can two processes have the same virtual address?**

Yes. Each process can have different page tables mapping the same virtual address to different physical pages.

**Q. How does the TLB distinguish between processes?**

Using an ASID (Address Space Identifier) for non-global mappings.

**Q. Can translation finish before reaching L3?**

Yes. With a 4 KB translation granule, an L1 block descriptor can map 1 GB, and an L2 block descriptor can map 2 MB.

**Q. What happens when the MMU is disabled?**

Without another active translation stage, CPU-generated addresses are treated as physical addresses.

#### Interview-ready answer (30 seconds)

In ARM64, the MMU translates virtual addresses into physical addresses using translation tables and a TLB. When the CPU generates a virtual address, the MMU first checks the TLB. On a miss, it performs a hardware page table walk starting from TTBR0_EL1 or TTBR1_EL1. For a 48-bit virtual address with 4 KB pages, four levels of translation are typically used. The final descriptor provides the physical page base and access permissions. The MMU combines the physical page base with the unchanged page offset to generate the physical address and caches the translation in the TLB. If the mapping is invalid or permissions fail, the CPU generates a synchronous exception.

### What data structure is used for MMU page tables? {M}

The MMU page table in ARMv8-A uses a **multilevel Radix Tree (also called a Radix Trie)** data structure.

Each node of the tree is an **array of page table entries**, and each entry contains either:

- Address of the next-level table.
- Physical address of a memory page or block.
- Invalid entry.

#### 1. Data structure representation

For 4 KB pages and 48-bit virtual addresses:

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L0 Table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L1 Table</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L1 Table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">↳ L2 Table</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L2 Table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">↳ L3 Table</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L3 Table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Page</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Page</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical Page</div></div></div>

Each table can have up to **512 entries (children)**.

#### 2. C implementation

Conceptually, a page table can be represented as:

```c
typedef struct {
    uint64_t entry[512];
} page_table_t;
```

Each entry is 64 bits (8 bytes).

```c
sizeof(page_table_t) = 512 * 8 = 4096 bytes;
```

A simplified representation of the hierarchy:

```c
page_table_t *L0;
page_table_t *L1;
page_table_t *L2;
page_table_t *L3;
```

Each intermediate table descriptor stores the next table's physical address along with control bits.

#### 3. Why is it called a Radix Tree?

Because different groups of virtual address bits directly determine the index at each level.

| Virtual address bits | Tree level | Index range |
|---|---|---|
| `[47:39]` | L0 | 0–511 |
| `[38:30]` | L1 | 0–511 |
| `[29:21]` | L2 | 0–511 |
| `[20:12]` | L3 | 0–511 |
| `[11:0]` | Page offset | 0–4095 |

No sequential searching or key comparison is required.

#### 4. Time complexity

| Operation | Complexity |
|---|---|
| Page table lookup | O(1) for fixed four-level architecture |
| General radix tree lookup | O(tree depth) |
| TLB lookup | Typically hardware associative lookup |

#### 5. Linux page table data structures

| Linux type | Full form | ARM64 four-level equivalent |
|---|---|---|
| `pgd_t` | Page Global Directory | L0 |
| `p4d_t` | Page Fourth-level Directory | Folded |
| `pud_t` | Page Upper Directory | L1 |
| `pmd_t` | Page Middle Directory | L2 |
| `pte_t` | Page Table Entry | L3 entry |

**Interview answer:** ARM MMU page tables use a multilevel radix tree, where each node is an array of descriptors indexed using specific bits of the virtual address. Intermediate descriptors point to lower-level tables, while leaf descriptors map physical memory pages or blocks.

### Explain ARMv8-A architecture in very brief. {E}

**ARMv8-A** is a 64-bit ARM architecture designed for high-performance application processors used in smartphones, embedded Linux systems, and servers.

#### Key features

- **Execution states**
    - AArch64 – 64-bit execution.
    - AArch32 – 32-bit execution, where supported.
- **Registers** – 31 general-purpose 64-bit registers (`X0–X30`), along with SP, PC and PSTATE.
- **MMU** – Provides virtual-to-physical address translation and memory protection.
- **Cache** – Supports multiple cache levels such as L1, L2 and L3.
- **TrustZone** – Separates Secure and Non-secure worlds.
- **Virtualization** – Provides hardware support for hypervisors such as KVM.
- **Exception handling** – Supports synchronous exceptions, IRQ, FIQ and SError.

#### Exception levels

|Level|Purpose|Example|
|---|---|---|
|EL0|User applications|Android apps|
|EL1|Operating system|Linux kernel, OP-TEE (Secure EL1)|
|EL2|Hypervisor|KVM|
|EL3|Secure monitor|TF-A BL31|

#### Interview-ready answer

ARMv8-A is an application-profile ARM architecture that introduced 64-bit execution while supporting 32-bit compatibility. It provides four exception levels for privilege separation, an MMU for memory management, TrustZone for security, and hardware-assisted virtualization.

### What happens if an interrupt arrives during boot? {H}

In ARMv8-A, the behavior depends on the **current boot stage, interrupt masking, GIC configuration, exception routing and exception vector table initialization**.

#### 1. Interrupt behavior at different boot stages

|Boot stage|What happens if an interrupt arrives?|
|---|---|
|Power-on reset|IRQ and FIQ are masked by default.|
|Boot ROM|Interrupts are usually masked. Polling is commonly used.|
|SPL / DDR initialization|Interrupts are generally masked to avoid unexpected execution during hardware initialization.|
|TF-A (BL31)|Can handle configured secure interrupts at EL3.|
|U-Boot|Typically uses polling, although interrupt support depends on configuration.|
|Early Linux boot|Interrupts remain masked until the interrupt infrastructure is initialized.|
|Linux runtime|Enabled interrupts are handled by registered interrupt handlers.|

#### 2. How does ARM mask interrupts?

ARM64 uses the `DAIF` bits in the `PSTATE` register.

|Bit|Meaning|Reset value|
|---|---|---|
|D|Debug exception mask|1|
|A|SError mask|1|
|I|IRQ mask|1|
|F|FIQ mask|1|

**Disable IRQ and FIQ**

```asm
msr DAIFSet, #0x3
```

**Enable IRQ and FIQ**

```asm
msr DAIFClr, #0x3
```

**Disable all four exception classes**

```asm
msr DAIFSet, #0xf
```

A mask bit of `1` means masked, while `0` means unmasked. Interrupts routed to a higher exception level have different masking rules.

#### 3. What happens to an interrupt when it is masked?

Suppose a UART interrupt arrives during DDR initialization.

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/what-happens-if-an-interrupt-arrives-during-boot-1.svg" alt="UART Interrupt Generated · GIC Detects Interrupt, Delivery Enabled and CPU Unmasked?, Interrupt May Remain Pending, Boot Execution Continues, Interrupts Enabled Later, Still Pending and Eligible?, CPU Takes IRQ, Continue Execution, Execute Interrupt Handler, ERET, Resume Interrupted Code"></div>

The interrupt is not necessarily lost.

- **Edge-triggered interrupt:** An edge captured by the GIC can remain pending until acknowledged or cleared.
- **Level-triggered interrupt:** Generally remains pending while the peripheral keeps the interrupt line asserted.
- **GIC not initialized:** There is no guarantee that an early interrupt will be captured and delivered later.

#### 4. What if interrupts are enabled before the vector table is initialized?

This is a critical boot failure scenario.

If an eligible interrupt arrives, the CPU:

1. Saves the return address in `ELR_ELx`.
2. Saves the previous processor state in `SPSR_ELx`.
3. Calculates the exception handler address using `VBAR_ELx`.
4. Branches to the corresponding exception vector.

If `VBAR_ELx` is uninitialized, the CPU may execute invalid instructions, enter an exception loop or hang.

#### 5. What is the correct initialization sequence?

```c
void early_boot(void)
{
    disable_interrupts();

    init_stack();
    setup_exception_vectors();
    gic_init();
    register_interrupt_handlers();
    clear_pending_interrupts();
    enable_peripheral_interrupts();

    enable_interrupts();
}
```

Simplified pseudocode. The actual initialization order depends on the platform.

#### 6. What if a secure interrupt arrives while U-Boot is executing at EL2?

If the interrupt is configured and routed to EL3:

- CPU suspends U-Boot execution.
- CPU enters EL3 through the appropriate exception vector.
- TF-A handles the configured secure interrupt.
- TF-A executes `ERET` to resume U-Boot.

Interrupt routing is controlled by registers such as `SCR_EL3` and `HCR_EL2`. Masking interrupts at EL2 does not necessarily prevent an interrupt routed to EL3.

#### Important interview follow-up

**Q. Can an exception occur even if all interrupts are disabled?**

Yes. Synchronous exceptions can still occur, including:

- Data abort.
- Instruction abort.
- Undefined instruction.
- Alignment fault.
- SVC, HVC and SMC exceptions, where applicable.

For example, accessing an invalid memory address during DDR initialization can generate a synchronous data abort even when `DAIF = 1111`.

#### Interview-ready answer (30 seconds)

During early ARM64 boot, IRQ and FIQ are masked by default. If an interrupt arrives, it may remain pending in the GIC while the CPU continues executing boot code. Once the exception vector table, stack, interrupt controller and handlers are initialized, interrupts can be safely enabled. If an interrupt is taken before proper initialization, the processor may jump to an invalid handler and hang. Additionally, secure interrupts routed to EL3 can preempt lower exception levels even when local interrupts are masked.

### When does GIC get enabled during ARM64 boot? {H}

In a typical ARM64 Secure Boot architecture using TF-A and GICv3, **GIC is initially configured during BL31 (EL3)** for secure interrupts. Later, Linux configures and enables non-secure interrupt handling during kernel initialization.

#### 1. GIC initialization at different boot stages

|Boot stage|Exception level|GIC status|
|---|---|---|
|Power-on reset|EL3|Interrupt delivery generally disabled|
|Boot ROM (BL1)|EL3|Usually polling-based|
|BL2|S-EL1|Usually polling-based|
|**BL31 (TF-A)**|**EL3**|**Initializes GIC and secure interrupts**|
|BL32 (OP-TEE)|S-EL1|Configures required secure interrupts|
|BL33 (U-Boot)|NS-EL2|Usually polling-based|
|**Linux kernel**|**NS-EL1/EL2**|**Initializes non-secure interrupts**|
|Device drivers|Kernel space|Enable individual device interrupts|

The exact initialization stage depends on the SoC and firmware implementation.

#### 2. GIC initialization in TF-A (BL31)

During BL31 initialization, the typical function flow is:

```text
bl31_main()
    └── bl31_platform_setup()
          ├── plat_arm_gic_driver_init()
          └── plat_arm_gic_init()
                ├── gicv3_distif_init()
                ├── gicv3_rdistif_init()
                └── gicv3_cpuif_enable()
```

|Function|Functionality|
|---|---|
|`gicv3_distif_init()`|Initializes Distributor and shared interrupt configuration|
|`gicv3_rdistif_init()`|Initializes per-CPU Redistributor, SGIs and PPIs|
|`gicv3_cpuif_enable()`|Enables the CPU interface for interrupt delivery|

TF-A also configures interrupt security groups, priorities and routing.

#### 3. GIC initialization in Linux

During Linux boot, the typical function flow is:

```text
start_kernel()
    ├── early_irq_init()
    ├── init_IRQ()
    │     └── irqchip_init()
    │           └── gic_of_init()
    │                 └── gic_init_bases()
    │                       ├── gic_dist_init()
    │                       └── gic_cpu_init()
    └── local_irq_enable()
```

|Function|Functionality|
|---|---|
|`early_irq_init()`|Initializes IRQ descriptor infrastructure|
|`init_IRQ()`|Initializes architecture-specific interrupt handling|
|`irqchip_init()`|Discovers interrupt controllers from device tree|
|`gic_of_init()`|Initializes GIC using device tree information|
|`gic_dist_init()`|Configures non-secure Distributor settings|
|`gic_cpu_init()`|Initializes per-CPU interrupt handling|
|`local_irq_enable()`|Enables local CPU IRQ handling|

Relevant Linux source files:

- `init/main.c`
- `arch/arm64/kernel/irq.c`
- `drivers/irqchip/irq-gic-v3.c`

#### 4. Which registers enable GIC interrupts?

|Register|Purpose|
|---|---|
|`GICD_CTLR`|Enables interrupt groups at Distributor level|
|`GICD_ISENABLERn`|Enables individual shared interrupts|
|`GICR_ISENABLER0`|Enables individual SGIs and PPIs|
|`ICC_IGRPEN0_EL1`|Enables Group 0 interrupt delivery|
|`ICC_IGRPEN1_EL1`|Enables Group 1 interrupt delivery for the current security state|
|`ICC_PMR_EL1`|Controls interrupt priority masking|
|`PSTATE.DAIF`|Controls CPU exception masking|

#### 5. Does enabling GIC mean the CPU immediately receives interrupts?

**No.** Multiple conditions must be satisfied.

For example, consider a UART interrupt targeting Linux.

<div style="overflow-x:auto"><img loading="lazy" style="display:block;margin:1em auto;max-width:100%;height:auto;border-radius:12px" src="/static/arm-boot/when-does-gic-get-enabled-during-arm64-boot-1.svg" alt="UART generates interrupt → UART interrupt enabled → GIC Distributor group enabled → Individual interrupt enabled → Priority and routing permit delivery → GIC CPU interface group enabled → CPU IRQ unmasked → CPU enters IRQ vector → UART interrupt handler"></div>

Even if the GIC is initialized, normal Linux IRQ delivery can remain masked at the CPU.

```asm
msr DAIFSet, #2    // Mask IRQ
msr DAIFClr, #2    // Unmask IRQ
```

#### Interview-ready answer

In a typical ARM64 secure boot system, GIC initialization happens in stages. TF-A BL31 initializes the GIC Distributor, Redistributor and CPU interface at EL3 and configures secure interrupts. Later, Linux initializes non-secure Group 1 interrupts through `init_IRQ()` and the GIC driver. Finally, `local_irq_enable()` enables local IRQ handling, and individual device drivers enable their respective interrupts through APIs such as `request_irq()`.
