import os

all_y = [l.strip() for l in open("tg_exact_y.txt") if l.strip()]
all_m = [l.strip() for l in open("tg_exact_m.txt") if l.strip()]

os.makedirs("out", exist_ok=True)
os.system("cp arch/arm64/configs/kangarooox-vili_defconfig out/.config")
os.system('yes "" | make O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 olddefconfig')

# Re-apply any =y or =m flag that olddefconfig dropped (now that parent symbols like DEBUG_KERNEL=y are active)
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
    os.system('yes "" | make O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 olddefconfig')

cfg_final = open("out/.config").read()
still_missing = [k for k in all_y if f"{k}=y" not in cfg_final]
print(f"[OK] Verified {len(all_y) - len(still_missing)}/{len(all_y)} Telegram+A17 =y flags active")
if still_missing:
    print("[INFO] Arch-excluded symbols:", still_missing[:20])
