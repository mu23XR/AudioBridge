# Android game audio capture · 2.0.3-test.1

In progress. Start from 08e73d9, whose Android tree matches v2.0.2 (51a90aa).
On Android 17, the Shizuku sender selected a MEDIA-only loopback while
two active GAME tracks stayed on the tablet speaker. A MEDIA stream from
the same game reached the virtual output.

Try the existing MEDIA/GAME/UNKNOWN rule first, preserve the compatibility
paths and report the selected rule. Leave the receiver, protocol, volume,
signing and publication workflows unchanged. Verify the signed preview,
the actual tablet routes and the PC listening result before publication.

## Implementation

The existing system-shell attempts now run in broad, then MEDIA-only order.
The app-shell and Remote Submix fallbacks are retained. A source comparison
against v2.0.2 confirmed identical attempt bodies after normalizing their
order and status fields, with no other changes to the service.

## Local checks

All 175 JVM tests passed with no skips. Android lint completed with zero
errors. Preview lint and permanent certificate / package checks passed.
A tablet running Android 17 selected MEDIA, GAME and UNKNOWN in loopback
mode. Both the gaming and media tracks of Honkai: Star Rail switched to the
same virtual output. The previous GAME tracks were routed to the speaker.
