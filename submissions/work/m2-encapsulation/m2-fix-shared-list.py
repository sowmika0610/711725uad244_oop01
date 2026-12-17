class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def join(self, member):
        self.members.append(member)


red = Team("Red")
blue = Team("Blue")

red.join("Asha")
blue.join("Ravi")

print(red.members)
print(blue.members)