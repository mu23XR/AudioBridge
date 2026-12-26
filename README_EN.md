# AudioBridge

[简体中文](README.md) · [Download the latest release](https://github.com/mu23XR/AudioBridge/releases/latest) · [All releases](https://github.com/mu23XR/AudioBridge/releases)

Play a game on your tablet and listen through the headset plugged into your PC. You can also send PC audio to a phone or stream between two Android devices on the same local network.

## Download

- **Android** — Install the APK that starts with `AudioBridge-Android-`. Preview builds have separate settings and permissions and can coexist with the stable app.
- **Windows 10 or 11, 64-bit** — Extract the entire `windows-x86_64.zip` archive and run `AudioBridge.exe`. The archive includes Java.

## Send tablet audio to a PC

1. Connect both devices to the same local network. The PC can use Ethernet.
2. Start Shizuku on the tablet and grant AudioBridge access. Choose whether to keep sound playing on the tablet, then select **Send**.
3. Select **Receive** on the PC and choose the tablet. If the list is empty, enter the IP address and port shown on the tablet.

To listen to PC audio on a phone, select **Send** on the PC and **Receive** on the phone. An Android receiver does not need Shizuku.

The receiver can mix audio from multiple devices, each with its own volume control. Leave WFAS unicast enabled for AudioBridge connections. Use Shizuku on a trusted network because this capture mode does not support authentication or encryption. Other sender modes offer RTP, HTTP, DLNA and Snapcast for players, browsers and network speakers.

## Troubleshooting

- **Changed networks?** Check the sender address again. Some hotspots block connections between devices.
- **Music reaches the PC but games play on the tablet?** Android 2.0.4 tries to capture both game and media audio first. Stop sending before changing the playback mode. Some apps and devices restrict capture.
- **Choppy playback?** Try adaptive buffering on the receiver. For manual buffering, raise the delay a little and reconnect.

## Development and support

[Build for Android](android/README_EN.md) · [Build for Windows](desktop/README.md) · [WFAS protocol](WFAS_PROTOCOL.md) · [Contributing](CONTRIBUTING.md)

When [reporting an issue](https://github.com/mu23XR/AudioBridge/issues), include the device models, OS and app versions, which device sent audio, and which app was playing. For security reports, see [SECURITY.md](SECURITY.md).

## Credits and licence

AudioBridge includes code from WiFi Audio Streaming by Marco Morosi.

[EUPL 1.2](LICENSE.md) · [Android third-party notices](android/THIRD_PARTY_LICENSES.md) · [Desktop third-party notices](desktop/THIRD_PARTY_LICENSES.md)
