---
slug: embedded-linux
title: Embedded Linux & Boot
icon: 📦
level: Advanced
order: 9
desc: The full boot flow from boot ROM to U-Boot to start_kernel to init, root filesystems, Yocto and Buildroot, cross-compilation, OTA updates and secure boot.
---
Embedded Linux roles care about the whole system: how the board boots, how the image is built, and how it is updated in the field. Interviewers love "walk me through the boot process" because it shows whether you have actually brought up a board. Each answer starts with the short version, then goes into the detail you would add if the interviewer keeps asking.

### Walk through the complete boot process of an embedded Linux system, from power-on to the login prompt. {M}
Embedded Linux boot proceeds from reset through platform firmware, bootloader, Linux kernel and userspace. Exact stages differ between SoCs.

#### 1. Typical boot sequence

<div style="max-width:650px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 365" width="100%" role="img" aria-label="Boot ROM to firmware, U-Boot, kernel, root filesystem, PID 1 and login">
<rect x="13" y="5" width="314" height="44" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Boot ROM</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">Select boot medium and load initial firmware</text><path d="M170 49 v16 m-4-5 4 5 4-5" stroke="currentColor" fill="none"/><rect x="13" y="65" width="314" height="44" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Early firmware / SPL</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">Initialize required clocks, RAM and security state</text><path d="M170 109 v16 m-4-5 4 5 4-5" stroke="currentColor" fill="none"/><rect x="13" y="125" width="314" height="44" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">U-Boot</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">Load kernel Image, DTB, optional initramfs</text><path d="M170 169 v16 m-4-5 4 5 4-5" stroke="currentColor" fill="none"/><rect x="13" y="185" width="314" height="44" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Linux kernel</text><text x="170" y="217" text-anchor="middle" font-size="10" fill="currentColor">MMU, memory, scheduler, interrupts, drivers</text><path d="M170 229 v16 m-4-5 4 5 4-5" stroke="currentColor" fill="none"/><rect x="13" y="245" width="314" height="44" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="262" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Root filesystem / PID 1</text><text x="170" y="277" text-anchor="middle" font-size="10" fill="currentColor">Mount filesystems and start init</text><path d="M170 289 v16 m-4-5 4 5 4-5" stroke="currentColor" fill="none"/><rect x="13" y="305" width="314" height="44" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="322" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Services / login</text><text x="170" y="337" text-anchor="middle" font-size="10" fill="currentColor">getty, authentication, shell or UI</text></svg></div>

#### 2. Example: Arm application SoC

Boot ROM is immutable on-chip code. It reads the boot source and starts platform firmware. Some systems use SPL in SRAM to initialize DRAM, trusted firmware or a system controller before full U-Boot. Others have different firmware arrangements.

U-Boot loads the Linux image and hardware description, supplies boot arguments and enters the kernel using its boot protocol. Linux initializes memory, interrupts, scheduler, driver subsystems and filesystems.

#### 3. Userspace

The kernel executes the first userspace init program. It starts necessary services, mounts additional filesystems, configures networking and launches a login service or application. Android normally uses its own /init.

**Interview takeaway:** Boot is a dependency chain. Identify the last successful stage before debugging; do not assume every SoC uses SPL or the same trusted-firmware order.

### What happens inside U-Boot from reset until it boots the kernel? {M}
U-Boot initializes the hardware necessary to load and start an operating system. Its startup sequence depends on architecture, build configuration and whether SPL or earlier firmware already initialized the platform.

#### 1. Typical full U-Boot flow

```text
Architecture entry (start.S / CRT code)
    -> establish early stack and required CPU state
    -> board_init_f(): early initialization, relocation planning
    -> relocate code/data when required
    -> board_init_r(): full initialization
    -> main_loop(): autoboot or interactive shell
    -> boot command: load and start OS
```

#### 2. What each stage does

Early code sets up a valid execution environment. board_init_f commonly initializes early devices and calculates relocation addresses; DRAM may already be ready from SPL/firmware or be initialized in the configured early path. Relocation moves U-Boot to its runtime memory area when required.

board_init_r completes driver model, environment, storage, networking and other configured subsystems. The autoboot flow selects a boot configuration and executes the relevant boot command.

#### 3. Typical U-Boot shell

```sh
printenv bootcmd
printenv bootargs
mmc list
```

Inspect actual board configuration and environment; do not assume universal load addresses or command availability.

**Interview takeaway:** U-Boot is already executing on a CPU before board_init_f. Early CPU initialization refines the processor state for the next stage; it does not make a previously inactive CPU start running.

### How does U-Boot pass control to the Linux kernel, and what state must the CPU be in? {H}
U-Boot transfers control to Linux after placing the kernel and required boot data in suitable memory and establishing the architecture-defined entry state.

#### 1. Direct ARM64 device-tree boot

A typical command uses booti for an appropriate ARM64 Image:

```sh
booti ${kernel_addr_r} - ${fdt_addr_r}
```

The environment variables must refer to valid loaded objects. The dash indicates no initrd in this example.

#### 2. Required entry contract

For the ordinary arm64 boot protocol, x0 carries the physical DTB address; x1–x3 are reserved and zero. The MMU must be off at kernel entry, with the required cache maintenance, interrupt masking and supported exception-level state. Other requirements apply to system registers, firmware services and secondary CPUs.

The exact requirements should be checked against the target kernel's arm64 booting documentation. UEFI boot and other architectures have different entry protocols.

#### 3. Transfer flow

```text
Load Image / DTB / optional initramfs
Prepare bootargs and memory reservations
Clean or synchronize caches as required
Quiesce platform state according to boot protocol
Branch to kernel entry address
```

Linux then establishes its own translation environment. U-Boot does not remain an ordinary running process underneath Linux.

**Interview takeaway:** Bootloader-to-kernel handoff is an ABI. Correct addresses alone are insufficient; CPU state, cache visibility, DTB and firmware interfaces must also be valid.

### What does the Linux kernel do from head.S to starting the init process? {H}
Linux initializes itself in stages, from architecture-specific early assembly to generic kernel initialization and finally userspace. Function details change between versions.

#### 1. Representative ARM64 flow

```text
arch/arm64/kernel/head.S
    -> early entry, preserve boot arguments
    -> establish translation and execution environment
    -> start_kernel()
       -> architecture setup, memory management
       -> scheduler, IRQ, timer and core initialization
    -> rest_init()
       -> create init and kthreadd execution contexts
    -> kernel_init()
       -> initialization calls and root filesystem setup
       -> execute userspace init
```

#### 2. Important functions

start_kernel is the central generic initialization entry. Architecture-specific setup discovers CPU and memory information and processes the supplied hardware description. The kernel builds its own mappings and initializes the page allocator, scheduler and interrupts.

