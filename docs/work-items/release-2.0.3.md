# AudioBridge 2.0.3 and 2.0.4

The v2.0.3 tag remains at 171445e. No stable assets were published.
The simulated input missed its deadline in three native runs, including
one standalone run. The reported maxima were 83.823, 102.371 and 126.764 ms.
These figures measure the fixture's pacing error, not network latency.

The next stable candidate is 2.0.4. The emulator gets 90 seconds after
installation to complete startup work before instrumentation starts.
No test phase, input deadline, assertion or signature check has changed.
The tablet preview routed game and media tracks to the same virtual output.
No new runtime behavior is planned after the preview. Review the user-facing
guides and strings, preserve the licence and notices, and verify both packages
with the existing stable release workflow before updating main.

## Copy and checks

The guides now start with downloads and connection steps. Both apps show
the licence name, credit the original project and link to the full text
and third-party notices. No licence file, signing step or audio code changed
relative to the tested preview. Local checks passed for 64 release script
tests and 9 desktop preview tests. Resource checks covered all 121 edited strings, preserved format placeholders and verified relative documentation links.
