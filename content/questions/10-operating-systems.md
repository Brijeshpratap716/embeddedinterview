---
slug: operating-systems
title: Operating System Concepts
icon: 🧠
level: Intermediate
order: 10
desc: Processes and threads, process states, context switches, scheduling with worked examples, CFS/EEVDF, virtual memory, page tables, TLB maths, page replacement, synchronisation and I/O.
---
These questions come up for Linux, BSP and systems roles, and as warm-ups in RTOS interviews. University-style questions (scheduling Gantt charts, page-table sizes, TLB maths) are common in campus and early-career interviews, so worked examples are included. Each answer starts with the one-line version, then the explanation and the follow-ups. Linux details are given where they differ from the textbook view.

### What are the main jobs of an operating system kernel, and what is the difference between a monolithic kernel and a microkernel? {E}
An operating system kernel manages CPU scheduling, memory, interrupts, devices, filesystems and controlled access to system resources.

#### 1. Kernel architecture

```text
Monolithic: applications -> syscall -> kernel services/drivers
Microkernel: applications -> IPC -> user-space servers
                            microkernel: scheduling, IPC, low-level protection
```

Linux is a monolithic kernel with modular components. A microkernel such as seL4 keeps a smaller core and can place many services in separate protection domains.

| Monolithic | Microkernel |
|---|---|
| Many services execute in kernel space | Many services can execute outside the kernel |
| Direct internal calls common | IPC between components common |
| Driver faults may affect kernel | Isolation can contain some service faults |

#### 2. Example

A Linux read system call may proceed through VFS and a kernel driver without crossing separate user service processes. A microkernel-based design may send requests to a filesystem or device server through IPC.

**Interview takeaway:** The distinction is service placement and protection boundaries, not whether the kernel supports modules. Performance and reliability depend on the actual design.

### What is the difference between a process and a thread? {E}

#### 1. Process

A **process is an instance of a program under execution**. It has its own virtual address space and system resources.

Each process has:

- Code (text segment).
- Data and BSS segments.
- Heap.
- Stack.
- Virtual address space and page tables.
- Process ID (PID).
- File descriptors.

In Linux, a process can be created using:

```c
pid_t pid = fork();
```

Linux uses **Copy-on-Write (COW)** to avoid immediately copying all physical memory during `fork()`.

#### 2. Thread

A **thread is the smallest schedulable execution unit within a process**.

Threads belonging to the same process share code, data, heap, virtual address space and file descriptors, but each thread has its own:

- Stack.
- CPU registers.
- Program Counter (PC).
- Stack Pointer (SP).
- Thread ID (TID).
- Thread-local storage (TLS).

A POSIX thread can be created using:

```c
pthread_create(&tid, NULL, thread_function, NULL);
```

#### 3. Process and thread memory architecture

<figure style="max-width:620px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 385" width="100%" role="img" aria-label="Two processes have independent address spaces; threads in each process share code, data, heap and file descriptors but have individual stacks and CPU contexts." font-family="system-ui,sans-serif"><rect x="5" y="5" width="300" height="338" rx="8" fill="#f8fafc" stroke="#64748b"/><text x="155" y="28" text-anchor="middle" font-size="16" fill="#334155" font-weight="600">Process 1</text><rect x="19" y="40" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="155" y="60" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">Code</text><rect x="19" y="75" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="155" y="95" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">Data / BSS</text><rect x="19" y="110" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="155" y="130" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">Heap</text><rect x="19" y="145" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="155" y="165" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">File descriptors</text><text x="155" y="192" text-anchor="middle" font-size="13" fill="#334155" font-weight="400">Shared by threads</text><rect x="19" y="205" width="134" height="125" rx="5" fill="#f0fdfa" stroke="#0d9488"/><text x="86" y="224" text-anchor="middle" font-size="13" fill="#134e4a" font-weight="600">Thread 1</text><rect x="26" y="235" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="86" y="251" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Stack</text><rect x="26" y="263" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="86" y="279" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Registers</text><rect x="26" y="291" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="86" y="307" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">PC / SP</text><rect x="157" y="205" width="134" height="125" rx="5" fill="#f0fdfa" stroke="#0d9488"/><text x="224" y="224" text-anchor="middle" font-size="13" fill="#134e4a" font-weight="600">Thread 2</text><rect x="164" y="235" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="224" y="251" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Stack</text><rect x="164" y="263" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="224" y="279" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Registers</text><rect x="164" y="291" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="224" y="307" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">PC / SP</text><rect x="315" y="5" width="300" height="338" rx="8" fill="#f8fafc" stroke="#64748b"/><text x="465" y="28" text-anchor="middle" font-size="16" fill="#334155" font-weight="600">Process 2</text><rect x="329" y="40" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="465" y="60" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">Code</text><rect x="329" y="75" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="465" y="95" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">Data / BSS</text><rect x="329" y="110" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="465" y="130" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">Heap</text><rect x="329" y="145" width="272" height="30" rx="5" fill="#dbeafe" stroke="#3b82f6"/><text x="465" y="165" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="400">File descriptors</text><text x="465" y="192" text-anchor="middle" font-size="13" fill="#334155" font-weight="400">Shared by threads</text><rect x="329" y="205" width="134" height="125" rx="5" fill="#f0fdfa" stroke="#0d9488"/><text x="396" y="224" text-anchor="middle" font-size="13" fill="#134e4a" font-weight="600">Thread 1</text><rect x="336" y="235" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="396" y="251" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Stack</text><rect x="336" y="263" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="396" y="279" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Registers</text><rect x="336" y="291" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="396" y="307" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">PC / SP</text><rect x="467" y="205" width="134" height="125" rx="5" fill="#f0fdfa" stroke="#0d9488"/><text x="534" y="224" text-anchor="middle" font-size="13" fill="#134e4a" font-weight="600">Thread 2</text><rect x="474" y="235" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="534" y="251" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Stack</text><rect x="474" y="263" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="534" y="279" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">Registers</text><rect x="474" y="291" width="120" height="23" rx="3" fill="#ccfbf1" stroke="#99f6e4"/><text x="534" y="307" text-anchor="middle" font-size="12" fill="#134e4a" font-weight="400">PC / SP</text><rect x="115" y="359" width="14" height="14" rx="3" fill="#dbeafe" stroke="#3b82f6"/><text x="190" y="371" text-anchor="middle" font-size="12" fill="#334155" font-weight="400">Shared resources</text><rect x="315" y="359" width="14" height="14" rx="3" fill="#ccfbf1" stroke="#0d9488"/><text x="425" y="371" text-anchor="middle" font-size="12" fill="#334155" font-weight="400">Thread-specific resources</text></svg></figure>

#### 4. How Linux implements processes and threads

Linux represents both processes and threads using:

```c
struct task_struct;
```

Both are created through the kernel's task creation mechanism, using functions such as:

```text
fork() / pthread_create()
         ↓
clone() or clone3()
         ↓
kernel_clone()
         ↓
copy_process()
         ↓
wake_up_new_task()
         ↓
Scheduler
```

Threads share resources using clone flags such as:

```c
CLONE_VM       // Share virtual address space
CLONE_FILES    // Share file descriptor table
CLONE_FS       // Share filesystem information
CLONE_SIGHAND  // Share signal handlers
CLONE_THREAD   // Same thread group
```

#### 5. Process vs Thread

| Feature | Process | Thread |
|---|---|---|
| Virtual address space | Independent | Shared |
| Page tables | Generally separate | Shared |
| Stack | Independent | Independent |
| CPU registers | Independent | Independent |
| Heap | Independent | Shared |
| Communication | IPC | Shared memory |
| Creation overhead | Higher | Lower |
| Context switching | Generally slower | Generally faster |
| Isolation | High | Low |
| Synchronization | Required for shared resources | Mutex, semaphore, spinlock |

#### 6. Context switching at ARM hardware level

**Thread switching within the same process:**

- Save and restore CPU register context.
- Switch stack pointer.
- Resume execution of the next thread.
- User-space page tables generally remain unchanged.

**Process switching:**

- Save and restore CPU register context.
- Switch stack pointer.
- Switch virtual address space using `TTBR0_EL1` and ASID on ARM64, as required.
- ASIDs allow existing TLB entries to be retained where appropriate.

**Interview takeaway:** A process is a resource ownership and isolation unit, whereas a thread is an execution and scheduling unit. In Linux, the scheduler schedules individual tasks (threads), not entire processes.


### What are the states of a process, and how does a process move between them? {E}
A process or thread moves between execution states according to scheduling, waiting and termination.

```text
New -> Ready -> Running -> Exited
         ^       |
         |       v
         +---- Blocked (event / I/O / timeout)
Running -> Ready on preemption
```

#### 1. Typical states

Ready means eligible but not necessarily running. Running means executing on a CPU. Blocked means waiting for an event. A stopped task is paused by a control mechanism, and a terminated task may retain exit status until reaped.

#### 2. Linux example

```sh
ps -eo pid,stat,comm
```

Common state letters include R (running/runnable), S (interruptible sleep), D (uninterruptible sleep), T (stopped) and Z (zombie). These are Linux-specific reporting categories.

#### 3. Transition example

A read from an empty blocking pipe puts a thread to sleep. A writer supplies data, waking the reader; the scheduler later selects it to run.

**Interview takeaway:** Waking a task makes it eligible; it does not guarantee immediate execution. Linux R includes runnable tasks as well as currently running ones.

### What information does the OS keep about each process (the PCB / task_struct)? {M}
The process control block (PCB) holds information the OS needs to manage a task. Linux uses task_struct and related objects.

| Information | Purpose |
|---|---|
| PID and relationships | Identity, parent and thread group |
| Scheduling state | Priority, policy, runqueue information |
| CPU context | Saved architecture-specific state |
| Memory context | Address-space description (mm_struct for normal user tasks) |
| File and credential references | Open files, UID/GID and permissions |
| Signal/accounting state | Pending signals and execution statistics |

#### 1. Linux structure relationships

```text
task_struct
   -> mm_struct -> virtual memory areas / page tables
   -> files_struct -> file descriptors
   -> credentials
   -> architecture thread state / stack
```

Threads may share some referenced objects rather than duplicate them.

#### 2. Debugging

Use /proc/PID/status, /proc/PID/maps and appropriate kernel debugging tools to inspect task information. Internal structure fields are not a stable userspace ABI.

**Interview takeaway:** The PCB is task metadata and saved state, not a copy of all process memory. Linux separates shared resources into referenced objects.

