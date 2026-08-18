import datetime
from boardgameEX2 import boardplay
from classplayer import Player
from classgroup import Group

players = []
groups = []
game_history = []


def create_player():#Create a player
    name = declare_name("please enter name for the player", True)
    while True:
        try:
            age = int(input("please enter the year of birth of the player: "))#Choosing a date of birth
            if age > 0 and age <= 2026:  # הוספת תנאי!
                break
            elif age > 2026:
                print("Year of birth cannot be in the future! Must be 2026 or earlier.")
            else:
                print("Please enter a positive year.")
        except ValueError:
            print("Please enter a valid year.")

    while True:
        try:
            add_choice = int(input(f"add {name} to a group? (1-Yes, 2-No): "))#Adding a player to a group
            if add_choice in [1, 2]:
                break
            else:
                print("error Enter number 1 / 2")
        except ValueError:
            print("invalid input. please enter a number")

    if add_choice == 1:
        if groups is not None and len(groups) > 0:
            all_groups_list = show_groups()

            while True:
                try:
                    group_number = int(input("enter the number of the group, 0 for no group: "))
                    break
                except ValueError:
                    print("invalid input. please enter a number")

            if group_number != 0:
                if group_number <= len(all_groups_list):
                    group = all_groups_list[group_number - 1]
                    new_player = Player(name, age, group)
                    group.add_player(new_player)

                else:
                    print("group number out of range.")
                    new_player = Player(name, age, None)
            else:
                new_player = Player(name, age, None)
        else:
            print("no groups available yet.")
            new_player = Player(name, age, None)


    elif add_choice == 2:
        new_player = Player(name, age, None)

    else:
        print("Error Enter number 1 / 2")
        return create_player()

    players.append(new_player)
    print(f"player '{name}' created successfully")

    while True:
        print("""
            1. add another player
            2. return to Management Menu
            """)

        choice = input("Select an option: ")

        if choice == "1":
            return create_player()

        elif choice == "2":
            print("Returning to PLAYER MANAGEMENT MENU:")
            return player_management_menu()

        else:
            print("Error: Please enter number 1 or 2")


def create_group():  # Create a group
    while True:
        try:
            choose_group = int(input(f"""Choose whether you want a sub group or not:
                                        1) subgroup
                                        2) no, group alone
                                        0) go back
                                            >>>>>> """))#Create subgroup or momgroup

            if choose_group == 0:
                return player_management_menu()

            elif choose_group == 2:
                break

            elif choose_group == 1:
                if len(groups) == 0:
                    print("there are no defined groups yet. you cannot create a sub-group.")#not yet a sub group
                    print("please choose option 2 to create the first group.")
                    continue
                break

            else:
                print("invalid number, please choose only 0, 1 or 2.")

        except ValueError:
            print("invalid input, please enter a number (0, 1, or 2).")

    name = declare_name("please enter name for the group", False)
    if name == "0":
        return

    mothergroup = None

    if choose_group == 1:
        print("choose group from the list:")# choose a group from the list
        for i in range(len(groups)):
            print(f"{i + 1}. {groups[i].name}")

        while True:
            try:
                group_index = int(input("choose the group number: "))
                if 1 <= group_index <= len(groups):
                    mothergroup = groups[group_index - 1]
                    break
                else:
                    print("invalid group number.")
            except ValueError:
                print("please enter a valid number.")

    new_group = Group(name, mothergroup)

    if mothergroup is None:
        groups.append(new_group)

    print(f"group '{name}' created successfully")

    while True:
        choice = input("""
                1. add another group 
                2. return to Management Menu
                select an option: """)

        if choice == "1":
            return create_group()#Recursive call
        elif choice == "2":
            print("returning to menu...")
            return player_management_menu()#Back to the menu
        else:
            print("invalid option. please choose 1 or 2.")


