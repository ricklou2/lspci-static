# lspci — Fully Static Build

**Languages:** [English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

---

## English

A standalone, fully static build of **lspci**, a PCI device information lister (pciutils), for four Linux architectures, bundled with the upstream source code. The executables have no dynamic interpreter and no shared-library dependencies, so they run directly on Android phones, embedded devices, and minimal Linux systems.

**Upstream version:** pciutils 3.13.0

### Executables

| File | Size | MD5 |
|---|---:|---|
| lspci-linux-arm64 | 1,905,000 B | `7e5bf18ca09ccfeb1b1b78f4c0a0098a` |
| lspci-linux-armhf | 1,891,608 B | `348058c65eb190f8a4fedf795c74ffe3` |
| lspci-linux-x64 | 1,914,064 B | `94c691cc4add08dfe60b8dadd8f4183b` |
| lspci-linux-x86 | 1,901,936 B | `ef379f33c83af7aa454ed22fb8ae629f` |

### Static verification

```bash
llvm-readelf -l <binary> | grep -c INTERP   # 0
llvm-readelf -d <binary> | grep -c NEEDED   # 0
llvm-readelf -l <binary> | awk '/LOAD/{print $NF}' | sort -u   # 0x4000
```

All binaries report `INTERP=0`, `NEEDED=0`, and `LOAD align=0x4000` — musl static executables.

### Install and run

```bash
# Linux
install -m755 lspci-linux-x64 /usr/local/bin/lspci
lspci --help

# Android (via adb)
adb push lspci-linux-arm64 /data/local/tmp/lspci
adb shell "chmod 755 /data/local/tmp/lspci"
adb shell "/data/local/tmp/lspci --help"
```

### Repository layout

```
bins/   Executables for linux-x64/x86/arm64/armhf
src/    Upstream source: patch_pciids.py, pci.ids, pciutils-3.13.0.kernel.tar.gz
```

### Offline build

The source is included under `src/` for fully offline reproduction, using the zig toolchain (musl cross-compilation):

```bash
tar xf <source archive> && cd <source dir>
CC="zig cc -target x86_64-linux-musl -static" ./configure --host=x86_64-linux-musl --disable-shared --enable-static
make -j4
```

Architecture triples:

| Target | Linux triple |
|---|---|
| x64 | x86_64-linux-musl |
| x86 | x86-linux-musl |
| arm64 | aarch64-linux-musl |
| armhf | arm-linux-musleabihf |

### Known limitations

- A small number of sub-features that rely on host tools may be unavailable on very restricted systems.

### License

This project redistributes a static build of **lspci (pciutils)** under the **GNU GPL-2.0** license; see [LICENSE](LICENSE) for the full text. The upstream source and copyright belong to the original authors.

---

## 简体中文

**lspci** 的独立全静态构建包，PCI 设备信息列出工具（pciutils），覆盖四个 Linux 架构，并附上游源码。可执行文件无动态解释器、无共享库依赖，可直接在安卓手机、嵌入式设备和精简 Linux 系统上运行。

**上游版本：**pciutils 3.13.0

### 可执行文件

| 文件 | 体积 | MD5 |
|---|---:|---|
| lspci-linux-arm64 | 1,905,000 B | `7e5bf18ca09ccfeb1b1b78f4c0a0098a` |
| lspci-linux-armhf | 1,891,608 B | `348058c65eb190f8a4fedf795c74ffe3` |
| lspci-linux-x64 | 1,914,064 B | `94c691cc4add08dfe60b8dadd8f4183b` |
| lspci-linux-x86 | 1,901,936 B | `ef379f33c83af7aa454ed22fb8ae629f` |

### 静态性核验

```bash
llvm-readelf -l <二进制> | grep -c INTERP   # 0
llvm-readelf -d <二进制> | grep -c NEEDED   # 0
llvm-readelf -l <二进制> | awk '/LOAD/{print $NF}' | sort -u   # 0x4000
```

全部为 `INTERP=0`、`NEEDED=0`、`LOAD align=0x4000`：musl 静态可执行文件。

### 安装与运行

```bash
# Linux
install -m755 lspci-linux-x64 /usr/local/bin/lspci
lspci --help

# Android（通过 adb）
adb push lspci-linux-arm64 /data/local/tmp/lspci
adb shell "chmod 755 /data/local/tmp/lspci"
adb shell "/data/local/tmp/lspci --help"
```

### 仓库结构

```
bins/   四个可执行文件（linux-x64/x86/arm64/armhf）
src/    上游源码：patch_pciids.py, pci.ids, pciutils-3.13.0.kernel.tar.gz
```

### 离线编译

源码位于 `src/`，可完全离线复现，工具链使用 zig（musl 交叉编译）：

```bash
tar xf <源码包> && cd <源码目录>
CC="zig cc -target x86_64-linux-musl -static" ./configure --host=x86_64-linux-musl --disable-shared --enable-static
make -j4
```

架构 triple：

| 目标 | Linux triple |
|---|---|
| x64 | x86_64-linux-musl |
| x86 | x86-linux-musl |
| arm64 | aarch64-linux-musl |
| armhf | arm-linux-musleabihf |

### 已知限制

- 在受限严重的系统上，个别依赖宿主工具的子功能可能不可用。

### 许可证

本项目以 **GNU GPL-2.0** 许可证重新分发 **lspci (pciutils)** 的静态构建，完整文本见 [LICENSE](LICENSE)。上游源码与版权归原作者所有。

---

## 繁體中文

**lspci** 的獨立全靜態建構包，PCI 裝置資訊列出工具（pciutils），涵蓋四個 Linux 架構，並附上游原始碼。可執行檔無動態直譯器、無共用程式庫相依性，可直接在安卓手機、嵌入式裝置和精簡 Linux 系統上執行。

**上游版本：**pciutils 3.13.0

### 可執行檔

| 檔案 | 體積 | MD5 |
|---|---:|---|
| lspci-linux-arm64 | 1,905,000 B | `7e5bf18ca09ccfeb1b1b78f4c0a0098a` |
| lspci-linux-armhf | 1,891,608 B | `348058c65eb190f8a4fedf795c74ffe3` |
| lspci-linux-x64 | 1,914,064 B | `94c691cc4add08dfe60b8dadd8f4183b` |
| lspci-linux-x86 | 1,901,936 B | `ef379f33c83af7aa454ed22fb8ae629f` |

### 靜態性核驗

```bash
llvm-readelf -l <可執行檔> | grep -c INTERP   # 0
llvm-readelf -d <可執行檔> | grep -c NEEDED   # 0
llvm-readelf -l <可執行檔> | awk '/LOAD/{print $NF}' | sort -u   # 0x4000
```

全部為 `INTERP=0`、`NEEDED=0`、`LOAD align=0x4000`：musl 靜態可執行檔。

### 安裝與執行

```bash
# Linux
install -m755 lspci-linux-x64 /usr/local/bin/lspci
lspci --help

# Android（透過 adb）
adb push lspci-linux-arm64 /data/local/tmp/lspci
adb shell "chmod 755 /data/local/tmp/lspci"
adb shell "/data/local/tmp/lspci --help"
```

### 倉庫結構

```
bins/   四個可執行檔（linux-x64/x86/arm64/armhf）
src/    上游原始碼：patch_pciids.py, pci.ids, pciutils-3.13.0.kernel.tar.gz
```

### 離線建構

原始碼位於 `src/`，可完全離線重現，工具鏈使用 zig（musl 交叉編譯）：

```bash
tar xf <原始碼封存> && cd <原始碼目錄>
CC="zig cc -target x86_64-linux-musl -static" ./configure --host=x86_64-linux-musl --disable-shared --enable-static
make -j4
```

架構 triple：

| 目標 | Linux triple |
|---|---|
| x64 | x86_64-linux-musl |
| x86 | x86-linux-musl |
| arm64 | aarch64-linux-musl |
| armhf | arm-linux-musleabihf |

### 已知限制

- 在受限嚴重的系統上，個別依賴宿主工具的子功能可能無法使用。
### 授權條款

本計畫以 **GNU GPL-2.0** 授權條款重新散佈 **lspci (pciutils)** 的靜態建構，完整內容見 [LICENSE](LICENSE)。上游原始碼與版權歸原作者所有。

---

## Donate

**English:** If you would like to donate to me:

**简体中文：** 如果你想捐赠支持我：

**繁體中文：** 如果你想捐贈支持我：

- USDT (BEP20): `0xf411865df639a6c39ba628856c4b193a3f7779a0`
- USDT (TRC20): `TCcHxQaE9As3a2nUBPYXXgue4HsPeHot8s`
- USDT (ERC20): `0xf411865df639a6c39ba628856c4b193a3f7779a0`
- HKD (FPS): Bank `930 EPAYLINKS TECHNOLOGY CO., LIMITED`; Account `ricklou2@outlook.com`
