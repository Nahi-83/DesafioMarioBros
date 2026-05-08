class Enemigo:
    def __init__(self, tipo, posicion_x=0, posicion_y=0, daño=1):
        self.tipo = tipo
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.daño = daño
        self.activo = True
    
    def mover(self, nueva_x, nueva_y):
        if self.activo:
            self.posicion_x = nueva_x
            self.posicion_y = nueva_y
            print(f"{self.tipo} se movió a la posición ({self.posicion_x}, {self.posicion_y})")
    
    def atacar(self):
        if self.activo:
            print(f"{self.tipo} está atacando! Provoca {self.daño} punto/s de daño.")
    
    def morir(self):
        self.activo = False
        print(f"{self.tipo} ha sido derrotado!")