def declare_name(input_string, is_player):  # Conditions for creating a name
    while True:
        name_exist = False
        name = input(input_string)

        if name == "0":
            return "0"

        if name != "":
            if is_player:
                for player in players:
                    if player.get_name() == name:
                        name_exist = True
                        print(" name exists! try another or press 0 to go back.")  # same name
                        break
            else:
                for group in groups:
                    if group.name == name:
                        name_exist = True
                        print(" group exists! try another or press 0 to go back.")
                        break

            if name_exist == False:
                break
    return name


def show_players(players):  #print players list
    i = 0
    print("=== Players ===")
    for player in players:
        print(f"{i + 1}. {player.get_name()} (Age: {player.get_age()}, get_score: {player.get_score()})")
        i += 1


def collect_all_groups(group, result_list):#List of all groups
    result_list.append(group)  #Add an updated group
    for sub_group in group.sub_groups:
        collect_all_groups(sub_group, result_list)


def show_groups():  #print a group
    all_groups_list = []
    for group in groups:
        collect_all_groups(group, all_groups_list)

    print("=== Groups ===")
    i = 1
    for group in all_groups_list:#Goes through all groups and prints the groups and subgroups
        if group.mothergroup is None:
            print(f"{i}. {group.get_name()}")
        else:
            print(f"{i}. {group.get_name()} sub group: {group.mothergroup.get_name()}")
        i = i + 1
    return all_groups_list


def print_group(group, i):  # Finding a group and subgroup using recursion

    total_score = group.get_group_score()

    print(f"|-- [group] {group.get_name()} (total score: {total_score})")

    for player in group.players:  #Passing players on a group
        print(f"    |-- {player.get_name()} (score: {player.get_score()})")

    for sub in group.sub_groups:  # Passing groups on a group
        print_group(sub, i + 1)


def edit_player_name():#Edit player name
    if len(players) == 0:
        print("No players to edit.")
        return

    show_players(players)

    while True:
        try:
            choice = int(input("Enter the number of the player to edit "))

            if 1 <= choice <= len(players):
                index = choice - 1
                old_name = players[index].get_name()

                print(f"current name: {old_name}")
                new_name = declare_name("Enter new name for the player: ", True)

                if new_name == "0":
                    return

                players[index].set_name(new_name)#Changing the name and calling for a new name
                print(f"player name changed from '{old_name}' to '{new_name}' successfully!")
                return
            else:
                print(f"invalid number. please enter between 1 and {len(players)}")
        except ValueError:
            print("please enter a valid number.")


def edit_group_name():#edit group name
    if len(groups) == 0:
        print("no groups to edit.")
        return

    all_groups_list = show_groups()

    while True:
        try:
            choice = int(input("enter the number of the group to edit "))
            if choice == 0:
                return

            if 1 <= choice <= len(all_groups_list):
                index = choice - 1
                selected_group = all_groups_list[index]
                old_name = selected_group.get_name()

                print(f"current name: {old_name}")

                new_name = declare_name("enter new name for the group: ", False)

                if new_name == "0":
                    return

                selected_group.set_name(new_name)#Changing the name and calling for a new name

                print(f"group name changed from '{old_name}' to '{new_name}' successfully!")
                return
            else:
                print(f"invalid number. please enter between 1 and {len(all_groups_list)}")
        except ValueError:
            print("please enter a valid number.")


def create_tree():  # Recursively printing the function call tree
    if not players and not groups:
        print("\n--- Tree is empty ---")
        return

    print("\n=== Players & Groups Tree ===\n")
    for player in players: #players none groups
        if player.get_group() is None:
            print(f"|-- {player.get_name()} (Score: {player.get_score()})")

    for group in groups:  #subgroup in group
        if group.mothergroup is None:
            print_group(group, 0)

    print("\n" + "=" * 50 + "\n")

    return exit_options()#Conditions for returning to the menu

