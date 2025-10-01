
class Person:
    def __init__(self, name, age):
        # Atributos de instancias
        self.name = name
        self.age = age

    # Método
    def work(self):
        return f"{self.name} está trabajando duro."

# Obejos o instancias de clase
person1 = Person("Ricardo", 29)
person2 = Person("Fernando", 16)

print(person1.work())
print(person2.work())
