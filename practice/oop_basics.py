class Player:
    def __init__(self, name, player_id, age, team, position, kit_number):
        self.name = name
        self.player_id = player_id
        self.age = age
        self.team = team
        self.position = position
        self.kit_number = kit_number
    def __str__(self):
        return f'''---------------------
ID: {self.player_id}
Name: {self.name}
Age: {self.age}
Team: {self.team}
Position: {self.position}
Kit Number: {self.kit_number}\n'''
    
    def transfer(self, new_team):
        if len(new_team) > 0:
            self.team = new_team

    def change_kit(self, kit_number):
        if 1 <= kit_number <= 99:
            self.kit_number = kit_number

    def birthday(self):
        self.age += 1

player1 = Player("Erling Haaland", 1, 25,"Manchester City", "ST", 9)
player2 = Player("Mohamed Salah", 2, 33,"Liverpool", "RW", 11)
player3 = Player("Bukayo Saka", 3, 24,"Arsenal", "RW", 7)

players = [player1, player2, player3]

print(player2)

player2.transfer("Chelsea")
player2.change_kit(10)
player2.birthday()

print(player2)
