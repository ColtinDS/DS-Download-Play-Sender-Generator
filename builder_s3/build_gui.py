"""File-picker interface for the local ESP32-S3 Download Play builder."""

from pathlib import Path
from queue import Queue
from threading import Thread
from tkinter import Tk, Label, filedialog, messagebox

from build import ROOT, build


def main():
    root = Tk()
    root.withdraw()
    messagebox.showinfo(
        "S3 Download Play builder",
        "Choose your USA DS Download Station Volume 1 dump, GBA BIOS, and a "
        ".nds file up to 4 MiB. Building can take several minutes. "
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
        title="Choose the .nds to send (4 MiB maximum)",
        filetypes=[("Nintendo DS files", "*.nds"), ("All files", "*")])
    if not nds:
        return
    output = filedialog.asksaveasfilename(
        title="Save the ESP32-S3 firmware image",
        initialdir=str(ROOT), initialfile="Custom-S3-Download-Play-8MB.bin",
        defaultextension=".bin",
        filetypes=[("ESP32 firmware image", "*.bin")])
    if not output:
        return
    root.title("Building ESP32-S3 sender")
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
                                     Path(output), "8MB")))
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
                "\n\nThe generator has been hardware tested. Test this new image on your DS.")
        else:
            messagebox.showerror("Build failed", value)
        root.destroy()

    Thread(target=worker, daemon=True).start()
    root.after(200, poll)
    root.mainloop()


if __name__ == "__main__":
    main()
