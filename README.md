I'll build a desktop QR generator in Python and package it with a one-click build script for Windows.

I built the QR generator, but I couldn't produce the `.exe` itself. My environment runs Linux, and a Windows executable has to be built on Windows. I've included a build script that does it for you in one step.

**To get the .exe (Windows):**
1. Install Python from python.org and tick "Add Python to PATH" during setup.
2. Put `qr_generator.py` and `build.bat` in the same folder.
3. Double-click `build.bat`.
4. App will be at `dist\QRCodeGenerator.exe`. It's a single file that runs without Python installed.

**What the app does:**
- Turns any text or URL into a QR code, with a live preview.
- Lets you choose the error correction level (Low, Medium, Quartile, High).
- Lets you set the box size and border.
- Lets you pick the foreground and background colors.
- Saves the code as a PNG, or copies it to the clipboard.
- Generates on Ctrl+Enter.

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
