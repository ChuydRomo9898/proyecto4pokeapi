colores_diccionario = {
    "rojo": {"ingles": "red", "frances": "rouge"}, 
    "naranja": {"ingles": "orange", "frances": "orange"},
    "amarillo": {"ingles": "yellow", "frances": "jaune"},
    "verde": {"ingles": "green", "frances": "vert"},
    "azul": {"ingles": "blue", "frances": "bleu"},
    "violeta": {"ingles": "violet", "frances": "violet"}
}

idioma_elegido = input("¿A qué idioma deseas traducir (ingles/frances): ").lower()




if idioma_elegido not in ["ingles", "frances"]:
    print("Idioma no válido. Por favor, intente nuevamente.")
else:
    

    frase = input("Ingrese una frase en español que incluya un color del arcoiris: ")
palabras = frase.split()

resultado = " ".join(frase_traducida)

print(f"Frase original: {frase}")
print(f"Traducción: {resultado}")




input("Presione Enter para finalizar...")
