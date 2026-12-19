import tkinter as tk
from tkinter import ttk, filedialog, colorchooser, messagebox
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H
from PIL import ImageTk

EC = {"Low (7%)": ERROR_CORRECT_L, "Medium (15%)": ERROR_CORRECT_M,
      "Quartile (25%)": ERROR_CORRECT_Q, "High (30%)": ERROR_CORRECT_H}


def make_qr(data, ec, box, border, fg, bg):
    qr = qrcode.QRCode(version=None, error_correction=ec, box_size=box, border=border)
    qr.add_data(data)
    qr.make(fit=True)
    return qr.make_image(fill_color=fg, back_color=bg).convert("RGB")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("QR Code Generator")
        self.geometry("760x560")
        self.minsize(700, 520)
        self.fg, self.bg = "#000000", "#ffffff"
        self.image = None
        self.photo = None

        left = ttk.Frame(self, padding=12)
        left.pack(side="left", fill="y")
        right = ttk.Frame(self, padding=12)
        right.pack(side="right", fill="both", expand=True)

        ttk.Label(left, text="Text or URL").pack(anchor="w")
        self.text = tk.Text(left, width=34, height=8, wrap="word")
        self.text.pack(pady=(0, 10))
        self.text.insert("1.0", "https://example.com")

        ttk.Label(left, text="Error correction").pack(anchor="w")
        self.ec = ttk.Combobox(left, values=list(EC), state="readonly")
        self.ec.current(1)
        self.ec.pack(fill="x", pady=(0, 10))

        row = ttk.Frame(left); row.pack(fill="x", pady=(0, 10))
        ttk.Label(row, text="Box size").grid(row=0, column=0, sticky="w")
        ttk.Label(row, text="Border").grid(row=0, column=1, sticky="w", padx=(12, 0))
        self.box = tk.Spinbox(row, from_=1, to=40, width=6); self.box.delete(0, "end"); self.box.insert(0, 10)
        self.border = tk.Spinbox(row, from_=0, to=20, width=6); self.border.delete(0, "end"); self.border.insert(0, 4)
        self.box.grid(row=1, column=0, sticky="w")
        self.border.grid(row=1, column=1, sticky="w", padx=(12, 0))

        crow = ttk.Frame(left); crow.pack(fill="x", pady=(0, 10))
        self.fg_btn = tk.Button(crow, text="Foreground", width=12, command=self.pick_fg)
        self.bg_btn = tk.Button(crow, text="Background", width=12, command=self.pick_bg)
        self.fg_btn.pack(side="left"); self.bg_btn.pack(side="left", padx=8)
        self.update_swatches()

        ttk.Button(left, text="Generate", command=self.generate).pack(fill="x", pady=(6, 4))
        ttk.Button(left, text="Save as PNG...", command=self.save).pack(fill="x", pady=4)
        ttk.Button(left, text="Copy to clipboard", command=self.copy).pack(fill="x", pady=4)

        self.canvas = tk.Label(right, bg="#f0f0f0", relief="sunken")
        self.canvas.pack(fill="both", expand=True)
        self.status = ttk.Label(right, text="Ready")
        self.status.pack(anchor="w", pady=(6, 0))

        self.bind("<Control-Return>", lambda e: self.generate())
        self.generate()

    def update_swatches(self):
        self.fg_btn.config(bg=self.fg, fg="#fff" if self.fg < "#808080" else "#000")
        self.bg_btn.config(bg=self.bg, fg="#fff" if self.bg < "#808080" else "#000")

    def pick_fg(self):
        c = colorchooser.askcolor(color=self.fg)[1]
        if c: self.fg = c; self.update_swatches(); self.generate()

    def pick_bg(self):
        c = colorchooser.askcolor(color=self.bg)[1]
        if c: self.bg = c; self.update_swatches(); self.generate()

    def generate(self):
        data = self.text.get("1.0", "end").strip()
        if not data:
            self.status.config(text="Enter some text first")
            return
        try:
            self.image = make_qr(data, EC[self.ec.get()], int(self.box.get()),
                                 int(self.border.get()), self.fg, self.bg)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        w = max(self.canvas.winfo_width(), 300)
        h = max(self.canvas.winfo_height(), 300)
        side = min(w, h) - 20
        preview = self.image.resize((side, side))
        self.photo = ImageTk.PhotoImage(preview)
        self.canvas.config(image=self.photo)
        self.status.config(text=f"Generated ({self.image.size[0]}x{self.image.size[1]} px)")

    def save(self):
        if not self.image: return
        path = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG image", "*.png")])
        if path:
            self.image.save(path)
            self.status.config(text=f"Saved: {path}")

    def copy(self):
        if not self.image: return
        try:
            import io, win32clipboard  # optional, Windows only
            out = io.BytesIO(); self.image.save(out, "BMP")
            data = out.getvalue()[14:]
            win32clipboard.OpenClipboard(); win32clipboard.EmptyClipboard()
            win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
            win32clipboard.CloseClipboard()
            self.status.config(text="Copied to clipboard")
        except Exception:
            messagebox.showinfo("Copy", "Clipboard copy needs pywin32. Use Save instead.")


if __name__ == "__main__":
    App().mainloop()
