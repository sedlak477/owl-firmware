# Injects the firmware version as the FW_VERSION macro.
# CI sets the FW_VERSION environment variable to the release tag;
# local builds fall back to `git describe`.
import os
import subprocess

Import("env")

version = os.environ.get("FW_VERSION", "").strip()
if not version:
    try:
        version = subprocess.check_output(
            ["git", "describe", "--tags", "--dirty", "--always"],
            cwd=env.subst("$PROJECT_DIR"), stderr=subprocess.DEVNULL, text=True,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        version = ""

version = version or "unknown"
print(f"Firmware version: {version}")
env.Append(CPPDEFINES=[("FW_VERSION", env.StringifyMacro(version))])
