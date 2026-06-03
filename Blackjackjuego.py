cartas = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
import time
import random
import sys
while True:
    print("--Bienvenido a Black jack en python--")
    print("Elija una opción")
    print("1. Jugar")
    print("2. Reglas")
    print("3. Salir del juego")
    opcion = int(input())
    print("cargando...")
    time.sleep(3)
    match opcion:
        case 1:
            z = 0
            while z == 0:
                print("---Seleccione la dificultad---")
                print("1. facil, el bot tendrá entre 12-18; podras ver saber sus cartas")
                print("2. Normal, el bot tendrá entre 17-24; no podras saber sus cartas")
                print("3. Dificil, el bot siempre tiene entre 20-21 cartas")
                print("4. Volver al menú")
                opcion2 = int(input())
                match opcion2:
                    case 1:
                        copiacartas = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        cartaspc = random.randint(12, 18)
                        pchoise = random.choice(copiacartas)
                        player.append(pchoise)
                        time.sleep(3)
                        while True:
                            print(f"El bot tiene {cartaspc} cartas")
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")
                            print(f"Tus cartas: {player}")
                            print("1. pedir")
                            print("2. pasar")
                            opcion3 = int(input())
                            match opcion3:
                                case 1:
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    print("...")
                                    time.sleep(2)
                                case 2:
                                    print("El ganador es..")
                                    time.sleep(1)
                                    print("...")
                                    time.sleep(1)
                                    print("...")
                                    time.sleep(1)
                                    print("...")
                                    if sum(player)>21:
                                        print(f"Te has pasado de 21 y has perdido")
                                        break
                                    else:
                                        if sum(player)>cartaspc:
                                            print(f"Has ganado, el bot tenia: {cartaspc} cartas.")
                                            break
                                        elif sum(player)==cartaspc:
                                            print("Han quedado empate")
                                            print("Reiniciando la ronda...")
                                            time.sleep(3)
                                            break
                                        else:
                                            print(f"Has perdido, el bot tenia: {cartaspc} cartas")
                                            break
                    case 2:
                        copiacartas = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        cartaspc = random.randint(17, 24)
                        pchoise = random.choice(copiacartas)
                        player.append(pchoise)
                        time.sleep(3)
                        while True:
                            print(f"El bot tiene ? cartas")
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")
                            print(f"Tus cartas: {player}")
                            print("1. pedir")
                            print("2. pasar")
                            opcion3 = int(input())
                            match opcion3:
                                case 1:
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    print("...")
                                    time.sleep(2)
                                case 2:
                                    print("El ganador es..")
                                    time.sleep(1)
                                    print("...")
                                    time.sleep(1)
                                    print("...")
                                    time.sleep(1)
                                    print("...")
                                    if sum(player)>21:
                                        if sum(player)<cartaspc:
                                            print(f"Has ganado, el bot tenía {cartaspc}")
                                            break
                                        else:
                                            print(f"Has perdido, le bot tenía {cartaspc}")
                                            break
                                    else:
                                        if sum(player)>cartaspc:
                                            print(f"Has ganado, el bot tenia: {cartaspc} cartas.")
                                            break
                                        elif sum(player)==cartaspc:
                                            print("Han quedado empate")
                                            print("Reiniciando la ronda...")
                                            time.sleep(3)
                                            break
                                        else:
                                            print(f"Has perdido, el bot tenia: {cartaspc} cartas")
                                            break
                    case 3:
                        copiacartas = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        cartaspc = 21
                        pchoise = random.choice(copiacartas)
                        player.append(pchoise)
                        time.sleep(3)
                        while True:
                            print(f"El bot tiene ? cartas")
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")
                            print(f"Tus cartas: {player}")
                            print("1. pedir")
                            print("2. pasar")
                            opcion3 = int(input())
                            match opcion3:
                                case 1:
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    print("...")
                                    time.sleep(2)
                                case 2:
                                    print("El ganador es..")
                                    time.sleep(1)
                                    print("...")
                                    time.sleep(1)
                                    print("...")
                                    time.sleep(1)
                                    print("...")
                                    if sum(player)>21:
                                        if sum(player)<cartaspc:
                                            print(f"Has ganado, el bot tenía {cartaspc}")
                                            break
                                        else:
                                            print(f"Has perdido, le bot tenía {cartaspc}")
                                            break
                                    else:
                                        if sum(player)>cartaspc:
                                            print(f"Has perdido, tienes más que el bot")
                                            time.sleep(2)
                                            break
                                        elif sum(player)==cartaspc:
                                            print("Ambos han ganado")
                                            time.sleep(2)
                                            break
                                        else:
                                            print(f"Has perdido, tienes menos que el bot")
                                            break
                    case 4:
                        print("Volviendo al menú...")
                        time.sleep(2)
                        z += 1
                    case any:
                        print("Seleccione una de las opciones")
        case 2:
            print("a. El bot tendrá un numero aleatorio entre el rango que le permita su dificultad.")
            print("b. Al inicio tendrás una carta al azar entre 1 y 11")
            print("c. Podras pedir cartas para acercarte a 21 (No se repiten)")
            print("d. Cuando pasas terminas la partida.")
            print("e. El jugador que esté más cerca de 21 es el ganador.")
            print("f. Dado caso de que la suma de las cartas de ambos superen 21, ganará el que menos tenga.")
            print("g. Diviertete!!")
            time.sleep(2)
        case 3:
            print("Saliendo...")
            time.sleep(3)
            sys.exit()
        case any:
            print("Elija una opción valida")
            time.sleep(2)