Initcalls initialize built-in subsystems and drivers at ordered initialization levels. Probing can continue asynchronously or be deferred. The init path prepares root filesystem access and executes an appropriate init program.

#### 3. When does userspace begin?

The initial init task begins in kernel context and becomes a userspace program when the kernel successfully executes init. PID 1 then handles userspace initialization; it is not the function start_kernel.

**Interview takeaway:** Separate early architecture setup, generic kernel initialization, device initialization and userspace startup. Exact symbols and ordering are version-specific.

### What does the init process (PID 1) do, and what special rules apply to it? {M}
PID 1 is the first userspace process in the initial Linux PID namespace. It initializes userspace, manages service lifecycles and has special responsibilities for orphaned processes.

#### 1. Typical tasks

- Mount required virtual and additional filesystems such as /proc and /sys.
- Start services and device-management components.
- Configure networking and start login services or applications.
- Adopt/reap orphaned descendants when required by namespace and subreaper rules.

#### 2. What is special about PID 1?

Its signal behavior differs from ordinary processes, especially for signals without installed handlers. A namespace's init process also has special lifecycle rules. The loss of the initial namespace's PID 1 is fatal to normal system operation.

#### 3. Example

On a systemd-based distribution, PID 1 starts configured units and tracks dependencies. BusyBox init can use a much smaller configuration. Android init parses its own init configuration and starts platform services.

```sh
ps -p 1 -o pid,comm,args
```

This shows which init program is running on a Linux system.

**Interview takeaway:** The kernel initializes the OS core; PID 1 initializes userspace and manages its process hierarchy. The exact service behavior depends on the init implementation.

### How does a Raspberry Pi boot, and how is it different from a typical SoC? {M}
Raspberry Pi boards use a platform-specific firmware boot chain rather than one universal U-Boot/SPL sequence. The exact boot components depend on the Pi generation and configured boot medium.

#### 1. General sequence

```text
On-chip boot ROM
   -> platform boot firmware / EEPROM bootloader where applicable
   -> select and read boot files
   -> configure platform and load kernel / DTB
   -> Linux kernel
   -> root filesystem and init
```

Older models use boot files and firmware arrangements that differ from newer EEPROM-bootloader-based models. Do not assume filenames or execution order are identical across Pi 3, Pi 4 and Pi 5.

#### 2. Difference from conventional embedded SoC

Many Arm SoCs use a chain such as Boot ROM, SPL, trusted firmware and U-Boot. Raspberry Pi firmware can directly load Linux using its own supported configuration. U-Boot can also be included in selected custom boot flows.

#### 3. Debugging

Identify the board revision and bootloader generation. Check the boot medium, platform-specific boot diagnostics, configuration, kernel/DTB compatibility and root filesystem. Use the board's supported UART diagnostic setup.

**Interview takeaway:** Raspberry Pi boot is a useful example of platform-specific firmware. Describe the general chain, then verify model-specific details instead of applying the same SoC boot sequence everywhere.

### What happens when a user logs in on a Linux terminal? {M}
A Linux terminal login establishes an authenticated user session and starts a shell or another configured program.

#### 1. Typical local-console flow

```text
PID 1 starts getty
       -> display login prompt on tty
       -> login / authentication stack
       -> set user and group credentials
       -> establish environment and session
       -> execute user's shell
```

On many distributions, PAM participates in authentication and session setup. Minimal embedded systems may use a different authentication implementation.

#### 2. Why credentials matter

The login process validates credentials, then establishes the user's UID, GID, supplementary groups, home directory and environment according to system policy. The resulting shell executes with the user's permissions, not automatically root privileges.

#### 3. Related commands

```sh
tty
id
ps -o pid,ppid,tty,comm
```

An SSH login uses a network service and a different session setup path, while a graphical login uses a display manager or equivalent.

**Interview takeaway:** A login prompt is userspace functionality. The kernel provides process, terminal and credential mechanisms; userspace authentication and session software apply the login policy.

### What is a bootloader and why does an embedded Linux system need one? {E}
A bootloader is software that prepares a system to start an operating system or another firmware image. It bridges the platform's reset environment and the next image's entry requirements.

#### 1. Responsibilities

Initialize required hardware, select a boot image, load it into accessible memory, validate/authenticate it when configured, supply hardware description and boot parameters, then transfer control.

#### 2. Example

```text
Boot ROM -> early firmware -> U-Boot -> Linux
```

U-Boot may load Image and DTB from eMMC, SD, SPI flash or network storage. Its command/environment and recovery mechanisms simplify development and maintenance.

#### 3. Does every board need U-Boot?

No. A firmware component, UEFI or a custom loader can perform the required handoff. Some small MCU applications execute directly after reset and do not need a separate application bootloader.

#### 4. Recovery and updates

A bootloader can select an alternate image, enter recovery, enforce secure boot or manage A/B slot metadata. These features depend on the configured design.

**Interview takeaway:** A bootloader is not the OS. It establishes the next image's required environment and starts it; the implementation may be split across several firmware stages.

### What are the common U-Boot commands? {E}
U-Boot offers commands for inspecting the platform, manipulating its environment, loading images and starting an operating system. Available commands depend on build configuration.

| Command | Purpose |
|---|---|
| printenv / setenv | Inspect/change environment variables |
| saveenv | Persist environment when supported |
| mmc list / mmc dev | Inspect/select MMC devices |
| fatload / ext4load | Load a file from supported filesystems |
| tftpboot | Load using TFTP when network is configured |
| md / mw | Display/write memory (carefully) |
| booti / bootm / bootz | Boot supported image formats |
| reset | Reset platform |

#### 1. Illustrative ARM64 boot commands

```sh
fatload mmc 0:1 ${kernel_addr_r} Image
fatload mmc 0:1 ${fdt_addr_r} board.dtb
booti ${kernel_addr_r} - ${fdt_addr_r}
```

The partition, filenames and addresses must match the actual board. Ensure loaded objects do not overlap.

#### 2. Debugging autoboot

Inspect bootcmd and bootargs and interrupt autoboot using the platform's configured console mechanism. Avoid persisting experimental environment changes until the boot flow is validated.

**Interview takeaway:** U-Boot commands manipulate real hardware and memory. Understand address ranges and image formats before issuing memory writes or persistent environment operations.

### What are kernel command line (bootargs) parameters? {E}
Kernel command-line parameters supply configuration options to Linux at boot. U-Boot commonly stores the command line in bootargs and passes it through the configured boot mechanism, such as the device tree's chosen node.

#### 1. Example

```text
console=ttyS0,115200 root=/dev/mmcblk0p2 rootwait rw
```

| Parameter | Purpose |
|---|---|
| console= | Select kernel console device/settings |
| root= | Specify root filesystem device or identifier |
| rootwait | Wait for the root device to appear |
| ro / rw | Initial root mount mode |
| earlycon | Enable supported early console output |
| init= | Override normal init program selection |

