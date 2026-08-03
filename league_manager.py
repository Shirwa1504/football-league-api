from database import get_connection
from player import Player
from team import Team


class LeagueManager:
    def __init__(self):
        self.players = []
        self.teams = [
            Team("Manchester City", 1, "Enzo Maresca", "Etihad Stadium"),
            Team("Arsenal", 2, "Mikel Arteta", "Emirates Stadium"),
            Team("Liverpool", 3, "Andoni Iraola", "Anfield"),
            Team("Chelsea", 4, "Xabi Alonso", "Stamford Bridge")
        ]

    def find_team_by_id(self, search_id):
        for team in self.teams:
            if team.team_id == search_id:
                return team
        return None

    def find_player_by_id(self, search_id):
        for player in self.players:
            if player.player_id == search_id:
                return player
        return None

    def view_players(self):
        if not self.players:
            print("No players available\n")
            return

        for player in self.players:
            print(player)

    def delete_player(self, player_id):
        player = self.find_player_by_id(player_id)
        if player is None:
            raise ValueError("Player not found.") 
        
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("DELETE FROM players WHERE player_id = %s", (player_id,))
        connection.commit()

        cursor.close()
        connection.close()
        
        player.team.remove_player(player)
        self.players.remove(player)

    def transfer_player(self, player_id, team_id):

        player = self.find_player_by_id(player_id)
        if player is None:
            return
        new_team = self.find_team_by_id(team_id)
        if new_team is None:
            return

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("UPDATE players SET team_id = %s WHERE player_id = %s", (team_id, player_id))
        connection.commit()
        connection.close()

        player.team.remove_player(player)
        player.transfer(new_team)
        new_team.add_player(player)

    def update_player(self, player_id):
        player = self.find_player_by_id(player_id)
        if player is None:
            return

        while True:
            choice = int(input("""
1. Name
2. Age
3. Position
4. Team
5. Kit Number
6. Exit

Select: """))

            if choice == 1:
                name = input("Enter new name: ")
                while len(name) == 0:
                    name = input("Enter new name: ")

                player.name = name

            elif choice == 2:
                age = int(input("Enter new age: "))
                while age < 14 or age > 50:
                    age = int(input("Invalid age. Enter again: "))
                player.age = age

            elif choice == 3:
                position = input("Enter new position: ")
                while len(position) == 0:
                    position = input("Enter new position: ")

                player.position = position

            elif choice == 4:
                team_id = int(input("""
1. Manchester City
2. Arsenal
3. Liverpool
4. Chelsea

Select team: """))
                while self.find_team_by_id(team_id) is None:
                    team_id = int(input("Invalid team. Enter again: "))

                self.transfer_player(player.player_id, team_id)
            elif choice == 5:
                kit = int(input("Enter new kit number: "))
                while kit < 1 or kit > 99:
                    kit = int(input("Invalid kit number: "))
                player.change_kit(kit)

            elif choice == 6:
                break

            else:
                print("Invalid selection.")

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE players
            SET name = %s,
                age = %s,
                team_id = %s,
                position = %s,
                kit_number = %s
            WHERE player_id = %s
            """,
            (
                player.name,
                player.age,
                player.team.team_id,
                player.position,
                player.kit_number,
                player.player_id
            )
        )

        connection.commit()

        cursor.close()
        connection.close()
    
    def update_player_data(
        self,
        player_id,
        name,
        age,
        team_id,
        position,
        kit_number
    ):
        player = self.find_player_by_id(player_id)

        if player is None:
            raise ValueError("Player not found.")

        if len(name.strip()) == 0:
            raise ValueError("Player name cannot be empty.")

        if age < 14 or age > 45:
            raise ValueError("Age must be between 14 and 45.")

        if kit_number < 1 or kit_number > 99:
            raise ValueError("Kit number must be between 1 and 99.")

        team = self.find_team_by_id(team_id)

        if team is None:
            raise ValueError("Invalid team.")

        # Transfer only if the team actually changes
        if player.team.team_id != team_id:
            self.transfer_player(player.player_id, team_id)

        # Update remaining fields
        player.name = name
        player.age = age
        player.position = position
        player.change_kit(kit_number)

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE players
            SET
                name = %s,
                age = %s,
                team_id = %s,
                position = %s,
                kit_number = %s
            WHERE player_id = %s
            """,
            (
                player.name,
                player.age,
                player.team.team_id,
                player.position,
                player.kit_number,
                player.player_id
            )
        )

        connection.commit()

        cursor.close()
        connection.close()

        return player

    def patch_player_data(
    self,
    player_id,
    name=None,
    age=None,
    team_id=None,
    position=None,
    kit_number=None
):
        player = self.find_player_by_id(player_id)

        if player is None:
            raise ValueError("Player not found.")

        if all(value is None
            for value in [name, age, team_id, position, kit_number]
        ):
            raise ValueError("No fields were provided to update.")

        if name is not None:
            if len(name.strip()) == 0:
                raise ValueError("Player name cannot be empty.")
            player.name = name

        if age is not None:
            if age < 14 or age > 45:
                raise ValueError("Age must be between 14 and 45.")
            player.age = age

        if team_id is not None:
            team = self.find_team_by_id(team_id)

            if team is None:
                raise ValueError("Invalid team.")

            if player.team.team_id != team_id:
                self.transfer_player(player.player_id, team_id)

        if position is not None:
            if len(position.strip()) == 0:
                raise ValueError("Position cannot be empty.")
            player.position = position

        if kit_number is not None:
            if kit_number < 1 or kit_number > 99:
                raise ValueError("Kit number must be between 1 and 99.")
            player.change_kit(kit_number)

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE players
            SET
                name = %s,
                age = %s,
                team_id = %s,
                position = %s,
                kit_number = %s
            WHERE player_id = %s
            """,
            (
                player.name,
                player.age,
                player.team.team_id,
                player.position,
                player.kit_number,
                player.player_id
            )
        )

        connection.commit()

        cursor.close()
        connection.close()

        return player

    def total_players(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM players")

        total = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return total
    
    def average_age(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT AVG(age) FROM players")

        average = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return average if average is not None else 0

    def youngest_player(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT player_id FROM players WHERE age = (SELECT MIN(age) FROM players)")

        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row:
            return self.find_player_by_id(row[0])
        
        return None

    def oldest_player(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT player_id FROM players WHERE age = (SELECT MAX(age) FROM players)")

        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row:
            return self.find_player_by_id(row[0])
        
        return None

    def league_statistics(self):

        while True:
            choice = int(input("""
