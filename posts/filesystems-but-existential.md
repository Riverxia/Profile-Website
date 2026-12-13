---
title: Filesystems, but Existential
date: 2026-12-04
description: An unnecessarily disrespectful investigation into the persistence of information.
tags: linux, filesystems, storage, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful investigation into the persistence of information.*

What is a file?

Is it a sequence of bytes? An inode? A directory entry? A collection of extents? An object with metadata? A temporary representation of kernel state?

Can a file exist without a name? Can two names refer to the same file? Can a file continue to exist after being deleted?

Unix has answered all of these questions.

Unfortunately, the answers have generated additional questions.

## I. The Major Filesystems

| Filesystem | Description |
|---|---|
| FAT12 | We have approximately seven bytes of storage. Let's organize them. |
| FAT16 | FAT12 has discovered larger numbers. |
| FAT32 | Your file is too large. It is 1996. |
| exFAT | FAT32 has discovered even larger numbers. |
| NTFS | Your files have permissions you didn't know existed. |
| ReFS | NTFS has developed concerns about its long-term health. |
| ext2 | Files. |
| ext3 | Files, with a diary. |
| ext4 | Files, with a better diary. It works. Go away. |
| XFS | Large files. Serious business. |
| Btrfs | What if your filesystem was also a time machine? |
| ZFS | Your filesystem has become a storage philosophy. |
| Bcachefs | What if we combined several excellent ideas and an enormous amount of ambition? |
| F2FS | The storage medium is flash. Perhaps we should acknowledge that. |
| HFS+ | Your Mac remembers the twentieth century. |
| APFS | Your Mac has several volumes. You can see approximately one of them. |
| UFS | Unix has been doing this since before you were born. |
| JFS | IBM has entered the filesystem discussion. |
| ReiserFS | A fascinating historical artifact with an exceptionally unfortunate history. |
| MINIX FS | A filesystem small enough to explain in a textbook. |
| ISO 9660 | Your files have been engraved onto a shiny circle. |
| UDF | The shiny circle has become considerably more sophisticated. |
| SquashFS | Your files have been compressed into a small, immutable brick. |
| EROFS | SquashFS, but we have additional performance considerations. |
| tmpfs | Your files are a temporary philosophical construct. |

The ideal filesystem is fast, reliable, space-efficient, portable, resilient, easy to recover, and supported everywhere.

Please select approximately four of these properties.

## II. FAT: The Cockroach of Computing

FAT is technologically ancient.

It lacks many features considered fundamental to modern filesystems. It has limited metadata capabilities, no native Unix permissions, and, in its FAT32 incarnation, a maximum individual file size of just under 4 GiB.

It is also supported by practically everything.

| Technology | Relationship with FAT |
|---|---|
| Windows | Of course. |
| Linux | Naturally. |
| macOS | Fine. |
| Digital cameras | Absolutely. |
| UEFI firmware | Welcome aboard. |
| Car stereos | Probably. |
| Printers | Somehow. |
| Embedded devices | We have 32 KB of RAM. Thank you. |

FAT32 is the filesystem equivalent of a Nokia 3310.

Nobody is particularly impressed by its capabilities, but it will probably outlive several of its replacements.

**exFAT:** What if we kept the interoperability and stopped pretending that 4 GiB was an unreasonable amount of data?

## III. Unix: Everything Is a File

Unix famously embraces the philosophy that everything is a file.

This is not strictly true, but it is sufficiently true to cause considerable confusion.

| Path | Description |
|---|---|
| `/` | Everything begins here. |
| `/home` | Your stuff. |
| `/root` | God's stuff. |
| `/etc` | Configuration files and historical naming decisions. |
| `/usr` | Most of the operating system, despite what the name might suggest. |
| `/bin` | Programs. Possibly a symlink to more programs. |
| `/sbin` | Programs with administrative ambitions. |
| `/lib` | Things your programs cannot emotionally function without. |
| `/var` | Things that keep changing. |
| `/tmp` | Things that shouldn't become emotionally attached to existence. |
| `/opt` | Third-party software has been granted its own territory. |
| `/boot` | The reason your computer might turn on tomorrow. |
| `/mnt` | Something is visiting. |
| `/media` | Something is visiting, automatically. |
| `/srv` | Things we provide to other computers. |
| `/run` | The operating system's short-term memory. |
| `/lost+found` | Your filesystem has recovered something. It would prefer not to discuss the circumstances. |

Windows assigns letters to drives.

Unix takes an entire storage device and attaches it to an arbitrary directory.

The directory may already contain files. Mounting another filesystem there temporarily obscures them.

They still exist.

You just cannot see them.

