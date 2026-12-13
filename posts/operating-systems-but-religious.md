---
title: Operating Systems, but Religious
date: 2026-12-02
description: An unnecessarily disrespectful examination of computational belief systems.
tags: operating systems, linux, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful examination of computational belief systems.*

An operating system is responsible for managing hardware resources, scheduling processes, enforcing security boundaries, and providing abstractions through which applications can interact with a computer.

Naturally, people have made this their entire personality.

## I. The Major Denominations

| Operating system | Description |
|---|---|
| Windows | Your computer belongs to you, subject to periodic administrative clarification. |
| macOS | Unix, but the interior designer has root privileges. |
| Linux | Here are the components. Establish your own civilization. |
| FreeBSD | Unix, but we would like the components to have been designed together. |
| OpenBSD | No. It's a security feature. |
| NetBSD | Does it have a processor? We can probably install an operating system on it. |
| DragonFly BSD | FreeBSD, but we have architectural disagreements. |
| Android | Linux underneath several layers of corporate interpretation. |
| iOS | Unix, but the user is a guest. |
| ChromeOS | Your computer is a browser with hardware responsibilities. |
| Solaris | Unix wearing an enterprise lanyard. |
| illumos | Solaris has escaped corporate custody. |
| Haiku | What if desktop computing had taken a different evolutionary path? |
| Plan 9 | Unix was insufficiently Unix. |
| Inferno | Plan 9 was insufficiently portable. |
| GNU Hurd | The operating system is theoretically very interesting. |
| MINIX | Your operating system is an educational resource. |
| QNX | Your operating system has a deadline. An actual deadline. |
| TempleOS | The title of this article has become unexpectedly literal. |
| MS-DOS | One program at a time. Please organize your ambitions accordingly. |

The fundamental disagreement between operating systems is not whether the computer should perform useful work.

It is how much authority the user should have over the process.

## II. Linux Distributions: The Great Schism

Linux is a kernel.

A Linux distribution is an opinion about what should surround that kernel.

There are many opinions.

| Distribution | Description |
|---|---|
| Debian | We have tested this software extensively. It is from another era. |
| Ubuntu | Debian, but your grandmother can install it. |
| Linux Mint | Ubuntu, but we have concerns about Ubuntu. |
| Fedora | Tomorrow's Linux, available this afternoon. |
| RHEL | Linux with contractual obligations. |
| Rocky Linux | RHEL without the invoice, with historical grievances. |
| AlmaLinux | Enterprise Linux, but compatibility has become a community project. |
| CentOS Stream | The enterprise software is approaching. |
| Arch Linux | Here are the parts. The wiki is over there. |
| EndeavourOS | Arch, but we have assembled the initial parts for you. |
| Manjaro | Arch, but the packages have been asked to wait outside. |
| Gentoo | Your processor has been assigned homework. |
| Slackware | We have been doing this correctly since 1993. |
| Alpine | Linux has been placed on a strict binary-size budget. |
| Void Linux | We have rejected several prevailing theological doctrines. |
| NixOS | Your operating system is a mathematical expression. |
| Guix System | Your operating system is a mathematical expression, but Lisp. |
| openSUSE Tumbleweed | Rolling release, but someone is conducting quality assurance. |
| openSUSE Leap | We would prefer not to roll quite so aggressively. |
| Kali Linux | Debian with an unusually suspicious application menu. |
| Parrot OS | Security tooling, but the bird is different. |
| Tails | Your operating system would prefer not to remember you. |
| Qubes OS | Your applications have been placed in separate jurisdictions. |
| Linux From Scratch | You have been given a textbook instead of an operating system. |
| Puppy Linux | Your entire civilization fits on a USB stick. |
| Tiny Core Linux | We have reduced civilization to its essential components. |

### The Arch Linux experience

Install the operating system.

Configure the bootloader.

Configure networking.

Configure audio.

Configure the display server.

Configure the window manager.

Configure the compositor.

Configure the terminal emulator.

Configure the shell.

Configure the editor.

Discover that you have spent six hours creating an environment in which to edit configuration files.

**I use Arch, btw.**

### The Gentoo experience

Arch users believe that selecting their own packages constitutes freedom.

Gentoo users believe that selecting their own compiler flags constitutes freedom.

Their processors have not been consulted.

### The NixOS experience

