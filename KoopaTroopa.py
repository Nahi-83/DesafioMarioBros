from enemigos import Enemigo

class KoopaTroopa(Enemigo):  
    def __init__(self, posicion_x=0, posicion_y=0):
        super().__init__("Koopa Troopa", posicion_x, posicion_y, daño=1)
        self.tiene_caparazon = True
    
    def usar_caparazon(self):
        if self.tiene_caparazon and self.activo:
            print(f"{self.tipo} se esconde en su caparazón!")
                