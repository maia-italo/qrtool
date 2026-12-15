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

   args = parser.parse_args()

   generate_qrcode(args.text, args.output, args.version)

   print(f'QR Code saved as: {args.output}')