Actual device names and console settings are platform-specific. Stable identifiers such as PARTUUID may be preferable to enumeration-dependent names.

#### 2. Inspect running kernel

```sh
cat /proc/cmdline
```

This reports the command line the kernel received. Built-in kernel parameters, module parameters and userspace-consumed options have distinct handling.

**Interview takeaway:** bootargs configures the kernel at boot; it is not the same as U-Boot bootcmd, which determines the bootloader commands that run.

### What is an initramfs and when is it needed? {M}
An initramfs is an initial root filesystem unpacked into RAM during Linux boot. It provides early userspace before the final root filesystem is available.

#### 1. Boot sequence

```text
Kernel starts
    -> unpack built-in/external initramfs archive
    -> execute /init if present
    -> discover storage / unlock or assemble volumes
    -> mount final root filesystem
    -> switch_root and execute final init
```

An initramfs commonly uses a compressed cpio archive. It may be built into the kernel or loaded separately by the bootloader.

#### 2. When needed

Use it when root storage requires early modules, encryption unlock, RAID assembly, network setup or recovery logic. Some embedded systems keep their entire root filesystem in RAM. A kernel with all necessary root drivers built in can often mount its final root directly.

#### 3. Minimal content

A functional early userspace may contain /init, BusyBox or other required binaries, libraries if dynamically linked, and access to appropriate device nodes and virtual filesystems.

#### 4. initramfs vs initrd

Traditional initrd is an initial RAM disk image with a filesystem; initramfs is an archive unpacked into the kernel's initial rootfs. The terms are sometimes used loosely.

**Interview takeaway:** Initramfs solves early userspace dependencies before the final root is available. It is not mandatory for every embedded Linux system.

### What is the difference between Buildroot and Yocto? {M}
Buildroot and the Yocto Project are tools for building customized embedded Linux systems, but they organize the build and distribution lifecycle differently.

| Buildroot | Yocto / OpenEmbedded |
|---|---|
| Simple integrated image-building workflow | Highly configurable distribution-building framework |
| Kconfig-style package selection | BitBake recipes, layers and configuration |
| Commonly rebuilds complete images | Supports granular metadata and package-oriented workflows |
| Lower initial complexity | More flexible for multi-product customization |

#### 1. Buildroot example

```sh
make menuconfig
make
```

Select target architecture, toolchain, kernel, packages and image format. Buildroot can generate a cross-toolchain, rootfs and other configured artifacts.

#### 2. Yocto example

```sh
source oe-init-build-env
bitbake core-image-minimal
```

This assumes a configured OpenEmbedded/Yocto environment. The image recipe and layers determine the resulting distribution.

#### 3. Selection

Buildroot is attractive for a small appliance or straightforward image. Yocto is useful for maintaining multiple products, reusable BSP layers, custom distributions and detailed package/license metadata. Both require security maintenance and reproducible build practices.

**Interview takeaway:** Buildroot is an integrated build system; Yocto is a distribution construction ecosystem. Choose based on product lifecycle and customization, not simply image size.

### What are Yocto layers, recipes and bbappend files? {M}
Yocto/OpenEmbedded uses BitBake metadata to describe how software is fetched, configured, built, installed and packaged.

#### 1. Main concepts

| Item | Role |
|---|---|
| Layer | Organized collection of metadata |
| .bb recipe | Describes a software build and packages |
| .bbappend | Extends or modifies a matching recipe |
| Machine configuration | Board/architecture-specific configuration |
| Distro configuration | Distribution policy and features |

#### 2. Recipe example

```bitbake
SUMMARY = "Demo program"
LICENSE = "MIT"
LIC_FILES_CHKSUM = "file://LICENSE;md5=<actual-checksum>"
SRC_URI = "file://demo.c file://LICENSE"

do_compile() {
    ${CC} ${CFLAGS} ${LDFLAGS} ${WORKDIR}/demo.c -o demo
}

do_install() {
    install -d ${D}${bindir}
    install -m 0755 demo ${D}${bindir}/demo
}
```

This is illustrative; source unpack locations and build-directory conventions vary with Yocto release, so adapt to the target metadata version and use the real license checksum.

#### 3. Extend a recipe

A layer can provide a matching .bbappend to add a patch, change configuration or extend installation without editing the upstream recipe. Layer priority and matching version patterns affect selection.

**Interview takeaway:** Recipes describe software builds, layers organize reusable metadata, and bbappend files customize recipes. Verify the effective configuration with BitBake tools.

### What is cross-compilation and what is a toolchain? {E}
Cross-compilation builds software on one architecture (host) for execution on another (target). A toolchain contains a compiler, assembler, linker, supporting tools and often target headers/libraries.

#### 1. Example

Build an ARM64 Linux executable on an x86-64 workstation:

```sh
aarch64-linux-gnu-gcc hello.c -o hello
file hello
```

The output should identify an AArch64 executable. It cannot execute natively on an ordinary x86-64 CPU without emulation.

#### 2. Target ABI

```text
Source --> host-running cross compiler --> target ELF
                                          |
                               target OS / CPU / ABI
```

The target architecture, ABI, floating-point conventions, C library and sysroot must match the deployed system. Bare-metal arm-none-eabi and Linux arm-linux-gnueabihf toolchains target different environments.

#### 3. Kernel build example

```sh
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- Image
```

Use the appropriate kernel configuration and prepared source tree. LLVM-based builds may use different flags.

**Interview takeaway:** The compiler runs on the host but emits target instructions and ABI-compatible objects. A correct CPU architecture alone does not guarantee library or OS compatibility.

### What is the difference between glibc, musl and uClibc-ng? {M}
glibc, musl and uClibc-ng are C library implementations used in Linux systems. They provide standard C APIs and operating-system interfaces, with different design and compatibility characteristics.

| Library | Common characteristics |
|---|---|
| glibc | Broad GNU/Linux compatibility and extensive functionality |
| musl | Compact implementation, simple design and static-linking suitability |
| uClibc-ng | Configurable lightweight library for embedded targets |

#### 1. Why the choice matters

Dynamically linked programs need the matching runtime loader and libraries. An executable built against glibc cannot generally be moved unchanged to a musl-based rootfs merely because both use the same CPU architecture.

```sh
readelf -l app
readelf -d app
```

Inspect the interpreter and shared-library dependencies.

#### 2. Selection

Consider application compatibility, target architecture, memory footprint, locale/threading requirements, security support and licensing obligations. Static linking can simplify deployment but has its own size, update and licensing considerations.

**Interview takeaway:** A C library is part of the userspace ABI. Select it with the toolchain and root filesystem, not independently of the application ecosystem.

### Which filesystems are used on embedded flash? {M}
Embedded storage filesystems depend on whether the device exposes raw flash or a managed block interface.

