from clases.herencia2.persona import(Persona)
class AutoParticular(Persona):
    def __init__(self, clave, nombre, edad, Marca, color, Placa):
        super().__init__(clave, nombre, edad)
        self.marca = Marca
        self.color = color
        self.placa = Placa
    def __str__(self):
        return super().__str__() + "" + self.marca + "" + self.color + "" + self.placa
    def subirAuto(self):
        print("Subir al Auto")
    def arrancarAuto(self):
        print("Encendiendo el radio")
        print("Arrancando el auto")
    def llegarDestino(self):
        print("Llegando al destino")
    def bajandoAuto(self):
        print("Bajando del auto")