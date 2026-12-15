import pytest
from qrtool.generator import generate_qrcode

@pytest.mark.parametrize(
   'filename, expected',
   [
      ('test', 'test.png'),
      ('teste.jpg', 'teste.png'),
      ('imagem.jpeg', 'imagem.png'),
      ('qr.png', 'qr.png'),
      ('minha.imagem.jpg', 'minha.imagem.png')
   ]
)

def test_generate_qrcode_creates_file(tmp_path, filename, expected):
   output = generate_qrcode(
      'http://youtube.com',
      output=tmp_path / filename
   )

   assert output.exists()
   assert output.name == expected
   assert output.suffix == '.png'

def test_generate_qrcode_creates_directory(tmp_path):
   directory = tmp_path / 'imagens' / 'projetos'

   output = generate_qrcode(
      'http://youtube.com',
      output = directory / 'youtube'
   )

   assert directory.exists()
   assert output.exists()
   assert output.name == 'youtube.png'