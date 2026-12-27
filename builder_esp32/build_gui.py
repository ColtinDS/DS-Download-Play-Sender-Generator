"""File-picker interface for the local ESP32 Download Play builder."""

from pathlib import Path
from queue import Queue
from threading import Thread
from tkinter import Tk, Label, Button, StringVar, filedialog, messagebox
from tkinter.ttk import Combobox

from build import ROOT, CHIPS, DEFAULT_CHIP, DEFAULT_FLASH_SIZE, TARGET_CHIP, FLASH_SIZES, build, check_nds, nds_limit


def main():
    root = Tk()
    chip = DEFAULT_CHIP
    flash_size = "4MB" if TARGET_CHIP == "esp32" else DEFAULT_FLASH_SIZE
    if TARGET_CHIP != "esp32":
        root.title("Download Play sender target")
        root.geometry("360x140")
        chip_choice = StringVar(value=chip)
        flash_choice = StringVar(value=flash_size)
        Label(root, text="ESP32 board chip:").grid(row=0, column=0, padx=12, pady=10, sticky="w")
        Combobox(root, textvariable=chip_choice, values=(TARGET_CHIP,) if TARGET_CHIP else CHIPS,
                 state="readonly", width=15).grid(row=0, column=1, padx=12, pady=10)
        Label(root, text="Board flash capacity:").grid(row=1, column=0, padx=12, pady=4, sticky="w")
        Combobox(root, textvariable=flash_choice, values=list(FLASH_SIZES),
                 state="readonly", width=15).grid(row=1, column=1, padx=12, pady=4)
        selected = []
        Button(root, text="Choose input files", command=lambda: (selected.append(True), root.quit())).grid(
            row=2, column=0, columnspan=2, pady=10)
        root.protocol("WM_DELETE_WINDOW", root.quit)
        root.mainloop()
        if not selected:
            root.destroy()
            return
        chip = chip_choice.get()
        flash_size = flash_choice.get()
    for widget in root.winfo_children():
        widget.destroy()
    root.withdraw()
    messagebox.showinfo(
        "Download Play sender builder",
        "Choose your USA DS Download Station Volume 1 dump, GBA BIOS, and a "
        f".nds file up to {nds_limit(chip, flash_size) // (1024 * 1024)} MiB for {chip}. "
        "Building can take several minutes. "
        "Your files stay on this PC.")
    station = filedialog.askopenfilename(
        title="Choose DS Download Station Volume 1 (USA)",
        filetypes=[("Nintendo DS files", "*.nds"), ("All files", "*")])
    if not station:
        return
    bios = filedialog.askopenfilename(
        title="Choose your 16 KiB GBA BIOS",
        filetypes=[("BIOS files", "*.bin"), ("All files", "*")])
    if not bios:
        return
    nds = filedialog.askopenfilename(
        title=f"Choose the .nds to send ({nds_limit(chip, flash_size) // (1024 * 1024)} MiB maximum)",
        filetypes=[("Nintendo DS files", "*.nds"), ("All files", "*")])
    if not nds:
        return
    if TARGET_CHIP == "esp32":
        try:
            check_nds(Path(nds).read_bytes(), chip, flash_size)
        except (OSError, ValueError) as error:
            messagebox.showerror("Program cannot fit", str(error))
            root.destroy()
            return
    output = filedialog.asksaveasfilename(
        title=f"Save the {chip} firmware image",
        initialdir=str(ROOT), initialfile=f"Custom-{chip.upper()}-Download-Play-{flash_size}.bin",
        defaultextension=".bin",
        filetypes=[("ESP32 firmware image", "*.bin")])
    if not output:
        return
    root.title(f"Building {chip} sender")
    root.geometry("460x120")
    Label(root, text="Building the Download Play sender. This may take several minutes.\n"
         "The build log is in build\\last-build.log.", wraplength=430).pack(expand=True)
    root.protocol("WM_DELETE_WINDOW", lambda: messagebox.showinfo(
        "Build in progress", "Wait for the build result before closing this window."))
    root.deiconify()
    results = Queue()

    def worker():
        try:
            results.put((True, build(Path(station), Path(bios), Path(nds),
                                     Path(output), flash_size, chip)))
        except (OSError, ValueError, RuntimeError) as error:
            results.put((False, str(error)))

    def poll():
        if results.empty():
            root.after(200, poll)
            return
        success, value = results.get()
        if success:
            messagebox.showinfo(
                "Build complete", f"Saved: {value['path']}\n\nBytes: {value['bytes']:,}"
                f"\nSHA-256: {value['sha256']}"
                f"\nBIOS embedded: {'yes' if value['bios_embedded'] else 'no'}"
                "\n\nThe original ESP32 file-picker path was hardware tested "
                "with the 4 MB layout. Each selected program still needs "
                "its own DS compatibility check.")
        else:
            messagebox.showerror("Build failed", value)
        root.destroy()

    Thread(target=worker, daemon=True).start()
    root.after(200, poll)
    root.mainloop()


if __name__ == "__main__":
    main()
