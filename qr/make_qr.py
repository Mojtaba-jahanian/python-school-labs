# make_qr.py
# Usage:
#   python make_qr.py "https://YOUR-DOMAIN/python-start/PS-L01.html" "PS-L01-QR.png"

import sys
import qrcode

if len(sys.argv) != 3:
    print("Usage: python make_qr.py <url> <output_png>")
    raise SystemExit(1)

url, out = sys.argv[1], sys.argv[2]
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save(out)
print("Saved:", out)