Welcome to philosophy.

## IV. Linux Pseudo-Filesystems: The Files Are a Lie

| Filesystem | Description |
|---|---|
| procfs | The kernel has published its internal monologue. |
| sysfs | Your hardware has become a directory structure. |
| devtmpfs | Your devices have become files. |
| tmpfs | RAM wearing a filesystem costume. |
| ramfs | RAM wearing a filesystem costume without an inherent size limit. |
| debugfs | The kernel has stopped pretending its internals are private. |
| tracefs | The kernel has started documenting its every movement. |
| configfs | Create a directory. Configure a kernel object. Somehow. |
| cgroupfs | Your processes have been assigned a resource budget. |
| securityfs | Security mechanisms have requested their own administrative office. |
| efivarfs | Your motherboard's firmware variables are now accessible from Linux. Consider the implications. |
| overlayfs | Two filesystems in a trench coat pretending to be one filesystem. |
| FUSE | What if the filesystem was just some guy in userspace? |

The contents of `/proc/cpuinfo` are not stored in a conventional file on your SSD.

The kernel generates them when requested.

You are reading a file that is not really a file, from a filesystem that is not really storing files.

It works with `cat`.

Unix considers this sufficient justification.

## V. Special Devices: Applied Metaphysics

| Device | Description |
|---|---|
| `/dev/null` | Your data has achieved enlightenment. |
| `/dev/zero` | An infinite supply of nothing. |
| `/dev/full` | An infinite supply of administrative rejection. |
| `/dev/random` | The kernel has provided unpredictability. |
| `/dev/urandom` | The kernel has provided unpredictability, without most of the historical waiting. |
| `/dev/tty` | Your terminal would like to speak directly. |
| `/dev/pts` | Your terminal is a simulation of a terminal. |
| `/dev/loop0` | A file has become a disk. |
| `/dev/sda` | A disk has become a file. |
| `/dev/nvme0n1` | A very fast disk has become a very long filename. |
| `/dev/mapper` | Your disk is actually several layers of abstraction. |

`/dev/null` accepts an unlimited amount of data without storing any of it.

`/dev/zero` produces an unlimited amount of zero bytes without storing any of them.

Linux has successfully implemented both a bottomless pit and an infinite fountain.

They have permissions.

## VI. Links: The Ship of Theseus, but Inodes

| Concept | Description |
|---|---|
| Inode | The file's actual identity, minus its name. |
| Directory entry | A name associated with an inode. |
| Hard link | One file. Two names. Neither is the original. |
| Symbolic link | A file whose contents are directions to another file. |
| Broken symlink | Directions to somewhere that no longer exists. |
| Bind mount | This directory is also over there. |
| Reflink | Two files sharing the same underlying data until one develops independent ambitions. |
| Unlink | Remove the name. We'll discuss existence later. |
| Open file descriptor | I know the file personally. I do not require its name. |

Consider a file called `a.txt`.

Create a hard link called `b.txt`.

Delete `a.txt`.

```sh
ln a.txt b.txt
rm a.txt
```

Has the original file been deleted?

No.

Which name was the original file?

Neither name possesses a privileged relationship with the inode.

Now delete `b.txt` while a process still has the file open.

Does the file exist?

Yes, for the process holding it open.

Can you find it through its former directory entries?

No.

Does it still consume storage?

Yes.

The file has no name, cannot be reached through its previous paths, and has been explicitly deleted.

It continues to exist.

Unix has accidentally implemented a graduate-level philosophy seminar.

## VII. Permissions: Administrative Existentialism

| Permission | Description |
|---|---|
| Read | You may observe the file. |
| Write | You may alter the file. |
| Execute | You may ask the kernel to interpret the file as instructions. |
| Owner | The file's designated responsible adult. |
| Group | Collective administrative responsibility. |
| Other | Everyone else. |
| ACL | The basic permission model was insufficiently bureaucratic. |
| Extended attributes | The file has additional personal information. |
| SUID | This program has acquired its owner's effective identity. |
| SGID | Group identity has entered the conversation. |
| Sticky bit | You may participate in this directory, but you may not casually remove everyone else's files. |
| Immutable attribute | The file has declined further modification. |
| SELinux | Your permissions say yes. An additional security policy says no. |
| AppArmor | Your application has been issued a behavioral contract. |

### Octal permissions

| Mode | Translation |
|---|---|
| 644 | You may look. I may edit. |
| 755 | Everyone may execute. I retain editorial control. |
| 600 | This is none of your business. |
| 700 | This is none of your business, but executable. |
| 777 | The administrator has chosen to postpone understanding permissions. |
| 000 | Nobody gets anything through ordinary discretionary permissions. |

