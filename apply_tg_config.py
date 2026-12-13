import os

all_y = [l.strip() for l in open("tg_exact_y.txt") if l.strip()]
all_m = [l.strip() for l in open("tg_exact_m.txt") if l.strip()]

# Symbols that are bool (=y) in Nextgen_V3 instead of tristate (=m)
force_y_instead_of_m = {
    "CONFIG_MI_HARDWARE_ID",
    "CONFIG_MI_THERMAL_INTERFACE",
    "CONFIG_TOUCHSCREEN_XIAOMI_TOUCHFEATURE",
}
all_y = sorted(set(all_y) | force_y_instead_of_m)
all_m = [k for k in all_m if k not in force_y_instead_of_m]

os.makedirs("out", exist_ok=True)
os.system("cp arch/arm64/configs/kangarooox-vili_defconfig out/.config")

# Required integer CPU masks for Snapdragon 888 (sm8350 / vili)
int_masks = [
    "CONFIG_LITTLE_CPU_MASK=15",
    "CONFIG_BIG_CPU_MASK=112",
    "CONFIG_PRIME_CPU_MASK=128",
]

with open("out/.config", "a") as f:
    f.write("\n" + "\n".join(int_masks) + "\n")

os.system("make O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 olddefconfig")

for _ in range(2):
    cfg = open("out/.config").read()
    missing_y = [k for k in all_y if f"{k}=y" not in cfg]
    missing_m = [k for k in all_m if f"{k}=m" not in cfg and f"{k}=y" not in cfg]
    if not missing_y and not missing_m:
        break
    with open("out/.config", "a") as f:
        for k in missing_y:
            f.write(f"\n{k}=y\n")
        for k in missing_m:
            f.write(f"\n{k}=m\n")
        f.write("\n" + "\n".join(int_masks) + "\n")
    os.system("make O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 olddefconfig")

cfg_final = open("out/.config").read()
for mask in int_masks:
    assert mask in cfg_final, f"Missing required mask: {mask}"

still_missing = [k for k in all_y if f"{k}=y" not in cfg_final]
print(f"[OK] CPU masks (15/112/128) locked & {len(all_y) - len(still_missing)}/{len(all_y)} =y flags verified!")