Your operating system is reproducible.

Your dependencies are isolated.

Your configuration is declarative.

Your configuration language has introduced an entirely new category of problems.

You can reproduce the problem perfectly.

## III. Kernel Architecture: Theological Foundations

| Architecture | Description |
|---|---|
| Monolithic kernel | Everything important lives together. Please behave. |
| Modular monolithic kernel | Everything important lives together, but some residents can move in and out. |
| Microkernel | We have evicted most of the kernel into userspace. |
| Hybrid kernel | We have developed a nuanced interpretation of the previous two positions. |
| Exokernel | Here is the hardware. Please develop your own abstractions. |
| Unikernel | What if the application and operating system were the same thing? |
| Multikernel | Your CPU cores have become a distributed system. |
| Library OS | Your application has brought its own operating system. |

### The monolithic kernel

Drivers, filesystems, networking, memory management, and scheduling operate within a shared privileged environment.

This is extremely efficient.

It is also an arrangement in which a badly behaved driver can introduce its problems to the entire computer.

### The microkernel

Move as much functionality as possible into isolated userspace services.

Communicate through message passing.

Improve fault isolation.

Develop exceptionally strong opinions about IPC overhead.

### The hybrid kernel

The architecture is somewhere between the previous two approaches.

The terminology is sufficiently flexible that everyone can continue arguing.

## IV. Privilege Levels: The Computational Social Hierarchy

| Concept | Description |
|---|---|
| Ring 0 | The hardware has granted you considerable authority. |
| Ring 1 | An architectural feature most mainstream operating systems politely ignore. |
| Ring 2 | See Ring 1. |
| Ring 3 | You are an application. Know your place. |
| Hypervisor mode | The operating system itself has been placed under supervision. |
| SMM | The firmware has requested a private meeting with the processor. |
| ARM EL0 | Applications. |
| ARM EL1 | The operating system. |
| ARM EL2 | The operating system's landlord. |
| ARM EL3 | The secure monitor has entered the conversation. |
| Secure enclave | A separate security domain with considerable trust issues. |

A userspace application cannot ordinarily execute privileged instructions.

It must request that the kernel perform certain operations on its behalf.

This is the computational equivalent of discovering that you need administrative approval to access your own filing cabinet.

## V. System Calls: Petitioning a Higher Authority

| System call | Description |
|---|---|
| `read()` | May I have some bytes? |
| `write()` | Please accept these bytes. |
| `open()` | I would like access to this thing. |
| `close()` | I am no longer interested in this thing. |
| `fork()` | I have become two people. |
| `execve()` | I have become someone else. |
| `clone()` | I would like to specify precisely which aspects of myself are shared. |
| `waitpid()` | I am waiting for my child to conclude its affairs. |
| `exit()` | My affairs have concluded. |
| `mmap()` | I would like this thing to become part of my address space. |
| `munmap()` | I have reconsidered that arrangement. |
| `mprotect()` | These pages have been issued new permissions. |
| `brk()` | I require additional heap territory. |
| `ioctl()` | I would like to ask the device something extremely specific. |
| `poll()` | Is anything happening yet? |
| `epoll()` | Tell me when something happens. I have other things to do. |
| `io_uring` | We have constructed shared queues because entering the kernel repeatedly was getting expensive. |
| `futex()` | We would prefer to resolve this synchronization problem without involving you. |
| `ptrace()` | I would like to supervise another process's existence. |
| `getpid()` | Who am I? |
| `getppid()` | Who is responsible for me? |
| `getuid()` | Under whose authority do I exist? |

Unix process creation is particularly entertaining.

First, create a child process that is substantially identical to the parent.

Then replace the child's program image with something completely different.

**`fork()` + `execve()`:** Reproduction followed by an immediate career change.

## VI. Processes and Threads: Identity Is Complicated

| Concept | Description |
|---|---|
| Process | A program has been granted its own address space and administrative identity. |
| Thread | Several execution contexts have agreed to share a household. |
| PID | Your temporary government-issued identity number. |
| TID | Your identity within the household. |
| Context switch | The CPU has temporarily lost interest in you. |
| Preemption | The CPU has lost interest in you without asking permission. |
| Cooperative multitasking | Please voluntarily stop using the CPU occasionally. |
| Zombie process | The process has finished, but the paperwork remains. |
| Orphan process | The parent has left. Administrative responsibility will be reassigned. |
| Daemon | A background process with medieval branding. |
| Kernel thread | The kernel has its own employees. |
| Process group | Several processes have formed an association. |
| Session | Several process groups have formed a larger association. |
| Namespace | Your association has been given its own interpretation of reality. |

