@echo off
echo Installing dependencies...
python -m pip install --upgrade pip
python -m pip install qrcode[pil] pillow pywin32 pyinstaller
echo Building EXE...
python -m PyInstaller --onefile --windowed --name QRCodeGenerator qr_generator.py
echo.
echo Done! Your app is at dist\QRCodeGenerator.exe
pause
