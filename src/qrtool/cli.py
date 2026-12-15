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

   args = parser.parse_args()

   generate_qrcode(args.text, args.output)

   print(f'QR Code saved as: {args.output}')

if __name__ == '__main__':
   main()