### What happens during an OS context switch, and why is it expensive? {M}
A context switch changes which task executes on a CPU while preserving the outgoing task's ability to resume.

#### 1. Typical sequence

Save required registers and stack state, update scheduling/accounting data, choose the next runnable task, switch memory context if needed, restore the incoming execution state and resume it.

#### 2. Why expensive?

The direct cost includes scheduler and register-switch operations. Indirect cost can include lost cache locality, TLB misses and migration-related coherency traffic. ASIDs/PCIDs can avoid a full translation-cache flush when supported and managed correctly.

#### 3. Process versus thread switch

A switch between threads sharing the same address space may avoid changing the memory context, but still requires task-state and register handling. A context switch does not copy all pages or flush every cache automatically.

**Interview takeaway:** Context-switch cost depends on architecture, working set, CPU migration and memory context. Measure it under representative load rather than assuming one fixed cost.

### What happens during fork() and exec()? {M}
`fork()` creates a child process with a separate logical address space; `execve()` replaces the calling process's executable image.

#### 1. Example

```c
pid_t pid = fork();
if (pid == 0) {
    char *argv[] = {"/bin/echo", "hello", NULL};
    execv(argv[0], argv);
    _exit(127);
} else if (pid > 0) {
    waitpid(pid, NULL, 0);
}
```

Check fork failure in production. Successful exec does not return.

#### 2. Copy-on-write

After fork, parent and child may share physical pages read-only until one writes. The kernel handles a write fault and creates a private copy when necessary. File descriptors refer to shared underlying open file descriptions as specified.

#### 3. exec behavior

The process retains its identity but receives a new program image, stack and mappings. Some resources survive, while close-on-exec descriptors are closed.

**Interview takeaway:** fork creates another process; exec replaces the current process image. Copy-on-write makes fork cheaper than eagerly copying every page.

### What is a zombie process and an orphan process? {E}
A zombie is a terminated child whose exit information has not yet been collected by its parent. An orphan is a process whose parent has exited while the process still exists.

#### 1. Zombie example

A child exits, but its parent does not call wait or waitpid. The kernel retains minimal exit/accounting information so the parent can collect it. A zombie does not execute and normally no longer owns its ordinary address space.

#### 2. Reaping

```c
int status;
pid_t child = waitpid(pid, &status, 0);
```

Handle errors and interrupted waits. A parent that creates children should arrange to reap them.

#### 3. Orphan

An orphan is reparented according to Linux namespace/subreaper rules, often to PID 1 or an eligible subreaper. It can continue running normally.

**Interview takeaway:** Killing a zombie does not reap it; it has already exited. The parent or designated reaper must collect its exit status.

### What is virtual memory and why is it used? {E}
Virtual memory gives each process an address-space abstraction independent of the exact physical locations backing it. The MMU translates addresses and checks permissions.

```text
Process A VA 0x4000 -> MMU -> physical page A
Process B VA 0x4000 -> MMU -> physical page B
```

#### 1. Benefits

Process isolation, sparse address spaces, shared libraries, mapped files, demand paging, copy-on-write and controlled access to memory.

#### 2. Example

malloc can return a virtual address before all underlying physical pages have been allocated. The kernel may establish physical backing when the process first accesses a page.

#### 3. Protection

Page-table permissions restrict read, write and execution. Invalid access may generate a fault; the kernel can resolve a valid demand fault or deliver an error such as SIGSEGV.

**Interview takeaway:** Virtual memory is not synonymous with swap. Address translation and protection remain useful even when no swap is configured.

### What is paging and what is a page fault? {M}
Paging divides virtual memory into fixed-size pages and maps them to physical page frames using translation tables. A page fault occurs when an access cannot proceed under the current translation or permissions.

#### 1. Example

For a 4 KiB page, the lowest 12 address bits are the page offset. If VA 0x40001234 maps its virtual page to physical base 0x80000000, the resulting PA is 0x80000234.

#### 2. Fault handling

```text
CPU memory access -> TLB/page-table lookup
                         |
                  invalid / permission fault
                         |
                kernel checks access and VMA
                |                           |
        establish valid mapping       signal/error
```

Demand allocation, copy-on-write and loading a file-backed page can be normal faults. An illegal access may be unrecoverable.

#### 3. TLB miss

A TLB miss can trigger a hardware table walk and refill without any page fault. It is not equivalent to a missing mapping.

**Interview takeaway:** A page fault is an exception requiring fault handling, not necessarily a bug. Distinguish translation-cache misses, demand faults and invalid accesses.

### How do multi-level page tables work? Calculate the size of the page tables. {M}

**Yes, exactly. Each intermediate-level page table entry contains the physical base address of the next-level page table**, along with some control bits.

The final-level entry contains the physical page base address and memory attributes.

#### 1. What does a level mean?

Each level is simply a table stored in RAM, similar to an array in C.

Assuming 4 KB pages and 8-byte entries:

```c
uint64_t L0[512];
uint64_t L1[512];
uint64_t L2[512];
uint64_t L3[512];
```

Each table occupies 4 KB of memory.

#### 2. How are these tables connected?

Consider your previous example.

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">TTBR0_EL1 = 0x10000000</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L0 Table at 0x10000000<br>L0[0] = <strong>0x20000000</strong><br>L0[1] = Other table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L1 Table at 0x20000000<br>L1[0] = Other table<br>L1[1] = <strong>0x30000000</strong></div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L2 Table at 0x30000000<br>L2[0] = <strong>0x40000000</strong><br>L2[1] = Other table</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">L3 Table at 0x40000000<br>L3[0] = Other page<br>L3[1] = <strong>0x80005000</strong></div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Physical page 0x80005000</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Add offset 0x234</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Final PA = 0x80005234</div></div></div>

For simplicity, descriptor control bits are omitted.

#### 3. What is actually stored in RAM?

##### L0 table

Base address = `0x10000000`

| Index | Memory address | Stored address |
|---|---|---|
| **0** | **0x10000000** | **0x20000000** |
| 1 | 0x10000008 | 0x21000000 |
| 2 | 0x10000010 | 0x22000000 |
| ... | ... | ... |

The MMU reads index 0 and obtains the L1 table address.

##### L1 table

Base address = `0x20000000`

| Index | Memory address | Stored address |
|---|---|---|
| 0 | 0x20000000 | 0x31000000 |
| **1** | **0x20000008** | **0x30000000** |
| 2 | 0x20000010 | 0x32000000 |

The MMU reads index 1 and obtains the L2 table address.

##### L2 table

Base address = `0x30000000`

| Index | Memory address | Stored address |
|---|---|---|
| **0** | **0x30000000** | **0x40000000** |
| 1 | 0x30000008 | 0x41000000 |
| 2 | 0x30000010 | 0x42000000 |

##### L3 table

Base address = `0x40000000`

| Index | Memory address | Stored address |
|---|---|---|
| 0 | 0x40000000 | 0x80004000 |
| **1** | **0x40000008** | **0x80005000** |
| 2 | 0x40000010 | 0x80006000 |

Now the MMU obtains the actual physical page base.

```c
PA = 0x80005000 + 0x234;
PA = 0x80005234;
```

#### 4. How would this look in C?

Simplified pseudocode representing the hardware page table walk:

```c
uint64_t va = 0x40001234;

uint64_t l0_index = (va >> 39) & 0x1FF;
uint64_t l1_index = (va >> 30) & 0x1FF;
uint64_t l2_index = (va >> 21) & 0x1FF;
uint64_t l3_index = (va >> 12) & 0x1FF;

uint64_t offset = va & 0xFFF;

// Get L0 table base from TTBR0_EL1
uint64_t *L0 = (uint64_t *)0x10000000;

// Read next-level table addresses
uint64_t *L1 = (uint64_t *)L0[l0_index];
uint64_t *L2 = (uint64_t *)L1[l1_index];
uint64_t *L3 = (uint64_t *)L2[l2_index];

// Get physical page base
uint64_t page_base = L3[l3_index];

// Calculate final physical address
uint64_t pa = page_base + offset;
```

This illustrates the concept. Actual hardware also checks descriptor types, validity, permissions and extracts address bits.

#### 5. Why do we need multiple levels? Why not a single table?

**The main reason is to save memory.**

Suppose we have:

- Virtual address width = 48 bits.
- Page size = 4 KB.
- Page table entry size = 8 bytes.

##### Single-level page table

Total virtual address space:

2<sup>48</sup> = 256 TiB

Number of pages:

2<sup>48</sup> / 2<sup>12</sup> = 2<sup>36</sup>

Memory required for a single page table:

2<sup>36</sup> × 8 = **512 GiB**

Even if a process uses only 4 KB of memory, a fully allocated flat page table would require 512 GiB.

##### Multilevel page table

If a process maps only one 4 KB page:

| Table | Memory required |
|---|---:|
| L0 | 4 KB |
| L1 | 4 KB |
| L2 | 4 KB |
| L3 | 4 KB |
| **Total** | **16 KB** |

Unused branches do not require allocation.

| Single-level | Multilevel |
|---|---|
| 512 GiB | 16 KB for one mapped page |
| Entire table allocated | Tables allocated as needed |
| Fewer lookup steps | Multiple lookup steps |
| High memory consumption | Lower memory consumption for sparse mappings |

#### 6. How much memory does each entry cover?

| Level | Address coverage per entry |
|---|---:|
| L0 | 512 GB |
| L1 | 1 GB |
| L2 | 2 MB |
| L3 | 4 KB |

One L3 table can map:

```c
512 × 4 KB = 2 MB
```

One L2 table can cover:

```c
512 × 2 MB = 1 GB
```

**Important:** ARM also supports block mappings at L1 and L2. Therefore, the MMU can finish translation early for a 1 GB or 2 MB block without reaching L3.

#### 7. Who creates these tables?

- **Linux kernel or firmware** allocates and populates the page tables in RAM.
- **TTBR** stores the initial page table base address.
- **MMU hardware** walks these tables automatically.
- **TLB** caches translations to avoid repeated table walks.

**Remember:** Multilevel page tables work similarly to a tree of pointers in C. Intermediate entries point to other tables, and leaf entries point to actual physical memory pages or blocks.

### What is a TLB, and how do you calculate the effective memory access time? {M}
A Translation Lookaside Buffer (TLB) caches address translations and associated attributes, avoiding repeated page-table walks.

#### 1. Example timing model

Assume a 10 ns TLB lookup, 100 ns memory access, a one-level page table stored in memory, no overlap, and a 95% TLB hit rate.