A zombie process is not consuming CPU time by continuing to execute.

It has already terminated.

Its parent simply hasn't collected its termination status.

The operating system is retaining a small amount of administrative information because someone has neglected to complete a form.

Even computers have bureaucracy.

## VII. Scheduling: The CPU Has Favorites

| Algorithm or mechanism | Description |
|---|---|
| FCFS | Whoever arrived first gets served first. We have not considered the consequences. |
| SJF | Small jobs receive preferential treatment. |
| SRTF | Small jobs receive preferential treatment, even if someone else has already started. |
| Round robin | Everyone gets a turn. Please stop when the timer expires. |
| Priority scheduling | Some processes are more important than others. |
| MLFQ | Your scheduling privileges depend on your historical behavior. |
| CFS | We have developed a mathematical interpretation of fairness. |
| EEVDF | Fairness has acquired eligibility criteria and virtual deadlines. |
| EDF | Whoever has the nearest deadline gets priority. |
| Rate-monotonic scheduling | Whoever needs to work more frequently gets priority. |
| CPU affinity | You have been assigned a particular desk. |
| Load balancing | Some desks are busier than others. |
| Work stealing | Your colleague has finished their work and would like some of yours. |
| Nice value | Please be considerate of the other processes. |
| Real-time scheduling | This process's deadline is not a suggestion. |
| Priority inversion | Management is waiting for an intern who is waiting for everyone else. |
| Priority inheritance | The intern has temporarily been promoted. |

### Scheduling and competitive programming

The scheduling problem looks deceptively familiar.

You have jobs, processing times, priorities, deadlines, and a limited number of machines.

Surely this is just a greedy algorithm.

Unfortunately, the jobs can arrive dynamically, block on I/O, contend for locks, migrate between cores, interfere with caches, and acquire new priorities.

The judge is the physical universe.

There is no editorial.

## VIII. Virtual Memory: The Address Is a Lie

| Concept | Description |
|---|---|
| Virtual address | Where your program believes something lives. |
| Physical address | Where something actually lives. |
| MMU | The department responsible for reconciling these beliefs. |
| Page table | The official correspondence between imagined and physical locations. |
| TLB | A cache of the correspondence. |
| TLB miss | We must consult the paperwork. |
| TLB shootdown | Everyone must discard their outdated paperwork. Immediately. |
| Page fault | Your requested memory requires administrative attention. |
| Minor page fault | The memory is available without reading it from storage. We still have paperwork. |
| Major page fault | We need to retrieve something from storage. Please wait. |
| Demand paging | We will allocate resources when you actually need them. |
| Copy-on-write | You and your child may share this memory until one of you changes it. |
| Huge pages | The paperwork was becoming excessive. |
| Swap | Your RAM has acquired a storage-based retirement facility. |
| zram | Your RAM has acquired a compressed section of itself. |
| zswap | Your swap system has acquired a compressed waiting room. |
| Memory overcommit | We have promised more memory than we necessarily possess. |
| OOM killer | Management has determined that not everyone can remain employed. |

Every process is presented with a largely independent virtual address space.

Multiple processes can use the same virtual addresses while referring to entirely different physical memory.

Two programs can therefore disagree about what exists at address `0x400000`.

Both are correct.

The operating system is maintaining multiple simultaneous interpretations of reality.

### The page fault

A page fault is not necessarily an error.

It may be a completely ordinary part of demand paging.

A segmentation fault, on the other hand, is your program's interpretation of memory being formally rejected.

## IX. Memory Allocation: Who Owns This?

