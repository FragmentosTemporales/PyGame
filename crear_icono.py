from PIL import Image, ImageDraw, ImageFont

# Crear una imagen de 256x256 píxeles con fondo degradado
size = 256
image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)

# Fondo circular con degradado
for i in range(size // 2, 0, -1):
    # Colores del degradado: azul a morado
    r = int(52 + (142 - 52) * (1 - i / (size // 2)))
    g = int(73 + (68 - 73) * (1 - i / (size // 2)))
    b = int(94 + (173 - 94) * (1 - i / (size // 2)))
    draw.ellipse(
        [(size // 2 - i, size // 2 - i), (size // 2 + i, size // 2 + i)],
        fill=(r, g, b, 255)
    )

# Dibujar símbolos de piedra, papel y tijera
try:
    # Intentar usar una fuente grande
    font = ImageFont.truetype("seguiemj.ttf", 60)  # Fuente de emojis de Windows
except:
    try:
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        font = ImageFont.load_default()

# Dibujar los símbolos en posiciones triangulares
symbols = ["🪨", "📄", "✂️"]
positions = [
    (size // 2 - 30, 40),      # Arriba centro (Piedra)
    (50, size - 100),          # Abajo izquierda (Papel)
    (size - 90, size - 100)    # Abajo derecha (Tijera)
]

for symbol, pos in zip(symbols, positions):
    draw.text(pos, symbol, font=font, fill=(255, 255, 255, 255))

# Dibujar un borde circular
draw.ellipse([(5, 5), (size - 5, size - 5)], outline=(255, 255, 255, 200), width=8)

# Guardar el icono en múltiples tamaños (requerido para .ico)
icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
icons = []
for icon_size in icon_sizes:
    icons.append(image.resize(icon_size, Image.Resampling.LANCZOS))

# Guardar como .ico
icons[0].save(
    'game_icon.ico',
    format='ICO',
    sizes=[icon.size for icon in icons],
    append_images=icons[1:]
)

print("✅ Icono creado exitosamente: game_icon.ico")
print("🎨 El icono tiene un diseño circular con los símbolos del juego")