- Hit: 10 + 100 = 110 ns.
- Miss: 10 + 100 (table entry) + 100 (data) = 210 ns.

Effective access time = 0.95 × 110 + 0.05 × 210 = 115 ns.

#### 2. Real processors

Modern processors can overlap translation and cache lookup, cache intermediate translation-table entries and walk multiple levels. Therefore, actual timing differs from this simplified model. A miss may be resolved by a hardware walk without kernel entry.

#### 3. ASIDs and invalidation

Address-space identifiers distinguish cached translations for different processes. When mappings change, the kernel performs appropriate TLB invalidation and synchronization on affected CPUs.

**Interview takeaway:** TLB caches translations, not application data. State your timing assumptions before computing effective access time; a TLB miss is not automatically a page fault.

### Why is the page size usually 4 KB? What happens with smaller or larger pages? {M}
4 KiB is a common base page size because it balances mapping granularity, page-table overhead, memory fragmentation and TLB coverage. It is not a universal architectural requirement.

#### 1. Comparison

| Smaller pages | Larger pages |
|---|---|
| Finer protection/allocation granularity | Greater TLB coverage per entry |
| Less internal fragmentation | Fewer page-table entries |
| More mappings for the same memory range | Larger allocation/fragmentation constraints |

#### 2. Example

Mapping 2 MiB using 4 KiB pages requires 512 base-page translations. If the CPU and OS support a 2 MiB block or huge-page mapping, one larger translation may cover the entire range.

#### 3. ARM64

AArch64 supports different translation granules depending on implementation and kernel configuration, commonly 4 KiB, 16 KiB or 64 KiB. Huge/block mappings are additional possibilities.

#### 4. Embedded impact

Large mappings may benefit large contiguous buffers, but memory availability, alignment and isolation requirements matter. DMA/IOMMU page sizes can differ from CPU page sizes.

**Interview takeaway:** Page size trades fragmentation and mapping flexibility against translation overhead. Check the actual system with getconf PAGESIZE instead of assuming 4096.

### What are page replacement algorithms (FIFO, LRU, Clock), and what is Belady's anomaly? {M}
Page replacement chooses which resident pages to reclaim when memory is under pressure. The goal is to keep useful pages in memory and minimize expensive faults or writeback.

| Algorithm | Selection rule |
|---|---|
| FIFO | Evict oldest loaded page |
| LRU | Evict least recently used page |
| Clock | Approximate recency using reference bits and a rotating pointer |

#### 1. Belady's anomaly

With FIFO, increasing the number of page frames can sometimes increase the number of faults. A standard reference string is:

```text
1 2 3 4 1 2 5 1 2 3 4 5
FIFO with 3 frames: 9 faults
FIFO with 4 frames: 10 faults
```

Exact LRU has the stack property, so it does not suffer this anomaly.

#### 2. Real Linux

Linux reclaim is more complex than a textbook FIFO or LRU: it considers page activity, file-backed versus anonymous memory, writeback, reclaim context and kernel configuration.

**Interview takeaway:** Replacement is an approximation of future reuse. More RAM does not make every possible replacement algorithm monotonic, and real OS reclaim involves more than selecting a victim page.

### What is an inverted page table? {H}
An inverted page table organizes entries primarily by physical page frame rather than maintaining one flat entry for every virtual page of every process.

#### 1. Concept

A physical-frame entry records which virtual page/address-space identity maps to that frame, together with required attributes or associated metadata.

```text
(ASID / process identity, virtual page)
             |
       hash / lookup
             |
       physical frame entry
```

#### 2. Advantage and cost

For a system with 1 GiB physical RAM and 4 KiB frames, there are 262,144 frames. A hypothetical 16-byte entry per frame uses 4 MiB for the main array. Additional hash, alias and metadata structures can increase the cost.

A reverse organization can reduce storage for very large sparse virtual address spaces, but translation lookup, shared pages and aliases complicate implementation.

#### 3. Modern Arm

Ordinary AArch64 hardware translation uses architecture-defined hierarchical translation tables, not a generic inverted table. OS reverse-mapping structures serve related but distinct purposes.

**Interview takeaway:** Inverted tables scale primarily with physical frames, while ordinary per-address-space tables organize mappings by virtual address.

### What is the difference between an MMU and an MPU? {E}

- **MMU (Memory Management Unit)** — Provides virtual-to-physical address translation and memory protection.
- **MPU (Memory Protection Unit)** — Provides memory protection without address translation.

#### 1. MMU (Memory Management Unit)

The MMU is a hardware component that translates virtual addresses generated by the CPU into physical addresses.

It is commonly used in Cortex-A processors running Linux and Android.

##### Responsibilities

- Virtual-to-physical address translation.
- Process memory isolation.
- Read, write and execute permissions.
- Memory attributes and cacheability.
- Support for virtual memory and demand paging.

##### How does the MMU work?

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU generates virtual address</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">MMU checks TLB</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Hit → Check access permissions</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Miss → Page table walk<br>Invalid mapping → Page fault<br>Valid mapping → Check access permissions</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Allowed → Physical address → Memory system</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Denied → Permission fault</div></div></div>

##### Example

Suppose two Linux processes access the same virtual address.

| Process | Virtual address | Physical address |
|---|---|---|
| Process A | 0x40001000 | 0x80001000 |
| Process B | 0x40001000 | 0x90001000 |

Both processes use the same virtual address but access different physical memory locations because they have different page tables.

##### Important MMU registers in AArch64

| Register | Purpose |
|---|---|
| `SCTLR_EL1` | Enable or disable MMU |
| `TTBR0_EL1` | Typically user-space page table base |
| `TTBR1_EL1` | Typically kernel-space page table base |
| `TCR_EL1` | Translation configuration |
| `MAIR_EL1` | Memory attributes |
| `FAR_EL1` | Faulting address |
| `ESR_EL1` | Exception cause |

##### Enable MMU

After configuring page tables and translation registers:

```asm
MRS X0, SCTLR_EL1
ORR X0, X0, #1       // Set M bit
MSR SCTLR_EL1, X0
ISB
```