| Mechanism | Description |
|---|---|
| Stack | Temporary storage organized according to your current call hierarchy. |
| Heap | Storage whose administrative arrangements are more complicated. |
| `malloc()` | I would like some memory. |
| `calloc()` | I would like some memory that has been tidied up first. |
| `realloc()` | I have underestimated my requirements. |
| `free()` | I relinquish ownership. |
| Double free | I relinquish ownership again, despite no longer possessing it. |
| Use-after-free | I continue using something after relinquishing ownership. |
| Memory leak | I possess something, but have forgotten how to find or release it. |
| Fragmentation | We have sufficient space, distributed inconveniently. |
| Buddy allocator | Memory blocks have been assigned mathematically convenient siblings. |
| Slab allocator | Frequently used kernel objects have been granted prearranged accommodation. |
| SLUB | Slab allocation with different administrative arrangements. |
| jemalloc | Your heap allocator has developed performance ambitions. |
| tcmalloc | Your threads would prefer not to argue over every allocation. |
| Garbage collection | The runtime has volunteered to manage your abandoned possessions. |
| Reference counting | Your objects must maintain a record of their social relationships. |
| Rust ownership | Your memory allocation decisions must survive judicial review before execution. |

A C programmer manually manages memory.

A Java programmer delegates much of the responsibility to the runtime.

A Rust programmer argues with the compiler until the compiler is satisfied that the responsibility has been assigned correctly.

A Python programmer discovers that the actual memory management is happening in C.

## X. Interrupts: Excuse Me

| Mechanism | Description |
|---|---|
| Hardware interrupt | Excuse me. Something has happened. |
| Timer interrupt | Excuse me. Your time is up. |
| Software interrupt | Excuse me. I have deliberately interrupted myself. |
| Exception | Excuse me. Your current instruction requires attention. |
| NMI | Excuse me is not optional. |
| IRQ | Something would like the processor's attention. |
| APIC | The processor's attention has become a managed resource. |
| MSI | The device has submitted its interrupt electronically. |
| MSI-X | The device has several reasons to interrupt you. |
| DMA | The device would like to move data without involving the CPU in every byte. |
| IOMMU | The device's freedom to access memory has been administratively restricted. |
| Interrupt coalescing | Please collect your interruptions into a single email. |
| Polling | Has anything happened? Has anything happened? |
| NAPI | We have decided that interrupts and polling should cooperate. |

The processor is attempting to execute a program.

The timer, network card, storage controller, keyboard, and various other devices would all like to discuss unrelated matters.

This is modern computing.

## XI. Init Systems: The Protestant Reformation

| Init system | Description |
|---|---|
| SysVinit | Here is a directory of shell scripts. Execute them in the prescribed order. |
| systemd | What if the init system coordinated most of userspace? |
| OpenRC | We would prefer the init system to remain primarily an init system. |
| runit | Start the process. Keep it running. Why are we still discussing this? |
| s6 | Process supervision has become an engineering discipline. |
| dinit | Dependency-aware service management without the surrounding empire. |
| Upstart | An event-driven interpretation of initialization, now largely historical. |
| launchd | Apple has developed its own interpretation of service management. |

### The systemd debate

**Position A:** An integrated service manager provides consistent interfaces, dependency resolution, socket activation, logging, and resource management.

**Position B:** Why does PID 1 have an ecosystem?

Both positions have generated substantial quantities of mailing-list traffic.

Meanwhile, the service you actually wanted to start has failed because you forgot to reload the unit configuration.

### The systemd extended universe

| Component | Description |
|---|---|
| systemd | The service manager. |
| systemctl | Petition the service manager. |
| journald | The service manager has acquired a diary. |
| journalctl | Read the diary. |
| logind | Your login session has acquired an administrator. |
| networkd | The network has joined the ecosystem. |
| resolved | DNS has joined the ecosystem. |
| timedated | Time has joined the ecosystem. |
| homed | Your home directory has joined the ecosystem. |
| boot | The ecosystem has arrived before the kernel. |

At some point, a sufficiently integrated init system begins to resemble an operating system's operating system.

## XII. Display Servers: The Windowing Schism

| Technology | Description |
|---|---|
| X11 | We have designed a network-transparent windowing system. It is 1987. |
| Xorg | X11 has survived long enough to acquire historical obligations. |
| Wayland | We have reconsidered several decades of architectural decisions. |
| XWayland | We have reconsidered them, but your application hasn't. |
| Mir | Ubuntu once had additional ambitions. |
| DRM | The kernel would like to manage graphics hardware. Not that DRM. |
| KMS | Display modes have become a kernel responsibility. |
| GBM | Graphics buffers require standardized accommodation. |
| EGL | Your graphics API would like to communicate with the surrounding platform. |
| PipeWire | Screen sharing and multimedia routing have entered a common infrastructure. |
| xdg-desktop-portal | Your sandboxed application has submitted a request to interact with the outside world. |

