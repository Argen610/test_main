"""
setter getter
saluu korgozuu
"""
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_name(self):
        return self.name

    def set_name(self, new_name):
        self.name = new_name

    def get_afe(self):
        return self.age

    def set_age(self, new_age):
        self.age = new_age

    def get_age(self, new_age):
        self.age = new_age

person = Person( 'Sanjar', 17)
print(person.get_name())
person.set_name('Sakish')
print(person.get_name())
print(person.get_age())
person.set_age(18)
print(person.get_age(18))
