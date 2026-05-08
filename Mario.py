from personaje import Personaje

class Mario(Personaje):
    def __init__(self, posicion_x=0, posicion_y=0, vidas=4):
        super().__init__("Mario", posicion_x, posicion_y, vidas)
        self.poder = "Super Mario"
    
    def lanzar_fuego(self):
        print(f"{self.nombre} lanza una bola de fuego!")