The Unix permission model is elegantly compact.

Unfortunately, a complete answer to whether a process can access a file may involve ownership, group membership, mode bits, ACLs, capabilities, mount options, namespaces, mandatory access controls, and whether the filesystem is feeling cooperative.

`Permission denied`

Thank you for the comprehensive diagnostic information.

## VIII. Journaling: Filesystems with Diaries

A journaling filesystem records information about pending changes so that it can recover a consistent state after an interruption.

In other words, the filesystem has learned that it cannot trust the power supply.

| Mechanism | Description |
|---|---|
| Metadata journaling | I remember what I was doing to the organizational structure. |
| Data journaling | I remember what I was doing to the contents, too. |
| Write-ahead logging | Before I do something, I write down what I intend to do. |
| Journal replay | Something happened. Let's consult the diary. |
| Checkpoint | We have reached a point at which the paperwork can be consolidated. |
| fsck | Your filesystem has been summoned for questioning. |
| Dirty bit | Something may have happened. |
| Clean unmount | Nothing happened that requires an investigation. |

A journal helps maintain filesystem consistency.

It does not guarantee that every unsaved document survives a power interruption.

The filesystem remembers its administrative responsibilities.

Your word processor's responsibilities are a separate matter.

## IX. Copy-on-Write: The Past Refuses to Die

Traditional in-place updates overwrite existing storage locations.

Copy-on-write filesystems take a different approach.

Instead of immediately replacing the old data, they write the modified data elsewhere and update the references.

The old data may remain accessible through snapshots or other references.

| Feature | Description |
|---|---|
| Copy-on-write | I have changed, but my previous self may still exist. |
| Snapshot | The filesystem remembers who it used to be. |
| Read-only snapshot | The past is not accepting amendments. |
| Writable snapshot | We have created an alternate timeline. |
| Reflink | Two files share a childhood. |
| Deduplication | These bytes are identical. Why are we paying rent twice? |
| Compression | Your data has been encouraged to occupy less physical space. |
| Checksum | Your data has been issued a mathematical identity document. |
| Scrub | The filesystem is conducting a wellness check on its stored data. |
| Rollback | We have reconsidered the present. |
| Send/receive | I would like to export this particular timeline. |

### Btrfs

Btrfs offers subvolumes, snapshots, compression, checksumming, reflinks, and integrated multi-device storage.

An Arch Linux user can spend three hours configuring a snapshot system that allows them to recover from the consequences of spending three hours configuring Arch Linux.

### ZFS

ZFS is not merely a filesystem.

ZFS is a worldview.

| ZFS concept | Description |
|---|---|
| zpool | Your disks have formed a collective. |
| vdev | A smaller collective within the collective. |
| Dataset | A filesystem with its own administrative preferences. |
| Zvol | The filesystem has decided to become a block device. |
| ARC | RAM has been recruited into the storage department. |
| L2ARC | The cache has acquired a cache. |
| ZIL | Synchronous writes have requested formal documentation. |
| SLOG | The synchronous-write documentation has acquired dedicated hardware. |
| RAID-Z | Parity, but integrated into the storage philosophy. |

You do not simply install ZFS.

You begin having opinions about ECC memory, record sizes, storage topology, and whether hardware RAID controllers should be permitted near your server.

## X. Storage Abstraction: A Disk Is Never Just a Disk

| Technology | Description |
|---|---|
| MBR | We have four primary partition slots. Surely that's enough. |
| Extended partition | We have discovered that it wasn't enough. |
| GPT | We have abandoned the previous numerical assumptions. |
| LVM | Your partitions have become negotiable. |
| LVM thin provisioning | We have promised storage that does not necessarily exist yet. |
| Device mapper | This block device is a mathematical interpretation of another block device. |
| LUKS | Your disk has secrets. |
| dm-crypt | Your secrets are being encrypted at the block layer. |
| dm-verity | Your block device has been asked to prove its integrity. |
| dm-cache | Your slow disk has acquired a fast assistant. |
| Loop device | Your file has become a disk. Again. |
| VHDX | Your disk is a Windows file. |
| QCOW2 | Your disk is a file with alternate timelines. |
| Raw disk image | Disk. But file. |

A perfectly ordinary Linux installation may consist of:

```text
Physical SSD
  -> GPT partition
     -> LUKS container
        -> LVM physical volume
           -> Volume group
              -> Logical volume
                 -> Filesystem
                    -> Subvolume
                       -> Directory
                          -> File
```

You wanted to store a JPEG.

The storage stack would like to discuss ontology.

## XI. RAID: Collective Responsibility

