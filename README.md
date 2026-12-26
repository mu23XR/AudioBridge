# AudioBridge

[English](README_EN.md) · [下载正式版](https://github.com/mu23XR/AudioBridge/releases/latest) · [所有版本](https://github.com/mu23XR/AudioBridge/releases)

耳机插在电脑上，也能听到平板里的游戏声。你也可以把电脑的声音传到手机上，把手机当作无线音箱。

AudioBridge 通过局域网传输声音。两台安卓设备之间也能互传。接收端可以同时听多个音源，分别调节音量。

## 下载

| 设备 | 选哪个文件 | 怎么打开 |
| --- | --- | --- |
| Android 手机或平板 | 文件名以 `AudioBridge-Android-` 开头的 APK | 安装后打开 AudioBridge |
| Windows 10 / 11（64 位） | 文件名以 `windows-x86_64.zip` 结尾的压缩包 | 完整解压，运行 `AudioBridge.exe`，无需另装 Java |

安卓正式版和测试版可以同时安装，设置和权限各自独立。测试版 APK 的文件名里会有 `Preview`。

## 把平板的声音传到电脑

1. 两台设备连到同一个局域网。电脑可以接网线。
2. 在平板上启动 Shizuku，打开 AudioBridge，按提示授权。只想用电脑耳机听，就选「仅远程播放」。想让平板也出声，就选「允许本机播放」。
3. 在平板上点「发送」。在电脑上选「接收」，点列表里的平板名称。

如果声音从电脑传到手机，就在电脑上点「发送」，手机上点「接收」。只接收声音时，手机无需安装 Shizuku。

两端都用 AudioBridge 时，保留默认的 WFAS 单播即可。Shizuku 发送不支持认证和加密，请在可信的局域网内使用。要连接 VLC、浏览器或网络音箱，可在支持的发送模式下选用 RTP、HTTP、DLNA 或 Snapcast。

## 常见问题

**找不到发送设备？** 在接收端输入发送页显示的 IP 地址和端口。换过热点的话，先核对地址有没有变。有些热点会限制设备之间的连接。

**音乐能传，游戏还在平板上响？** 安卓版从 2.0.4 开始会优先同时抓取游戏和媒体声音。切换播放方式前先停止发送，改好后重新发送。部分设备或应用会限制音频抓取。

**听起来断断续续？** 先试接收端的「自适应」。如果手动设置延迟，可以把数值稍微调高再重连。缓冲时间越长，声音通常越连贯，但也会晚一点听到。

## 开发与反馈

[Android 构建指南](android/README.md) · [Windows 构建指南](desktop/README.md) · [WFAS 协议](WFAS_PROTOCOL.md) · [参与开发](CONTRIBUTING.md)

[反馈问题](https://github.com/mu23XR/AudioBridge/issues)时，请写明两台设备的型号、系统和应用版本，哪台发送、哪台接收，以及出问题时正在用什么应用。安全问题请按[安全报告说明](SECURITY.md)提交。

## 致谢与许可

AudioBridge 的部分代码来自 Marco Morosi 的 WiFi Audio Streaming 项目。感谢原作者的工作。

[项目许可证 · EUPL 1.2](LICENSE.md) · [Android 第三方许可](android/THIRD_PARTY_LICENSES.md) · [桌面端第三方许可](desktop/THIRD_PARTY_LICENSES.md)