| Storage | Suitable examples |
|---|---|
| Raw NAND/NOR flash via MTD | UBIFS on UBI, JFFS2 where appropriate |
| Managed eMMC, SD, SSD | ext4, F2FS, other block filesystems |
| Read-only compressed image | SquashFS |
| RAM-backed storage | tmpfs |

#### 1. Raw versus managed flash

Raw NAND has erase blocks, bad blocks and endurance constraints. UBI manages eraseblock mapping and wear-related concerns; UBIFS operates on UBI volumes. Managed block devices generally hide physical flash management behind their controller.

#### 2. Embedded design example

Use a read-only SquashFS system image for predictable deployment and a separate writable partition for persistent configuration. An overlay filesystem can combine layers if the system design requires it.

#### 3. Power-loss concerns

Select the filesystem and update strategy according to consistency requirements. Journaling and atomic update protocols help, but do not guarantee every recent write survives unexpected power loss. Use appropriate fsync and storage flush semantics.

**Interview takeaway:** Do not place a normal block filesystem directly on arbitrary raw NAND. Choose according to the storage abstraction, endurance, power-loss behavior and update strategy.

### How do A/B (dual-copy) OTA updates work? {M}
A/B OTA (over-the-air) updates keep two bootable system slots so a new image can be installed without overwriting the currently working system.

#### 1. Update flow

```text
Running slot A
   -> download and authenticate update
   -> write inactive slot B
   -> verify B
   -> mark B as trial boot
   -> reboot into B
   -> health checks pass: mark B successful
   -> failure / exhausted attempts: roll back to A
```

The bootloader and update system cooperate through durable slot metadata and retry counters.

#### 2. Why safer?

A power loss while writing the inactive slot need not destroy the active image. Rollback provides recovery if the new system cannot boot or pass health checks.

#### 3. Important details

Authenticate update manifests and payloads, validate compatibility, atomically update boot metadata, and account for shared persistent data schema migrations. Anti-rollback security policies must be coordinated with legitimate recovery behavior.

#### 4. Health check

Do not mark the new slot successful merely because the kernel started. Verify the services and device functions required by the product.

**Interview takeaway:** A/B updates reduce downtime and failed-update risk, but only if slot selection, power-loss handling, verification and rollback are designed together.

### What is secure boot and a chain of trust? {H}
Secure boot verifies the authenticity and integrity of executable boot components before trusting them. A chain of trust starts from a trusted root and extends verification to later stages.

#### 1. Typical chain

```text
Immutable ROM / hardware root of trust
        verifies
First-stage firmware
        verifies
Bootloader
        verifies
Kernel, DTB, initramfs or signed boot bundle
        verifies / enforces
Protected root filesystem and other components
```

The actual verified objects and trust boundaries depend on the platform.

#### 2. Digital signature versus hash

A hash detects changes when compared with a trusted expected value. A digital signature authenticates data using a trusted public key and a corresponding private signing key. The device must protect the root key or key hash and enforce verification failures.

#### 3. Anti-rollback

A correctly signed but vulnerable older image may still be dangerous. A version policy using protected counters or equivalent mechanisms can prevent unauthorized rollback.

#### 4. Secure boot versus measured boot

Secure boot enforces a verification policy. Measured boot records measurements for later assessment; it does not necessarily block execution. Encryption protects confidentiality and is separate from signature verification.

**Interview takeaway:** Secure boot is an enforced trust chain, not simply checking a checksum. Cover the complete boot path, key management, recovery and update policy.

### What is the difference between systemd, SysVinit and BusyBox init? {E}
systemd, SysVinit and BusyBox init are userspace initialization/service-management approaches. They run or support PID 1 responsibilities but differ in configuration and features.

| System | Typical behavior |
|---|---|
| systemd | Unit dependencies, supervision, activation and integrated service management |
| SysVinit | Runlevels and traditional init scripts |
| BusyBox init | Small configurable init implementation often used in minimal embedded systems |

#### 1. systemd example

```ini
[Unit]
Description=Demo application
After=network.target

[Service]
ExecStart=/usr/bin/demo
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

This is an illustrative service unit. After= expresses ordering, not a guarantee that network connectivity is available.

#### 2. Choosing

For a small dedicated appliance, BusyBox init may be sufficient. For multiple interdependent services, systemd can provide structured supervision and dependency handling. SysVinit is common in traditional configurations.

**Interview takeaway:** Init is responsible for starting and managing userspace. Choose based on service complexity, resource constraints and distribution integration.

### How do you reduce boot time on an embedded Linux device? {M}
Boot-time optimization begins by measuring where time is spent rather than disabling features blindly.

#### 1. Break down stages

```text
Firmware -> bootloader -> kernel -> init -> application ready
```

Measure each stage using serial timestamps, hardware trace or platform timing facilities. For systemd-based systems:

```sh
systemd-analyze
systemd-analyze critical-chain
```

These report supported userspace/kernel timing information; not every firmware stage is measured.

#### 2. Common optimizations

Reduce unnecessary bootloader delays, choose efficient storage/image formats, remove unused kernel features and services, eliminate avoidable probe retries and long fixed delays, and parallelize independent userspace services where safe.

#### 3. Example

If a driver sleeps 500 ms waiting for a device that is ready after 20 ms, a bounded readiness poll based on the hardware specification can reduce delay. Do not remove required power/reset timing.

#### 4. Define readiness

The relevant metric may be time to display, first control action or application-ready state, not merely time to login.

**Interview takeaway:** Optimize the measured critical path while preserving security, reliability and required initialization. A fast boot that occasionally fails is not an improvement.

### How do you access GPIO from Linux user space? {M}
Linux userspace GPIO access normally uses the GPIO character-device interface exposed as /dev/gpiochipN. libgpiod provides convenient APIs and command-line tools.

#### 1. Inspect GPIO lines

```sh
gpiodetect
gpioinfo
```

Identify the correct GPIO chip and line by board configuration or line name. Exact command syntax for reads/writes differs between libgpiod major versions.

#### 2. Access pattern

Open the chip, request the relevant lines with direction, initial value and polarity settings, then read/write or wait for edge events. Release the request when finished.

```text
Userspace application -> libgpiod -> GPIO character device
                     -> kernel GPIO controller driver -> pin
