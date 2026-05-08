from personaje import Personaje

class Luigi(Personaje):
    def __init__(self, posicion_x=0, posicion_y=0, vidas=4):
        super().__init__("Luigi", posicion_x, posicion_y, vidas)
        self.poder = "Salto Alto"
    
    def usar_hongo(self):
        print(f"{self.nombre} usó un hongo mágico y creció!")