# Exercício 56 - Usando a biblioteca pillow - Baseado na aula do curso do professor Otávio Miranda.
from PIL import Image
from pathlib import Path

ROOT_FOLDER = Path(__file__).parent
ORIGINAL = ROOT_FOLDER / 'original.JPEG'
NEW_IMAGE = ROOT_FOLDER / 'new.JPEG'

pil_image = Image.open(ORIGINAL)
width, height = pil_image.size
exif = pil_image.info['exif']

new_width = 1920
new_height = round(height * new_width / width)

new_image = pil_image.resize((new_width, new_height))
new_image.save(
    NEW_IMAGE,
    optimize=True,
    quality=70,
    exif=exif
)
