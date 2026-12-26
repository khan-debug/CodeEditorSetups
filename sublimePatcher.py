import os
import shutil
import sys

OLD_BYTES = b"\x0F\xB6\x51\x0C\x83\xF2\x01"
NEW_BYTES = b"\xC6\x41\x0C\x01\x31\xD2\x90"
IS_WINDOWS = sys.platform.startswith("win")

CANDIDATES = (
    [r"C:\Program Files\Sublime Text\sublime_text.exe"]
    if IS_WINDOWS
    else [
        "/opt/sublime_text/sublime_text",
        "/usr/bin/sublime_text",
        "/usr/local/bin/sublime_text",
        "/snap/bin/sublime-text",
    ]
)


def find_binary(explicit_path=None):
    if explicit_path:
        p = os.path.expanduser(explicit_path.strip().strip('"'))
        return os.path.realpath(p) if os.path.exists(p) else None

    cmd = "sublime_text.exe" if IS_WINDOWS else "sublime_text"
    found = shutil.which(cmd)
    if found:
        return os.path.realpath(found)

    for c in CANDIDATES:
        p = os.path.expanduser(c)
        if os.path.isfile(p):
            return os.path.realpath(p)
    return None


def patch(target=None):
    exe_path = find_binary(target)
    if not exe_path:
        raise FileNotFoundError("Binary not found; pass path explicitly.")

    with open(exe_path, "rb") as f:
        data = f.read()

    if NEW_BYTES in data and OLD_BYTES not in data:
        return "Already patched."

    count = data.count(OLD_BYTES)
    if count == 0:
        raise ValueError("Pattern not found.")

    bak_path = exe_path + ".bak"
    if not os.path.exists(bak_path):
        shutil.copy2(exe_path, bak_path)

    orig_mode = os.stat(exe_path).st_mode
    with open(exe_path, "wb") as f:
        f.write(data.replace(OLD_BYTES, NEW_BYTES))

    if not IS_WINDOWS:
        os.chmod(exe_path, orig_mode | 0o755)

    return f"Patched {count} occurrence(s) in {exe_path}"


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    print(patch(arg))
