from PIL import Image

# Abrir el icono y mostrarlo
icon = Image.open('game_icon.ico')

# Guardar también como PNG para fácil visualización
icon.save('icon_preview.png')

print("✅ Vista previa del icono guardada como: icon_preview.png")
print("🎨 Abre icon_preview.png para ver cómo se ve el icono")
print("\n📋 El icono ahora está integrado en:")
print("   - dist/PiedraPapelTijera.exe")
print("   - Acceso directo en el escritorio")
print("\n🔍 Para verlo, busca el archivo en el explorador de Windows")
print("   y verás el icono personalizado con los símbolos del juego!")
