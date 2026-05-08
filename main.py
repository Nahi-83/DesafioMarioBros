from Mario import Mario
from Luigi import Luigi

def menu_personaje():
    print("\n--- Elegí tu personaje ---")
    print("1. Jugar con Mario")
    print("2. Jugar con Luigi")
    print("3. Salir")
    return input("Elige una opción: ")

def opcionesMario(mario):
    while True:
        print("\n--- MARIO ---")
        print("1. Mover")
        print("2. Saltar")
        print("3. Caer")
        print("4. Lanzar fuego")
        print("5. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            x = int(input("Posición X Actual: "))
            y = int(input("Posición Y actual: "))
            mario.mover(x, y)
        elif opcion == "2":
            mario.saltar()
        elif opcion == "3":
            mario.caer()
        elif opcion == "4":
            mario.lanzar_fuego()
        elif opcion == "5":
            break
        else:
            print("Esta opción no es válida.")

def menu_luigi(luigi):
    while True:
        print("\n--- LUIGI ---")
        print("1. Mover")
        print("2. Saltar")
        print("3. Caer")
        print("4. Usar hongo")
        print("5. Volver al menú principal")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            x = int(input("Posición X actual: "))
            y = int(input("Posición Y actual: "))
            luigi.mover(x, y)
        elif opcion == "2":
            luigi.saltar()
        elif opcion == "3":
            luigi.caer()
        elif opcion == "4":
            luigi.usar_hongo()
        elif opcion == "5":
            break
        else:
            print("Esta opción no es  válida.")

def main():
    while True:
        opcion = menu_personaje()
        if opcion == "1":
            mario = Mario()
            opcionesMario(mario)
        elif opcion == "2":
            luigi = Luigi()
            menu_luigi(luigi)
        elif opcion == "3":
            print("Saliendo del juego...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()