| RAID level | Description |
|---|---|
| RAID 0 | Two disks. Twice the opportunities for everything to go wrong. |
| RAID 1 | Two disks have agreed to remember the same thing. |
| RAID 5 | We can tolerate one disk developing other plans. |
| RAID 6 | We have made allowances for a second disk developing other plans. |
| RAID 10 | Mirroring and striping have entered a mutually beneficial arrangement. |
| JBOD | Disks. Plural. |
| Hot spare | A disk waiting for its colleague to disappoint management. |
| Rebuild | Everyone is working overtime. Please do not introduce additional problems. |
| Degraded array | We are still operational, but the atmosphere is tense. |
| Hardware RAID | Your storage controller has opinions and proprietary metadata. |
| Software RAID | Your operating system has opinions and source code. |

RAID is not a backup.

A redundant filesystem is not a backup.

A snapshot on the same storage pool is not an independent backup.

A second copy of a file in a different directory on the same disk is not a backup against disk failure.

Storage engineers have spent decades repeating these statements.

Someone will nevertheless discover them experimentally.

## XII. Network Filesystems: Your Files Live Elsewhere

| Filesystem or protocol | Description |
|---|---|
| NFS | Your files live elsewhere. Unix would prefer you didn't notice. |
| SMB | Your files live elsewhere. Windows would like your credentials. |
| SSHFS | Your SSH connection has become a directory. |
| WebDAV | HTTP is attempting to become a filesystem. |
| CephFS | Your files live across an entire distributed storage cluster. |
| GlusterFS | Several servers have agreed to present a unified identity. |
| Lustre | The supercomputer has extremely ambitious storage requirements. |
| AFS | Your files have an institutional affiliation. |
| 9P | Everything is a file, including things on other computers. |
| virtio-fs | Your virtual machine would like to borrow your directory. |
| rclone mount | The cloud is now pretending to be a local disk. |

The most entertaining property of a network filesystem is that a directory listing can become a networking problem.

You typed `ls`.

The kernel is waiting for a server in another building.

Your terminal has entered a philosophical state known as uninterruptible sleep.

## XIII. Filesystem Utilities: Administrative Tools of Judgment

| Utility | Description |
|---|---|
| `ls` | What exists here? |
| `ls -a` | What exists here that you weren't telling me about? |
| `stat` | I would like the file's complete biography. |
| `file` | What are you, really? |
| `find` | I know you're somewhere. |
| `locate` | I remember where you were. |
| `du` | How much storage are these things occupying? |
| `df` | How much storage does the filesystem believe is available? |
| `lsblk` | How many layers of storage abstraction have I created? |
| `blkid` | Identify yourself. |
| `mount` | You belong here now. |
| `umount` | Please leave. |
| `lsof` | Who is still holding onto this thing? |
| `sync` | Please finish what you said you had done. |
| `fsync` | Specifically this thing. |
| `fstrim` | These storage blocks are no longer required. |
| `mkfs` | We are beginning a new civilization. |
| `fsck` | We are investigating the remains of the previous civilization. |
| `testdisk` | The previous civilization may have left archaeological evidence. |
| `photorec` | We have abandoned the directory structure and begun excavating the bytes. |
| `dd` | Bytes. From here to there. I will not question your intentions. |

### The eternal `df` versus `du` dispute

```text
df:   The disk is full.
du:   I cannot find enough files to explain that.
lsof: Have you considered the files that no longer have names?
df:   Thank you.
```

The storage was occupied by a deleted log file that a process still had open.

The file was gone.

The file was there.

Both utilities were correct.

## XIV. Error Messages: The Filesystem Expresses Its Feelings

| Error | Translation |
|---|---|
| ENOENT | That thing does not exist. Or something on the way to it doesn't. |
| EEXIST | That thing already exists. |
| EACCES | You are not authorized to interact with that thing. |
| EPERM | That operation is not permitted, for reasons beyond ordinary access checks. |
| ENOSPC | We have run out of something necessary. Not necessarily bytes. |
| EDQUOT | We have space. You personally do not. |
| EROFS | You may observe reality, but you may not alter it. |
| EIO | Something went wrong at a lower level. Good luck. |
| EBUSY | Someone is still using this. |
| EXDEV | Your request has crossed a filesystem boundary. |
| ELOOP | Your symbolic links have become excessively philosophical. |
| ENOTDIR | That is not a directory. |
| EISDIR | That is, in fact, a directory. |
| ENOTEMPTY | The directory has unresolved attachments. |
| ESTALE | The file you remember is no longer the file we recognize. |
| EFBIG | Your file has exceeded the applicable ambitions of this system. |

