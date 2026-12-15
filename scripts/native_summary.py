"""Render only the native runner's bounded result fields in the Actions summary."""
import html
import json
import os
from pathlib import Path
import re

from run_android_native import CLASSES, EXPECTED_TESTS


def render(directory, source, outcome):
    if not re.fullmatch(r"[0-9a-f]{40}", source):
        raise ValueError("Expected an exact native test source")
    lines = ["## Android native audio", "", f"Source `{source}`", ""]
    if directory.is_symlink():
        raise ValueError("Native diagnostic root must not be a link")
    result_file = directory / "result.json"
    if not result_file.is_file():
        if outcome == "success":
            raise ValueError("Successful native step is missing its result")
        return "\n".join(lines + ["No completed test result. See the setup and runner logs."])

    for name in ("result.json", "acceptance.json"):
        path = directory / name
        if path.is_symlink() or (path.exists() and path.stat().st_size > 128 * 1024):
            raise ValueError("Invalid native summary input: " + name)
    result = json.loads(result_file.read_text(encoding="utf-8"))
    if result["sourceCommit"] != source or result["expectedTests"] != EXPECTED_TESTS:
        raise ValueError("Native result source or expected count differs")
    if result["status"] == "passed" and outcome == "success" and not result["failures"]:
        acceptance = json.loads((directory / "acceptance.json").read_text(encoding="utf-8"))
        if acceptance["status"] != "passed" or acceptance["tests"] != CLASSES:
            raise ValueError("Native acceptance counts differ")
        lines.append(f"Passed {EXPECTED_TESTS}/{EXPECTED_TESTS} tests, zero skipped.")
    elif outcome == "success":
        raise ValueError("Native runner and step results disagree")
    else:
        lines.append("Native acceptance did not complete successfully. See the failed step.")
        for failure in result["failures"][:3]:
            # Never include raw logcat, audio dumps or the binary runtime journal.
            detail = str(failure).strip().partition("\n")[0][:1500]
            lines.append("<pre>" + html.escape(detail) + "</pre>")
    return "\n".join(lines)


if __name__ == "__main__":
    summary = render(Path("out/android-native"), os.environ["SOURCE_SHA"], os.environ["ACCEPTANCE_OUTCOME"])
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as stream:
        print(summary, file=stream)
