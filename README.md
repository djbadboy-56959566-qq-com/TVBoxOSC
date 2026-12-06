# TVBoxOSC

![Build](https://shields.io/github/actions/workflow/status/djbadboy-56959566-qq-com/TVBoxOSC/test.yml?branch=master&logo=github&label=Build)
[![Channel](https://img.shields.io/badge/Follow-Telegram-blue.svg?logo=telegram)](https://t.me/TVBoxOSC)
[![Download](https://img.shields.io/github/v/release/djbadboy-56959566-qq-com/TVBoxOSC?color=orange&logoColor=orange&label=Download&logo=DocuSign)](https://github.com/djbadboy-56959566-qq-com/TVBoxOSC/releases/tag/latest)
[![Total](https://shields.io/github/downloads/djbadboy-56959566-qq-com/TVBoxOSC/total?logo=Bookmeter&label=Counts&logoColor=yellow&color=yellow)](https://github.com/djbadboy-56959566-qq-com/TVBoxOSC/releases)

本仓每天 14:59（北京时间）自动检查六个上游源码，哪个有新提交就只重编、只换那个壳，其他壳不动、不重编。六个壳都发布在同一个 Release（tag: `latest`，[最新合集](https://github.com/djbadboy-56959566-qq-com/TVBoxOSC/releases/tag/latest)）里，说明分白盒子 / 黑盒子 / 黑盒子手机版 / 彩盒子 / 白盒子手机版 / kertou 手机版六段，每段都写了本次更新了什么功能 / 修复了什么、支持哪些设备、该机型装哪个包。都是空壳，不内置任何影视资源和数据源，自己填点播源、直播源就能用。

## 哪个机型装哪个

不会看 32/64 位：电视/盒子装当贝市场搜 `AIDA64` 看 CPU 是 arm64-v8a 还是 armeabi-v7a；手机近 5 年的新机基本都是 64 位。不确定架构时白盒子装通用版，黑盒子、彩盒子没有通用版，先试 64 位，装不上再试 32 位。java 版跑 jar 爬虫，默认装 java；只有源明确要 `.py` 时才换同架构的 python 版。

### 电视 / 盒子

| 机型 | 首选 | 备选 |
| --- | --- | --- |
| 老电视/老盒子，Android 4.4，32 位 | 白盒子 `q215613905-tv-pad-java-32`，或 `q215613905-tv-pad-java-32-64` 通用 | 只能白盒子，黑盒子和彩盒子都装不了 |
| 老电视/老盒子，Android 5~6，32 位 | 白盒子 `q215613905-tv-pad-java-32` | 黑盒子 `takagen99-tv-pad-java-32`、彩盒子 `okcaptain-tv-pad-java-32` |
| 老电视/老盒子，Android 5~6，64 位 | 白盒子 `q215613905-tv-pad-java-64` | 黑盒子 `takagen99-tv-pad-java-64`、彩盒子 `okcaptain-tv-pad-java-64` |
| 新电视/新盒子，Android 7+，64 位 | 彩盒子 `okcaptain-tv-pad-java-64` | 黑盒子 `takagen99-tv-pad-java-64`、白盒子 `q215613905-tv-pad-java-64` |
| 新电视/新盒子，Android 7+，32 位 | 彩盒子 `okcaptain-tv-pad-java-32` | 黑盒子 `takagen99-tv-pad-java-32`、白盒子 `q215613905-tv-pad-java-32` |
| 海信电视 | 黑盒子 `takagen99-tv-pad-java-64-hisense`（64 位）或 `takagen99-tv-pad-java-32-hisense`（32 位） | 不是海信不要装 hisense 版 |

### 手机 / 平板

| 机型 | 首选 | 备选 |
| --- | --- | --- |
| 新手机/平板，Android 7+，64 位 | 彩盒子 `okcaptain-Mobile-java-64`，触摸竖屏 | 黑盒子手机版 `takagen99-Mobile-java-64`、kertou 手机版、白盒子手机版 `q215613905-Mobile-java-64` |
| 老手机/平板，Android 7+，32 位 | 彩盒子 `okcaptain-Mobile-java-32` | 黑盒子手机版 `takagen99-Mobile-java-32`、白盒子手机版 `q215613905-Mobile-java-32` |
| 手机/平板，Android 5~6，32 位 | 白盒子手机版 `q215613905-Mobile-java-32` | 黑盒子手机版 `takagen99-Mobile-java-32`、彩盒子 `okcaptain-Mobile-java-32`、白盒子 TV 版 `q215613905-tv-pad-java-32`，也能装，就是电视界面 |
| 手机/平板，Android 5~6，64 位 | 白盒子手机版 `q215613905-Mobile-java-64` | 黑盒子手机版 `takagen99-Mobile-java-64`、彩盒子 `okcaptain-Mobile-java-64`、白盒子 TV 版 `q215613905-tv-pad-java-64` |
| 手机/平板，Android 4.4 | 只能白盒子 TV 版 `q215613905-tv-pad-java-32-64` 通用，电视界面 | 手机版都装不了 |

## 白盒子 / 黑盒子 / 彩盒子 / 白盒子手机版 / kertou 手机版怎么选

|  | ⬜ 白盒子 | ⬛ 黑盒子 | 黑盒子手机版 | 🟦 彩盒子（OK 影视） | 白盒子手机版 | kertou 手机版 |
| --- | --- | --- | --- | --- | --- | --- |
| 源码 | [q215613905/TVBoxOS](https://github.com/q215613905/TVBoxOS)（Q 版） | [takagen99/Box](https://github.com/takagen99/Box)（T 版 / taka 版） | [djbadboy-56959566-qq-com/Box-Mobile](https://github.com/djbadboy-56959566-qq-com/Box-Mobile)（黑盒子竖屏移植版） | [okcaptain/TV](https://github.com/okcaptain/TV)（release 分支，OK 哥在老 FongMi 基础上接着做的版本，2.5.8） | [liukiss/TVBoxOS-MultiwarehouseToMobile](https://github.com/liukiss/TVBoxOS-MultiwarehouseToMobile)（多仓手机移植版） | [kertou/TVBox-mobile](https://github.com/kertou/TVBox-mobile) |
| 包名 | `com.github.tvbox.osc.jun` | `com.github.tvbox.osc.tk`（海信版 `com.github.hisense.osc.tk`） | `com.github.tvbox.osc.tk.mobile` | `com.fongmi.android.tv` | `com.github.tvbox.osc.jun`，与白盒子 TV 版相同 | `com.kertou.tvplayer` |
| 点播 / 直播 | ✅ 都支持 | ✅ 都支持 | ✅ 都支持 | ✅ 都支持 | ✅ 都支持 | ✅ 都支持 |
| 最低安卓 | Android 4.4+（64 位版要 Android 5.0+） | Android 5.0+，**Android 4.x 装不了** | Android 5.0+，**Android 4.x 装不了** | Android 5.0+，**Android 4.x 装不了** | Android 5.0+ | Android 7.0+，**只支持 64 位** |
| 手机版 / 电视版 | 不分，只有一个电视界面 | 不分，只有一个电视界面 | 只有竖屏手机版 | 分 `mobile` 手机版 / `leanback` 电视版，还分 java/python、x86/arm64/armeabi | 只有竖屏手机版 | 只有竖屏手机版 |
| 特点 | 兼容性最好，老设备首选 | 全黑现代界面，聚合搜索、阿里云盘挂载、多 jar、直播 EPG 预览 | 黑盒子 TV 版的竖屏移植：黑色皮肤、聚合搜索、云盘挂载、多 jar、直播 EPG 原样保留 | 老 FongMi 2.5.8 底子，播放器可选系统/IJK/EXO，解码兼容性好 | 白盒子 TV 版的竖屏移植，多仓多线路 | Material 3 竖屏、离线缓存，兼容 TVBox 通用数据源 |
| 包数 | 6 个 | 8 个 | 8 个 | 12 个 | 6 个 | 1 个 |

白盒子、黑盒子、黑盒子手机版、彩盒子、kertou 手机版包名各不相同，可以同时安装。白盒子手机版与白盒子 TV 版包名相同，不能同时装；彩盒子的 mobile 和 leanback 包名相同，也不能同时装，装一个会覆盖另一个。

### 白盒子 6 个包

| 文件 | 架构 | 适用机型 |
| --- | --- | --- |
| `q215613905-tv-pad-java-32-64.apk` | 通用（32+64 位） | 不确定架构时装这个；老盒子、老电视、手机都能装 |
| `q215613905-tv-pad-java-32.apk` | 32 位 armeabi-v7a | 老盒子、老电视（Android 4.4+） |
| `q215613905-tv-pad-java-64.apk` | 64 位 arm64-v8a | 新盒子、新电视、手机、平板（Android 5.0+） |
| `q215613905-tv-pad-python-32-64.apk` | 通用（32+64 位） | 源需要 `.py` 爬虫时装这个，包更大 |
| `q215613905-tv-pad-python-32.apk` | 32 位 armeabi-v7a | 老盒子、老电视，源需要 `.py` 时 |
| `q215613905-tv-pad-python-64.apk` | 64 位 arm64-v8a | 新盒子、新电视、手机，源需要 `.py` 时 |

java 版跑 jar 爬虫，默认选它；只有配置明确要 `.py` 源时才选 python 版。

### 黑盒子 8 个包

| 文件 | 架构 / 品牌 | 适用机型 |
| --- | --- | --- |
| `takagen99-tv-pad-java-64.apk` | 64 位 / 通用 | 新盒子、新电视、手机、平板，首选 |
| `takagen99-tv-pad-java-32.apk` | 32 位 / 通用 | 老盒子、老电视（Android 5.0+） |
| `takagen99-tv-pad-java-64-hisense.apk` | 64 位 / 海信 | 海信电视 64 位 |
| `takagen99-tv-pad-java-32-hisense.apk` | 32 位 / 海信 | 海信电视 32 位 |
| `takagen99-tv-pad-python-64.apk` | 64 位 / 通用 | 新设备，源需要 `.py` 时 |
| `takagen99-tv-pad-python-32.apk` | 32 位 / 通用 | 老设备，源需要 `.py` 时 |
| `takagen99-tv-pad-python-64-hisense.apk` | 64 位 / 海信 | 海信电视 64 位，源需要 `.py` 时 |
| `takagen99-tv-pad-python-32-hisense.apk` | 32 位 / 海信 | 海信电视 32 位，源需要 `.py` 时 |

不是海信电视不要装 hisense 版；黑盒子没有通用架构包，32 / 64 位必须选对，不确定架构时装白盒子 java 通用版。

### 黑盒子手机版 8 个包（竖屏手机版）

黑盒子 TV 版的竖屏手机移植版：黑色皮肤、聚合搜索、阿里云盘挂载、多 jar、直播 EPG 原样保留。包名 `com.github.tvbox.osc.tk.mobile`，与黑盒子 TV 版不同，可以同时安装。

| 文件 | 架构 / 品牌 | 适用机型 |
| --- | --- | --- |
| `takagen99-Mobile-java-64.apk` | 64 位 / 通用 | 新手机、新平板，首选 |
| `takagen99-Mobile-java-32.apk` | 32 位 / 通用 | 老手机、老平板（Android 5.0+） |
| `takagen99-Mobile-java-64-hisense.apk` | 64 位 / 海信 | 海信手机 64 位 |
| `takagen99-Mobile-java-32-hisense.apk` | 32 位 / 海信 | 海信手机 32 位 |
| `takagen99-Mobile-python-64.apk` | 64 位 / 通用 | 新设备，源需要 `.py` 时 |
| `takagen99-Mobile-python-32.apk` | 32 位 / 通用 | 老设备，源需要 `.py` 时 |
| `takagen99-Mobile-python-64-hisense.apk` | 64 位 / 海信 | 海信手机 64 位，源需要 `.py` 时 |
| `takagen99-Mobile-python-32-hisense.apk` | 32 位 / 海信 | 海信手机 32 位，源需要 `.py` 时 |

这是黑盒子 TV 版的竖屏手机移植版，电视、盒子不要装这个，装黑盒子 TV 版。

### 彩盒子（OK 影视）12 个包（leanback / mobile × java / python × x86 / arm64 / armeabi）

| 文件 | 版本 / 架构 | 适用机型 |
| --- | --- | --- |
| `okcaptain-tv-pad-java-64.apk` | 电视版 / java / 64 位 | 新电视、新盒子，遥控器操作，首选 |
| `okcaptain-tv-pad-java-32.apk` | 电视版 / java / 32 位 | 老电视、老盒子（Android 5.0+），遥控器操作 |
| `okcaptain-tv-pad-java-x86.apk` | 电视版 / java / x86 | x86 架构的电视、盒子 |
| `okcaptain-tv-pad-python-64.apk` | 电视版 / python / 64 位 | 新电视、新盒子，源需要 `.py` 时 |
| `okcaptain-tv-pad-python-32.apk` | 电视版 / python / 32 位 | 老电视、老盒子，源需要 `.py` 时 |
| `okcaptain-tv-pad-python-x86.apk` | 电视版 / python / x86 | x86 架构，源需要 `.py` 时 |
| `okcaptain-Mobile-java-64.apk` | 手机版 / java / 64 位 | 新手机、新平板，触摸操作 |
| `okcaptain-Mobile-java-32.apk` | 手机版 / java / 32 位 | 老手机、老平板（Android 5.0+），触摸操作 |
| `okcaptain-Mobile-java-x86.apk` | 手机版 / java / x86 | x86 架构的手机、平板 |
| `okcaptain-Mobile-python-64.apk` | 手机版 / python / 64 位 | 新手机、新平板，源需要 `.py` 时 |
| `okcaptain-Mobile-python-32.apk` | 手机版 / python / 32 位 | 老手机、老平板，源需要 `.py` 时 |
| `okcaptain-Mobile-python-x86.apk` | 手机版 / python / x86 | x86 架构，源需要 `.py` 时 |

电视、盒子装 leanback，手机、平板装 mobile；java 版默认选它，只有源明确要 `.py` 时才选 python 版。

### 白盒子手机版 6 个包（竖屏手机版）

| 文件 | 架构 | 适用机型 |
| --- | --- | --- |
| `q215613905-Mobile-java-32-64.apk` | 通用（32+64 位） | 不确定架构时装这个；手机、平板都能装 |
| `q215613905-Mobile-java-32.apk` | 32 位 armeabi-v7a | 老手机、老平板（Android 5.0+） |
| `q215613905-Mobile-java-64.apk` | 64 位 arm64-v8a | 新手机、新平板，首选 |
| `q215613905-Mobile-python-32-64.apk` | 通用（32+64 位） | 源需要 `.py` 爬虫时装这个，包更大 |
| `q215613905-Mobile-python-32.apk` | 32 位 armeabi-v7a | 老手机、老平板，源需要 `.py` 时 |
| `q215613905-Mobile-python-64.apk` | 64 位 arm64-v8a | 新手机、新平板，源需要 `.py` 时 |

这是白盒子 TV 版的竖屏手机移植版，电视、盒子不要装这个，装白盒子 TV 版。

### kertou 手机版 1 个包（竖屏手机版）

| 文件 | 架构 | 适用机型 |
| --- | --- | --- |
| `kertou-Mobile-java-64.apk` | 64 位 arm64-v8a | 新手机、新平板（Android 7.0+），只有一个包 |

32 位手机装不了；电视、盒子不要装这个，装白盒子 TV 版或彩盒子 leanback 版。

## Credits
This repo relies on the following third-party projects:
- [CatVodTVOfficial/TVBoxOSC](https://github.com/CatVodTVOfficial/TVBoxOSC)
- [q215613905/TVBoxOS](https://github.com/q215613905/TVBoxOS) (Updated: 89ec1b7504426b3ff5e9d0996c3bbf50c9d2eff0)
- [takagen99/Box](https://github.com/takagen99/Box) (Updated: 258a5fef61578869ae905ca230bdde9e99fc19a8)
- [djbadboy-56959566-qq-com/Box-Mobile](https://github.com/djbadboy-56959566-qq-com/Box-Mobile) (Updated: 420ed7cf2f19af30aa998a2a29718605a59af0ea)
- [okcaptain/TV](https://github.com/okcaptain/TV) (Updated: 2362d6845f4b91b7846b5cd77f947cd5884e0894)
- [liukiss/TVBoxOS-MultiwarehouseToMobile](https://github.com/liukiss/TVBoxOS-MultiwarehouseToMobile) (Updated: 4b5565c2b70233e44481966d52ce58494afadadf)
- [kertou/TVBox-mobile](https://github.com/kertou/TVBox-mobile) (Updated: 423144c0380127c8fe4e1cbc6adbf7f25792923f)
