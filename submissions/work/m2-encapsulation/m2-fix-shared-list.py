class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, member):
        self.members.append(member)


red = Team("Red")
blue = Team("Blue")

red.add("Asha")
blue.add("Ravi")

print(red.members)
print(blue.members)