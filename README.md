# TVBoxOSC

![Build](https://shields.io/github/actions/workflow/status/djbadboy-56959566-qq-com/TVBoxOSC/test.yml?branch=master&logo=github&label=Build)
[![Channel](https://img.shields.io/badge/Follow-Telegram-blue.svg?logo=telegram)](https://t.me/TVBoxOSC)
[![Download](https://img.shields.io/github/v/release/djbadboy-56959566-qq-com/TVBoxOSC?color=orange&logoColor=orange&label=Download&logo=DocuSign)](https://github.com/djbadboy-56959566-qq-com/TVBoxOSC/releases/tag/latest)
[![Total](https://shields.io/github/downloads/djbadboy-56959566-qq-com/TVBoxOSC/total?logo=Bookmeter&label=Counts&logoColor=yellow&color=yellow)](https://github.com/djbadboy-56959566-qq-com/TVBoxOSC/releases)

本仓每天 14:59（北京时间）自动检查三个上游源码，哪个有新提交就只重编、只换那个壳，其他壳不动、不重编。三个壳都发布在同一个 Release（tag: `latest`，[最新合集](https://github.com/djbadboy-56959566-qq-com/TVBoxOSC/releases/tag/latest)）里，说明分白盒子 / 黑盒子 / OK 影视三段，每段都写了本次更新了什么功能 / 修复了什么、支持哪些设备、该机型装哪个包。

## 白盒子 / 黑盒子 / OK 影视怎么选

|  | ⬜ 白盒子 | ⬛ 黑盒子 | OK 影视 |
| --- | --- | --- | --- |
| 源码 | [q215613905/TVBoxOS](https://github.com/q215613905/TVBoxOS)（Q 版） | [takagen99/Box](https://github.com/takagen99/Box)（T 版 / taka 版） | [FongMi/TV](https://github.com/FongMi/TV)（fongmi 分支，OK 影视） |
| 包名 | `com.github.tvbox.osc.jun` | `com.github.tvbox.osc.tk`（海信版 `com.github.hisense.osc.tk`） | `com.fongmi.android.tv` |
| 点播 / 直播 | ✅ 都支持 | ✅ 都支持 | ✅ 都支持 |
| 最低安卓 | Android 4.4+（64 位版要 Android 5.0+） | Android 5.0+，**Android 4.x 装不了** | Android 7.0+，**Android 6 及以下装不了** |
| 手机版 / 电视版 | 不分，只有一个电视界面 | 不分，只有一个电视界面 | 分 `mobile` 手机版 / `leanback` 电视版，两个版 |
| 特点 | 兼容性最好，老设备首选 | 全黑现代界面，聚合搜索、阿里云盘挂载、多 jar、直播 EPG 预览 | 深度定制、遥控器友好，解码兼容性好 |
| 包数 | 6 个 | 8 个 | 4 个 |

白盒子、黑盒子、OK 影视包名各不相同，可以同时安装。OK 影视的 mobile 和 leanback 包名相同，不能同时装，装一个会覆盖另一个。

### 白盒子 6 个包

| 文件 | 架构 | 适用机型 |
| --- | --- | --- |
| `TVBox_q215613905_<时间>-java.apk` | 通用（32+64 位） | 不确定架构时装这个；老盒子、老电视、手机都能装 |
| `TVBox_q215613905_<时间>-java32.apk` | 32 位 armeabi-v7a | 老盒子、老电视（Android 4.4+） |
| `TVBox_q215613905_<时间>-java64.apk` | 64 位 arm64-v8a | 新盒子、新电视、手机、平板（Android 5.0+） |
| `TVBox_q215613905_<时间>-python.apk` | 通用（32+64 位） | 源需要 `.py` 爬虫时装这个，包更大 |
| `TVBox_q215613905_<时间>-python32.apk` | 32 位 armeabi-v7a | 老盒子、老电视，源需要 `.py` 时 |
| `TVBox_q215613905_<时间>-python64.apk` | 64 位 arm64-v8a | 新盒子、新电视、手机，源需要 `.py` 时 |

java 版跑 jar 爬虫，默认选它；只有配置明确要 `.py` 源时才选 python 版。

### 黑盒子 8 个包

| 文件 | 架构 / 品牌 | 适用机型 |
| --- | --- | --- |
| `TVBox_takagen99_<时间>-arm64-generic-java.apk` | 64 位 / 通用 | 新盒子、新电视、手机、平板，首选 |
| `TVBox_takagen99_<时间>-armeabi-generic-java.apk` | 32 位 / 通用 | 老盒子、老电视（Android 5.0+） |
| `TVBox_takagen99_<时间>-arm64-hisense-java.apk` | 64 位 / 海信 | 海信电视 64 位 |
| `TVBox_takagen99_<时间>-armeabi-hisense-java.apk` | 32 位 / 海信 | 海信电视 32 位 |
| `TVBox_takagen99_<时间>-arm64-generic-python.apk` | 64 位 / 通用 | 新设备，源需要 `.py` 时 |
| `TVBox_takagen99_<时间>-armeabi-generic-python.apk` | 32 位 / 通用 | 老设备，源需要 `.py` 时 |
| `TVBox_takagen99_<时间>-arm64-hisense-python.apk` | 64 位 / 海信 | 海信电视 64 位，源需要 `.py` 时 |
| `TVBox_takagen99_<时间>-armeabi-hisense-python.apk` | 32 位 / 海信 | 海信电视 32 位，源需要 `.py` 时 |

不是海信电视不要装 hisense 版；黑盒子没有通用架构包，32 / 64 位必须选对，不确定架构时装白盒子 java 通用版。

### OK 影视 4 个包（只保留 mobile、leanback 两个版）

| 文件 | 版本 / 架构 | 适用机型 |
| --- | --- | --- |
| `TVBox_FongMi_<时间>-leanback-arm64_v8a.apk` | 电视版 / 64 位 | 新电视、新盒子，遥控器操作，首选 |
| `TVBox_FongMi_<时间>-leanback-armeabi_v7a.apk` | 电视版 / 32 位 | 老电视、老盒子，遥控器操作 |
| `TVBox_FongMi_<时间>-mobile-arm64_v8a.apk` | 手机版 / 64 位 | 新手机、新平板，触摸操作 |
| `TVBox_FongMi_<时间>-mobile-armeabi_v7a.apk` | 手机版 / 32 位 | 老手机、老平板，触摸操作 |

电视、盒子装 leanback，手机、平板装 mobile。

## Credits
This repo relies on the following third-party projects:
- [CatVodTVOfficial/TVBoxOSC](https://github.com/CatVodTVOfficial/TVBoxOSC)
- [q215613905/TVBoxOS](https://github.com/q215613905/TVBoxOS) (Updated: 89ec1b7504426b3ff5e9d0996c3bbf50c9d2eff0)
- [takagen99/Box](https://github.com/takagen99/Box) (Updated: 258a5fef61578869ae905ca230bdde9e99fc19a8)
- [FongMi/TV](https://github.com/FongMi/TV) (Updated: 8ab53f37d25cdd6307f28b5fc86a3f459d6e763e)