```

A requested output is generally owned for the lifetime of the line request. Other users may not be able to acquire it simultaneously.

#### 3. Legacy sysfs

The old GPIO sysfs interface is deprecated. Use the character-device ABI for new designs when supported.

#### 4. Limitations

Userspace GPIO is unsuitable for precise high-speed bit-banging when scheduling jitter matters. Do not take control of pins already owned by a kernel driver or required by a safety-critical function.

**Interview takeaway:** Use libgpiod and the documented GPIO character-device ABI; hardware ownership and timing requirements still apply.

### What is the difference between a kernel driver and a user-space driver (UIO, spidev)? {M}
A kernel driver integrates hardware into Linux's driver model and functional subsystems. A userspace driver uses kernel-provided access interfaces to implement selected device behavior in a process.

| Kernel driver | Userspace driver |
|---|---|
| Direct integration with kernel frameworks | Uses permitted device file/API |
| Can handle hard IRQ and low-level resources | Subject to process scheduling and access restrictions |
| More complex kernel debugging | Easier ordinary process debugging |
| Fault may affect kernel/system | Some faults isolated to process |

#### 1. Examples

UIO can expose selected MMIO and interrupt notifications. spidev enables SPI transfers to appropriately bound devices. VFIO supports controlled device access with isolation mechanisms where configured.

#### 2. Selection

For a simple laboratory device, userspace control may be sufficient. For a touch controller integrated with the input subsystem, or a display controller requiring DRM/KMS, clocks, DMA and power management, a kernel driver is generally appropriate.

#### 3. Security and timing

A userspace driver still depends on kernel mediation and correct device ownership. Direct DMA and MMIO can affect the system if not properly isolated. A userspace implementation does not automatically meet real-time requirements.

**Interview takeaway:** Choose based on functional subsystem, timing, isolation and lifecycle requirements. Userspace drivers are not a replacement for every kernel driver.

### How do you debug an embedded Linux board that does not boot? {M}
When an embedded Linux board does not boot, identify the last verified stage before changing software. A failure before UART output has different causes from a root-filesystem panic.

#### 1. Debug checklist

| Last evidence | Investigate |
|---|---|
| No activity | Power rails, reset, reference clock, boot straps |
| Boot ROM / early firmware only | Boot image layout, authentication, SRAM/DRAM setup |
| U-Boot prompt | Storage reads, image/DTB validity, load addresses |
| Kernel starts then hangs | Early console, DTB, CPU state, memory or driver initialization |
| Cannot mount root | root=, storage driver, filesystem and partition |
| PID 1 failure | Rootfs contents, executable ABI, libraries and init configuration |

#### 2. Practical tools

Use serial logs first. Inspect bootloader environment and image metadata. JTAG can halt early firmware when console output is unavailable. Linux earlycon, initcall_debug and appropriate loglevel can expose later initialization problems.

#### 3. Example

If Linux reports that it cannot open the root device, verify the actual partition identifier, built-in storage controller driver or required initramfs, and filesystem support. Changing DDR timing is unlikely to address a clearly diagnosed root-mount problem.

#### 4. Compare a known-good image

Change one variable at a time and record evidence. Preserve recovery access and avoid overwriting known-good boot slots without a backup.

**Interview takeaway:** Boot debugging is stage isolation. Confirm hardware, firmware handoff, kernel initialization and rootfs/userspace independently.

### Explain full boot flow of i.MX8 in very brief. {M}

The following is the corrected flow for **NXP i.MX8QuadMax (QM) and i.MX8QuadXPlus (QXP)**.

#### 1. Initial boot stages

| Stage | Explanation |
|---|---|
| Power ON / Reset | Processor starts executing Boot ROM. |
| Boot ROM | Identifies the boot device, such as eMMC, SD card or QSPI. |
| SECO Firmware | Handles security and firmware authentication. |
| SCFW | System Controller Firmware manages power, clocks, DDR initialization and hardware resources. |
| SPL (if enabled) | Small bootloader that loads subsequent boot images. |
| ARM Trusted Firmware (BL31) | Initializes EL3 secure monitor and transfers control to U-Boot. |
| U-Boot (BL33) | Prepares the system and loads Linux. |

**Note:** SPL is optional on i.MX8QM/QXP, depending on the boot configuration.

#### 2. U-Boot initialization

| Function | Purpose |
|---|---|
| `start.S` | Initializes CPU registers, execution state and masks interrupts. |
| `_main()` | Sets up the initial stack and global data. |
| `board_init_f()` | Early board initialization, UART and DRAM setup or detection. |
| `relocate_code()` | Relocates U-Boot to its final location in DDR. |
| `board_init_r()` | Initializes remaining hardware and software components. |
| `env_init()` | Initializes environment handling during early boot. |
| `console_init_f()` / `console_init_r()` | Initializes console functionality. |
| `main_loop()` | Starts autoboot or provides the U-Boot command prompt. |

**Correction:** `board_init_f()` executes before relocation and `board_init_r()` executes after relocation.

#### 3. Loading the Linux kernel

U-Boot loads the following into DDR:

- **Image:** Linux kernel binary.
- **DTB:** Hardware description.
- **Initramfs:** Optional temporary root filesystem.
- **Bootargs:** Kernel command-line parameters, typically passed through the DTB.

Boot commands:

| Command | Purpose |
|---|---|
| `bootm` | Boots legacy or FIT images. |
| `bootz` | Boots ARM32 compressed zImage. |
| `booti` | Boots ARM64 Image. |

For i.MX8 ARM64:

```bash
booti ${loadaddr} - ${fdt_addr_r}
```

#### 4. Jumping to the Linux kernel

U-Boot prepares the CPU, disables the MMU and transfers control to the kernel entry address.

ARM64 kernel entry is equivalent to:

```c
kernel_entry(dtb_addr, 0, 0, 0);
```

| Register | Value |
|---|---|
| X0 | Physical address of DTB |
| X1 | 0 |
| X2 | 0 |
| X3 | 0 |

**Correction:** ARM64 does not use the ARM32 machine ID (`machid`) boot mechanism.

#### 5. Linux kernel initialization

**`head.S`**

Location: `arch/arm64/kernel/head.S`

- Configures CPU execution state.
- Creates initial page tables.
- Enables MMU.
- Sets up the kernel stack and exception vectors.
- Calls `start_kernel()`.

**`start_kernel()`**

Location: `init/main.c`

| Function | Purpose |
|---|---|
| `setup_arch()` | Parses DTB, bootargs and physical memory information. |
| `mm_init()` | Initializes memory management (name varies by kernel version). |
| `sched_init()` | Initializes the process scheduler. |
| `init_IRQ()` | Initializes interrupt handling and interrupt controller (GIC). |
| `init_timers()` | Initializes kernel timers. |
| `timekeeping_init()` | Initializes system timekeeping. |
| `rcu_init()` | Initializes Read-Copy-Update synchronization. |
| `console_init()` | Initializes kernel console. |
| `workqueue_init_early()` | Initializes early workqueue infrastructure. |
| `rest_init()` | Creates essential kernel tasks. |

#### 6. `rest_init()`

Creates two important tasks:

| Task | Purpose |
|---|---|
| `kernel_init()` — PID 1 | Completes kernel initialization and launches userspace. |
| `kthreadd()` — PID 2 | Manages the creation of kernel threads. |
| Idle task — PID 0 | Executes when no runnable task is available. |

#### 7. `kernel_init()`

| Function | Purpose |
|---|---|
| `kernel_init_freeable()` | Completes remaining kernel initialization. |
| `smp_init()` | Brings additional CPU cores online. |
| `workqueue_init()` | Completes workqueue initialization. |
| `do_basic_setup()` | Initializes device infrastructure and runs initcalls. |
| `do_initcalls()` | Executes built-in driver and subsystem initialization functions. |
| `prepare_namespace()` | Mounts the root filesystem when no early userspace init is used. |
| `free_initmem()` | Releases initialization-only memory. |
| `run_init_process()` | Executes the first userspace program. |

#### 8. Userspace initialization

The kernel executes `/init` or `/sbin/init` (typically systemd on modern Linux distributions).

It performs:

- Mounting `/proc`, `/sys`, `/dev` and additional filesystems as needed.
- Starting system services and daemons.
- Configuring networking.
- Starting login prompts or graphical interfaces.

In Android, `/init` is normally the first userspace program.

#### 9. Complete boot flow for interview

<figure style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 1112" width="100%" role="img" aria-label="Complete i.MX8 Linux boot flow" font-family="system-ui,sans-serif" text-anchor="middle"><rect x="16" y="4" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="34" fill="currentColor" font-size="14" font-weight="600">Power ON / Reset</text><path d="M240 53 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="73" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="92" fill="currentColor" font-size="14" font-weight="600">Boot ROM</text><text x="240" y="109" fill="currentColor" font-size="11">Boot device selection</text><path d="M240 122 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="142" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="161" fill="currentColor" font-size="14" font-weight="600">SECO Firmware + SCFW</text><text x="240" y="178" fill="currentColor" font-size="11">Security, power, clocks and DDR</text><path d="M240 191 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="211" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="230" fill="currentColor" font-size="14" font-weight="600">SPL (Optional)</text><text x="240" y="247" fill="currentColor" font-size="11">Loads subsequent boot images</text><path d="M240 260 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="280" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="299" fill="currentColor" font-size="14" font-weight="600">ARM Trusted Firmware (BL31)</text><text x="240" y="316" fill="currentColor" font-size="11">EL3 secure monitor</text><path d="M240 329 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="349" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="368" fill="currentColor" font-size="14" font-weight="600">U-Boot: start.S → _main()</text><text x="240" y="385" fill="currentColor" font-size="11">Early CPU initialization</text><path d="M240 398 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="418" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="437" fill="currentColor" font-size="14" font-weight="600">board_init_f()</text><text x="240" y="454" fill="currentColor" font-size="11">Early board initialization</text><path d="M240 467 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="487" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="506" fill="currentColor" font-size="14" font-weight="600">relocate_code()</text><text x="240" y="523" fill="currentColor" font-size="11">Relocate U-Boot in DDR</text><path d="M240 536 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="556" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="575" fill="currentColor" font-size="14" font-weight="600">board_init_r() → main_loop()</text><text x="240" y="592" fill="currentColor" font-size="11">Hardware initialization and autoboot</text><path d="M240 605 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="625" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="644" fill="currentColor" font-size="14" font-weight="600">booti → Kernel entry</text><text x="240" y="661" fill="currentColor" font-size="11">Pass DTB and jump to Linux</text><path d="M240 674 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="694" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="713" fill="currentColor" font-size="14" font-weight="600">head.S</text><text x="240" y="730" fill="currentColor" font-size="11">Page tables and MMU</text><path d="M240 743 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="763" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="782" fill="currentColor" font-size="14" font-weight="600">start_kernel()</text><text x="240" y="799" fill="currentColor" font-size="11">Core kernel subsystems</text><path d="M240 812 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="832" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="851" fill="currentColor" font-size="14" font-weight="600">rest_init()</text><text x="240" y="868" fill="currentColor" font-size="11">PID 1 and PID 2 creation</text><path d="M240 881 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="901" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="920" fill="currentColor" font-size="14" font-weight="600">kernel_init()</text><text x="240" y="937" fill="currentColor" font-size="11">Drivers and root filesystem</text><path d="M240 950 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="970" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="989" fill="currentColor" font-size="14" font-weight="600">/sbin/init or /init</text><text x="240" y="1006" fill="currentColor" font-size="11">Userspace initialization</text><path d="M240 1019 v15 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none"/><rect x="16" y="1039" width="448" height="49" rx="7" fill="#3b82f6" fill-opacity=".1" stroke="#3b82f6"/><text x="240" y="1069" fill="currentColor" font-size="14" font-weight="600">System Ready</text></svg></figure>

**Remember:** Boot ROM → SECO/SCFW → SPL (optional) → ATF → U-Boot → Linux Kernel → Init → Userspace.

The exact internal function sequence may vary slightly depending on the U-Boot version, Linux kernel version and board configuration.


### What is the difference between BIOS and UEFI? {M}

BIOS is legacy PC firmware; UEFI provides a standardized boot interface, EFI applications, GPT support and optional Secure Boot.


### What is GRUB? {M}

GRUB is a bootloader that selects and loads an OS kernel and optional initramfs, then transfers control to the kernel.

### Explain ARMv8 Secure Boot {H}

Secure boot ensures that a device runs only authenticated boot software. The **chain of trust** starts in immutable Boot ROM and extends to the Linux kernel. Each trusted loader checks the images it loads before allowing them to run.

#### 1. Complete boot flow

This example uses Trusted Firmware-A (TF-A), OP-TEE and U-Boot with secure boot enabled. The exact stages and exception levels depend on the SoC.

<div style="text-align:center;margin:1em auto;max-width:30rem">
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Power-on reset</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL1 · Boot ROM (EL3)</strong></div>
<div>↓ Verifies BL2</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL2 · Trusted boot firmware (S-EL1)</strong></div>
<div>↓ Verifies BL31, BL32 and BL33</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 · Secure monitor (EL3)</strong></div>
<div>↓ Initializes OP-TEE</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL32 · OP-TEE (S-EL1)</strong></div>
<div>↓ Returns control to BL31</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 · Secure monitor (EL3)</strong></div>
<div>↓ Enters the normal world</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL33 · U-Boot (NS-EL2)</strong></div>
<div>↓ Verifies the signed FIT configuration and images</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Linux kernel (NS-EL1 or NS-EL2)</strong></div>
<div>↓ Starts user space</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Applications (NS-EL0)</strong></div>
</div>

#### 2. Responsibility of each stage

| Stage | Exception level | Responsibility |
|---|---|---|
| BL1 | EL3 | Authenticates BL2 using the hardware root of trust. |
| BL2 | Secure EL1 | Initializes DRAM and verifies BL31, BL32 and BL33. |
| BL31 | EL3 | Handles world switches, secure monitor calls and power management. |
| BL32 | Secure EL1 | Runs OP-TEE and hosts trusted applications. |
| BL33 | Non-secure EL2 or EL1 | Runs U-Boot, verifies the OS images and starts Linux. |
| Linux | Non-secure EL1 or EL2 | Initializes drivers and starts user space. |

#### 3. How signature verification works

1. The manufacturer stores a hash of the root public key in one-time programmable memory (OTP) or eFuses.
2. The firmware signer uses the corresponding private key to sign a certificate containing the expected hash of BL2.
3. BL1 hashes the public key supplied in the certificate and compares it with the fused hash.
4. BL1 verifies the certificate signature, then hashes BL2 and compares the result with the authenticated image hash.
5. If all checks pass, BL1 runs BL2. If a check fails, the device halts or enters a trusted recovery mode.

#### 4. What happens after Linux boots?

BL31 and OP-TEE remain resident. For example, a Linux application can request a cryptographic operation from a trusted application.

<div style="text-align:center;margin:1em auto;max-width:30rem">
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Linux application</strong></div>
<div>↓ Request through the TEE client library</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Linux OP-TEE driver</strong></div>
<div>↓ Secure Monitor Call (SMC)</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 · Secure monitor</strong></div>
<div>↓ Switches to the secure world</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>OP-TEE</strong></div>
<div>↓ Invokes the requested service</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Trusted application</strong></div>
</div>

The result returns through OP-TEE, BL31 and the Linux driver to the calling application.

#### 5. Common interview follow-ups

**Why does BL31 remain in memory?**

Linux still needs BL31 to start secondary CPUs, manage power through PSCI and switch between the normal and secure worlds.

**Who verifies OP-TEE and U-Boot?**

BL2 verifies both in this TF-A reference flow. BL31 then initializes OP-TEE and transfers control to U-Boot.

**Who verifies Linux?**

U-Boot can verify a signed FIT configuration and check the hashes of the kernel, device tree and optional initramfs.

**What prevents booting older signed firmware?**

Anti-rollback counters in trusted non-volatile storage set the minimum acceptable firmware version. An older image can have a valid signature and still fail this check.

**What is the difference between SMC and ERET?**

- `SMC` requests a secure monitor service.
- `ERET` returns from an exception using the saved processor state and return address. BL31 uses it to enter the selected execution context.

#### 6. AMD boot flow examples

**Zynq UltraScale+**  
CSU Boot ROM → FSBL → BL31 → optional OP-TEE initialization → BL31 → U-Boot → Linux

**Versal**  
PMC ROM → PLM → BL31 → optional OP-TEE initialization → BL31 → U-Boot → Linux

When OP-TEE is omitted, BL31 transfers control directly to U-Boot.

**Easy way to remember the stages**

- **BL1** anchors trust in ROM.
- **BL2** loads and verifies firmware.
- **BL31** manages transitions between worlds.
- **BL32** runs the secure OS.
- **BL33** boots the normal-world OS.

### Explain ARMv8 Secure Boot in brief {H}

#### ARMv8 Secure Boot – Step-by-Step with Code

The following explains the TF-A, OP-TEE and U-Boot reference boot flow. Code snippets are simplified for understanding.

#### 1. Power ON / Reset (EL3)

When power is supplied, the CPU starts executing instructions from the reset address specified by `RVBAR_EL3`.

- MMU and caches are initially disabled in this example.
- Boot ROM execution starts.
- Stack pointer and exception vector table are initialized.

```asm
reset_handler:
    ldr x0, =stack_top
    mov sp, x0

    ldr x0, =vector_table
    msr VBAR_EL3, x0

    bl bl1_main
