import os, subprocess

# Apply official 10_enable_susfs_for_ksu.patch first
subprocess.run("patch -d KernelSU-Next -p1 --forward --fuzz=3 < susfs_patches/10_enable_susfs_for_ksu.patch || true", shell=True)

# Guarantee KSU_SUSFS Kconfig options exist and default y inside KernelSU-Next/kernel/Kconfig
kp = "KernelSU-Next/kernel/Kconfig"
ktxt = open(kp).read()
susfs_kcfg = """
menu "SUSFS for KernelSU"
config KSU_SUSFS
\tbool "KernelSU addon - SUSFS"
\tdepends on KSU
\tdefault y

config KSU_SUSFS_SUS_PATH
\tbool "Enable to hide suspicious path"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_SUS_MOUNT
\tbool "Enable to hide suspicious mounts"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_AUTO_ADD_SUS_KSU_DEFAULT_MOUNT
\tbool "Enable to hide KSU default mounts"
\tdepends on KSU_SUSFS_SUS_MOUNT
\tdefault y

config KSU_SUSFS_AUTO_ADD_SUS_BIND_MOUNT
\tbool "Enable to hide suspicious bind mounts"
\tdepends on KSU_SUSFS_SUS_MOUNT
\tdefault y

config KSU_SUSFS_SUS_KSTAT
\tbool "Enable to spoof suspicious kstat"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_SUS_OVERLAYFS
\tbool "Enable to hide suspicious overlayfs"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_TRY_UMOUNT
\tbool "Enable to use ksu try_umount"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_AUTO_ADD_TRY_UMOUNT_FOR_BIND_MOUNT
\tbool "Enable to add bind mounts to try_umount"
\tdepends on KSU_SUSFS_TRY_UMOUNT
\tdefault y

config KSU_SUSFS_SPOOF_UNAME
\tbool "Enable to spoof uname"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_ENABLE_LOG
\tbool "Enable SUSFS kernel logging"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_HIDE_KSU_SUSFS_SYMBOLS
\tbool "Enable to hide KSU and SUSFS symbols"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_SPOOF_CMDLINE_OR_BOOTCONFIG
\tbool "Enable to spoof /proc/cmdline or /proc/bootconfig"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_OPEN_REDIRECT
\tbool "Enable to redirect open file path"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_SUS_SU
\tbool "Enable SUS_SU"
\tdepends on KSU_SUSFS
\tdefault y

config KSU_SUSFS_SUS_MAP
\tbool "Enable to hide suspicious memory maps"
\tdepends on KSU_SUSFS
\tdefault y
endmenu
"""
if "config KSU_SUSFS" not in ktxt:
    idx = ktxt.rfind("endmenu")
    if idx != -1:
        ktxt = ktxt[:idx] + susfs_kcfg + "\n" + ktxt[idx:]
    else:
        ktxt += susfs_kcfg
else:
    ktxt = ktxt.replace("depends on KSU_SUSFS", "default y\n\tdepends on KSU_SUSFS")
open(kp, "w").write(ktxt)
print("[OK] Injected full SUSFS v2.4.0 Kconfig into KernelSU-Next")
