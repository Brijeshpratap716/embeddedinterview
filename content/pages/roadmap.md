---
title: Embedded Interview Roadmap
desc: A step-by-step roadmap for embedded C/C++, firmware, ARM, RTOS, Linux drivers, virtualization, safety-critical systems and Embedded AI interviews.
---
Start with the foundations, build practical firmware and systems programming skills, then choose the specialization that matches your target job. Each phase links to interview questions, coding exercises and learning resources. Mark questions as done to track your progress, and sign in to sync your progress across devices.

> **Short on time?** Prioritize Phases 1–4, solve coding questions relevant to your role, and use the AI mock interview in Phase 8. The suggested weeks are flexible; experienced engineers can skip familiar material. Phases 5–6 are role-specific, and Embedded AI is the final specialization, not a prerequisite for every embedded role.

## Phase 1 — C/C++ and programming foundations (week 1)
- [C Programming](../topics/c-programming/): storage classes, scope, qualifiers, macros, integer promotions, undefined behaviour and structure padding.
- [Pointers & Memory](../topics/pointers-memory/): arrays vs pointers, pointer arithmetic, stack and heap, alignment, endianness, memory allocation and lifetime.
- [Bit Manipulation](../topics/bit-manipulation/): masks, shifts, register fields, bit counting and overflow.
- [C++ for Embedded](../topics/cpp-embedded/): classes, RAII, templates, virtual functions, move semantics, constexpr and resource management.
- [Coding: Memory & String Functions](../topics/coding-memory-strings/): implement strlen, memcpy, memmove, memset and aligned allocation.
- Practice: [Set, Clear, Toggle a Bit](../problems/set-clear-toggle-bits/), [Count Set Bits](../problems/count-set-bits/), [Safe String Copy](../problems/safe-string-copy/), [Implement memmove](../problems/implement-memmove/).
- Read: [Memory Layout of a C Program on a Microcontroller](../articles/memory-layout-mcu/).

## Phase 2 — Embedded C, microcontrollers and ARM architecture (week 2)
- [Embedded C](../topics/embedded-c/): volatile, memory-mapped registers, ISRs, critical sections, startup code, linker scripts and bootloaders.
- [Microcontrollers & ARM Cortex-M](../topics/microcontrollers-arm/): GPIO, NVIC, exceptions, faults, clocks, timers, ADC/DAC, DMA, MPU and low power.
- [ARM Architecture](../topics/arm-architecture/): Cortex-A/R/M, AArch64 registers, exception levels, MMU, TLB, caches, coherency, memory barriers and TrustZone.
- Practice: [Register Field](../problems/register-field/), [Wrap-Safe Timeout](../problems/wrap-safe-timeout/), [Debounce](../problems/debounce-button/), [Reset Handler](../problems/reset-handler/), [HardFault Handler](../problems/hardfault-handler/).
- Read: [The volatile Keyword](../articles/volatile-keyword/) and [Interrupt Latency](../articles/interrupt-latency/).
- Project: bring up GPIO, a timer and an interrupt on an STM32 or equivalent microcontroller.

## Phase 3 — Operating systems, RTOS and concurrency (week 3)
- [Operating System Concepts](../topics/operating-systems/): processes, threads, scheduling, context switching, system calls, virtual memory, page tables and IPC.
- [RTOS & Real-Time Systems](../topics/rtos/): task states, priorities, mutexes, semaphores, queues, priority inversion, deadlines, FreeRTOS and Zephyr.
- [Coding: Concurrency Primitives](../topics/coding-concurrency/): atomics, spinlocks, mutexes, semaphores, reference counting and memory ordering.
- Practice: [Lock-Free Ring Buffer](../problems/ring-buffer/) and [Fixed-Block Memory Pool](../problems/memory-pool/).
- Project: build a producer-consumer application with two RTOS tasks, an interrupt and a message queue.

## Phase 4 — Communication protocols, hardware and bare-metal drivers (week 4)
- [Communication Protocols](../topics/communication-protocols/): UART, SPI, I2C, CAN, CAN FD, Modbus, PCI/PCIe concepts, USB, Ethernet, TCP/UDP and protocol selection.
- [Electronics & Hardware Basics](../topics/electronics-hardware/): pull-ups, level shifting, power, signal integrity, ADC/DAC and board bring-up.
- [Coding: Embedded Drivers, Buffers & Schedulers](../topics/coding-embedded-drivers/): register-level UART/SPI/I2C transfers, timeouts, interrupt-driven buffers, watchdogs, state machines and DMA descriptor rings.
- Practice: [Bit-Banged SPI](../problems/bitbang-spi/), [CRC-16](../problems/crc16-ccitt/), [UART Packet Parser](../problems/frame-parser/), [NMEA Checksum](../problems/nmea-checksum/).
- Read: [UART vs SPI vs I2C vs CAN](../articles/uart-spi-i2c-can/).
- Project: write bare-metal UART, SPI and I2C drivers; verify transfers using a logic analyser or oscilloscope where available.

