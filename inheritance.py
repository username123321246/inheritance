class parent:
    def __init__(self, name, age, nationality, occupation):
        self.name = name
        self.age = age
        self.nationality = nationality
        self.occupation = occupation

class child(parent):
    def show(self):
        return f"Child's name is {self.name}, he/she is {self.age} years old, he/she comes from {self.nationality}, he/she is a {self.occupation}"
obj1 = child("Mark", 12, "Uzbekistan", "student")
print(obj1.show())



