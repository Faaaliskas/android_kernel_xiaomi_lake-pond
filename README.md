# android_kernel_xiaomi_lake-pond

Standalone Android 15 GKI **6.6** kernel source (`lake` / `pond`, MT6768) for:
- **Redmi 14C 4G** (`lake` / `pond`)
- **POCO C75 4G** (`lake` / `pond`)
- **Redmi A3 Pro** (`lake` / `pond`)

## Base & References
- **Kernel Base:** AOSP `kernel/common` (`android15-6.6`) with `lake`/`pond` patches and Xiaomi/MTK ABI symbol lists integrated
- **Defconfig:** `arch/arm64/configs/lake_defconfig` (`6.6.118-android15-8-ge56cf6b09cca-ab15511674-4k`)
- **Device Tree / DTBO:** `dts/lake.dts` & `dts/lake_dtbo.dts` (packed via `scripts/mkdtboimg.py`)
- **Reference (`dew`):** [android-kernels/xiaomi-dew-v-oss](https://github.com/android-kernels/xiaomi-dew-v-oss)
- **Device Tree:** [Faaaliskas/android_device_xiaomi_lake-pond](https://github.com/Faaaliskas/android_device_xiaomi_lake-pond)
- **Vendor Blobs:** [Faaaliskas/android_vendor_xiaomi_lake-pond](https://github.com/Faaaliskas/android_vendor_xiaomi_lake-pond)
