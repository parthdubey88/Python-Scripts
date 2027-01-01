class Person:
    def __init__(self, firstname, lastname, health, status):
        "initialise attributes to be used in available for all class methods in this class\
        and class objects created by this class"
        self.firstname = firstname
        self.lastname = lastname
        self.health = health
        self.status = status

    def introduce(self): #class methods
        "All people introduce themselves"
        print("Hello my name is {} {}".format(self.firstname, self.lastname))
    def emote(self): #class methods
        emotion = randomrange(1,3)
        if emotion == 1:
            print("{} is happy today".format(self.firstname))
        elif emotion == 2:
            print("{} is sad today".format(self.firstname))
    def status_change(self): #class methods
        if self.health == 100:
            print("{} is healthy today".format(self.firstname))
        elif self.health >= 76:
            print("{} is little tired today".format(self.firstname))
        elif self.health >= 51:
            print("{} is unwell".format(self.firstname))
        elif self.health >= 40:
            print("{} goes to doctor".format(self.firstname))
        else:
            print("{} is unconscious".format(self.firstname))

Maria = Person("Maria", "Jones", 95, status=True)
Rey = Person("Rey", "Mike", 88, status=False)
Lee = Person("Lee", "Rocks", 72, status=True)
print("{} is my friend? {}".format(Maria.firstname, Maria.status))
print("{} is my friend? {}".format(Rey.firstname, Rey.status))

Maria.introduce()
Rey.introduce()
Lee.introduce()

Maria.status_change()
Rey.status_change()
Lee.status_change()

class Enemy(Person):
    def __init__(self, weapon, firstname, lastname, health, status):
        super().__init__(firstname, lastname, health, status)
        self.weapon = weapon

    def introduce(self):
        print("You are my mortal enemy!!")
    def hurt(self, other):
        if self.weapon == "Rock":
            other.health -=10
        elif self.weapon == "Stick":
            other.health -=5
        print(other.health)
    def insult(self, other):
        if other.health <=80:
            print("{}, You are tired and weak".format(other.firstname))
    def steal(self, other):
        print("ha ha, {}, I have your stuff!".format(other.firstname))
        if other.status == True:
            other.status = False

Alex = Enemy("Rock", "Alex", "Grayson", 75, status = False)
Alex.hurt(Maria)
Alex.insult(Rey)
Alex.insult(Lee)
Alex.steal(Rey)
Alex.introduce()
