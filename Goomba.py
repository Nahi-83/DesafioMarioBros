from enemigos import Enemigo

class Goomba(Enemigo):
    def __init__(self, posicion_x=0, posicion_y=0):
        super().__init__("Goomba", posicion_x, posicion_y, daño=1)
        self.velocidad = 2
    
    def saltar(self):
        if self.activo:
            print(f"{self.tipo} salta hacia el jugador!")