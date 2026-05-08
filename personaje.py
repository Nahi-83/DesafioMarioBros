class Personaje:
    def __init__(self,nombre, posicion_x=0, posicion_y=0, vidas=4):
        self.nombre = nombre
        self. posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.vidas = vidas    

    def mover(self, nueva_x, nueva_y):
        self.posicion_x = nueva_x
        self.posicion_y = nueva_y
        mensaje = f"El personaje {self.nombre} se movió a la posición ({self.posicion_x}, {self.posicion_y})"
        print(mensaje)
        return mensaje

    def saltar(self):
        print(f"{self.nombre} saltó!")
   
    def caer(self):
        print(f"{self.nombre} cayó!")
