while True:
    # Mostramos el menú
    print("\n--- MENÚ ---")
    print("1. Escribir nota")
    print("2. Ver notas")
    print("3. Salir")

    opcion = input("Elige una opción (1-3): ")

    if opcion == "1":
        # Opción 1: escribir nota
        nota = input("Escribe tu nota: ")
        try:
            # Abrimos el archivo en modo 'a' (append = agregar)
            with open("notas.txt", "a") as archivo:
                archivo.write(nota + "\n")  # agregamos la nota y salto de línea
            print("Nota guardada.")
        except:
            print("Error al guardar la nota.")

    elif opcion == "2":
        # Opción 2: ver notas
        try:
            with open("notas.txt", "r") as archivo:
                notas = archivo.readlines()  # leemos todas las líneas
                if notas:
                    print("Tus notas:")
                    for n in notas:
                        print("-", n.strip())  # .strip() quita el salto de línea
                else:
                    print("No hay notas guardadas.")
        except FileNotFoundError:
            # Si el archivo no existe todavía
            print("No hay notas guardadas.")

    elif opcion == "3":
        # Opción 3: salir
        print("Saliendo del programa... ¡Adiós!")
        break

    else:
        print("Opción no válida, intenta de nuevo.")