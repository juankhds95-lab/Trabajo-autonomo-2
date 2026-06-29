import random

print("=== BIENVENIDO AL JUEGO: PIEDRA, PAPEL O TIJERA ===")
print("             (Al mejor de 3 rondas)             ")

puntos_usuario = 0
puntos_maquina = 0
ronda = 1

while puntos_usuario < 3 and puntos_maquina < 3:
    print(f"\n--- RONDA {ronda} ---")
    print(f"Marcador actual -> Jugador: {puntos_usuario} | Máquina: {puntos_maquina}")
    print("\nOpciones disponibles:")
    print("1 -> Piedra")
    print("2 -> Papel")
    print("3 -> Tijera")
    
    while True:
        try:
            eleccion_usuario = int(input("Elige una opción (1, 2 o 3): "))
            if eleccion_usuario in [1, 2, 3]:
                break 
            else:
                print("XXX ERROR XXX Número fuera de rango. Por favor, ingresa solo 1, 2 o 3.")
        except ValueError:
            print("XXX ERROR XXX.  Ingrese un número entero, ya sea 1, 2 o 3.")

    eleccion_maquina = random.randint(1, 3)

    print(f"\nTú elegiste la opción: {eleccion_usuario}")
    print(f"La máquina elegió la opción: {eleccion_maquina}")

    if eleccion_usuario == eleccion_maquina:
        print("\n¡Resultado: Es un empate en esta ronda!")
        
    elif (eleccion_usuario == 1 and eleccion_maquina == 3) or \
         (eleccion_usuario == 2 and eleccion_maquina == 1) or \
         (eleccion_usuario == 3 and eleccion_maquina == 2):
        print("\n¡Resultado: Ganaste esta ronda! =)")
        puntos_usuario += 1  
        
    else:
        print("\n¡Resultado: La máquina gana esta ronda. =(")
        puntos_maquina += 1  

    ronda += 1  

print("\n=========================================")
print("           FIN DEL JUEGO                 ")
print("=========================================")
print(f"Marcador Final -> Jugador: {puntos_usuario} | Máquina: {puntos_maquina}")

if puntos_usuario == 3:
    print("\n ¡FELICITACIONES! Ganaste el juego al ser el primero en llegar a 3 puntos. ")
else:
    print("\n XxXx Game Over XxXx. La máquina llegó a 3 puntos primero. ¡Inténtalo otra vez! ")