```

- `sp` sets the stack pointer.
- `VBAR_EL3` holds the exception vector table address.
- `bl` calls the BL1 main function.

#### 2. BL1 – Boot ROM (EL3)

BL1 is immutable code stored inside the SoC.

It initializes minimum hardware, loads BL2 from flash into SRAM and verifies its authenticity.

```c
void bl1_main(void)
{
    platform_init();
    storage_init();

    if (load_auth_image(BL2_IMAGE_ID, &bl2_info))
        panic();

    enter_bl2();
}
```

**How authentication works**

1. Reads the root public key hash from eFuse.
2. Validates the supplied public key.
3. Verifies the certificate signature.
4. Compares BL2's calculated hash with its authenticated hash.

After successful verification, BL1 transfers control to BL2.

```asm
msr ELR_EL3, x0     // BL2 entry address
msr SPSR_EL3, x1    // Target S-EL1 state
eret
```

`ERET` transfers execution to BL2 using the prepared processor state.

#### 3. BL2 – Trusted Boot Firmware (S-EL1)

BL2 initializes external DDR because internal SRAM is too small for larger firmware images.

It also configures secure memory access and authenticates the remaining firmware.

```c
void bl2_main(void)
{
    ddr_init();
    tzasc_init();

    load_and_verify(BL31);
    load_and_verify(BL32);
    load_and_verify(BL33);

    smc_run_bl31();
}
```

- `ddr_init()` configures the DDR controller and performs memory training.
- `tzasc_init()` restricts normal-world access to secure memory.
- `load_and_verify()` loads and authenticates firmware, stopping on failure.

BL2 cannot directly jump from S-EL1 to EL3. It executes an SMC instruction.

```asm
mov x0, #BL1_SMC_RUN_IMAGE
mov x1, x19         // BL31 entry-point information
smc #0
```

BL1 receives the exception and transfers control to BL31.

#### 4. BL31 – Secure Monitor (EL3)

BL31 manages communication between the secure and normal worlds.

It initializes:

- GIC for interrupt management.
- PSCI for CPU power management.
- SMC handlers.
- OP-TEE dispatcher.

```c
void bl31_main(void)
{
    bl31_platform_setup();
    runtime_svc_init();

    initialize_bl32();

    bl31_prepare_next_image_entry();
}
```

BL31 first initializes OP-TEE and then prepares U-Boot execution.

```c
scr = read_scr_el3();