def choose_players(players): #Selecting players for the game
    if len(players) < 2:
        print("you need at least 2 players to start a game")
        return None, None

    show_players(players)
    while True:
        try:
            player1_number = int(input("enter the number of player 1"))
            player2_number = int(input("enter the number of player 2"))

            if player1_number == player2_number:
                print("you can't choose the same player twice!")
                continue

            if player1_number < 1 or player1_number > len(players):
                print(f"player number must be between 1 and {len(players)}")
                continue

            if player2_number < 1 or player2_number > len(players):
                print(f"player number must be between 1 and {len(players)}")
                continue

            player_1 = players[player1_number - 1]
            player_2 = players[player2_number - 1]

            if -10 < player_1.get_age() - player_2.get_age() < 10:  #Age difference conditions
                return player_1, player_2
            else:
                print("the difference between ages is more than 10!")
        except ValueError:
            print("invalid input. Please enter valid numbers")


def board_play():  #call to play
    player1, player2 = choose_players(players)

    if player1 is None or player2 is None:
        return

    print(f" starting game: {player1.get_name()} vs {player2.get_name()}")  #start game
    time_start = datetime.datetime.now()  # measuring time

    game = boardplay(player1, player2)
    winner, loser, rounds = game.main()

    time_end = datetime.datetime.now()  # end game

    duration_delta = time_end - time_start  # function time
    duration_in_seconds = duration_delta.total_seconds()
    date_time(winner, loser, rounds, duration_in_seconds, time_end)

    print(f" Game finished!")
    print(f" Final scores:")
    print(f"{player1.name}: {player1.get_score()} points")
    print(f"{player2.name}: {player2.get_score()} points")

    return exit_options()


def list_score_player(): #List of the best players
    if len(players) == 0:
        print("no players yet")
        return

    player_list = []
    for player in players:
        player_list.append([player.get_name(), player.get_score()])

    num_players = len(player_list)
    for i in range(num_players):
        max_player = i#The arrangement of the players
        for j in range(i + 1, num_players):#Comparing the players
            if player_list[j][1] > player_list[max_player][1]:
                max_player = j
        player_list[i], player_list[max_player] = player_list[max_player], player_list[i]

    print("\n---  Top 5 Players ---")
    top_5_players = player_list[:5]
    for i in range(len(top_5_players)):
        place = i + 1
        name = top_5_players[i][0]
        score = top_5_players[i][1]

        print(f"{place}. Player: {name} | Score: {score}")


def list_score_groups():  # List of the best groups
    if len(groups) == 0:
        print("no groups yet")
        return

    group_list = []
    for group in groups:
        total = group.get_group_score()
        group_list.append([group.get_name(), total])

    num_groups = len(group_list)
    for i in range(num_groups):
        max_group = i
        for j in range(i + 1, num_groups):
            if group_list[j][1] > group_list[max_group][1]:
                max_group = j
        group_list[i], group_list[max_group] = group_list[max_group], group_list[i]

    print("\n---  Top 5 Groups ---")  # הדפסת טופ 5
    top_5_groups = group_list[:5]
    for i in range(len(top_5_groups)):
        place = i + 1
        name = top_5_groups[i][0]
        score = top_5_groups[i][1]

        print(f"{place}. Group: {name} | Score: {score}")


def exit_options():#Departure conditions
    while True:
        next_step = input("""
        Back to main menu Press
        0) Return to Main Menu
        >>>> """)

        if next_step == '0':
            print("Returning to menu")
            return main()

        else:
            print("Invalid choice. Please enter 1 or 0.")


def delete_player():  # delelte player
    if len(players) == 0:
        print("no players to delete.")
        return

    show_players(players)
    try:
        choice = int(input("enter the number of the player to delete "))

        if 1 <= choice <= len(players):
            index = choice - 1
            player_del = players[index]

            if player_del.get_group:
                for i in range(len(player_del.get_group.players)):#pass to the player located at the requested location.
                    if player_del.get_group.players[i] == player_del:
                        del player_del.set_group.players[i]
                        break

            print(f" player {players[index].get_name()} deleted successfully.")
            del players[index]
        else:
            print("invalid number.")
    except ValueError:
        print("please enter a valid number.")


