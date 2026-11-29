"""Create Steam Grid artwork from the tested Deck title screen."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = Path(__file__).parent
source = Path('/tmp/twin-snakes-final-visual.png')
out = R / 'steam-grid-cover.png'
screen = Image.open(source).convert('RGB')
cover = Image.new('RGB', (600, 900), (3, 14, 17))
# Fill the portrait canvas with a soft, darkened crop of the in-game title.
bg = screen.resize((1200, 675), Image.Resampling.LANCZOS).crop((300, 0, 900, 675)).resize((600, 900), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
shade = Image.new('RGBA', cover.size, (0, 8, 12, 115))
cover.paste(bg, (0, 0)); cover = Image.alpha_composite(cover.convert('RGBA'), shade)
draw = ImageDraw.Draw(cover)
font = '/usr/share/fonts/liberation/LiberationSans-Regular.ttf'
bold = '/usr/share/fonts/liberation/LiberationSans-Bold.ttf'
draw.rectangle((0, 690, 600, 900), fill=(1, 10, 13, 205))
def centered(text, y, size, color, face=font):
    f = ImageFont.truetype(face, size)
    box = draw.textbbox((0, 0), text, font=f)
    draw.text(((600 - box[2]) // 2, y), text, font=f, fill=color)
centered('METAL GEAR SOLID', 706, 42, (225, 230, 228), bold)
centered('THE TWIN SNAKES', 758, 27, (190, 212, 204), bold)
centered('EDICAO PT-BR', 818, 19, (92, 192, 145), bold)
cover.convert('RGB').save(out, quality=94)
print(out)
