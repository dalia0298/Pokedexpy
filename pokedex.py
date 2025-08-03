import requests
import matplotlib.pyplot as plt
from PIL import Image

while True:
    nombre = input("Escribe el nombre del Pokémon (o 'salir' para terminar): ").lower()

    if nombre == "salir":
        print("¡Gracias por usar la Pokédex!")
        break

    url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"
    respuesta = requests.get(url)

    if respuesta.status_code == 200:
        datos = respuesta.json()

        nombre_mostrar = datos["name"].capitalize()
        altura = datos["height"]
        peso = datos["weight"]
        tipos = [tipo["type"]["name"] for tipo in datos["types"]]
        habilidades = [hab["ability"]["name"] for hab in datos["abilities"]]
        movimientos = [mov["move"]["name"] for mov in datos["moves"]][:5]
        imagen_url = datos["sprites"]["front_default"]

        # Guardar imagen
        ruta_imagen = f"pokedex_{nombre}.png"
        imagen_data = requests.get(imagen_url).content
        with open(ruta_imagen, "wb") as archivo_imagen:
            archivo_imagen.write(imagen_data)

        # Guardar características en archivo de texto
        ruta_txt = f"pokedex_{nombre}.txt"
        with open(ruta_txt, "w", encoding="utf-8") as archivo_txt:
            archivo_txt.write(f"Nombre: {nombre_mostrar}\n")
            archivo_txt.write(f"Altura: {altura}\n")
            archivo_txt.write(f"Peso: {peso}\n")
            archivo_txt.write(f"Tipos: {', '.join(tipos)}\n")
            archivo_txt.write(f"Habilidades: {', '.join(habilidades)}\n")
            archivo_txt.write(f"Movimientos: {', '.join(movimientos)}\n")
            archivo_txt.write(f"Imagen guardada en: {ruta_imagen}\n")

        print(f"\n✅ {nombre_mostrar} guardado exitosamente en {ruta_txt} y {ruta_imagen}\n")

        
        imagen = Image.open(ruta_imagen)
        plt.imshow(imagen)
        plt.axis("off")
        plt.title(nombre_mostrar)
        plt.show()

    else:
        print("❌ Pokémon no encontrado. Intenta con otro nombre.\n")