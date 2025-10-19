intentos = 0
maximo = 3

while intentos < maximo:
    print(f"\nIntento {intentos + 1} de {maximo}")
    
    contraseña = input('Ingresa una contraseña que inicie con un número: ')

    if not contraseña or not contraseña[0].isdigit():
        print('Error: La contraseña debe iniciar con número.')
        intentos += 1
        continue

    validacion = input('Ingresa nuevamente la contraseña para verificar: ')
    if contraseña == validacion:
        print(' Contraseña registrada con éxito.')
        break
    else:
        print(' Error: Las contraseñas no coinciden.')
        intentos += 1

if intentos == maximo:
    print('\n Has cometido tres errores. El programa se cerrará.')