scr |= (1UL << 0);   // NS = 1

write_scr_el3(scr);
```

`SCR_EL3.NS` controls the security state of lower exception levels in this configuration.

| NS bit | Execution world |
|---|---|
| 0 | Secure world |
| 1 | Non-secure world |

BL31 then uses `ERET` to enter U-Boot.

BL31 remains resident throughout system execution.

#### 5. BL32 – OP-TEE (S-EL1)

OP-TEE is a secure operating system running inside TrustZone.

It initializes secure memory, MMU, cryptographic services and Trusted Application support.

```c
void optee_init(void)
{
    secure_mmu_init();
    secure_heap_init();
    crypto_init();
    init_ta_manager();

    return_to_bl31();
}
```

- Secure MMU maps protected memory.
- Secure heap provides memory for secure operations.
- TA manager loads and manages Trusted Applications.

After initialization, OP-TEE returns control to BL31 using SMC.

```asm
mov x0, #ENTRY_DONE
smc #0
```

OP-TEE remains available for secure operations such as fingerprint authentication, key management and encryption.

#### 6. BL33 – U-Boot (Non-secure EL2)

U-Boot initializes remaining hardware and loads Linux into DDR.

##### U-Boot execution flow

```c
board_init_f();   // Early initialization
relocate_code();  // Relocate U-Boot
board_init_r();   // Remaining initialization
main_loop();      // Execute boot commands
```

##### Loading Linux

Example U-Boot commands:

```bash
fatload mmc 0:1 0x48000000 image.itb
bootm 0x48000000
```

- `fatload` loads the FIT image from MMC into DDR.
- `bootm` processes the FIT image and starts Linux.

With mandatory signature verification configured, U-Boot authenticates the FIT configuration and checks the included images.

A FIT image can contain:

- Linux kernel
- Device Tree Blob (DTB)
- Initramfs
- Digital signatures

##### Jumping to Linux

```c
kernel_entry(dtb_addr, 0, 0, 0);
```

ARM64 Linux expects the following register values.

| Register | Value |
|---|---|
| x0 | DTB physical address |
| x1 | 0 |
| x2 | 0 |
| x3 | 0 |

U-Boot prepares the required CPU state, disables the MMU and transfers execution to Linux.

#### 7. Linux Kernel Boot (NS-EL1/EL2)

Linux execution starts from `arch/arm64/kernel/head.S`.

##### Assembly initialization

```asm
// Simplified execution sequence
bl create_page_tables
bl __cpu_setup
bl __enable_mmu
b  start_kernel
```

Linux prepares page tables, configures the CPU and enables virtual memory.

##### C initialization

File `init/main.c`

```c
void start_kernel(void)
{
    setup_arch(&command_line);
    mm_core_init();
    sched_init();
    init_IRQ();
    time_init();
    console_init();

    arch_call_rest_init();
}
```

| Function | Responsibility |
|---|---|
| `setup_arch()` | Architecture and device tree initialization |
| `mm_core_init()` | Memory management initialization |
| `sched_init()` | Scheduler initialization |
| `init_IRQ()` | Interrupt initialization |
| `time_init()` | Timer initialization |
| `console_init()` | Console initialization |

Eventually, `rest_init()` creates the initial kernel tasks.

```c
user_mode_thread(kernel_init, NULL, CLONE_FS);

