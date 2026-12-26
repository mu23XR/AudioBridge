# AudioBridge for Android

[简体中文](README.md) · [Download](https://github.com/mu23XR/AudioBridge/releases/latest) · [Connection guide](../README_EN.md)

Choose **Receive** to listen on a phone or tablet. Shizuku is only needed for the default system audio capture option on the sender.

## Send system audio

Start Shizuku and grant AudioBridge access. Root access is unnecessary. On supported devices running Android 13 or later, you can keep audio playing locally while sending.

If Shizuku is unavailable, select **Screen sharing** under **Internal audio capture** and follow the system prompts. Some apps restrict audio capture.

## Build

The stable package is `io.github.mu23xr.audiobridge`. Preview and debug packages add `.test` and `.debug` respectively. Each has separate settings and permissions.

Install JDK 17 and Android SDK 36, then run these commands from the repository root.

```bash
cd android
./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug
```

On Windows use `.\gradlew.bat`. Find the debug APK in `app/build/outputs/apk/debug/`.

[WFAS protocol](../WFAS_PROTOCOL.md) · [Report an issue](https://github.com/mu23XR/AudioBridge/issues)

Includes code from WiFi Audio Streaming by Marco Morosi. [EUPL 1.2](LICENSE.md) · [Third-party notices](THIRD_PARTY_LICENSES.md)