### X11

An application can communicate with a display server, potentially over a network.

The application and the display server have distinct responsibilities.

Historically, applications connected to the same display server have enjoyed considerable visibility into one another's activities.

The architecture is remarkably flexible.

So is its interpretation of trust.

### Wayland

The compositor has assumed a more central role.

Applications submit buffers.

The compositor decides how they appear on the screen.

Screen capture, global shortcuts, and input handling require different arrangements.

A desktop user discovers that a utility they have used since 2009 no longer works.

A new protocol extension is proposed.

The mailing lists awaken.

## XIII. Desktop Environments: Interior Decorating as Ideology

| Desktop environment or WM | Description |
|---|---|
| GNOME | We have decided what a desktop should look like. |
| KDE Plasma | You may decide what every individual pixel should look like. |
| Xfce | Your desktop should not be the most demanding application on your computer. |
| LXQt | Your desktop has been assigned a modest resource budget. |
| Cinnamon | We would like the desktop to remain recognizably desktop-shaped. |
| MATE | GNOME 2 has refused to cease existing. |
| i3 | Your windows have been assigned rectangular territories. |
| Sway | i3, but the underlying theological position has changed. |
| Hyprland | Your windows have been assigned rectangular territories with elaborate animations. |
| dwm | Your configuration is C source code. |
| awesome | Your configuration is Lua. |
| Qtile | Your configuration is Python. |
| XMonad | Your configuration is a functional programming exercise. |
| bspwm | Your windows are a binary tree. Competitive programmers rejoice. |
| Openbox | Windows. Manage them. |
| FVWM | Your desktop remembers an earlier civilization. |
| Windows Explorer | Your file manager is also part of your desktop infrastructure. |
| Aqua | Your desktop has been professionally art-directed. |

The tiling window manager community has successfully converted opening a web browser into a tree-partitioning problem.

This is not a criticism.

## XIV. Audio: The Sound of Abstraction

| Technology | Description |
|---|---|
| OSS | The original Unix sound-system experience. |
| ALSA | Your sound card has been exposed through a Linux audio interface. |
| PulseAudio | We would like several applications to use the sound card simultaneously without negotiating directly. |
| JACK | Your audio applications have become a low-latency directed graph. |
| PipeWire | What if audio, video, and their routing graphs shared an infrastructure? |
| WirePlumber | The graph has acquired a policy manager. |
| Core Audio | Apple has provided a sophisticated multimedia infrastructure. |
| WASAPI | Windows has provided a modern audio interface. |
| ASIO | Musicians would like Windows to stop introducing unnecessary latency. |
| DirectSound | Your audio remembers an earlier Windows gaming ecosystem. |

### The Linux audio stack

```text
Application -> Audio API -> PipeWire -> ALSA
            -> Kernel driver -> Hardware
```

The user hears nothing.

Every component reports that it is functioning correctly.

The default sink is an HDMI monitor that does not contain speakers.

## XV. Executable Formats and ABIs: The Passport Office

| Format or mechanism | Description |
|---|---|
| ELF | Here are the segments, sections, symbols, and several opportunities for confusion. |
| PE | Windows would like your executable to carry the appropriate paperwork. |
| Mach-O | Apple has selected a different binary container. |
| Fat binary | Your executable contains several architectural identities. |
| a.out | Executables before we developed more elaborate expectations. |
| COFF | Executables have acquired standardized administrative structure. |
| ABI | We have agreed on how compiled programs interact. Do not change your mind. |
| Calling convention | Here is where the arguments go. Please remember who preserves the registers. |
| Symbol table | Here are the names of things. |
| Relocation | Some addresses were provisional. |
| PLT | The function lives elsewhere. Please consult the intermediary. |
| GOT | Here is where elsewhere currently is. |
| Dynamic linker | Your executable has dependencies it would like to meet at runtime. |
| Static linking | Your executable has brought its dependencies with it. |
| PIE | Your executable would prefer not to live at a predictable address. |
| ASLR | Your address space has been rearranged for security reasons. |
| NX | These bytes are data. They are not instructions. |
| Stack canary | The stack has been issued a tamper-evident seal. |
| RELRO | Certain relocation-related structures have been placed under additional protection. |
| CFI | Your indirect control transfers must remain within an approved interpretation of the program. |

