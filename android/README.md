# AudioBridge 安卓版

[English](README_EN.md) · [下载安装包](https://github.com/mu23XR/AudioBridge/releases/latest) · [连接步骤](../README.md)

手机和平板都可以发送或接收声音。只接收声音时，打开 AudioBridge 选择「接收」即可。

## 发送系统声音

默认使用 Shizuku，无需 Root。先启动 Shizuku，再授权 AudioBridge。Android 13 及以上的部分设备支持发送时保留本机声音。

如果无法使用 Shizuku，可以在设置的「内部音频抓取方式」里选择「屏幕共享」，按系统提示授权。部分应用会限制抓取，切换方式后也可能没有声音。

## 安装与构建

正式版的包名为 `io.github.mu23xr.audiobridge`，测试版以 `.test` 结尾，调试版以 `.debug` 结尾。三者可以共存，设置和权限各自独立。

开发需要 JDK 17 和 Android SDK 36。在仓库根目录运行以下命令。

```bash
cd android
./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug
```

Windows 下用 `.\gradlew.bat`。调试包在 `app/build/outputs/apk/debug/`。

[WFAS 协议](../WFAS_PROTOCOL.md) · [反馈问题](https://github.com/mu23XR/AudioBridge/issues)

部分代码来自 Marco Morosi 的 WiFi Audio Streaming 项目。[EUPL 1.2](LICENSE.md) · [第三方许可](THIRD_PARTY_LICENSES.md)
