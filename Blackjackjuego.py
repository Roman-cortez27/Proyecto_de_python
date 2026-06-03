cartas = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
ecofija = 100 #economía fija para transferir al jugador
dolores = 0 #Economía progresiva del jugador
import time
import random
import sys
while True:
    print("--Bienvenido a Black jack en python--")
    print("Elija una opción")
    print("1. Jugar")
    print("2. Reglas")
    print("3. Salir del juego")
    #Añadir un sistema de registro de usuario
    #Añadir sistema de ranking
    #Añadir economía (Dolores)
    opcion = int(input())
    match opcion:
        case 1:
            print("cargando...")
            time.sleep(3)
            while True:
                print("---Seleccione la dificultad---")
                print("1. facil") #Se planta en 15
                print("2. Normal") # Se planta en 17
                print("3. Dificil") #Se planta en 19
                print("4. Volver al menú")
                opcion2 = int(input())
                match opcion2:
                    case 1:
                        copiacartas = cartas.copy()
                        copiacartasbot = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        bot = []
                        c = 0
                        while c <= 1:
                            playercartas = random.choice(copiacartas)
                            player.append(playercartas)
                            botcartas = random.choice(copiacartasbot)
                            bot.append(botcartas) #De manera aleatoria, se seleccionan dos cartas de la baraja de cada uno
                            c += 1
                        time.sleep(3)
                        while True:
                            print(f"El bot tiene ? más {sum(bot[1:])} cartas") #No enseña la primera carta del bot.
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")
                            print(f"Tus cartas: {player}") #Lista del jugador
                            print("1. pedir")
                            print("2. pasar")
                            opcion3 = int(input())
                            match opcion3:
                                case 1:
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    if sum(bot)<15:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                    print("El bot está pensando")
                                    print("...")
                                    time.sleep(2)
                                case 2:
                                    if sum(bot)<15:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                        print("El bot está pensando")
                                        print("...")
                                        time.sleep(3)
                                    else:
                                        print("El bot está pensando")
                                        print("...")
                                        time.sleep(3)
                                        print("El ganador es..")
                                        time.sleep(3)
                                        if sum(player)>21:
                                            if sum(player)>sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido, te pasaste de 21 y tienes más que el bot")
                                                time.sleep(2)
                                                break
                                        elif sum(bot)>21:
                                            if sum(player)<sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado. El bot se pasó")
                                                time.sleep(2)
                                                break
                                        else:
                                            if sum(player)>sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado.")
                                                time.sleep(2)
                                                break
                                            elif sum(player)==sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Han empatado.")
                                                time.sleep(2)
                                                break
                                            else:
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido en el modo FACIL.")
                                                break
                    case 2:
                        copiacartas = cartas.copy()
                        copiacartasbot = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        bot = []
                        c = 0
                        for i in range(2):
                            playercartas = random.choice(copiacartas)
                            player.append(playercartas)
                            botcartas = random.choice(copiacartasbot)
                            bot.append(botcartas) #De manera aleatoria, se seleccionan dos cartas de la baraja de cada uno
                        time.sleep(3)
                        while True:
                            print(f"El bot tiene ? más {sum(bot[1:])} cartas") #No enseña la primera carta del bot.
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")
                            print(f"Tus cartas: {player}") #Lista del jugador
                            print("1. pedir")
                            print("2. pasar")
                            opcion3 = int(input())
                            match opcion3:
                                case 1:
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    if sum(bot)<17:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                    print("El bot está pensando")
                                    print("...")
                                    time.sleep(2)
                                case 2:
                                    if sum(bot)<17:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                        print("El bot está pensando")
                                        print("...")
                                        time.sleep(3)
                                    else:
                                        print("El bot está pensando")
                                        print("...")
                                        time.sleep(3)
                                        print("El ganador es..")
                                        time.sleep(3)
                                        if sum(player)>21:
                                            if sum(player)>sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido, te pasaste de 21 y tienes más que el bot")
                                                time.sleep(2)
                                                break
                                        elif sum(bot)>21:
                                            if sum(player)<sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado. El bot se pasó")
                                                time.sleep(2)
                                                break
                                        else:
                                            if sum(player)>sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado.")
                                                time.sleep(2)
                                                break
                                            elif sum(player)==sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Han empatado.")
                                                time.sleep(2)
                                                break
                                            else:
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido en el modo FACIL.")
                                                break
                    case 3:
                        copiacartas = cartas.copy()
                        copiacartasbot = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        bot = []
                        for i in range(2):
                            playercartas = random.choice(copiacartas)
                            player.append(playercartas)
                            botcartas = random.choice(copiacartasbot)
                            bot.append(botcartas) #De manera aleatoria, se seleccionan dos cartas de la baraja de cada uno
                        time.sleep(3)
                        while True:
                            print(f"El bot tiene ? más {sum(bot[1:])} cartas") #No enseña la primera carta del bot.
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")
                            print(f"Tus cartas: {player}") #Lista del jugador
                            print("1. pedir")
                            print("2. pasar")
                            opcion3 = int(input())
                            match opcion3:
                                case 1:
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    if sum(bot)<21:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                    print("El bot está pensando")
                                    print("...")
                                    time.sleep(2)
                                case 2:
                                    if sum(bot)<21:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                        print("El bot está pensando")
                                        print("...")
                                        time.sleep(3)
                                    else:
                                        print("El bot está pensando")
                                        print("...")
                                        time.sleep(3)
                                        print("El ganador es..")
                                        time.sleep(3)
                                        if sum(player)>21:
                                            if sum(player)>sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido, te pasaste de 21 y tienes más que el bot")
                                                time.sleep(2)
                                                break
                                        elif sum(bot)>21:
                                            if sum(player)<sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado. El bot se pasó")
                                                time.sleep(2)
                                                break
                                        else:
                                            if sum(player)>sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado.")
                                                time.sleep(2)
                                                break
                                            elif sum(player)==sum(bot):
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Han empatado.")
                                                time.sleep(2)
                                                break
                                            else:
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido.")
                                                break
                    case 4:
                        print("Volviendo al menú...")
                        time.sleep(2)
                        break
                    case any:
                        print("Seleccione una de las opciones")
        case 2:
            print("a. El bot tendrá un numero aleatorio entre el rango que le permita su dificultad.")
            print("b. Al inicio tendrás dos cartas al azar entre 1 y 11")
            print("c. Podras pedir cartas para acercarte a 21 (No se repiten)")
            print("d. Cuando pasas terminas la partida.")
            print("e. El jugador que esté más cerca de 21 es el ganador.")
            print("f. Dado caso de que la suma de las cartas de ambos superen 21, ganará el que menos tenga.")
            print("g. Diviertete!!")
            time.sleep(2)
        case 3:
            print("Saliendo...")
            time.sleep(3)
            sys.exit("Gracias por jugar.")
        case any:
            print("Elija una opción valida")
            time.sleep(2)
