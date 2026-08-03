class Team:
    
    def __init__(self, name, team_id, manager, stadium):
        self.team_id = team_id
        self.name = name
        self.manager = manager
        self.stadium = stadium
        self.players = []

    def __str__(self):
        return f''' 
-----------------------
Team ID: {self.team_id}
Name: {self.name}
Stadium: {self.stadium}
Manager: {self.manager}
Total Players: {self.total_players()}'''
    
    def add_player(self, player):
        if player not in self.players:
            self.players.append(player)

    def remove_player(self, player):
        if player in self.players:
            self.players.remove(player)
    
    def total_players(self):
        return len(self.players)
    
    def avg_age(self):
        if not self.players:
            return 0
        return sum(player.age for player in self.players) / len(self.players)
    
    def find_player(self, player_id):
        for player in self.players:
            if player.player_id == player_id:
                return player
        return None
    
    def show_players(self):
        for player in self.players:
            print(player)