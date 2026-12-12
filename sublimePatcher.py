import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

OLD_BYTES = b"\x0F\xB6\x51\x0C\x83\xF2\x01"
NEW_BYTES = b"\xC6\x41\x0C\x01\x31\xD2\x90"
DEFAULT_PATH = r"C:\Program Files\Sublime Text\sublime_text.exe"


def browse_file():
    selected = filedialog.askopenfilename(
        title="Select sublime_text.exe",
        filetypes=[("Executable", "*.exe"), ("All Files", "*.*")],
    )
    if selected:
        path_var.set(selected)


def apply_patch():
    exe_path = path_var.get().strip().strip('"')
    if not exe_path or not os.path.isfile(exe_path):
        messagebox.showerror("Error", "Valid file path not found.")
        return

    try:
        with open(exe_path, "rb") as f:
            data = f.read()

        if NEW_BYTES in data and OLD_BYTES not in data:
            status_var.set("Already patched.")
            messagebox.showinfo("Info", "Target bytes are already patched.")
            return

        count = data.count(OLD_BYTES)
        if count == 0:
            status_var.set("Pattern not found.")
            messagebox.showwarning("Warning", "Target byte sequence not found in file.")
            return

        bak_path = exe_path + ".bak"
        if not os.path.exists(bak_path):
            shutil.copy2(exe_path, bak_path)

        patched = data.replace(OLD_BYTES, NEW_BYTES)
        with open(exe_path, "wb") as f:
            f.write(patched)

        status_var.set(f"Done! Patched {count} occurrence(s).")
        messagebox.showinfo("Success", f"Patched successfully.\nBackup saved: {bak_path}")

    except PermissionError:
        status_var.set("Permission denied.")
        messagebox.showerror(
            "Permission Error",
            "Access denied. Close Sublime Text and run this script as Administrator.",
        )
    except Exception as exc:
        status_var.set("Failed.")
        messagebox.showerror("Error", str(exc))


root = tk.Tk()
root.title("Sublime Binary Patcher")
root.resizable(False, False)
root.configure(padx=16, pady=14)

tk.Label(root, text="Target Executable Path:").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

path_var = tk.StringVar(value=DEFAULT_PATH)
entry = tk.Entry(root, textvariable=path_var, width=52)
entry.grid(row=1, column=0, padx=(0, 8))

browse_btn = tk.Button(root, text="Browse...", command=browse_file, width=10)
browse_btn.grid(row=1, column=1)

done_btn = tk.Button(root, text="Done", command=apply_patch, width=14)
done_btn.grid(row=2, column=0, columnspan=2, pady=(12, 6))

status_var = tk.StringVar(value="Ready")
tk.Label(root, textvariable=status_var, fg="#555555").grid(row=3, column=0, columnspan=2)

root.mainloop()
