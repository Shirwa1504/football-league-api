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
Team: {self.team.name}
Position: {self.position}
Kit Number: {self.kit_number}\n'''
    
    def transfer(self, new_team):
        self.team = new_team

    def change_kit(self, kit_number):
        if 1 <= kit_number <= 99:
            self.kit_number = kit_number

    def birthday(self):
        self.age += 1

    def to_dict(self):
        return {
            "name": self.name,
            "player_id": self.player_id,
            "age": self.age,
            "team_id": self.team.team_id,
            "position": self.position,
            "kit_number": self.kit_number
        }