The most beautiful filesystem error is `ENOSPC`.

You can have gigabytes of available storage and still receive it because you have exhausted your inodes or some other allocation resource.

You have space.

You have no space.

Both statements are simultaneously true.

## XV. Flash Storage: The Hardware Is Also Lying

An SSD does not generally overwrite physical flash cells in the straightforward manner suggested by a block device interface.

Instead, it uses a flash translation layer, wear leveling, garbage collection, and other mechanisms to manage the underlying medium.

| Mechanism | Description |
|---|---|
| FTL | The physical location of your data is none of your business. |
| Wear leveling | All flash cells deserve an equitable distribution of suffering. |
| Garbage collection | The SSD is reorganizing its personal belongings. |
| TRIM | The operating system has informed the SSD that certain memories are no longer necessary. |
| Overprovisioning | The SSD has storage it did not tell you about. |
| SLC cache | The SSD is temporarily pretending to be more expensive storage. |
| TLC | Three bits per cell. |
| QLC | Four bits per cell. The cell has additional responsibilities. |
| Write amplification | You wrote one thing. The SSD wrote several things. |
| SMART | The disk has provided a self-assessment. This is not a guarantee of its future behavior. |
| NVMe | Storage has finally escaped the architectural assumptions of spinning metal. |

An SSD may retain old physical data after the logical contents have changed.

The filesystem does not necessarily know where those physical bytes reside.

The operating system has delegated that knowledge to the controller.

The controller has declined to elaborate.

## XVI. The Cloud: Files, but Someone Else's

| Technology | Description |
|---|---|
| S3 | Your file is an object. Your directory is a naming convention. |
| Object storage | Stop asking for POSIX semantics. |
| Block storage | Here is a disk. Please ignore the fact that it is in a data center. |
| Cloud file storage | A network filesystem with a billing department. |
| Versioning | Your mistakes have become billable historical artifacts. |
| Lifecycle policy | Your data has been issued a retirement plan. |
| Cold storage | Your files are available, in a geological sense. |
| Egress fees | You are welcome to have your data back. For a fee. |
| Eventual consistency | We will agree on reality eventually. |
| Strong consistency | We have made a more substantial commitment to agreeing on reality. |

Cloud storage solves the problem of having insufficient physical storage in your immediate vicinity.

It replaces this problem with the considerably more abstract problem of having insufficient money.

## XVII. Backups: Regret, Preventatively Managed

| Mechanism | Description |
|---|---|
| Full backup | Remember everything. |
| Incremental backup | Remember what has changed since the previous backup. |
| Differential backup | Remember what has changed since the last full backup. |
| Versioned backup | Remember my previous mistakes, too. |
| Off-site backup | Remember everything somewhere else. |
| Immutable backup | The past has acquired legal protection. |
| Deduplicated backup | We have already remembered that particular sequence of bytes. |
| Restore | We would like the past to become the present. |
| Restore test | We would like evidence that this is actually possible. |

A backup that has never been tested is a hypothesis.

A successful restore is experimental confirmation.

The difference between these two states becomes particularly important at approximately 2:00 AM.

## XVIII. The Fundamental Laws of Storage

**First law:** A file is not necessarily its name.

**Second law:** A directory is not necessarily where its contents physically reside.

**Third law:** Deleting a file does not necessarily cause its data to immediately cease existing.

**Fourth law:** Saving a file does not necessarily mean its contents have reached persistent storage.

**Fifth law:** Free storage space does not necessarily imply the ability to create a file.

**Sixth law:** Redundancy is not a backup.

**Seventh law:** Compression makes data smaller. Deduplication makes repeated data less repetitive. Neither makes your storage requirements stop growing.

**Eighth law:** Every sufficiently advanced filesystem eventually becomes a volume manager.

**Ninth law:** Every sufficiently advanced volume manager eventually becomes a philosophical problem.

**Tenth law:** The importance of a file is inversely proportional to the number of verified backups that exist.

**Eleventh law:** The filesystem's definition of available space and the user's definition of available space are separate academic disciplines.

**Twelfth law:** Everything is a file, except the things that aren't, many of which can nevertheless be accessed through files.

**Thirteenth law:** The storage medium is replaceable. The data may not be.

**Fourteenth law:** A successful write proves considerably less than you think it does.

---

Humanity has developed storage systems capable of retaining petabytes of information, verifying data integrity through mathematical checksums, recovering from hardware failures, maintaining historical snapshots, and distributing files across continents.

And yet, somewhere, an Arch Linux user is staring at a terminal displaying:

```text
No space left on device
```

There are 87 GiB free.

*Bytes. Allegedly.*