The executable is not simply a collection of machine instructions.

It is a formally structured document explaining to the operating system how those instructions would like to exist.

The operating system reserves the right to reject the application.

```text
Exec format error
```

Your passport is invalid.

## XVI. Compatibility Layers: Theological Translation

| Technology | Description |
|---|---|
| Wine | Windows applications, without Windows. Please stop calling it an emulator. |
| Proton | Wine has been granted a gaming department. |
| DXVK | Direct3D has learned to speak Vulkan. |
| VKD3D-Proton | Direct3D 12 has learned to speak Vulkan, with considerable effort. |
| Rosetta 2 | Your processor speaks ARM. Your application has not received the memo. |
| FEX | Your x86 application has arrived in an ARM environment. |
| Box64 | Your application has brought the wrong instruction set. We can discuss this. |
| WSL 1 | Linux system calls have been introduced to Windows infrastructure. |
| WSL 2 | Windows has installed a Linux kernel in a lightweight virtual machine. |
| Cygwin | Windows has acquired a POSIX accent. |
| MSYS2 | Windows has acquired a Unix-like development environment and a package manager. |
| Darling | Wine, but the applications are from a different denomination. |

A compatibility layer is an engineering effort to convince an application that it is running somewhere it isn't.

The application may never know the difference.

The user will know the difference when the application opens a file dialog.

## XVII. Virtualization: Computers All the Way Down

| Technology | Description |
|---|---|
| Type 1 hypervisor | The hardware has been assigned a landlord. |
| Type 2 hypervisor | The landlord is renting from another landlord. |
| KVM | The Linux kernel has acquired virtualization responsibilities. |
| QEMU | Your computer is another computer's software project. |
| Xen | Several operating systems have agreed to coexist under supervision. |
| Hyper-V | Windows has entered the property management business. |
| VMware | Your virtual infrastructure has a licensing department. |
| VirtualBox | Your laptop contains another laptop. |
| Virtio | The virtual hardware would prefer not to impersonate obsolete physical hardware. |
| PCI passthrough | This virtual machine has been granted exclusive use of a physical possession. |
| Nested virtualization | The tenant has become a landlord. |
| Live migration | Your computer has moved to another computer without stopping being your computer. |
| Snapshot | Your entire computer has become a historical artifact. |

A virtual machine is a computer running inside another computer.

A nested virtual machine is a computer running inside a computer running inside another computer.

Eventually, someone will attempt to run Docker inside WSL inside a Windows virtual machine hosted by Linux.

The physical processor would like to know what the original task was.

## XVIII. Containers: Shared-Kernel Apartment Complexes

| Technology | Description |
|---|---|
| chroot | Your process has been given a different interpretation of `/`. |
| PID namespace | Your process believes it is the first process in existence. |
| Mount namespace | Your process has its own filesystem geography. |
| Network namespace | Your process has its own networking infrastructure. |
| User namespace | Your process's identity is context-dependent. |
| cgroups | Your process has been issued a resource allowance. |
| seccomp | Your process has been given a restricted system-call vocabulary. |
| Linux capabilities | Root privileges have been divided into smaller administrative permissions. |
| Docker | Your application has brought its own apartment. |
| Podman | Docker-like apartment management without requiring a central daemon. |
| LXC | Your apartment resembles an entire operating system. |
| Kubernetes | The apartment complex has become a municipality. |
| Helm | The municipality has developed standardized construction plans. |
| OCI | We have standardized the apartments and their management interfaces. |

Containers are not virtual machines.

They generally share the host kernel while isolating aspects of userspace.

This distinction is very important.

It will nevertheless be explained incorrectly in several corporate presentations.

## XIX. Security Models: Original Sin

| Technology | Description |
|---|---|
| Unix DAC | You own the file. You decide who can access it, within applicable constraints. |
| MAC | An additional authority has opinions about your decisions. |
| SELinux | The operation has violated a formally defined security policy. |
| AppArmor | Your application has violated its behavioral profile. |
| Landlock | Your process would like to restrict its own future behavior. |
| pledge | Your program has promised not to do certain things. |
| unveil | Your program has been granted a limited view of the filesystem. |
| UAC | Windows would like you to confirm that you meant to do that. |
| SIP | macOS has decided that even root should not be permitted to modify certain things. |
| Gatekeeper | Apple would like additional information about this application. |
| Secure Boot | Your boot chain must present acceptable credentials. |
| Measured Boot | Your boot chain's components have been recorded for subsequent verification. |
| TPM | Cryptographic trust has acquired dedicated hardware. |
| Sandbox | Your application has been placed in a supervised play area. |

