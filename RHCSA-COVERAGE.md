# RHCSA coverage — native RHEL 10, v5.0.3

Reference: [official EX200 objectives](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam), RH124 and RH134 (RHEL 10). The seven daily categories are fixed; each round draws a random eligible family and one random variant from that family. Existing task IDs and history are retained. The numbers below count families, not duplicated A/B templates.

| Training category | Families |
| --- | ---: |
| Network analysis | 23 |
| Network configuration | 24 |
| Storage | 27 |
| System operations | 26 |
| Software & scheduling | 24 |
| Accounts & security | 26 |
| Essential tools | 28 |
| **Total** | **178** |

## Objective checklist

Catalog mapping, not a claim that every scenario has passed on a RHEL 10 VM.

| EX200 skill | Representative active exercises / limitations |
| --- | --- |
| Shell, redirection, text editing, regex, files and links | shell, files, practical-sed, practical-links |
| SSH access and switching users | native-account-ssh-login, native-account-switch-user; actual local SSH service, no second host |
| Archive and compression | files-07-A, files-08-A, native-archive-bzip2 |
| Permissions and local documentation | permissions, practical-shared-directory, native-doc-manual |
| RPM repository configuration and package lifecycle | native-rpm-repo, native-rpm-disable-repo, native-rpm-install, native-rpm-repo-install, native-rpm-upgrade, native-rpm-remove |
| Flatpak repositories, installation and removal | native-flatpak, native-flatpak-user-remote, native-flatpak-enable, native-flatpak-disable, native-flatpak-remote-list, native-flatpak-user, native-flatpak-remove, native-flatpak-user-uninstall, native-flatpak-user-remove |
| Shell scripting: conditionals, loops, inputs and command output | native-script-condition, native-script-arguments, native-script-command-output, native-script-while, workbench-loop-report |
| Boot, reboot, targets and boot interruption | recovery-root-password, recovery-fstab-boot, recovery-manual-target, practical-boot-target, native-bootloader; normal power-off is not independently graded |
| CPU/memory, signals, scheduling priority | workbench-process-start, workbench-process-cpu, workbench-process-memory, workbench-process-terminate, workbench-process-nice, workbench-process-pause, workbench-process-resume |
| Tuning, logs, persistent journal and services | workbench-tuning-profile, workbench-journal-filter, workbench-auth-log, recovery-journal, recovery-service-1, recovery-service-stop |
| Secure file transfer | native-ssh-scp, native-ssh-rsync; loopback SSH instead of a separate VM |
| GPT partitions, PV/VG/LV create/delete and non-destructive addition | storage-native-gpt-list, storage-native-gpt-create, storage-native-gpt-delete, storage-live-lvm, storage-native-lv-delete, storage-native-pv-delete, storage-lvm-extend, storage-native-swap-partition |
| Persistent mounts by UUID/label, swap | storage-live-xfs, native-ext4, storage-live-lvm, storage-live-swap, storage-native-swap-disable |
| VFAT, ext4, XFS, unmount and filesystem usage | storage-native-vfat, native-ext4, storage-live-xfs, storage-native-unmount, storage-native-fs-grow |
| NFS and autofs | recovery-nfs-mount, recovery-nfs-unmount, recovery-autofs-map |
| Extend existing LVs and diagnose access issues | storage-lvm-extend, practical-shared-directory, workbench-acl-inherit |
| at, cron, systemd timers, time clients | native-at-job, native-at-cancel, native-user-cron, native-cron, native-cron-remove, recovery-timer, native-chrony |
| IPv4, IPv6, DNS, gateway, autoconnect, firewall | network-network-addrs, native-ipv6, native-ipv4-gateway, native-dns, native-dns-repair, native-network-autoconnect, native-firewall, native-firewall-service, native-firewall-remove |
| Local users/groups, lifecycle, password aging, privileged access | practical-accounts, practical-membership, practical-expiry, native-account-delete, native-account-modify, native-account-group-delete, native-account-group-rename, workbench-account-rotate, workbench-sudo-scope |
| SELinux modes, contexts, default labeling, ports, booleans | workbench-selinux-mode, native-account-selinux-permissive, native-account-selinux-inspect, native-account-selinux-restore, workbench-selinux-context, workbench-selinux-ports, workbench-selinux-nfs |

## Validation and boundaries

- `./gym.sh list` shows the current catalog counts; `./gym.sh stats` continues to read the old append-only history. Selection does not depend on history.
- `python3 tests/balanced.py` tests selection, unique IDs, family balance, shell syntax and practice process behavior. CI runs non-destructive checks and a local Flatpak smoke test.
- The small Flatpak fixture uses genuine Flatpak refs and installs/removes them without Flathub or Red Hat credentials. Its contents are installation fixtures, not runnable desktop applications.
- Device and boot scenarios operate on the disposable VM. Loop-backed labs require the stated manual cleanup; restore the VM snapshot when necessary.
- Boot/recovery validators check observable end state and a changed boot ID, not the precise commands typed. SSH uses a real loopback connection, not two machines. Official EX200 requires persistence; a real RHEL 10 validation run remains necessary before declaring complete validated coverage.