1. Total Players
2. Average Age
3. Youngest Player
4. Oldest Player
5. Exit

Select: """))
            if choice == 1:
                print(f"\nTotal Players: {self.total_players()}\n")
            elif choice == 2:
                print(f"\nAverage Age: {self.average_age():.2f}\n")
            elif choice == 3:
                player = self.youngest_player()
                if player:
                    print(player)

            elif choice == 4:
                player = self.oldest_player()
                if player:
                    print(player)

            elif choice == 5:
                break

            else:
                print("Invalid selection.")

    def save_player(self, player):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO players
            (player_id, name, age, team_id, position, kit_number)
            VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (
            player.player_id,
            player.name,
            player.age,
            player.team.team_id,
            player.position,
            player.kit_number
        ))

        connection.commit()

        cursor.close()
        connection.close()

    def load_players(self):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT player_id, name, age, team_id, position, kit_number
            FROM players
            ORDER BY player_id
        """)

        rows = cursor.fetchall()
        self.players.clear()

        for team in self.teams:
            team.players.clear()

        for row in rows:
            player_id, name, age, team_id, position, kit_number = row

            team = self.find_team_by_id(team_id)

            player = Player(
                name,
                player_id,
                age,
                team,
                position,
                kit_number
            )

            self.players.append(player)
            team.add_player(player)

        cursor.close()
        connection.close()

    def create_player(
        self,
        name,
        player_id,
        age,
        team_id,
        position,
        kit_number
    ):

        if not name.strip():
            raise ValueError("Player name cannot be empty.")

        if player_id <= 0:
            raise ValueError("Player ID must be positive.")

        if self.find_player_by_id(player_id):
            raise ValueError("Player ID already exists.")

        if age < 14 or age > 45:
            raise ValueError("Age must be between 14 and 45.")

        if kit_number < 1 or kit_number > 99:
            raise ValueError("Kit number must be between 1 and 99.")

        team = self.find_team_by_id(team_id)

        if team is None:
            raise ValueError("Invalid team.")

        player = Player(
            name,
            player_id,
            age,
            team,
            position,
            kit_number
        )

        self.players.append(player)
        team.add_player(player)

        self.save_player(player)

        return player

    def add_player(self):

        name = ""

        while len(name.strip()) == 0:
            name = input("Enter player name: ")

        while True:
            try:
                player_id = int(input("Enter player ID: "))
                break
            except ValueError:
                print("Please enter a valid number.")

        while True:
            try:
                age = int(input("Enter player age: "))
                break
            except ValueError:
                print("Please enter a valid number.")

        while True:
            try:
                team_id = int(input("""
    Select Team

    1. Manchester City
    2. Arsenal
    3. Liverpool
    4. Chelsea

    Selection: """))
                break
            except ValueError:
                print("Please enter a valid number.")

        position = ""

        while len(position.strip()) == 0:
            position = input("Enter position: ")

        while True:
            try:
                kit_number = int(input("Enter kit number: "))
                break
            except ValueError:
                print("Please enter a valid number.")

        try:
            self.create_player(
                name,
                player_id,
                age,
                team_id,
                position,
                kit_number
            )

            print("\nPlayer added successfully.\n")

        except ValueError as e:
            print(f"\nError: {e}\n")