OpenBSD's security philosophy is particularly refreshing.

Instead of providing every conceivable feature and subsequently attempting to secure them, it frequently begins by asking whether the feature needs to exist.

This is a difficult question for software companies.

## XX. Booting: The Creation Myth

| Stage | Description |
|---|---|
| Power-on | Let there be voltage. |
| CPU reset | The processor has been assigned an initial location from which to contemplate existence. |
| POST | Do the essential components appear to exist? |
| BIOS | Firmware from the ancient scriptures. |
| UEFI | Firmware has developed a filesystem, executable formats, networking capabilities, and considerable ambition. |
| Boot manager | Which operating system would you like to believe in today? |
| GRUB | Your bootloader has its own command line and configuration language. |
| systemd-boot | We would like the boot menu to be less of an undertaking. |
| rEFInd | Your bootloader has acquired graphic design. |
| initramfs | A temporary userspace has arrived to locate the permanent userspace. |
| Kernel initialization | The hardware is being introduced to the operating system. |
| PID 1 | The first ordinary userspace process has arrived. |
| Display manager | Please identify yourself. |
| Desktop | Civilization has been established. |

### An Arch Linux boot sequence

The firmware successfully loads the bootloader.

The bootloader successfully loads the kernel.

The kernel successfully loads the initramfs.

The initramfs successfully locates the root filesystem.

The root filesystem successfully provides userspace.

The service manager successfully starts the display manager.

The display manager successfully launches the compositor.

The compositor displays a black screen.

We have successfully established approximately seven layers of infrastructure beneath the problem.

## XXI. Signals: Passive-Aggressive Interprocess Communication

| Signal | Translation |
|---|---|
| SIGINT | The user would like you to stop. |
| SIGTERM | Please conclude your affairs. |
| SIGKILL | The discussion has concluded. |
| SIGSTOP | Stop executing. This is not negotiable. |
| SIGCONT | You may resume your affairs. |
| SIGSEGV | Your interpretation of memory is unacceptable. |
| SIGBUS | Your memory access has encountered a more specific architectural objection. |
| SIGILL | That is not an instruction you may execute. |
| SIGFPE | Your arithmetic has encountered an exceptional circumstance. |
| SIGABRT | The program has formally rejected its own current state. |
| SIGPIPE | The other end of the pipe has lost interest in receiving data. |
| SIGHUP | Your terminal has left. Alternatively, please reconsider your configuration. |
| SIGCHLD | Your child has experienced a change in status. |
| SIGUSR1 | Something has happened. Consult the application documentation. |
| SIGUSR2 | Something else has happened. Consult the application documentation again. |

`SIGTERM` is a request.

`SIGKILL` is a kernel decision.

Neither guarantees that a task stuck in certain forms of uninterruptible kernel sleep will immediately disappear.

Even administrative authority has to wait for I/O.

## XXII. Shells: The Language of Prayer

| Shell | Description |
|---|---|
| sh | The ancient scriptures. |
| Bash | The ancient scriptures, with extensive annotations. |
| Zsh | Bash-like interaction with additional customization ambitions. |
| Fish | What if the shell was pleasant to use without six configuration files? |
| Dash | We would like the scripts to start quickly. |
| Ksh | Enterprise Unix remembers. |
| Tcsh | What if shell syntax resembled C just enough to cause problems? |
| Nushell | Your command output has become structured data. |
| PowerShell | Your command output has become an object graph. |
| CMD | Windows remembers DOS. |
| BusyBox ash | Your shell and approximately one hundred utilities share accommodation. |

### The Unix pipeline

One program produces bytes.

Another program consumes bytes.

The programs need not know anything about each other's internal implementation.

This is a remarkably elegant compositional abstraction.

It is also why a systems administrator can construct a seven-stage pipeline to extract a number from a text file that could have been represented as structured data in the first place.

## XXIII. Package Managers: Ecclesiastical Administration

