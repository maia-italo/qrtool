# QRTool

A simple command-line QR Code generator written in Python.

## Features

- Generate QR Codes from text or URLs.
- Save QR Codes as image files.
- Customize the output filename.

## Requirements

- Python 3.10 or newer.

## Installation

Change to temporary directory:

```bash
cd /tmp
```

Clone the repository:

```bash
git clone https://github.com/maia-italo/qrtool.git
```

Navigate to the project directory:

```bash
cd qrtool
```

Install the project:

```bash
pipx install -e .
```

## Usage

Generate a QR Code:

```bash
qrtool "https://example.com"
```

Specify the output filename:

```bash
qrtool "https://example.com" --output example.png
```

Display the available options:

```bash
qrtool --help
```

## Technologies

- Python
- qrcode
- argparse

## License

This project is licensed under the MIT License.