## Phase 5 — Embedded Linux, BSP and kernel drivers (weeks 5–6, for Linux roles)
- [Linux System Programming](../topics/linux-system-programming/): signals, fork/exec, POSIX threads, file descriptors, mmap, sockets, epoll and Linux filesystems.
- [Embedded Linux & Boot](../topics/embedded-linux/): boot ROM, bootloaders, U-Boot, kernel startup, device tree, root filesystem, Yocto/Buildroot, cross-compilation, secure boot and OTA.
- [Linux Kernel & Device Drivers](../topics/linux-device-drivers/): kernel modules, character drivers, ioctl, platform drivers, device model, I2C/SPI drivers, interrupt handling, workqueues, locking, DMA, mmap and power management.
- Read: [Writing Your First Linux Character Driver](../articles/linux-char-driver/).
- Project: boot an embedded Linux image in QEMU or on a development board and implement a character or platform driver with a userspace test program.

## Phase 6 — Advanced and industry-specific embedded systems (week 7 onward, choose your track)
- **Virtualization and hypervisors:** [Virtualization (QEMU & KVM)](../topics/virtualization/) — emulation vs virtualization, KVM ioctls, vCPUs, VM exits, stage-2 translation, memory regions, MMIO, vGIC and virtio.
- **Graphics and display:** [Display Driver](../topics/display-driver/) — Linux DRM/KMS, framebuffers, planes, CRTCs, connectors, atomic commits, DMA, VSync and panel initialization.
- **Safety-critical systems:** [Aerospace & Defence](../topics/aerospace-defence/) — DO-178C, DAL levels, requirements traceability, V-model, MC/DC, MISRA C, verification, validation and fault handling.
- **Systems and silicon programming:** [Coding: Systems, Bitmaps & Virtualization](../topics/coding-systems/) — bitmap allocators, page-table walks, guest memory mapping, MMIO device models, virtqueue parsing and dirty-page tracking.
- Project ideas: build a minimal KVM guest or QEMU device, trace a DRM/KMS display pipeline, or implement and test a safety-critical state machine. Choose one relevant to your job.

## Phase 7 — Coding interviews, debugging and practical problem solving (practice throughout)
- [Data Structures & Algorithms](../topics/data-structures/): complexity, searching, sorting, linked lists, stacks, queues, heaps, trees, hashing and ring buffers.
- [Arrays & Strings (Coding Round)](../topics/arrays-strings/): two pointers, sliding windows, rotations, duplicates, palindromes and edge cases.
- [Coding: Sorting & Array Problems](../topics/coding-sorting-arrays/) and [Coding: Linked Lists, Stacks & Queues](../topics/coding-lists-stacks-queues/): implement algorithms from scratch in C/C++ and explain the time and space complexity.
- [Debugging, Testing & Tools](../topics/debugging-testing/): GDB, JTAG/SWD, kernel logs, crash analysis, race conditions, memory corruption, static analysis, unit tests, HIL and CI.
- Use [interactive C/C++ Coding Practice](../problems/) daily. Write your own solution, run tests, request AI code review, compare the reference solution and study the animated dry run where available.
- Explain correctness, edge cases, memory usage, timing and trade-offs. Keep a list of mistakes and repeat weak problems.

## Phase 8 — Interview readiness and AI mock interviews
- Revise [interview questions](../questions/) by topic and difficulty. Take the [MCQ quiz](../quiz/) and aim for at least 80% in your target areas.
- Review [Company Interview Guides](../companies/) and [Interview Forum](../forum/) for role-specific preparation and interview experiences.
- Prepare two or three project/debugging stories: problem, architecture, your contribution, root cause, fix and verification.
- Practise with the [AI Mock Interview](../mock-interview/). Choose the domain, experience level and target company. Answer by voice or text, review follow-up questions and use the feedback report to improve. Free 5- and 10-minute demos are available subject to usage limits.
- Read: [How to Prepare for an Embedded Software Interview](../articles/embedded-interview-roadmap/).

## Phase 9 — Embedded AI / Edge AI (final step, weeks 8–12 or longer)
- Start with [Embedded AI](../topics/embedded-ai/): understand on-device inference, Edge AI use cases, latency, power and memory constraints.
- Learn Python and machine learning basics: datasets, preprocessing, training vs inference, neural networks, CNNs and model evaluation.
- Understand AI hardware: CPU, GPU, DSP, NPU, AI accelerators, SIMD/vector instructions, MAC operations, memory bandwidth, cache coherency and DMA.
- Learn model deployment and optimization: TensorFlow Lite for Microcontrollers (LiteRT for Microcontrollers), CMSIS-NN, ONNX Runtime or vendor-specific runtimes as appropriate; FP32, FP16, INT8 quantization, pruning, operator support and profiling.
- Study embedded AI system software: accelerator drivers, firmware, runtime integration, shared buffers, interrupts, memory management and power/performance tuning.
- Build a practical project: deploy a keyword spotting or sensor-classification model on an MCU, or an image-classification model on an embedded Linux board. Measure latency, RAM/flash usage, accuracy and power where possible.
- Prepare for interviews by explaining the complete data flow: sensor input → preprocessing → inference runtime → CPU/DSP/NPU execution → postprocessing → application output.
- Continue with the learning roadmap, courses and practical interview questions in the [Embedded AI section](../topics/embedded-ai/).

**Learning approach:** Read → code → run tests → review mistakes → take a quiz → practise a mock interview. Focus on understanding the system end to end rather than memorizing answers.
