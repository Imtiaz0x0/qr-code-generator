I'll package the Python version as a `.deb` for Kali, then test the GUI here under a virtual display.

I've built `qr-generator_1.0_all.deb`, a package you can install on Kali. I tested the app window here under a virtual display and it generated a QR code correctly. I haven't installed the `.deb` itself on a real Kali machine.

**Install it** (from the folder where you downloaded it):
```bash
sudo apt install ./qr-generator_1.0_all.deb
```
`apt` pulls in the Python dependencies (`python3-tk`, `python3-qrcode`, `python3-pil` and `python3-pil.imagetk`) automatically.

**Run it:** type `qr-generator` in a terminal, or search "QR Code Generator" in your applications menu.

**Remove it:**
```bash
sudo apt remove qr-generator
```

**What it does:** this is the full Python version, with a live preview, error correction levels, foreground and background color pickers, and saving as PNG. To use "Copy to clipboard", run `sudo apt install xclip` first.
