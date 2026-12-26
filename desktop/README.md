# AudioBridge for Windows

[Download](https://github.com/mu23XR/AudioBridge/releases/latest) · [中文连接指南](../README.md) · [English setup guide](../README_EN.md)

On Windows 10 or 11 x64, extract the entire ZIP and run `AudioBridge.exe`. Keep the `app` and `runtime` folders beside the executable.

- Choose **Receive** to listen to a phone, tablet or another PC through your Windows output device.
- Choose **Send** to share Windows audio. On the other device, select your PC or enter its IP address and port.
- Run `.\wfas.cmd --help` from the extracted folder for command-line options.

## Build from source

With JDK 17 installed, run the following from the repository root in PowerShell.

```powershell
cd desktop
.\gradlew.bat check
.\gradlew.bat createReleaseDistributable packagePortableArchives
```

The portable archives are in `desktop/build/packages/`.

[WFAS protocol](../WFAS_PROTOCOL.md) · [Report an issue](https://github.com/mu23XR/AudioBridge/issues)

Includes code from WiFi Audio Streaming Desktop by Marco Morosi. [EUPL 1.2](LICENSE.md) · [Third-party notices](THIRD_PARTY_LICENSES.md)
