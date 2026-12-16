import qrcode
from pathlib import Path

def generate_qrcode(text, output="qrimg.png", vers=3, color="black", back="white"):
   qr = qrcode.QRCode(
      version = vers,
      error_correction = qrcode.constants.ERROR_CORRECT_L,
      box_size=10,
      border=4,
   )

   qr.add_data(text)
   qr.make(fit=True)

   img = qr.make_image(
      fill_color=color,
      back_color=back
   )

   output = Path(output).with_suffix('.png')
   output.parent.mkdir(parents=True, exist_ok=True)
   img.save(output)

   return output