import requests
import json
import os

def crear_carpeta():
    """Crea la carpeta 'pokedex' si no existe."""
    if not os.path.exists("pokedex"):
        os.makedirs("pokedex")

def obtener_datos_pokemon(nombre):
    """Consulta la API y devuelve los datos del Pokémon."""
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"
    respuesta = requests.get(url)

    if respuesta.status_code == 404:
        return None
    elif respuesta.status_code != 200:
        raise Exception(f"Error al conectarse a la API: {respuesta.status_code}")

    return respuesta.json()

def procesar_datos(data):
    """Extrae la información relevante del Pokémon."""
    return {
        "nombre": data["name"].capitalize(),
        "peso": data["weight"],
        "altura": data["height"],
        "tipos": [t["type"]["name"] for t in data["types"]],
        "habilidades": [h["ability"]["name"] for h in data["abilities"]],
        "movimientos": [m["move"]["name"] for m in data["moves"][:5]],
        "imagen": data["sprites"]["front_default"]
    }

def guardar_json(info):
    """Guarda los datos del Pokémon en formato JSON."""
    ruta = f"pokedex/{info['nombre']}.json"
    with open(ruta, "w") as archivo:
        json.dump(info, archivo, indent=4)
    print(f"✅ Archivo guardado: {ruta}")

def mostrar_datos(info):
    """Imprime la información del Pokémon."""
    print(f"\n ....{info['nombre']} .....")
    print(f"Peso: {info['peso']}")
    print(f"Altura: {info['altura']}")
    print(f"Tipos: {', '.join(info['tipos'])}")
    print(f"Habilidades: {', '.join(info['habilidades'])}")
    print(f"Movimientos: {', '.join(info['movimientos'])}")
    print(f"Imagen: {info['imagen']}")

def main():
    crear_carpeta()
    nombre = input("Introduce el nombre de un Pokémon: ").strip()
    
    try:
        datos = obtener_datos_pokemon(nombre)
        if datos is None:
            print(" Pokémon no encontrado, intenta con otro nombre.")
            return
        
        info = procesar_datos(datos)
        mostrar_datos(info)
        guardar_json(info)

    except Exception as e:
     
     print(f" Error: {e}")

     
if __name__ == "__main__":
    main()
