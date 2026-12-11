class Animal:
    def speak(self):
        return 'sound'
class Dog(Animal):
    pass
print(Dog().speak())
