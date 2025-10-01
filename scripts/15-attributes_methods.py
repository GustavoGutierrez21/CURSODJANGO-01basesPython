
class Person:
    # Atributo de clase
    species = "Humano"

    def __init__(self, name, age):
        # Atributos de instancias
        self.name = name
        self.age = age
        self._energy = 100  # Atributo protegido (por convención)
        self.__password = "1234"  # Atributo privado

    # Método
    def work(self):
        return f"{self.name} está trabajando duro."

    def _waste_energy(self, quantity):  # Método protegido (por convención)
        self._energy -= quantity
        return self._energy

    def __generate_password(self):  # Método privado
        return f"$${self.name}{self.age}$$"


person1 = Person("Ricardo", 29)
person2 = Person("Fernando", 16)

print(person1.work())
print(person1._waste_energy(10))
# print(person1._Person__password)  # Forma de entrar a atributo privado
# print(person1._Person__generate_password())   # Forma de entrar a método privado
print(person2.work())
