import argparse
from qrtool.generator import generate_qrcode


def main():
   parser = argparse.ArgumentParser(
      description='Generate QR Codes from text or URLs'
   )

   parser.add_argument(
      'text',
      help='Text or URL to generate the QR Code'
   )

   parser.add_argument(
      '-o',
      '--output',
      default='qrimg.png',
      help='Output image filename'
   )

   parser.add_argument(
      '-v',
      '--version',
      type=int,
      choices=range(1, 41),
      default=3,
      help='QR Code version (1-40). Default: 3'
   )

   parser.add_argument(
      '-c',
      '--color',
      default='black',
      help='Choice a color, ex: black or "#000000")'
   )

   parser.add_argument(
      '--background',
      default='white',
      help='Choice the background color, ex: white or "#ffffff"'
   )

   args = parser.parse_args()

   generate_qrcode(args.text, args.output, args.version, args.color, args.background)

   print(f'QR Code saved as: {args.output}')
