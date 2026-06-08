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
                print("1. Facil (Comodines al inicio)") #Se planta en 15
                print("2. Normal (Probabilidad reducida de comodines)") # Se planta en 17
                print("3. Dificil (Sin comodines, a la suerte)") #Se planta en 19
                print("4. Volver al menú")
                opcion2 = int(input())
                match opcion2:
                    case 1: #MODO FACIL
                        cartascomodines = []
                        copiacartas = cartas.copy()
                        copiacartasbot = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        bot = []
                        c = 0
                        for i in range(2):
                            playercartas = random.choice(copiacartas)
                            player.append(playercartas)
                            copiacartas.remove(playercartas)
                            botcartas = random.choice(copiacartasbot)
                            bot.append(botcartas) #De manera aleatoria, se seleccionan dos cartas de la baraja de cada uno
                            copiacartasbot.remove(botcartas)
                        time.sleep(3)
                        comodin = 0 #Lo que define si sale la opción de comodin
                        comodin2 = 0 #Lo que define si sale la opción de comodin
                        chance = 1 #Lo que define si ya usó el comodín o no
                        chance2 = 1 #Lo que define si ya usó el comodín o no
                        while True:
                            if chance == 1:
                                if random.random() < 1:# Probabilidad de comodines 100% (MODO FACIL)
                                    comodin += 1
                                    chance -= 1
                            if chance2 == 1:
                                if random.random() < 1:# Probabilidad de comodines 100% (MODO FACIL)
                                    comodin2 += 1
                                    chance2 -= 1
                            print("-------------------------------------------------------")#Menu de juego
                            print(f"El bot tiene ? más {sum(bot[1:])} cartas")#Bot
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")#Jugador
                            print(f"Tus cartas: {player}")
                            print("1. pedir")
                            print("2. pasar")
                            if comodin == 1:
                                print("3. Agarra una carta (COMODIN)") #Opcion de comodin
                            if comodin2 == 1:
                                print("4. Elimina la ultima carta que robaste (COMODIN)")
                            opcion3 = int(input("Haz tu elección: "))
                            print("-------------------------------------------------------")
                            match opcion3:
                                case 1: #Pedir mecanica
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    if sum(bot)<15:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                    print("El bot está pensando...")
                                    time.sleep(2)
                                case 2: #Pasar mecanica
                                    if sum(bot)<15:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                        print("El bot está pensando...")
                                        time.sleep(3)
                                    else:
                                        print("El bot está pensando...")
                                        time.sleep(3)
                                        print("El ganador es..")
                                        time.sleep(3)
                                        if sum(player)>21:
                                            if sum(player)>sum(bot):
                                                print("-----------------------------------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido, te pasaste de 21 y tienes más que el bot")
                                                print("-----------------------------------------------------")
                                                time.sleep(2)
                                                break
                                        elif sum(bot)>21:
                                            if sum(player)<sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado. El bot se pasó")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                        else:
                                            if sum(player)>sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado.")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                            elif sum(player)==sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Han empatado.")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                            else:
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido en el modo FACIL.")
                                                print("-----------------------------")
                                                break
                                case 3: #Comodin añadir mecanica 
                                    if comodin == 1:
                                        copiacartascomodines = cartascomodines.copy()
                                        for i in range(3):
                                            añadir = random.randint(1, 9)
                                            copiacartascomodines.append(añadir)
                                        while True:
                                            print(copiacartascomodines)
                                            print("0. Destruir comodin.")
                                            eleccion = int(input("Elige una carta para añadir a tu baraja: "))
                                            if eleccion == 0:
                                                print("----------------------")
                                                print("Destruyendo comodin...")
                                                print("----------------------")
                                                time.sleep(2)
                                                chance -= 1
                                                comodin -= 1
                                                break
                                            elif eleccion in copiacartascomodines:
                                                copiacartascomodines.remove(eleccion)
                                                player.append(eleccion)
                                                print("------------------------")
                                                print("Añadiendo a tu baraja...")
                                                print("------------------------")
                                                time.sleep(2)
                                                chance -= 1
                                                comodin -= 1
                                                break
                                            else:
                                                print("------------------------------------------")
                                                print("Selecciona una carta de las disponibles...")
                                                print("------------------------------------------")
                                                time.sleep(2)
                                    elif comodin == 0:
                                        print("------------------------------")
                                        print("No tenes el comodin de robar")
                                        print("------------------------------")
                                        time.sleep(2)
                                case 4: #Comodin robar mecanica
                                    if comodin2 == 1:
                                        player.pop()
                                        print("-----------------------------------------")
                                        print("Eliminando la ultima carta que robaste...")
                                        print("-----------------------------------------")
                                        comodin2 -= 1
                                        time.sleep(2)
                                    elif comodin2 == 0:
                                        print("--------------------------------")
                                        print("No tienes el comodin de eliminar")
                                        print("--------------------------------")
                                        time.sleep(2)
                                case any:
                                    print("-----------------------------------------")
                                    print("Selecciona una de las opciones validas...")
                                    print("-----------------------------------------")
                                    time.sleep(2)
                    case 2: #MODO NORMAL
                        cartascomodines = []
                        copiacartas = cartas.copy()
                        copiacartasbot = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        bot = []
                        c = 0
                        for i in range(2):
                            playercartas = random.choice(copiacartas)
                            player.append(playercartas)
                            copiacartas.remove(playercartas)
                            botcartas = random.choice(copiacartasbot)
                            bot.append(botcartas) #De manera aleatoria, se seleccionan dos cartas de la baraja de cada uno
                            copiacartasbot.remove(botcartas)
                        time.sleep(3)
                        comodin = 0 #Lo que define si sale la opción de comodin
                        comodin2 = 0 #Lo que define si sale la opción de comodin
                        chance = 1 #Lo que define si ya usó el comodín o no
                        chance2 = 1 #Lo que define si ya usó el comodín o no
                        while True:
                            if chance == 1:
                                if random.random() < 0.55:# Probabilidad de comodines 55% (MODO NORMAL)
                                    comodin += 1
                                    chance -= 1
                            if chance2 == 1:
                                if random.random() < 0.55:# Probabilidad de comodines 55% (MODO NORMAL)
                                    comodin2 += 1
                                    chance2 -= 1
                            print("-------------------------------------------------------")#Menu de juego
                            print(f"El bot tiene ? más {sum(bot[1:])} cartas")#Bot
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")#Jugador
                            print(f"Tus cartas: {player}")
                            print("1. pedir")
                            print("2. pasar")
                            if comodin == 1:
                                print("3. Agarra una carta (COMODIN)") #Opcion de comodin
                            if comodin2 == 1:
                                print("4. Elimina la ultima carta que robaste (COMODIN)")
                            opcion3 = int(input())
                            print("-------------------------------------------------------")
                            match opcion3:
                                case 1: #Pedir mecanica
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    if sum(bot)<16:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                    print("El bot está pensando...")
                                    time.sleep(2)
                                case 2: #Pasar mecanica
                                    if sum(bot)<16:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                        print("El bot está pensando...")
                                        time.sleep(3)
                                    else:
                                        print("El bot está pensando...")
                                        time.sleep(3)
                                        print("El ganador es..")
                                        time.sleep(3)
                                        if sum(player)>21:
                                            if sum(player)>sum(bot):
                                                print("-----------------------------------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido, te pasaste de 21 y tienes más que el bot")
                                                print("-----------------------------------------------------")
                                                time.sleep(2)
                                                break
                                        elif sum(bot)>21:
                                            if sum(player)<sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado. El bot se pasó")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                        else:
                                            if sum(player)>sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado.")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                            elif sum(player)==sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Han empatado.")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                            else:
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido en el modo FACIL.")
                                                print("-----------------------------")
                                                break
                                case 3: #Comodin añadir mecanica 
                                    if comodin == 1:
                                        copiacartascomodines = cartascomodines.copy()
                                        for i in range(3):
                                            añadir = random.randint(1, 9)
                                            copiacartascomodines.append(añadir)
                                        while True:
                                            print(copiacartascomodines)
                                            print("0. Destruir comodin.")
                                            eleccion = int(input("Elige una carta para añadir a tu baraja: "))
                                            if eleccion == 0:
                                                print("----------------------")
                                                print("Destruyendo comodin...")
                                                print("----------------------")
                                                time.sleep(2)
                                                chance -= 1
                                                comodin -= 1
                                                break
                                            elif eleccion in copiacartascomodines:
                                                copiacartascomodines.remove(eleccion)
                                                player.append(eleccion)
                                                print("------------------------")
                                                print("Añadiendo a tu baraja...")
                                                print("------------------------")
                                                time.sleep(2)
                                                chance -= 1
                                                comodin -= 1
                                                break
                                            else:
                                                print("------------------------------------------")
                                                print("Selecciona una carta de las disponibles...")
                                                print("------------------------------------------")
                                                time.sleep(2)
                                    elif comodin == 0:
                                        print("------------------------------")
                                        print("No tenes el comodin de robar")
                                        print("------------------------------")
                                        time.sleep(2)
                                case 4: #Comodin robar mecanica
                                    if comodin2 == 1:
                                        player.pop()
                                        print("-----------------------------------------")
                                        print("Eliminando la ultima carta que robaste...")
                                        print("-----------------------------------------")
                                        comodin2 -= 1
                                        time.sleep(2)
                                    elif comodin2 == 0:
                                        print("---------------------------------")
                                        print("No tienes el comodin de eliminar.")
                                        print("---------------------------------")
                                        time.sleep(2)
                                case any:
                                    print("-----------------------------------------")
                                    print("Selecciona una de las opciones validas...")
                                    print("-----------------------------------------")
                                    time.sleep(2)
                    case 3: #MODO DIFICIL
                        cartascomodines = []
                        copiacartas = cartas.copy()
                        copiacartasbot = cartas.copy()
                        print("comenzando el juego...")
                        player = []
                        bot = []
                        c = 0
                        for i in range(2):
                            playercartas = random.choice(copiacartas)
                            player.append(playercartas)
                            copiacartas.remove(playercartas)
                            botcartas = random.choice(copiacartasbot)
                            bot.append(botcartas) #De manera aleatoria, se seleccionan dos cartas de la baraja de cada uno
                            copiacartasbot.remove(botcartas)
                        time.sleep(3)
                        comodin = 0 #Lo que define si sale la opción de comodin
                        comodin2 = 0 #Lo que define si sale la opción de comodin
                        chance = 1 #Lo que define si ya usó el comodín o no
                        chance2 = 1 #Lo que define si ya usó el comodín o no
                        while True:
                            if chance == 1:
                                if random.random() < 0:# Probabilidad de comodines 0% (MODO DIFICIL)
                                    comodin += 1
                                    chance -= 1
                            if chance2 == 1:
                                if random.random() < 0:# Probabilidad de comodines 0% (MODO DIFICIL)
                                    comodin2 += 1
                                    chance2 -= 1
                            print("-------------------------------------------------------")#Menu de juego
                            print(f"El bot tiene ? más {sum(bot[1:])} cartas")#Bot
                            print(f"Tu tienes {sum(player)} cartas, quieres pedir o pasar?")#Jugador
                            print(f"Tus cartas: {player}")
                            print("1. pedir")
                            print("2. pasar")
                            if comodin == 1:
                                print("3. Agarra una carta (COMODIN)") #Opcion de comodin
                            if comodin2 == 1:
                                print("4. Elimina la ultima carta que robaste (COMODIN)")
                            opcion3 = int(input())
                            print("-------------------------------------------------------")
                            match opcion3:
                                case 1: #Pedir mecanica
                                    cartaazar = random.choice(copiacartas)
                                    player.append(cartaazar)
                                    copiacartas.remove(cartaazar)
                                    if sum(bot)<15:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                    print("El bot está pensando...")
                                    time.sleep(2)
                                case 2: #Pasar mecanica
                                    if sum(bot)<15:
                                        cartazarbot = random.choice(copiacartasbot)
                                        bot.append(cartazarbot)
                                        print("El bot está pensando...")
                                        time.sleep(3)
                                    else:
                                        print("El bot está pensando...")
                                        time.sleep(3)
                                        print("El ganador es..")
                                        time.sleep(3)
                                        if sum(player)>21:
                                            if sum(player)>sum(bot):
                                                print("-----------------------------------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido, te pasaste de 21 y tienes más que el bot")
                                                print("-----------------------------------------------------")
                                                time.sleep(2)
                                                break
                                        elif sum(bot)>21:
                                            if sum(player)<sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado. El bot se pasó")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                        else:
                                            if sum(player)>sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has ganado.")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                            elif sum(player)==sum(bot):
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Han empatado.")
                                                print("-----------------------------")
                                                time.sleep(2)
                                                break
                                            else:
                                                print("-----------------------------")
                                                print(f"bot: {sum(bot)}")
                                                print(f"player: {sum(player)}")
                                                print("Has perdido en el modo FACIL.")
                                                print("-----------------------------")
                                                break
                                case 3: #Comodin añadir mecanica 
                                    if comodin == 1:
                                        copiacartascomodines = cartascomodines.copy()
                                        for i in range(3):
                                            añadir = random.randint(3, 8)
                                            copiacartascomodines.append(añadir)
                                        while True:
                                            print(copiacartascomodines)
                                            print("0. Destruir comodin.")
                                            eleccion = int(input("Elige una carta para añadir a tu baraja: "))
                                            if eleccion == 0:
                                                print("----------------------")
                                                print("Destruyendo comodin...")
                                                print("----------------------")
                                                time.sleep(2)
                                                chance -= 1
                                                comodin -= 1
                                                break
                                            elif eleccion in copiacartascomodines:
                                                copiacartascomodines.remove(eleccion)
                                                player.append(eleccion)
                                                print("------------------------")
                                                print("Añadiendo a tu baraja...")
                                                print("------------------------")
                                                time.sleep(2)
                                                chance -= 1
                                                comodin -= 1
                                                break
                                            else:
                                                print("------------------------------------------")
                                                print("Selecciona una carta de las disponibles...")
                                                print("------------------------------------------")
                                                time.sleep(2)
                                    elif comodin == 0:
                                        print("------------------------------")
                                        print("No tenes el comodin de robar")
                                        print("------------------------------")
                                        time.sleep(2)
                                case 4: #Comodin robar mecanica
                                    if comodin2 == 1:
                                        player.pop()
                                        print("-----------------------------------------")
                                        print("Eliminando la ultima carta que robaste...")
                                        print("-----------------------------------------")
                                        time.sleep(2)
                                    elif comodin2 == 0:
                                        print("-----------------------")
                                        print("Ya usaste este comodin.")
                                        print("-----------------------")
                                case any:
                                    print("-----------------------------------------")
                                    print("Selecciona una de las opciones validas...")
                                    print("-----------------------------------------")
                                    time.sleep(2)
                    case 4: #SALIR DEL JUEGO
                        print("Volviendo al menú...")
                        time.sleep(2)
                        break
                    case any: #SI EL JUGADOR PONE OTRA OPCIÓN:
                        print("Seleccione una de las opciones")
        case 2: #REGLAS DEL JUEGO
            print("El bot y vos empezaran con 2 cartas de una baraja del 1 al 11")
            print("")
            time.sleep(2)
        case 3: #SALIR DEL PROGRAMA
            print("Saliendo...")
            time.sleep(3)
            sys.exit("Gracias por jugar.")
        case any: #SI EL JUGADOR PONE OTRA OPCIÓN EN EL MENÚ
            print("Elija una opción valida")
            time.sleep(2)
