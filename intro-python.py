# Abtracion
# Herencia
# Encapsulacion
# POlimorfismo
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        print(f"{self.nombre} hace un sonido")


class Gato(Animal):
    def hablar(self):
        print(f"{self.nombre} dice: Miau")


class Perro(Animal):
    def hablar(self):
        print(f"{self.nombre} dice: Guau")


animales = [Animal("Rokie"), Gato("Michi"), Perro("Fido")]
for animal in animales:
    animal.hablar()
