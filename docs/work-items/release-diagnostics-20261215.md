# Keep CI output out of Releases

The owner requested removal of existing CI native drafts and prevention of
new diagnostic releases or Actions artifact copies. Base: main at 7cb412b.

## Diagnosis

The native workflow saves a ZIP on both successful and failed runs. Retention
only runs when another draft is prepared. The packaging and storage smoke
checks also create CI-only drafts independently of the publication switch.

## Acceptance

- Write native counts and bounded failure context to the job summary and logs.
- Remove temporary cross-platform package transfers at the end of every run.
  Only authorized versioned prereleases and stable releases are published.
- Preserve native, unit, lint, Windows, signing, provenance and download checks.
- Limit deletion to confirmed workflow-owned native drafts. Compare published
  releases and their assets before and after cleanup and verify the remaining count.

## Cleanup and implementation

[Cleanup run 49491378349](https://github.com/mu23XR/AudioBridge/actions/runs/49491378349)
removed 16 verified native drafts. The second inventory found zero remaining
native drafts and verified the other 22 entries, their assets and Latest.
The maintenance branch was retired after verification.

The native job now needs read-only access. Its summary reads the tested source,
test counts and bounded failure messages. Package jobs keep the existing Linux
and Windows builders and signed release checks. Cleanup also removes temporary
transfer drafts on failure, cancellation or skipped publication. A subsequent
attempt needs a full run to recreate the inputs.

## Local validation

All 64 script tests, 9 desktop publication tests and actionlint passed.
Regression checks cover read-only native permissions, the absence of artifact
uploads, bounded summaries, missing or inconsistent counts and cleanup on
each outcome. The Android and desktop publication requests are disabled.
