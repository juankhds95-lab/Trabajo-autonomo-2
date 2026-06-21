import random

print("=== BIENVENIDO AL JUEGO: PIEDRA, PAPEL O TIJERA ===")

print("\nOpciones disponibles:")
print("1 -> Piedra")
print("2 -> Papel")
print("3 -> Tijera")

eleccion_usuario = int(input("Elige una opción (1, 2 o 3): "))

eleccion_maquina = random.randint(1, 3) # Genera un número entero aleatorio entre 1 y 3 inclusive

print(f"\nTú elegiste la opción: {eleccion_usuario}")
print(f"La máquina eligió la opción: {eleccion_maquina}")


if eleccion_usuario == eleccion_maquina:
    print("\n¡Resultado: Es un empate!")

elif (eleccion_usuario == 1 and eleccion_maquina == 3) or \
     (eleccion_usuario == 2 and eleccion_maquina == 1) or \
     (eleccion_usuario == 3 and eleccion_maquina == 2):
    print("\n¡Resultado: Ganaste! Felicitaciones.")

else:
    print("\n¡Resultado: La máquina gana. Inténtalo de nuevo!")