def delete_group():#delete group
    if len(groups) == 0:
        print("no groups to delete.")
        return

    print("--- Select a group to delete ---")
    for g in range(len(groups)):
        print(f"{g + 1}. {groups[g].name}")

    try:
        choice = int(input("enter the number of the group to delete"))

        index = choice - 1
        if 0 <= index < len(groups):
            group_to_del = groups[index]

            for i in range(len(players) - 1, -1, -1):
                if players[i].set_group == group_to_del:#delete all the players.
                    del players[i]

            print(f"group {groups[index].get_name()} and its players have been deleted.")#delete all the group
            del groups[index]

        else:
            print("Invalid number.")

    except ValueError:
        print(" Please enter a valid number.")


def date_time(winner, loser, rounds, duration, time_end):  #Choosing a date and time for each game

    current_date = time_end.strftime("%d/%m/%Y %H:%M")

    if winner is None:
        winner_name = "Draw"
        loser_name = "Draw"
    else:
        winner_name = winner.get_name()
        loser_name = loser.get_name()

    game_data = (current_date, winner_name, loser_name, rounds, duration)#function time according to the game function
    game_history.append(game_data)


def Hall_of_Fame():  #print the best players and groups
    print("" + "=" * 40)
    print("=== Hall of Fame ===")
    print("=" * 40)
    list_score_player()
    print()
    list_score_groups()
    print("=" * 40 + "")

    return exit_options()


def game_history_function(): #print history game
    print("" + "=" * 40)
    print("=== Game History ===")
    print("=" * 40)

    if len(game_history) == 0:
        print("No games played yet!")

    else:
        for i in range(len(game_history)):
            game = game_history[i]
            date = game[0]
            winner = game[1]
            loser = game[2]
            rounds = game[3]
            duration = game[4]

            print(f"\n{i + 1}. Date: {date}")
            print(f"   Duration: {duration} sec")
            print(f"   Rounds: {rounds}")

            if winner == "Draw":
                print(f" Result: Draw ({loser})")
            else:
                print(f" Result: Winner: {winner}, Loser: {loser}")

    print("=" * 40 + "")
    return exit_options()


def exit_game():#game over
    print("Exiting the game. thank you for participating")


def player_management_menu():  #Team and player management menu
    while True:
        print("""
    ==============================
          PLAYER MANAGEMENT
    ==============================
    1. create Player
    2. delete Player
    3. create Group
    4. delete Group
    5. view Players Tree
    6. edit player name
    7. edit group name
    8. back to Main Menu
    ==============================""")
        sub_choice = input("Select an option: ")
        if sub_choice == "1":
            create_player()
        elif sub_choice == "2":
            delete_player()
        elif sub_choice == "3":
            create_group()
        elif sub_choice == "4":
            delete_group()
        elif sub_choice == "5":
            create_tree()
        elif sub_choice == "6":
            edit_player_name()
        elif sub_choice == "7":
            edit_group_name()
        elif sub_choice == "8":
            main()
        else:
            print("Keyboard error, enter the correct numbers (1-6).")


def main():#main menu
    while True:
        print(f"""
        ==============================
           WELCOME TO GAME
        ==============================
        {1}. New Game
        {2}. Player Management
        {3}. Hall of Fame
        {4}. Game History
        {5}. Exit
        ==============================
        """)
        choose = input("Enter Choice: ")
        if choose == "1":
            board_play()
        elif choose == "2":
            player_management_menu()
        elif choose == "3":
            Hall_of_Fame()
        elif choose == "4":
            game_history_function()
        elif choose == "5":
            exit_game()
            break
        else:
            print("Keyboard error, enter correct numbers (1-4).")


if __name__ == "__main__":
    main()