kernel_thread(kthreadd, NULL,
              CLONE_FS | CLONE_FILES);
```

- PID 1 — `kernel_init`
- PID 2 — `kthreadd`

#### 8. Init Process (NS-EL0)

The kernel completes driver initialization, prepares the root filesystem and launches the first userspace program.

```c
run_init_process("/sbin/init");
```

On many Linux systems, `/sbin/init` points to `systemd`.

Systemd starts services such as:

- Networking
- SSH
- Logging
- Login services
- User applications

If initramfs provides `/init`, Linux can execute that first.

#### 9. How Linux Communicates with OP-TEE After Boot

Suppose a Linux application requests a secure operation.

<div style="text-align:center;margin:1em auto;max-width:30rem">
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Linux Application — EL0</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>OP-TEE Driver — EL1</strong></div>
<div>↓ SMC</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 — EL3</strong></div>
<div>↓ World switch</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>OP-TEE — S-EL1</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Trusted Application — S-EL0</strong></div>
<div>↓ Result</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>OP-TEE — S-EL1</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 — EL3</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>OP-TEE Driver — EL1</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Linux Application — EL0</strong></div>
</div>

Linux can issue an SMC using the ARM SMCCC interface.

```c
struct arm_smccc_res res;

arm_smccc_smc(function_id,
              arg1, arg2, arg3,
              0, 0, 0, 0, &res);
```

BL31 identifies the requested service, switches the execution context and transfers control to OP-TEE when required.

#### 10. Complete Boot Flow to Remember

<div style="text-align:center;margin:1em auto;max-width:30rem">
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Power ON</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL1 – Boot ROM – EL3</strong></div>
<div>↓ ERET</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL2 – DDR and Authentication – S-EL1</strong></div>
<div>↓ SMC</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL1 – EL3</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 – Secure Monitor – EL3</strong></div>
<div>↓ ERET</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL32 – OP-TEE – S-EL1</strong></div>
<div>↓ SMC</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL31 – Secure Monitor – EL3</strong></div>
<div>↓ ERET</div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>BL33 – U-Boot – NS-EL2</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>Linux head.S</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>start_kernel</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>rest_init</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>kernel_init</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>systemd – EL0</strong></div>
<div>↓ </div>
<div style="border:1px solid currentColor;border-radius:8px;padding:.5em"><strong>User Applications</strong></div>
</div>

**Most important point for your AMD interview:** Understand how `SMC`, `ERET`, `SCR_EL3`, `SPSR_EL3` and `ELR_EL3` work together to transfer execution between exception levels and secure/non-secure worlds.

### Difference between `bind()` and `probe()` in U-Boot {M}

**`bind()`** associates a device with its driver, while **`probe()`** initializes the actual hardware.

| Feature | `bind()` | `probe()` |
|---|---|---|
| Purpose | Associate device with driver | Initialize hardware |
| When called | During device discovery | Usually when device is required |
| Hardware access | Generally no | Yes |
| Enable clocks | No | Yes, if required |
| Configure registers | No | Yes, if required |
| Device state | Bound | Active |
| Execution | Early discovery | Lazy initialization |

#### 1. Bind example

```c
static int uart_bind(struct udevice *dev)
{
    printf("UART device bound\n");
    return 0;
}
```

During binding, U-Boot's Driver Model creates a `struct udevice`, associates it with the driver and registers it with its uclass.

#### 2. Probe example

```c
static int uart_probe(struct udevice *dev)
{
    fdt_addr_t base = dev_read_addr(dev);

    // Enable UART clock
    // Configure baud rate
    // Initialize UART registers

    return 0;
}
```

#### 3. Driver registration

```c
U_BOOT_DRIVER(my_uart) = {
    .name     = "my_uart",
    .id       = UCLASS_SERIAL,
    .of_match = my_uart_ids,
    .bind     = uart_bind,
    .probe    = uart_probe,
};
```

#### Why separate bind and probe?

Suppose a board has four UART controllers, but U-Boot only requires UART0.

| Device | Bound | Probed |
|---|---|---|
| UART0 | Yes | Yes |
| UART1 | Yes | No |
| UART2 | Yes | No |
| UART3 | Yes | No |

This saves boot time and memory through **lazy probing**.

**Interview answer:** Binding establishes the software association between a device and its driver. Probing makes the device operational by initializing its hardware when required.
