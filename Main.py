
import random
from Clases.Enemigo import Enemigo
from Clases.Jugador import Jugador


def main():
    nombre_jugador = input("Bienvenido al juego. ¿Cuál es tu nombre? ")
    jugador = Jugador(nombre_jugador)
    
    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("Zombie", 40, 12),
        Enemigo("Robot", 30, 15)
    ]
    enemigos_derrotados = []
    
    print("¡Que comience la batalla!")

    while enemigos and jugador.salud > 0:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue
        
        print(f"\nTe encuentras con un {enemigo_actual.nombre} en tu camino.")
        
        while enemigo_actual.salud > 0 and jugador.salud > 0: 
            accion = input("¿Qué deseas hacer? (atacar/huir): ").lower()
            
            if accion == "atacar":
                # Ataque del jugador
                dano_jugador = jugador.atacar()
                derrotado = enemigo_actual.recibir_dano(dano_jugador)
                print(f"Has atacado a {enemigo_actual.nombre} y le has causado {dano_jugador} puntos de daño")
                
                if derrotado:
                    print(f"¡Has derrotado al {enemigo_actual.nombre}!")
                    enemigos_derrotados.append(enemigo_actual)
                    enemigos.remove(enemigo_actual)
                    jugador.ganar_experiencia(50)
                    break
                else:
                    print(f"La salud del {enemigo_actual.nombre} es ahora: {enemigo_actual.salud}")
                    
                    # Ataque del enemigo
                    dano_enemigo = enemigo_actual.atacar()
                    jugador.recibir_dano(dano_enemigo)
                    print(f"El {enemigo_actual.nombre} te ha causado {dano_enemigo} puntos de daño")
                    print(f"Tu salud es ahora: {jugador.salud}")
                    
            elif accion == "huir":
                print("Has huido del combate. ¡Cobarde!")
                break
            else:
                print("Acción no válida. Escribe 'atacar' o 'huir'.")
        
        if jugador.salud <= 0:
            print("\n¡Has perdido la partida!")
            break
        
        if enemigos and jugador.salud > 0:
            continuar = input("¿Deseas continuar jugando? (si/no): ").lower()
            if continuar != "si":
                print("¡Gracias por haber jugado!")
                break
    
    if not enemigos and jugador.salud > 0:
        print("\n¡Felicidades! Has derrotado a todos los enemigos.")
        

if __name__ == "__main__":  # Esto nos permite ejecutar este script desde el programa principal
    main()
