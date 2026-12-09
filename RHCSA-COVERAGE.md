# Native RHEL practice coverage

The v5 active catalog uses the real RHEL installation. Existing shell, file, process and permission drills remain. Native exercises cover local accounts, password aging, sudo, hostnames, timezone, chrony, systemd services and timers, cron, journald, rsyslog, tmpfiles, SELinux, firewalld, IPv4/IPv6 addressing, routes and DNS, SSH server policy, real RPM transactions and DNF repositories, Flatpak, swap, tmpfs, XFS, ext4, LVM, NFS, autofs, TuneD, default target and persistent boot arguments.

IPv6 exercises also cover address expansion and compression, address types, /48, /56 and /64 network prefixes, subnet membership, loopback reachability, persistent static routes and address troubleshooting.

Device exercises use automatically detected VM hardware. Disk exercises fall back to swap or tmpfs when no unmounted disk exists. Some tasks require optional packages or Internet access. The catalog is not a claim of exhaustive EX200 coverage. Interactive root password recovery, a genuinely boot-blocking fstab fault, full LVM extension and a multi-host SSH setup remain to be added as native scenarios. Real VM validation is required.

## Balanced training update (v5.0.3)

Seven categories use random family selection while preserving task IDs and history. New drills: RPM removal, Flatpak remote enable/disable, user installation and removal, VFAT, unmount, swap deactivation, process termination and thread inspection, user cron and at. Native RHEL 10 execution remains unverified for these additions. Remaining gaps include complete LVM extension, real root recovery and boot failure, multi-host SSH, background job control, and full objective-by-objective coverage. Catalog counts are not yet equal across all categories.