The MMU uses [translation tables and a TLB](https://documentation-service.arm.com/static/6ac508d3f59e042617c76666) to perform efficient address translation.

#### 2. MPU (Memory Protection Unit)

The MPU is a hardware component that divides the physical address space into configurable regions and assigns access permissions to each region.

It is commonly used in Cortex-M and Cortex-R processors.

##### Responsibilities

- Memory region protection.
- Read, write and execute permissions.
- Privileged and unprivileged access control.
- Stack overflow detection using guard regions.
- Memory attribute configuration.

##### How does the MPU work?

<div style="margin:1.2em auto;max-width:580px;text-align:center;line-height:1.4"><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">CPU generates address</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">MPU checks memory region</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Check access permissions</div></div><div style="font-weight:600;padding:3px">↓ </div><div style="display:flex;gap:6px;justify-content:center"><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Allowed → Access original address</div><div style="flex:1;border:1px solid #429698;border-radius:8px;padding:7px 4px;background:rgba(48,160,160,.09);overflow-wrap:anywhere">Denied → Memory protection fault</div></div></div>

##### Example — STM32F4

Suppose we configure the following MPU regions.

| Memory region | Base address | Permissions |
|---|---|---|
| Flash | 0x08000000 | Read and execute |
| SRAM | 0x20000000 | Read and write |
| Peripheral | 0x40000000 | Privileged access only |

If an unprivileged application executes:

```c
volatile uint32_t *ptr =
    (volatile uint32_t *)0x40000000;

*ptr = 10;
```

The MPU detects an access violation and generates a **[MemManage fault](https://community.st.com/ysqtg83639/attachments/ysqtg83639/stm32-mcu-products-forum/99733/1/PM0214-rev6.pdf#page=193)**, which can escalate to HardFault if MemManage is disabled.

##### Important MPU registers in Cortex-M4

| Register | Purpose |
|---|---|
| `MPU_TYPE` | Number of supported regions |
| `MPU_CTRL` | Enable or disable MPU |
| `MPU_RNR` | Select region number |
| `MPU_RBAR` | Region base address |
| `MPU_RASR` | Region size, attributes and permissions |

#### 3. MMU vs MPU comparison

| Feature | MMU | MPU |
|---|---|---|
| Full form | Memory Management Unit | Memory Protection Unit |
| Address translation | Yes | No |
| Virtual memory | Yes | No |
| Memory protection | Yes | Yes |
| Page tables | Required for translation | Not required |
| TLB | Typically present | Not required |
| Memory organization | Pages and blocks | Regions |
| Process isolation | Separate address spaces | Region-based protection |
| Hardware complexity | Higher | Lower |
| Timing predictability | More variable | More predictable |
| Operating systems | Linux, Android | FreeRTOS, Zephyr, bare-metal |
| ARM processors | Cortex-A | Cortex-M, Cortex-R (typically) |
| Example | Cortex-A53 | Cortex-M4, Cortex-R5 |

#### 4. Why does Cortex-R typically use MPU instead of MMU?

Cortex-R is designed for deterministic real-time applications.

An MMU can introduce variable latency because of:

- TLB misses.
- Page table walks.
- Page faults.

An MPU checks configured memory regions directly, making memory protection timing more predictable.

#### 5. Can MPU provide task isolation?

**Yes.** An RTOS can reconfigure MPU regions during context switching.

| Memory | Task A | Task B |
|---|---|---|
| Task A stack | Read/write | No access |
| Task B stack | No access | Read/write |
| Shared memory | Read/write | Read/write |
| Kernel memory | No access | No access |

Both unprivileged tasks use the same physical address space with different access permissions.

#### Interview answer

An MMU translates virtual addresses into physical addresses using page tables and provides memory protection. It is commonly used in Cortex-A processors running Linux.

An MPU provides region-based memory protection without address translation. It is commonly used in Cortex-M and Cortex-R processors where low overhead and deterministic execution are important.

**Remember: MMU = Address translation + Protection. MPU = Protection only.**

### What are the common IPC mechanisms? {E}
IPC (Inter-Process Communication) provides controlled ways for independent processes to exchange data or coordinate execution.

| Mechanism | Typical use |
|---|---|
| Pipe / FIFO | Stream between processes |
| Unix-domain socket | Local bidirectional communication |
| Shared memory | High-volume shared data |
| Message queue | Structured messages |
| Signal | Asynchronous event notification |
| Semaphore | Synchronization / resource counting |

#### 1. Example: pipe

```c
int fd[2];
if (pipe(fd) == 0) {
    // fd[0] is read end; fd[1] is write end.
}
```

Close unused ends after fork and handle partial reads/writes and EOF.

#### 2. Shared memory

Processes can map the same memory using suitable mmap/shm interfaces. This avoids some copying but requires process-shared synchronization and agreed data layout. Shared memory alone does not provide message boundaries or atomicity.

**Interview takeaway:** Choose IPC based on data volume, latency, isolation, ownership and synchronization. Signals notify; shared memory shares storage; sockets and queues provide communication abstractions.

### What is a race condition, and what is a critical section? {E}
A race condition occurs when behavior depends incorrectly on the timing or interleaving of concurrent operations. A critical section is code that must execute with suitable protection against conflicting accesses.

#### 1. Lost update

```c
count++;
```

Two threads can both read the same old count, add one and store the same new value. In C, unsynchronized conflicting accesses to an ordinary object also constitute a data race and undefined behavior.

#### 2. Protect the critical section

```c
pthread_mutex_lock(&lock);
count++;
pthread_mutex_unlock(&lock);
```

All cooperating threads must use the same lock when accessing the protected state as required. A C11 atomic counter is another solution for independent increments.

#### 3. Race condition versus data race

A higher-level race can occur even when individual accesses are atomic, for example checking availability and then reserving a resource in separate atomic steps.

**Interview takeaway:** Protect the invariant, not just an individual variable. Use the synchronization mechanism appropriate to the execution context.

### What is a spinlock, and what are its advantages and disadvantages? {M}
A spinlock provides mutual exclusion by repeatedly checking a lock until it becomes available, rather than putting the waiter to sleep.

#### 1. Conceptual C11 example

```c
#include <stdatomic.h>

static atomic_flag lock = ATOMIC_FLAG_INIT;

void acquire(void)
{
    while (atomic_flag_test_and_set_explicit(
               &lock, memory_order_acquire)) {
        // Spin.
    }
}

void release(void)
{
    atomic_flag_clear_explicit(&lock,
                               memory_order_release);
}
```

This demonstrates acquire/release semantics. Production implementations use architecture and OS-specific mechanisms to reduce contention and handle scheduling/context rules.

#### 2. Advantages and disadvantages

Spinlocks can avoid sleep/wakeup overhead for very short critical sections. They waste CPU cycles under contention and may cause cache-line traffic or deadlock if the owner cannot run.

#### 3. Kernel use

Ordinary non-RT Linux spinlocks protect short non-sleeping sections. Interrupt-side locking may require local IRQ masking. PREEMPT_RT changes spinlock_t semantics; raw spinlocks retain strict spinning behavior.

**Interview takeaway:** Spin only when the owner can make progress quickly. Do not use a naive spinlock as a general-purpose mutex or block inside a non-sleeping critical section.

### What is a semaphore, and how does it differ from a mutex in POSIX? How are semaphores used for mutual exclusion and for synchronisation? {M}
A POSIX semaphore stores a nonnegative token count. sem_wait consumes a token or waits; sem_post adds a token and can wake a waiter. A pthread mutex provides ownership-based mutual exclusion.

#### 1. Mutual exclusion with a semaphore

```c
sem_t sem;
sem_init(&sem, 0, 1);

// In each cooperating thread:
if (sem_wait(&sem) == 0) {
    update_shared_state();
    sem_post(&sem);
}
```

Production code must handle EINTR and other errors, and destroy the semaphore after all users finish. A count of one can serialize access, but a mutex is generally clearer for ownership.

#### 2. Event synchronization

Initialize the semaphore to zero. A producer posts after producing an event; a consumer waits before processing it. The signaling thread need not be the thread that waited.

| Mutex | Semaphore |
|---|---|
| Lock owner releases it | No equivalent ownership requirement |
| Protect shared state | Count resources or events |
| May support priority protocols | Token-count semantics |

**Interview takeaway:** Use mutexes for ownership-based exclusion and semaphores for signaling/counting. Protect associated shared data and check API errors.

### What is a condition variable, and how do you build a thread-safe queue with one? {M}
A condition variable allows a thread to sleep while waiting for a predicate protected by a mutex. Waiting atomically releases the mutex and reacquires it before returning.

#### 1. Bounded thread-safe queue

```c
#include <pthread.h>
#define N 16

static int q[N];
static unsigned head, tail, count;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t not_empty = PTHREAD_COND_INITIALIZER;
static pthread_cond_t not_full  = PTHREAD_COND_INITIALIZER;

void push(int value)
{
    pthread_mutex_lock(&lock);
    while (count == N)
        pthread_cond_wait(&not_full, &lock);
    q[tail] = value;
    tail = (tail + 1) % N;
    count++;
    pthread_cond_signal(&not_empty);
    pthread_mutex_unlock(&lock);
}

int pop(void)
{
    pthread_mutex_lock(&lock);
    while (count == 0)
        pthread_cond_wait(&not_empty, &lock);
    int value = q[head];
    head = (head + 1) % N;
    count--;
    pthread_cond_signal(&not_full);
    pthread_mutex_unlock(&lock);
    return value;
}
```

This educational example assumes successful pthread calls and no cancellation/shutdown; production code needs error and lifetime handling.

#### 2. Why use while?

A wakeup can be spurious, or another thread can consume the available item before the waiter reacquires the lock. Recheck the predicate under the mutex.

**Interview takeaway:** The condition variable is a notification mechanism, not the condition itself. Protect queue state with the mutex and wait in a loop.

### Why does an OS need a scheduler, and what criteria are used to judge scheduling algorithms? {E}
An OS scheduler selects which ready task runs on each CPU. It allocates limited CPU time while respecting priorities, resource constraints and the chosen scheduling policy.

#### 1. Evaluation criteria

| Metric | Meaning |
|---|---|
| CPU utilization | Fraction of time CPU performs useful work |
| Throughput | Jobs completed per unit time |
| Turnaround | Completion time minus arrival time |
| Waiting time | Time spent ready but not running |
| Response time | Time until first service, or a defined application response |
| Deadline misses | Jobs failing their timing requirement |

#### 2. Example

A batch scheduler may emphasize throughput, an interactive scheduler responsiveness and fairness, and a real-time scheduler bounded response/deadline satisfaction.

#### 3. Trade-offs

A very short scheduling quantum can improve responsiveness but increases context-switch overhead. Giving urgent tasks priority can delay lower-priority work. SMP scheduling also balances load and cache locality.

**Interview takeaway:** There is no universally best scheduler. Evaluate it against workload objectives and worst-case timing requirements.

### Compare FCFS, SJF, SRTF and Round Robin with a worked example. {M}
FCFS, SJF, SRTF and Round Robin are classical CPU scheduling algorithms. Consider three jobs arriving at time zero, with burst lengths A=6, B=2, C=4 ms. Ignore context-switch overhead.

#### 1. Gantt charts

```text
FCFS:  0 -- A -- 6 - B - 8 -- C -- 12
SJF:   0 - B - 2 -- C -- 6 -- A -- 12
SRTF:  same as SJF here (all arrive together)
RR (2 ms):
       0 A 2 B 4 C 6 A 8 C 10 A 12
```

#### 2. Waiting time comparison

Waiting = completion − arrival − burst (for these CPU-only jobs).

| Algorithm | A | B | C | Average |
|---|---:|---:|---:|---:|
| FCFS | 0 | 6 | 8 | 4.67 ms |
| SJF / SRTF | 6 | 0 | 2 | 2.67 ms |
| Round Robin | 6 | 2 | 6 | 4.67 ms |

#### 3. Differences

FCFS uses arrival order; SJF chooses the shortest known job without preemption. SRTF is preemptive and can replace a running job when a shorter remaining job arrives. RR rotates runnable jobs using a quantum.

SJF requires knowledge or estimation of burst lengths. SRTF can starve long jobs under continuous short arrivals; RR trades waiting time and overhead for responsiveness.

**Interview takeaway:** State arrival times, tie-breaking and quantum before computing scheduling metrics. SJF and SRTF differ when new jobs arrive during execution.

### How does the Linux scheduler work (CFS and EEVDF)? {H}
Linux has multiple scheduler classes for deadline, real-time, normal fair and other policies. The normal fair scheduler has evolved from the classic CFS selection model toward EEVDF (Earliest Eligible Virtual Deadline First) in modern kernels.

#### 1. Classic CFS idea

CFS tracks weighted virtual runtime. Tasks with less accumulated virtual runtime are favored so that CPU service approaches their weighted share. Nice values influence weights rather than acting like strict real-time priorities.

#### 2. EEVDF idea

EEVDF uses virtual service accounting and eligibility based on lag relative to a task's ideal share. Among eligible tasks, it selects according to virtual deadlines. This helps balance fairness and latency for tasks with different service requests.

```text
Runnable fair tasks
    -> virtual service / lag accounting
    -> determine eligible tasks
    -> choose earliest eligible virtual deadline
```

The implementation has evolved since EEVDF entered the fair scheduler in Linux 6.6; exact data structures and heuristics depend on the kernel version.

#### 3. SMP

Each CPU has scheduling state, with load balancing, affinity and wakeup placement influencing where tasks run. Higher scheduling classes can take precedence over fair tasks.

**Interview takeaway:** CFS and EEVDF are fair-scheduling concepts, not strict deadline guarantees. Distinguish virtual deadlines in the fair scheduler from SCHED_DEADLINE's real-time scheduling interface.

### What is the difference between SCHED_FIFO, SCHED_RR and SCHED_DEADLINE in Linux? {M}
Linux provides real-time scheduling policies for workloads needing different execution guarantees or priority behavior.

| Policy | Selection behavior |
|---|---|
| SCHED_FIFO | Highest-priority runnable RT task; no ordinary time slice among equals |
| SCHED_RR | Similar fixed-priority rules, with round-robin quantum among equals |
| SCHED_DEADLINE | Deadline-based scheduling with runtime budget and admission control |

#### 1. FIFO versus RR

A FIFO task continues until it blocks, yields, is preempted by higher-priority work or is otherwise constrained by kernel policy. RR rotates equal-priority runnable tasks at quantum expiration.

#### 2. Deadline parameters

SCHED_DEADLINE uses runtime, deadline and period parameters. For example, a task may request a runtime budget of 2 ms in every 10 ms period, with a 10 ms relative deadline. The kernel enforces its budget and applies admission rules.

#### 3. Practical constraints

Setting these policies may require privileges or resource limits. An uncontrolled high-priority task can starve ordinary tasks; kernel throttling and other system constraints may affect behavior.

**Interview takeaway:** FIFO/RR are priority-based RT policies; DEADLINE uses explicit timing budgets and deadline scheduling. A policy alone does not prove end-to-end real-time correctness.

### What is processor affinity, and when should you control it? {M}
Processor affinity restricts the CPUs on which a task is eligible to run. It can improve cache locality or help isolate latency-sensitive workloads.

#### 1. Linux example

```c
#define _GNU_SOURCE
#include <sched.h>

cpu_set_t set;
CPU_ZERO(&set);
CPU_SET(2, &set);

if (sched_setaffinity(0, sizeof set, &set) < 0) {
    // Handle error: CPU may not be available/allowed.
}
```

PID 0 applies to the calling thread. CPU numbering and permitted masks depend on the system and cgroup/cpuset configuration.

#### 2. Command-line example

```sh
taskset -c 2 ./app
```

#### 3. When useful

Pin a periodic control task to a selected CPU, keep a producer/consumer close to shared cache, or separate workloads when testing latency. IRQ affinity is a separate control.

#### 4. Trade-offs

Pinning may reduce load-balancing flexibility and overload one CPU. Isolation also requires considering IRQs, kernel housekeeping and shared hardware contention.

**Interview takeaway:** Affinity restricts placement; it does not reserve a CPU exclusively or guarantee latency. Measure whether pinning improves the actual workload.

### What are the ways a CPU can communicate with an I/O device (polling, interrupts, DMA)? {E}
The CPU can communicate with peripherals through polling, interrupts or DMA, depending on the device and workload.

| Mechanism | CPU role | Example |
|---|---|---|
| Polling | Repeatedly read status | Wait for UART TX readiness |
| Interrupt | Service hardware notification | Handle incoming GPIO event |
| DMA | Configure transfer and handle completion | Receive a block of audio samples |

#### 1. Data flow

```text
Polling: CPU -> read device status -> repeat
Interrupt: device -> interrupt controller -> CPU ISR
DMA: device <--> DMA engine / interconnect <--> memory
     CPU configures and receives completion
```

#### 2. Linux use

Drivers map registers using MMIO APIs, register IRQ handlers and use DMA mapping APIs. For high-rate networking, a hybrid interrupt/polling mechanism such as NAPI can reduce per-packet interrupt overhead.

#### 3. Trade-offs

Polling wastes cycles during long waits but can be simple and predictable for short bounded waits. Interrupts reduce idle checking but add scheduling/service overhead. DMA improves bulk transfer efficiency but adds mapping and ownership requirements.

**Interview takeaway:** Choose based on transfer size, latency, event frequency and CPU overhead. DMA does not eliminate synchronization or error handling.

### What is a system call and how does it work? {M}
A system call is a controlled interface through which a userspace program requests a kernel service, such as reading a file, mapping memory or creating a process.

#### 1. ARM64 Linux example

```asm
MOV X8, #172 // Linux AArch64 getpid syscall
SVC #0
// X0 contains the return value
```

The AArch64 Linux syscall ABI uses X8 for the syscall number and X0–X5 for up to six arguments. Applications normally call a libc wrapper rather than writing assembly.

#### 2. Execution flow

```text
User function -> syscall ABI -> SVC exception
    -> kernel entry saves state
    -> syscall dispatch and argument validation
    -> subsystem operation
    -> return result, restore state, ERET
```

On a normal non-VHE arrangement, SVC from EL0 enters the kernel at EL1. Host virtualization arrangements can differ.

#### 3. Error handling

Raw Linux syscall errors commonly use negative errno values. libc wrappers typically translate these to -1 and set errno, according to the function's interface.

**Interview takeaway:** A syscall crosses a privilege boundary through an architecture-defined exception. It is not an ordinary C function call into arbitrary kernel code.

### What is thrashing? {E}
Thrashing occurs when a system spends excessive time reclaiming and faulting memory pages instead of doing useful work, often because active working sets exceed available memory.

#### 1. Example

Several processes repeatedly access more memory than the system can keep resident. The kernel evicts pages to make space; those pages are needed again shortly, causing additional faults and reclaim or storage I/O.

```text
Fault -> reclaim/evict -> load/allocate page -> reuse evicted page
                    repeated under memory pressure
```

#### 2. Symptoms

High page-fault/reclaim activity, increased I/O where swap or file-backed pages are involved, memory pressure and poor application response. CPU usage alone may not reveal the cause.

#### 3. Linux diagnosis

```sh
vmstat 1
cat /proc/pressure/memory
```

Inspect swap activity, working-set behavior and memory limits where supported.

#### 4. Mitigation

Reduce active working sets or concurrency, fix memory leaks, improve memory locality, adjust appropriate memory limits and provision adequate RAM. Adding swap can help some workloads but does not guarantee good latency.

**Interview takeaway:** Thrashing is a working-set and memory-pressure problem, not just one page fault. Identify repeated reclaim/refault behavior before tuning.

### Walk through what happens when malloc(4 KB) is called on ARM64 Linux. {M}
Calling malloc(4096) on ARM64 Linux returns a userspace allocation if successful. It does not necessarily cause an immediate system call or allocate a fresh 4 KiB physical page.

#### 1. Allocator

The C library allocator first checks existing free blocks and caches. If it needs additional virtual memory, it may use brk or mmap according to its implementation and configuration.

#### 2. Virtual memory

The kernel establishes a virtual memory range with suitable permissions. Physical backing may be deferred until a page is accessed.

#### 3. First touch

```c
unsigned char *p = malloc(4096);
if (p) {
    p[0] = 42;
    free(p);
}
```

If the accessed page is not yet backed, a write may generate a demand fault. The kernel allocates or otherwise establishes a writable physical page, updates translation state and resumes the instruction.

#### 4. Subsequent access

The MMU/TLB translates the virtual address; the data can be served by caches or memory. Free returns the allocation to the allocator, which may retain the virtual mapping for reuse.

#### 5. Caveats

A 4096-byte request does not guarantee page alignment, exactly one page, a syscall or immediate physical commitment. Allocator metadata and actual kernel page size affect the result.

**Interview takeaway:** malloc manages userspace allocation, while Linux manages virtual mappings and physical backing. Do not confuse allocated virtual size with resident memory.

### What is a memory barrier, and why is it needed on ARM? {M}
A memory barrier constrains ordering or completion of memory operations. Arm permits weak ordering of normal memory accesses, so a producer and consumer cannot assume every store becomes visible in source order.

#### 1. Example without ordering

A producer writes data=100 and then flag=1. A consumer observes flag=1 and reads data. Without synchronization, it may not observe the intended payload; in ordinary threaded C, a data race is also undefined.

#### 2. Linux kernel publication

```c
// Producer
WRITE_ONCE(data, 100);
smp_store_release(&flag, 1);

// Consumer
if (smp_load_acquire(&flag) == 1)
    value = READ_ONCE(data);
```

If the acquire reads the release in this one-time publication protocol, the ordering ensures the associated data is available to the consumer.

#### 3. ARM barrier instructions

| Instruction | Purpose |
|---|---|
| DMB | Orders specified memory accesses in the relevant scope |
| DSB | Requires specified operations to complete before proceeding as defined |
| ISB | Synchronizes subsequent instruction execution after context changes |

A compiler barrier does not emit a hardware fence. Cache maintenance and DMA ownership may require additional APIs.

**Interview takeaway:** Coherency is not ordering, and volatile is not synchronization. Use acquire/release, locks or documented barrier APIs appropriate to the observer and memory type.

### What is a Linux process? {M}

A **Linux process** is a running instance of a program. The executable on disk contains instructions. When you launch it, Linux gives the process an ID (PID), a virtual address space and resources such as open file descriptors.

For example, a temperature logger can use one thread to read a sensor and another to write samples to a file.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Temperature logger  ·  PID 4200. Shared code, heap, globals and open files. Sensor thread , Writer thread. Stack A + registers, Stack B + registers"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="34">Temperature logger  ·  PID 4200</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Shared code, heap, globals and open files</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Sensor thread </text><rect x="305" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="138">Writer thread</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="190">Stack A + registers</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="190">Stack B + registers</text></g></svg></div>

Linux schedules each thread independently. Each has its own stack and register state, so the writer can resume where it paused. Both threads can access the same sample queue in the heap, so they need to coordinate access to it.

### What is a thread? {M}

A **thread** is a sequence of instructions the OS can schedule independently. Its program counter records where execution continues, its stack holds active function calls, and its registers hold working values. Threads in one process share code, globals and heap memory.

Imagine a single-core data logger. Its sensor thread blocks while waiting for a sample. The scheduler can now run the display thread.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="One CPU core  ·  time →. Read sensor, Draw display, Use sample. Running, Waiting for I, O, Ready → runs"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">One CPU core  ·  time →</text><rect x="5" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="100" y="86">Read sensor</text><rect x="205" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Draw display</text><rect x="405" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="500" y="86">Use sample</text><rect x="5" y="109" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="75" y="138">Running</text><rect x="155" y="109" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="225" y="138">Waiting for I</text><rect x="305" y="109" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="375" y="138">O</text><rect x="455" y="109" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="525" y="138">Ready → runs</text></g></svg></div>

The bottom row tracks the sensor thread. When the sample arrives, that thread becomes **ready**. It resumes only when the scheduler selects it. This is how two threads can make progress even on one core.

### What is the difference between fork() and clone()? {M}

`fork()` creates a child process with its own virtual address space. Linux normally uses **copy-on-write** for private writable pages. Parent and child initially share physical pages, and a write can trigger a private copy.

Linux `clone()` lets the caller choose which resources to share. `CLONE_VM` shares the address space and `CLONE_FILES` shares the file descriptor table.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Private variable x starts at 5. fork(), clone with CLONE_VM. Child writes x = 9, Child writes x = 9. Parent reads 5, Parent reads 9"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Private variable x starts at 5</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">fork()</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">clone with CLONE_VM</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Child writes x = 9</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="138">Child writes x = 9</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="190">Parent reads 5</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="190">Parent reads 9</text></g></svg></div>

Here the parent waits for the child to finish before reading `x`. Sharing memory alone does not put both tasks in the same thread group. That requires `CLONE_THREAD` and its prerequisite flags.

### What do wait() and exit() do? {M}

`exit(7)` ends the calling process normally with status 7. The C library runs registered exit handlers and flushes standard I/O streams. Linux releases most process resources but normally keeps a small record so the parent can collect the result.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="Child calls exit(7)  →  execution stops. Zombie  ·  PID and termination status retained. Parent calls wait(&amp;status)  →  child reaped"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Child calls exit(7)  →  execution stops</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="86">Zombie  ·  PID and termination status retained</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">Parent calls wait(&amp;status)  →  child reaped</text></g></svg></div>

`wait(&status)` blocks if there are children but none has terminated yet. On success it returns the reaped child’s PID. The parent checks `WIFEXITED(status)` before using `WEXITSTATUS(status)` to recover **7**. The raw `status` also encodes how the child terminated.

### What is copy-on-write? {M}

**Copy-on-write (COW)** delays copying data until a process tries to modify it. After `fork()`, Linux can map a private writable page into both processes and mark the page table entries read-only. Reads still work normally.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="After fork  ·  both mappings point to frame A. Parent → A (42), Child → A (42). Child writes 99  →  page fault  →  copy. Parent → A (42), Child → B (99)"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">After fork  ·  both mappings point to frame A</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">Parent → A (42)</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">Child → A (42)</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="138">Child writes 99  →  page fault  →  copy</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="190">Parent → A (42)</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="190">Child → B (99)</text></g></svg></div>

If the page is still shared, the kernel copies it into a new frame, updates the writer’s mapping and retries the instruction. The parent still sees **42**. If the child immediately calls `exec()` instead, pages it never modified need no private copy.

### What are Linux scheduling classes? {M}

A **scheduling class** is a set of kernel rules for choosing the next runnable task. A scheduling policy such as `SCHED_RR` selects how a task is handled within that framework. On each CPU, the kernel considers higher classes first.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 262" style="display:block;width:100%;height:auto" role="img" aria-label="Selected classes  ·  highest first ↓. Deadline  ·  SCHED_DEADLINE. Real-time  ·  SCHED_FIFO and SCHED_RR. Fair  ·  ordinary SCHED_OTHER tasks. Idle  ·  per-CPU idle task"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Selected classes  ·  highest first ↓</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Deadline  ·  SCHED_DEADLINE</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">Real-time  ·  SCHED_FIFO and SCHED_RR</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">Fair  ·  ordinary SCHED_OTHER tasks</text><rect x="5" y="213" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="242">Idle  ·  per-CPU idle task</text></g></svg></div>

For example, an eligible real-time audio thread can preempt a normal compilation job. When the audio thread blocks, the compiler can run again. **`SCHED_IDLE`** is a very low priority policy in the fair class. The CPU’s idle task runs when no other work is eligible.

### What are nice values? {M}

A **nice value** controls the relative CPU weight of a normal Linux task. It ranges from **−20 to +19**. A lower number gives the task more weight when tasks compete for CPU time. The default is usually 0.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Two busy tasks  ·  one CPU  ·  same group. A  ·  nice 0, B  ·  nice +5. Weight 1024, Weight 335. A, A, A, B"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Two busy tasks  ·  one CPU  ·  same group</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">A  ·  nice 0</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">B  ·  nice +5</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Weight 1024</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="138">Weight 335</text><rect x="5" y="161" width="140" height="44" rx="7" fill="#b4f1df"/><text x="75" y="190">A</text><rect x="155" y="161" width="140" height="44" rx="7" fill="#b4f1df"/><text x="225" y="190">A</text><rect x="305" y="161" width="140" height="44" rx="7" fill="#b4f1df"/><text x="375" y="190">A</text><rect x="455" y="161" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="525" y="190">B</text></g></svg></div>

Over time A receives roughly `1024 ÷ (1024 + 335) ≈ 75%` of the CPU and B receives about 25%. The four blocks represent shares, not fixed time slices. If A sleeps, B can use the entire CPU.

### What is starvation? {M}

**Starvation** occurs when a task waits indefinitely for CPU time or another resource because other tasks repeatedly get it first. The system can look busy and healthy while that task makes no progress.

Suppose a single-core scheduler always picks the highest-priority ready task. A low-priority logger is ready, but high-priority work never runs out.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="CPU dispatches  →. High A, High B, High A, High B. Logger waits, Waits, Waits, Waits"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">CPU dispatches  →</text><rect x="5" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="75" y="86">High A</text><rect x="155" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="225" y="86">High B</text><rect x="305" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="375" y="86">High A</text><rect x="455" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="525" y="86">High B</text><rect x="5" y="109" width="140" height="44" rx="7" fill="#b4f1df"/><text x="75" y="138">Logger waits</text><rect x="155" y="109" width="140" height="44" rx="7" fill="#b4f1df"/><text x="225" y="138">Waits</text><rect x="305" y="109" width="140" height="44" rx="7" fill="#b4f1df"/><text x="375" y="138">Waits</text><rect x="455" y="109" width="140" height="44" rx="7" fill="#b4f1df"/><text x="525" y="138">Waits</text></g></svg></div>

If the high-priority tasks block, the logger gets a chance to run. A scheduler can also use **aging**, gradually raising a waiting task’s priority, or reserve a time budget for background work.

### What is priority inversion? {M}

**Priority inversion** happens when a high-priority task depends on a lower-priority task to release a resource. Imagine three tasks on one core. Low locks a mutex protecting an SPI bus. High wakes up, requests that mutex and blocks. Medium now preempts Low, delaying High even though Medium never uses SPI.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 262" style="display:block;width:100%;height:auto" role="img" aria-label="Low holds SPI mutex  →  High blocks. Without priority inheritance. Medium runs, Low unlocks, High runs. With priority inheritance. Low boosted, High runs, Medium runs"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Low holds SPI mutex  →  High blocks</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Without priority inheritance</text><rect x="5" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="138">Medium runs</text><rect x="205" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">Low unlocks</text><rect x="405" y="109" width="190" height="44" rx="7" fill="#b4f1df"/><text x="500" y="138">High runs</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="190">With priority inheritance</text><rect x="5" y="213" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="242">Low boosted</text><rect x="205" y="213" width="190" height="44" rx="7" fill="#b4f1df"/><text x="300" y="242">High runs</text><rect x="405" y="213" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="242">Medium runs</text></g></svg></div>

With **priority inheritance**, Low temporarily inherits High’s priority while High waits. Low can finish the critical section and release the mutex before Medium runs. High still waits for the SPI operation itself.

### What is priority inheritance? {M}

**Priority inheritance** lets a mutex owner temporarily run at the priority of its highest-priority waiter if that priority is higher. This keeps unrelated work from delaying the owner while a more urgent task waits.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Example  ·  larger number means higher priority. Low locks mutex, Effective priority 2. High (9) blocks, Owner boosted to 9. Owner unlocks, Back to 2"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Example  ·  larger number means higher priority</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">Low locks mutex</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">Effective priority 2</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">High (9) blocks</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="138">Owner boosted to 9</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="190">Owner unlocks</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="190">Back to 2</text></g></svg></div>

A medium-priority task at level 5 can normally preempt the owner at level 2. During the boost it cannot. After unlocking, the OS recalculates the owner’s priority, taking any other inherited boosts into account. The mutex must support this protocol.

### What is the difference between virtual and physical addresses? {M}

A **virtual address** is the address a program uses in a load or store. A **physical address** identifies a location in the system memory map, such as RAM or a device register. With paging enabled, the MMU uses the active address space’s mappings to translate between them.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 262" style="display:block;width:100%;height:auto" role="img" aria-label="Virtual address  ·  0x00401234. Page 0x00401, Offset 0x234. ↓  MMU translation  ·  4 KiB pages  ↓. Frame 0x8A002, Offset 0x234. Physical address  ·  0x8A002234"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Virtual address  ·  0x00401234</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">Page 0x00401</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="86">Offset 0x234</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">↓  MMU translation  ·  4 KiB pages  ↓</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="190">Frame 0x8A002</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="190">Offset 0x234</text><rect x="5" y="213" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="242">Physical address  ·  0x8A002234</text></g></svg></div>

A 4 KiB page contains 4096 bytes, so the lowest 12 bits select the byte within it. Only the page number changes. Another process can use the same virtual address and reach a different physical frame.

### What is a page and a page frame? {M}

A **page** is a block of virtual memory. A **page frame** is a block of physical RAM that can hold a page. For a 4 KiB mapping, both span 4096 bytes. A page table entry tells the MMU which frame backs a resident page.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 262" style="display:block;width:100%;height:auto" role="img" aria-label="Virtual pages  ·  consecutive. Page 0, Page 1, Page 2. ↓, ↓, ↓. Frame 8, Frame 21, Frame 3. RAM frames  ·  scattered"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Virtual pages  ·  consecutive</text><rect x="5" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="86">Page 0</text><rect x="205" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Page 1</text><rect x="405" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="86">Page 2</text><rect x="5" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="138">↓</text><rect x="205" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">↓</text><rect x="405" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="138">↓</text><rect x="5" y="161" width="190" height="44" rx="7" fill="#b4f1df"/><text x="100" y="190">Frame 8</text><rect x="205" y="161" width="190" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">Frame 21</text><rect x="405" y="161" width="190" height="44" rx="7" fill="#b4f1df"/><text x="500" y="190">Frame 3</text><rect x="5" y="213" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="242">RAM frames  ·  scattered</text></g></svg></div>

A 12 KiB page-aligned array can occupy these three virtual pages. Accessing byte offset 4096 takes the CPU to the first byte of frame 21. The program sees a continuous array even though the frames are far apart in RAM.

### What is a page table entry (PTE)? {M}

A **page table entry (PTE)** is a record in a page table. A valid leaf entry typically identifies a physical frame and describes which accesses are allowed. During a page table walk, the MMU uses the virtual page number to locate the entry.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="Example leaf PTE  ·  simplified fields. Valid = 1, Frame 0x35, Read only. Read → allowed, Write → fault"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Example leaf PTE  ·  simplified fields</text><rect x="5" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="86">Valid = 1</text><rect x="205" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="300" y="86">Frame 0x35</text><rect x="405" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="86">Read only</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Read → allowed</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="138">Write → fault</text></g></svg></div>

A read at offset `0x120` in this 4 KiB page accesses physical address `0x35120`. A write triggers a protection fault. The kernel checks whether it can resolve the fault, for example by copying a shared page. Exact flag positions and access or dirty tracking depend on the architecture.

### What is a page directory? {M}

A **page directory** is an upper level of a multi-level page table. Each entry covers a range of virtual addresses. It can point to a lower-level table, mark the range as unmapped or, on supported hardware, map a large page directly.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="32-bit example  ·  4 KiB pages. Directory 10 bits, Table 10 bits, Offset 12 bits. Directory[2]  →  table B  →  B[5]  →  frame 9. Frame 9 + unchanged byte offset"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">32-bit example  ·  4 KiB pages</text><rect x="5" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="86">Directory 10 bits</text><rect x="205" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Table 10 bits</text><rect x="405" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="500" y="86">Offset 12 bits</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">Directory[2]  →  table B  →  B[5]  →  frame 9</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">Frame 9 + unchanged byte offset</text></g></svg></div>

Here each lower table has `2¹⁰ = 1024` entries, covering **4 MiB**. If a process uses none of that range, the OS can leave the directory entry empty and save the memory needed for the entire lower table.

### What is the difference between minor and major page faults? {M}

A **minor page fault** can be resolved without reading the page from storage. A **major page fault** requires I/O to bring the page into memory. Both can occur during a perfectly valid memory access.

Suppose a program reads a file through `mmap()` and the required page has no entry in its page table yet.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="First access  →  page fault  →  kernel checks cache. Page already in RAM, Page on storage. Install mapping, Read page, then map. Minor fault, Major fault"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">First access  →  page fault  →  kernel checks cache</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">Page already in RAM</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">Page on storage</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Install mapping</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="138">Read page, then map</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="190">Minor fault</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="190">Major fault</text></g></svg></div>

In both cases the CPU retries the instruction once the mapping is ready. A major fault can add substantial latency because the thread may sleep waiting for I/O. An invalid access can instead result in a signal such as `SIGSEGV` or `SIGBUS`.

### What is the difference between a page fault and a segmentation fault? {M}

A **page fault** is a CPU exception raised when a memory access cannot proceed with the current translation or permissions. A **segmentation fault** usually means Linux delivered `SIGSEGV` to the process because the access was invalid.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="User-mode memory access  →  page fault. Kernel checks the address and requested access. Valid first write, Unmapped address. Allocate page → retry, Deliver SIGSEGV"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">User-mode memory access  →  page fault</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Kernel checks the address and requested access</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Valid first write</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="138">Unmapped address</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="190">Allocate page → retry</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="190">Deliver SIGSEGV</text></g></svg></div>

For example, the first write to a fresh anonymous mapping may simply require a zero-filled page. The program continues without seeing the fault. Dereferencing an unmapped null pointer typically triggers `SIGSEGV`, whose default action terminates the process.

### What is NUMA? {M}

**NUMA (Non-Uniform Memory Access)** is a hardware design in which memory access time depends on the CPU running the code and the location of the memory. Each node typically groups CPUs with nearby RAM. CPUs can also access RAM attached to other nodes.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Node 0, Node 1. CPU 0 → local RAM, CPU 1 → local RAM. CPU 0  →  interconnect  →  Node 1 RAM. Remote access adds a hop"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="34">Node 0</text><rect x="305" y="5" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="34">Node 1</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="86">CPU 0 → local RAM</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">CPU 1 → local RAM</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">CPU 0  →  interconnect  →  Node 1 RAM</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">Remote access adds a hop</text></g></svg></div>

For example, a thread on node 0 may repeatedly scan a buffer allocated on node 1. Remote reads can increase latency and consume interconnect bandwidth. Keeping the worker and its frequently used pages on the same node can improve performance.

### What is NUMA versus UMA? {M}

In **UMA (Uniform Memory Access)**, CPUs have roughly the same baseline latency to main memory. In **NUMA**, CPUs share an address space but access costs depend on which node holds a page. Compare two CPUs reading the same location after a cache miss.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 262" style="display:block;width:100%;height:auto" role="img" aria-label="UMA  ·  shared RAM. CPU A → RAM, CPU B → RAM. Similar latency, Similar latency. NUMA  ·  page in node A RAM. CPU A → local RAM, CPU B → remote RAM"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">UMA  ·  shared RAM</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">CPU A → RAM</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">CPU B → RAM</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="138">Similar latency</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="138">Similar latency</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="190">NUMA  ·  page in node A RAM</text><rect x="5" y="213" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="242">CPU A → local RAM</text><rect x="305" y="213" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="242">CPU B → remote RAM</text></g></svg></div>

Moving a worker from CPU A to CPU B on a NUMA system can slow it down if its data stays on node A. This is why thread placement and memory placement are often tuned together. Cache hits and contention affect timing on both designs.

### What is NUMA first-touch allocation? {M}

**First touch** means the location of a new physical page is usually decided when a thread first accesses it in a way that requires allocation. For fresh anonymous memory under Linux’s default local policy, the first write typically places the page near the CPU making that write.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="One virtual buffer  ·  two page-aligned halves. Worker A on node 0, Worker B on node 1. Writes first half, Writes second half. Pages on node 0, Pages on node 1"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">One virtual buffer  ·  two page-aligned halves</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">Worker A on node 0</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">Worker B on node 1</text><rect x="5" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="138">Writes first half</text><rect x="305" y="109" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="138">Writes second half</text><rect x="5" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="150" y="190">Pages on node 0</text><rect x="305" y="161" width="290" height="44" rx="7" fill="#b4f1df"/><text x="450" y="190">Pages on node 1</text></g></svg></div>

If one thread on node 0 initializes the entire buffer, worker B may later read remote memory. Letting each worker initialize its own pages can improve locality. A read alone may use a shared zero page. Explicit policies and available RAM can change placement.

### What is NUMA-aware scheduling? {M}

**NUMA-aware scheduling** considers where a task’s frequently accessed pages reside when choosing a CPU. The goal is to reduce remote memory traffic while keeping CPUs productively occupied.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Before  ·  frequent remote reads. Worker on node 0, Buffer on node 1. ↓  Move worker if node 1 has spare CPU time  ↓. Node 1  ·  worker → local buffer"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Before  ·  frequent remote reads</text><rect x="5" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="150" y="86">Worker on node 0</text><rect x="305" y="57" width="290" height="44" rx="7" fill="#e1ebfc"/><text x="450" y="86">Buffer on node 1</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">↓  Move worker if node 1 has spare CPU time  ↓</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">Node 1  ·  worker → local buffer</text></g></svg></div>

With automatic NUMA balancing enabled, Linux samples memory accesses using special page faults. It can move the task closer to its data or migrate pages toward the task. Moving a large buffer costs time, so a short-lived worker may gain little from migration.

### What is a binary semaphore? {M}

A **binary semaphore** stores at most one available token. A task that takes it consumes the token. If the count is zero, a blocking take waits until another context gives the semaphore.

For example, initialize a DMA completion semaphore to zero. The worker starts a transfer and waits. The interrupt handler uses the RTOS’s ISR-safe give operation.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="Worker waits  ·  count 0. DMA completes  →  ISR gives one token. Worker takes token  →  processes the buffer"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Worker waits  ·  count 0</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">DMA completes  →  ISR gives one token</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="138">Worker takes token  →  processes the buffer</text></g></svg></div>

A semaphore has no required owner, so the ISR can signal a task that was already waiting. If two events arrive before anyone takes the available token, a binary semaphore cannot preserve both. Use a counting semaphore or queue when every event matters.

### What is a reader-writer lock? {M}

A **reader-writer lock** has two modes. A read lock allows multiple readers to inspect the same data concurrently. A write lock gives one writer exclusive access until it releases the lock.

Imagine two tasks reading a calibration table when a third task requests a write lock to update it.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Time →, Both reading, One reading, Update. Reader A, Reading, Done, —. Reader B, Reading, Reading, Done. Writer, Waiting, Waiting, Writing"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="75" y="34">Time →</text><rect x="155" y="5" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="225" y="34">Both reading</text><rect x="305" y="5" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="375" y="34">One reading</text><rect x="455" y="5" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="525" y="34">Update</text><rect x="5" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="75" y="86">Reader A</text><rect x="155" y="57" width="140" height="44" rx="7" fill="#b4f1df"/><text x="225" y="86">Reading</text><rect x="305" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="375" y="86">Done</text><rect x="455" y="57" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="525" y="86">—</text><rect x="5" y="109" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="75" y="138">Reader B</text><rect x="155" y="109" width="140" height="44" rx="7" fill="#b4f1df"/><text x="225" y="138">Reading</text><rect x="305" y="109" width="140" height="44" rx="7" fill="#b4f1df"/><text x="375" y="138">Reading</text><rect x="455" y="109" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="525" y="138">Done</text><rect x="5" y="161" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="75" y="190">Writer</text><rect x="155" y="161" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="225" y="190">Waiting</text><rect x="305" y="161" width="140" height="44" rx="7" fill="#e1ebfc"/><text x="375" y="190">Waiting</text><rect x="455" y="161" width="140" height="44" rx="7" fill="#b4f1df"/><text x="525" y="190">Writing</text></g></svg></div>

The writer must wait for **both** readers to release their locks. This works well for long, frequent reads and occasional updates. If new readers can continually bypass a waiting writer, the writer may starve.

### What is compare-and-swap (CAS)? {M}

**Compare-and-swap (CAS)** compares a memory location with an expected value and, if they match, replaces it with a desired value. The comparison and conditional update happen as one atomic operation.

Suppose two threads read a counter at 5 and both want to increment it.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Both expect 5 and propose 6. A succeeds  ·  5 → 6. B expects 5, finds 6  →  no write. B retries with expected 6  ·  6 → 7"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Both expect 5 and propose 6</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="86">A succeeds  ·  5 → 6</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">B expects 5, finds 6  →  no write</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">B retries with expected 6  ·  6 → 7</text></g></svg></div>

B must recompute the desired value from the latest counter before retrying. This prevents a lost increment. In C, `atomic_compare_exchange_strong()` updates the expected variable with the observed value on failure.

### What is lock-free programming? {M}

A **lock-free algorithm** guarantees system-wide progress. As threads keep taking steps, some operation completes even if another thread is paused indefinitely. An individual thread may still retry many times.

Consider a counter increment implemented with a loop around a lock-free compare-and-swap operation.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="Round 1, Round 2, Round 3. A  ·  0 → 1, B  ·  1 → 2, A  ·  2 → 3. C retries, C retries, C retries"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="34">Round 1</text><rect x="205" y="5" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Round 2</text><rect x="405" y="5" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="34">Round 3</text><rect x="5" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="100" y="86">A  ·  0 → 1</text><rect x="205" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="300" y="86">B  ·  1 → 2</text><rect x="405" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="500" y="86">A  ·  2 → 3</text><rect x="5" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="138">C retries</text><rect x="205" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">C retries</text><rect x="405" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="138">C retries</text></g></svg></div>

Every failed comparison by C in this example means another thread changed the counter. The system advances, but C could starve. A **wait-free** algorithm gives each operation a bound on its own steps to completion.

### What is a compiler barrier versus a CPU memory barrier? {M}

A **compiler barrier** restricts how the compiler moves memory accesses during optimization. For example, GCC’s `asm volatile("" ::: "memory")` acts as a compiler memory barrier and emits no CPU instruction.

A **CPU memory barrier** orders specified memory accesses as observed by hardware. On Arm, `DMB ISH` orders relevant accesses in the inner shareable domain.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 262" style="display:block;width:100%;height:auto" role="img" aria-label="Source code  ·  write data, then publish ready. ↓  Compiler barrier constrains optimization  ↓. Machine instructions. ↓  CPU barrier orders hardware accesses  ↓. Other cores observe the required ordering"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Source code  ·  write data, then publish ready</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">↓  Compiler barrier constrains optimization  ↓</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">Machine instructions</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="190">↓  CPU barrier orders hardware accesses  ↓</text><rect x="5" y="213" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="242">Other cores observe the required ordering</text></g></svg></div>

For a Linux kernel producer and consumer, use `smp_store_release()` to publish the ready flag and `smp_load_acquire()` to check it. When the consumer observes the published value, it can safely read the preceding data, assuming the producer leaves it unchanged.

### Why can spinlocks be inefficient in user space? {M}

A **spinlock** makes a waiting thread repeatedly check whether the lock is free. Those checks consume CPU time. In user space, the scheduler can preempt the lock owner at any point, even in the middle of a tiny critical section.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 158" style="display:block;width:100%;height:auto" role="img" aria-label="One CPU core  ·  time →. A locks, B spins, A unlocks. A running, A preempted, A resumes"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">One CPU core  ·  time →</text><rect x="5" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="86">A locks</text><rect x="205" y="57" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">B spins</text><rect x="405" y="57" width="190" height="44" rx="7" fill="#b4f1df"/><text x="500" y="86">A unlocks</text><rect x="5" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="100" y="138">A running</text><rect x="205" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">A preempted</text><rect x="405" y="109" width="190" height="44" rx="7" fill="#e1ebfc"/><text x="500" y="138">A resumes</text></g></svg></div>

While B uses the only core to spin, A cannot run to release the lock. A blocking mutex lets B sleep so the scheduler can run A. Spinning can still be worthwhile when the owner is running on another core and the expected wait is shorter than the cost of sleeping and waking.

### Which IPC mechanism is fastest? {M}

**Shared memory** often provides high throughput for large transfers because both processes can access the same physical pages. For a camera frame, the producer can fill a shared buffer and send the consumer only the buffer index.

<div style="max-width:600px;margin:1em auto"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 210" style="display:block;width:100%;height:auto" role="img" aria-label="Typical pipe with read and write. Producer → kernel buffer → consumer. Shared memory. Producer writes → same pages ← consumer reads"><g font-family="sans-serif" font-size="18" font-weight="600" text-anchor="middle" fill="#122947"><rect x="5" y="5" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="34">Typical pipe with read and write</text><rect x="5" y="57" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="86">Producer → kernel buffer → consumer</text><rect x="5" y="109" width="590" height="44" rx="7" fill="#e1ebfc"/><text x="300" y="138">Shared memory</text><rect x="5" y="161" width="590" height="44" rx="7" fill="#b4f1df"/><text x="300" y="190">Producer writes → same pages ← consumer reads</text></g></svg></div>

The producer must signal when the frame is ready and wait before reusing that buffer. For a tiny command, a pipe or Unix domain socket may be simpler and just as fast. Compare **end-to-end latency and throughput** using realistic message sizes, including synchronization and wakeups.

### Explain mutex, semaphore and spinlock in very brief. {M}

Mutex, semaphore and spinlock are **synchronization mechanisms** used to control concurrent access to shared resources and prevent race conditions.

#### 1. Mutex (Mutual Exclusion)

A mutex allows only one thread to access a shared resource at a time.

If another thread holds the mutex, the requesting thread normally goes to sleep until the mutex becomes available.

```c
mutex_lock(&lock);

shared_data++;

mutex_unlock(&lock);
```

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 145" width="100%" role="img" aria-label="Thread 2 sleeps until thread 1 releases mutex" font-family="system-ui,sans-serif"><text x="5" y="34" text-anchor="start" font-size="14" fill="#334155">Thread 1</text><text x="5" y="90" text-anchor="start" font-size="14" fill="#334155">Thread 2</text><rect x="100" y="10" width="245" height="42" rx="6" fill="#dcfce7" stroke="#16a34a" /><text x="222.5" y="36" text-anchor="middle" font-size="14" fill="#166534">Critical section</text><rect x="130" y="66" width="215" height="42" rx="6" fill="#f1f5f9" stroke="#64748b" stroke-dasharray="4 3"/><text x="237.5" y="92" text-anchor="middle" font-size="14" fill="#334155">Sleeping</text><rect x="345" y="66" width="210" height="42" rx="6" fill="#dcfce7" stroke="#16a34a" /><text x="450" y="92" text-anchor="middle" font-size="14" fill="#166534">Critical section</text><path d="M345 52 V66" stroke="#64748b" stroke-dasharray="3 2"/><text x="345" y="134" text-anchor="middle" font-size="13" fill="#334155">Thread 1 releases mutex</text></svg></figure>

- Has ownership: the thread that acquires it must release it.
- Can sleep.
- Cannot be used in interrupt context.
- Used for protecting shared data and resources in process context.

#### 2. Semaphore

A semaphore maintains a counter representing available resources or permits.

```c
struct semaphore sem;

sema_init(&sem, 3);

down(&sem);

// Access resource

up(&sem);
```

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 155" width="100%" role="img" aria-label="Three semaphore permits are acquired; the fourth thread waits" font-family="system-ui,sans-serif"><rect x="5" y="7" width="178" height="77" rx="6" fill="#dcfce7" stroke="#16a34a"/><text x="94" y="28" text-anchor="middle" font-size="19" fill="#166534">✓</text><text x="94" y="49" text-anchor="middle" font-size="14" fill="#166534">Thread 1</text><text x="94" y="68" text-anchor="middle" font-size="12" fill="#166534">Resource acquired</text><rect x="191" y="7" width="178" height="77" rx="6" fill="#dcfce7" stroke="#16a34a"/><text x="280" y="28" text-anchor="middle" font-size="19" fill="#166534">✓</text><text x="280" y="49" text-anchor="middle" font-size="14" fill="#166534">Thread 2</text><text x="280" y="68" text-anchor="middle" font-size="12" fill="#166534">Resource acquired</text><rect x="377" y="7" width="178" height="77" rx="6" fill="#dcfce7" stroke="#16a34a"/><text x="466" y="28" text-anchor="middle" font-size="19" fill="#166534">✓</text><text x="466" y="49" text-anchor="middle" font-size="14" fill="#166534">Thread 3</text><text x="466" y="68" text-anchor="middle" font-size="12" fill="#166534">Resource acquired</text><rect x="5" y="94" width="550" height="54" rx="6" fill="#f1f5f9" stroke="#64748b"/><text x="280" y="116" text-anchor="middle" font-size="14" fill="#334155">Counter = 0</text><text x="280" y="136" text-anchor="middle" font-size="14" fill="#334155">Thread 4 waits</text></svg></figure>

- `down()` decrements the counter when a permit is available; otherwise, it waits.
- `up()` releases a permit and may wake a waiting thread.
- **Binary semaphore:** Counter initialized to 1.
- **Counting semaphore:** Counter initialized to N.
- Has no ownership requirement.

Used for resource management and synchronization.

#### 3. Spinlock

A spinlock continuously checks whether the lock is available instead of putting the requesting thread to sleep.

```c
spin_lock(&lock);

shared_data++;

spin_unlock(&lock);
```

<figure style="max-width:560px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 145" width="100%" role="img" aria-label="CPU 1 busy waits until CPU 0 releases spinlock" font-family="system-ui,sans-serif"><text x="5" y="34" text-anchor="start" font-size="14" fill="#334155">CPU 0</text><text x="5" y="90" text-anchor="start" font-size="14" fill="#334155">CPU 1</text><rect x="100" y="10" width="245" height="42" rx="6" fill="#dcfce7" stroke="#16a34a" /><text x="222.5" y="36" text-anchor="middle" font-size="14" fill="#166534">Critical section</text><rect x="130" y="66" width="215" height="42" rx="6" fill="#fef3c7" stroke="#d97706" /><text x="237.5" y="92" text-anchor="middle" font-size="14" fill="#92400e">Spinning (busy wait)</text><rect x="345" y="66" width="210" height="42" rx="6" fill="#dcfce7" stroke="#16a34a" /><text x="450" y="92" text-anchor="middle" font-size="14" fill="#166534">Critical section</text><path d="M345 52 V66" stroke="#64748b" stroke-dasharray="3 2"/><text x="345" y="134" text-anchor="middle" font-size="13" fill="#334155">CPU 0 releases lock</text></svg></figure>

At the ARM hardware level, spinlocks can use atomic instructions such as:

```asm
LDAXR   // Exclusive load with acquire semantics
STXR    // Exclusive store
STLR    // Release lock
```

Processors supporting LSE may use other atomic instructions.

- Does not sleep in a conventional non-RT Linux kernel.
- Consumes CPU cycles while waiting.
- Used for very short critical sections.
- Can be used in interrupt context with appropriate IRQ handling.

If the same lock is accessed from process and interrupt contexts:

```c
spin_lock_irqsave(&lock, flags);

shared_data++;

spin_unlock_irqrestore(&lock, flags);
```

#### 4. Mutex vs Semaphore vs Spinlock

| Feature | Mutex | Semaphore | Spinlock |
|---|---|---|---|
| Waiting mechanism | Sleep | Sleep | Busy wait |
| Ownership | Yes | No | Yes |
| Concurrent holders | One | N permits | One |
| CPU usage while waiting | Low | Low | High |
| Interrupt context | No | `up()` only | Yes, with proper IRQ handling |
| Critical section | Longer | Resource-dependent | Very short |
| Can sleep while holding | Yes | Yes | No |
| Main purpose | Mutual exclusion | Resource counting or signaling | Atomic-context protection |

**Interview takeaway:**

- **Mutex:** Sleep until exclusive access becomes available.
- **Semaphore:** Allow up to N threads to access resources.
- **Spinlock:** Keep checking until the lock becomes available.

The spinlock behavior described above applies to conventional non-PREEMPT_RT Linux kernels; `raw_spinlock_t` preserves spinning semantics on PREEMPT_RT kernels as well.