| Package manager | Description |
|---|---|
| APT | Your dependencies have been reviewed by a committee. |
| dpkg | Here is the package. Dependencies are a separate administrative matter. |
| pacman | We have updated everything. Please read the announcements. |
| AUR | Someone on the internet has provided a recipe. |
| yay | The recipe collection has acquired a convenient interface. |
| paru | The recipe collection has acquired a Rust implementation of a convenient interface. |
| DNF | RPM dependency resolution has developed modern administrative capabilities. |
| RPM | Your package has arrived with metadata and institutional expectations. |
| Portage | Your software has arrived as an assignment for your compiler. |
| XBPS | Package management without several layers of ceremony. |
| APK | Package management on a modest resource budget. |
| Nix | Your dependencies have become an immutable graph. |
| Guix | Your dependencies have become an immutable graph described using Scheme. |
| Flatpak | Your application has brought a runtime and a sandbox. |
| Snap | Your application has brought a compressed filesystem and an ecosystem. |
| AppImage | Your application has brought its luggage. |
| Homebrew | macOS has acquired a community-maintained software repository. |
| winget | Windows has remembered that command-line package management is useful. |
| Chocolatey | Windows software installation, with confectionery branding. |

Package managers solve the problem of manually installing software.

They introduce the problem of understanding why a package that depends on another package cannot be installed because a third package requires a different version of the second package.

USACO would classify this as a graph problem.

The package manager would classify it as Tuesday.

## XXIV. Operating System Updates: Divine Intervention

| Operating system | Update philosophy |
|---|---|
| Windows | We have scheduled an update. Your schedule has been considered. |
| macOS | Please allocate sufficient storage, time, and emotional resources. |
| Debian Stable | We have selected carefully considered changes. |
| Fedora | The future is now, within a supported release cycle. |
| Arch | The future is now. All of it. |
| Gentoo | The future will arrive after compilation. |
| NixOS | The future is a new generation. The past remains selectable. |
| Android | The update exists. Please consult your device manufacturer. |
| iOS | The update exists. Your device may or may not be invited. |
| FreeBSD | The base system and third-party packages have distinct administrative arrangements. |

### The rolling-release paradox

An Arch user installs the latest kernel, compiler, graphics stack, libraries, desktop environment, and applications.

Everything works.

The user becomes concerned.

Surely something should have happened.

## XXV. The Fundamental Laws of Operating Systems

**First law:** The operating system exists to abstract the hardware. Debugging the operating system requires understanding the hardware.

**Second law:** Everything is a file until it becomes an ioctl.

**Third law:** Root is not necessarily the highest authority.

**Fourth law:** A process can have terminated without ceasing to exist administratively.

**Fifth law:** A page fault is not necessarily a fault.

**Sixth law:** Free memory is not necessarily wasted memory, but useful memory is not necessarily reported as free.

**Seventh law:** The fastest context switch is the one you didn't need.

**Eighth law:** An application is portable until it encounters a platform.

**Ninth law:** The kernel ABI is sacred. The internal kernel API is subject to theological revision.

**Tenth law:** Containers are not virtual machines, regardless of the diagram in the sales presentation.

**Eleventh law:** Every sufficiently ambitious desktop environment eventually develops its own ecosystem.

**Twelfth law:** Every sufficiently ambitious init system eventually develops its own mailing-list controversy.

**Thirteenth law:** The Unix philosophy is simple. Its accumulated implementations are not.

**Fourteenth law:** Reproducible configuration does not imply correct configuration.

**Fifteenth law:** Given enough abstraction, every computer can contain another computer.

**Sixteenth law:** The operating system that gives you the most freedom also gives you the most opportunities to exercise that freedom incorrectly.

**Seventeenth law:** The number of hours spent customizing a development environment is not necessarily correlated with the number of lines of code subsequently written.

**Eighteenth law:** Every operating system is terrible in a sufficiently specific context.

---

Humanity has developed operating systems capable of scheduling thousands of concurrent processes, virtualizing physical hardware, isolating mutually untrusted applications, managing terabytes of memory, and providing sophisticated abstractions over nearly every component of a modern computer.

And yet, somewhere, a Linux user is reading a forum thread from 2014.

The thread describes their exact problem.

The final post reads:

> *Never mind, fixed it.*

No solution is provided.

*Kernel. Sacred.*
