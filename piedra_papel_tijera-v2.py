
import random


# --- MODELO (Lógica del juego y reglas) ---

def generar_eleccion_pc():
    opciones = ["piedra", "papel", "tijera"]
    return random.choice(opciones)


def evaluar_ganador(jugador, pc):
    if jugador == pc:
        return "empate"
    elif (
        (jugador == "piedra" and pc == "tijera")
        or (jugador == "tijera" and pc == "papel")
        or (jugador == "papel" and pc == "piedra")
    ):
        return "victoria"
    else:
        return "derrota"


# --- CONTROLADOR (Validación y flujo de la partida) ---

def validar_entrada(texto):
    opcion = texto.strip().lower()
    if opcion in ["piedra", "papel", "tijera"]:
        return opcion
    return None


def jugar():
    victorias = 0
    derrotas = 0
    empates = 0

    mostrar_bienvenida()

    # Ciclo repetitivo para jugar varias rondas
    while True:
        entrada = solicitar_opcion()

        if entrada.strip().lower() == "salir":
            mostrar_despedida(victorias, derrotas, empates)
            break

        jugada_jugador = validar_entrada(entrada)
        if jugada_jugador is None:
            print("Opción no válida. Escribe piedra, papel o tijera.")
            continue

        jugada_pc = generar_eleccion_pc()
        resultado = evaluar_ganador(jugada_jugador, jugada_pc)

        # Actualizar marcador
        if resultado == "victoria":
            victorias += 1
        elif resultado == "derrota":
            derrotas += 1
        else:
            empates += 1

        mostrar_resultado(jugada_jugador, jugada_pc, resultado)
        mostrar_marcador(victorias, derrotas, empates)


# --- VISTA (Mensajes en pantalla y entrada del usuario) ---

def mostrar_bienvenida():
    print("=== JUEGO: PIEDRA, PAPEL O TIJERA ===")
    print("Escribe piedra, papel o tijera para jugar (o 'salir' para terminar).")


def solicitar_opcion():
    return input("\nTu elección: ")


def mostrar_resultado(jugador, pc, resultado):
    print(f"Tú elegiste: {jugador}")
    print(f"La PC eligió: {pc}")

    if resultado == "victoria":
        print("Resultado: ¡Ganaste!")
    elif resultado == "derrota":
        print("Resultado: ¡Perdiste!")
    else:
        print("Resultado: ¡Empate!")


def mostrar_marcador(victorias, derrotas, empates):
    print(f"Marcador -> Victorias: {victorias} | Derrotas: {derrotas} | Empates: {empates}")


def mostrar_despedida(victorias, derrotas, empates):
    print("\nJuego terminado.")
    mostrar_marcador(victorias, derrotas, empates)


# --- INICIO DEL PROGRAMA ---
if __name__ == "__main__":
    jugar()
