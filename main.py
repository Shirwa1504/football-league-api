from league_manager import LeagueManager

manager = LeagueManager()
manager.load_players()

while True:
    while True:
        try:
            operation = int(input("""
        Select the operation you would like to perform:
        1. Add Player
        2. View Players
        3. Search Player
        4. Delete Player
        5. Transfer Player
        6. Update Player
        7. League Statistics
        8. Exit

        Enter your choice: """))
            if operation > 8 or operation < 1:
                print("Please select from the operation 1 to 8")
                continue
            break
        except ValueError:
            print("please enter a valid number..")

    if operation == 1:
        manager.add_player()

    elif operation == 2:
        manager.view_players()

    elif operation == 3:
        while True:
            try: 
                player_id = int(input("Enter player ID: "))
                if player_id <= 0 or manager.find_player_by_id(player_id) is None:
                    print("Invalid ID (must be positive) or ID does not exist..")
                    continue
            except ValueError:
                print("Please enter a valid  number.")
                continue
            break
        player = manager.find_player_by_id(player_id)
        print(player)

    elif operation == 4:
        while True:
            try: 
                player_id = int(input("Enter player ID to delete: "))
                if player_id <= 0 or manager.find_player_by_id(player_id) is None:
                    print("Invalid ID (must be positive) or ID does not exist..")
                    continue
            except ValueError:
                print("Please enter a valid  number.")
                continue
            break
        manager.delete_player(player_id)
        print("Player deleted successfully.\n")

    elif operation == 5:
        while True:
            try: 
                player_id = int(input("Enter player ID: "))
                if player_id <= 0 or manager.find_player_by_id(player_id) is None:
                    print("Invalid ID (must be positive) or ID does not exist..")
                    continue
            except ValueError:
                print("Please enter a valid  number.")
                continue
            break

        while True:
            try:
                team_id = int(input("""
Select New Team

1. Manchester City
2. Arsenal
3. Liverpool
4. Chelsea

Selection: """))
                if manager.find_team_by_id(team_id) is None:
                    print("Invalid team. Enter again..")
                    continue
            except ValueError:
                print("Please enter a valid  number.")
                continue
            break

        manager.transfer_player(player_id, team_id)
        print("Player transferred successfully.\n")

    elif operation == 6:
        while True:
            try: 
                player_id = int(input("Enter player ID: "))
                if player_id <= 0 or manager.find_player_by_id(player_id) is None:
                    print("Invalid ID (must be positive) or ID does not exist..")
                    continue
            except ValueError:
                print("Please enter a valid  number.")
                continue
            break

        manager.update_player(player_id)

    elif operation == 7:
        manager.league_statistics()

    elif operation == 8:
        break

    else:
        print("Invalid selection.\n")