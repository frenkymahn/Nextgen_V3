import os, subprocess

# Apply official 10_enable_susfs_for_ksu.patch first
subprocess.run("patch -d KernelSU-Next -p1 --forward --fuzz=3 < susfs_patches/10_enable_susfs_for_ksu.patch || true", shell=True)

# Guarantee KSU_SUSFS Kconfig options exist and default y inside KernelSU-Next/kernel/Kconfig
kp = "KernelSU-Next/kernel/Kconfig"
ktxt = open(kp).read()
susfs_kcfg = """
menu "SUSFS for KernelSU"
config KSU_SUSFS
	bool "KernelSU addon - SUSFS"
	depends on KSU
	default y

config KSU_SUSFS_SUS_PATH
	bool "Enable to hide suspicious path"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_SUS_MOUNT
	bool "Enable to hide suspicious mounts"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_AUTO_ADD_SUS_KSU_DEFAULT_MOUNT
	bool "Enable to hide KSU default mounts"
	depends on KSU_SUSFS_SUS_MOUNT
	default y

config KSU_SUSFS_AUTO_ADD_SUS_BIND_MOUNT
	bool "Enable to hide suspicious bind mounts"
	depends on KSU_SUSFS_SUS_MOUNT
	default y

config KSU_SUSFS_SUS_KSTAT
	bool "Enable to spoof suspicious kstat"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_SUS_OVERLAYFS
	bool "Enable to hide suspicious overlayfs"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_TRY_UMOUNT
	bool "Enable to use ksu try_umount"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_AUTO_ADD_TRY_UMOUNT_FOR_BIND_MOUNT
	bool "Enable to add bind mounts to try_umount"
	depends on KSU_SUSFS_TRY_UMOUNT
	default y

config KSU_SUSFS_SPOOF_UNAME
	bool "Enable to spoof uname"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_ENABLE_LOG
	bool "Enable SUSFS kernel logging"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_HIDE_KSU_SUSFS_SYMBOLS
	bool "Enable to hide KSU and SUSFS symbols"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_SPOOF_CMDLINE_OR_BOOTCONFIG
	bool "Enable to spoof /proc/cmdline or /proc/bootconfig"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_OPEN_REDIRECT
	bool "Enable to redirect open file path"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_SUS_SU
	bool "Enable SUS_SU"
	depends on KSU_SUSFS
	default y

config KSU_SUSFS_SUS_MAP
	bool "Enable to hide suspicious memory maps"
	depends on KSU_SUSFS
	default y
endmenu
"""
if "config KSU_SUSFS" not in ktxt:
    idx = ktxt.rfind("endmenu")
    if idx != -1:
        ktxt = ktxt[:idx] + susfs_kcfg + "
" + ktxt[idx:]
    else:
        ktxt += susfs_kcfg
else:
    ktxt = ktxt.replace("depends on KSU_SUSFS", "default y\n\tdepends on KSU_SUSFS")
open(kp, "w").write(ktxt)
print("[OK] Injected full SUSFS v2.4.0 Kconfig into KernelSU-Next")
