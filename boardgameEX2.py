import random#The start of the function, global variables


class boardplay:
    def __init__(self, player1, player2):
        self.new_list = {}
        self.base = 10
        self.board = []
        self.N = 0
        self.player1 = player1
        self.player2 = player2
        self.winner = None
        self.loser = None
        self.duration = 0

    def check_board_full(self):#Full board check
        for i in range(self.N):
            for j in range(self.N):
                if self.board[i][j] == ' ':
                    return False
        return True

    def check_row_col_diag(self):#Checking row and row diagonal equality
        for i in range(1, self.N + 1):# #check row
            values = []
            all_row = True

            for j in range(1, self.N + 1):
                cell = self.board[i - 1][j - 1]

                if cell == ' ':
                    all_row = False
                    break

                if (i, j) not in self.new_list:
                    all_row = False
                    break

                convert_value = self.new_list[(i, j)]
                values.append(convert_value)

            if all_row and len(values) == self.N and len(set(values)) == 1:
                return True

        for j in range(1, self.N + 1):#check column
            values_1 = []
            all_col = True

            for i in range(1, self.N + 1):
                cell = self.board[i - 1][j - 1]

                if cell == ' ':
                    all_col = False
                    break

                if (i, j) not in self.new_list:
                    all_col = False
                    break

                convert_value = self.new_list[(i, j)]
                values_1.append(convert_value)

            if all_col and len(values_1) == self.N and len(set(values_1)) == 1:
                return True

        values_2 = []#check diag left to right
        all_slant = True
        for i in range(1, self.N + 1):
            cell = self.board[i - 1][i - 1]

            if cell == ' ':
                all_slant = False
                break

            if (i, i) not in self.new_list:
                all_slant = False
                break

            convert_value = self.new_list[(i, i)]
            values_2.append(convert_value)

        if all_slant and len(values_2) == self.N and len(set(values_2)) == 1:
            return True

        values_3 = []#check diag right to left
        all_slant_2 = True
        for i in range(1, self.N + 1):
            j = self.N - i + 1
            cell = self.board[i - 1][j - 1]

            if cell == ' ':
                all_slant_2 = False
                break

            if (i, j) not in self.new_list:
                all_slant_2 = False
                break

            convert_value = self.new_list[(i, j)]
            values_3.append(convert_value)

        if all_slant_2 and len(values_3) == self.N and len(set(values_3)) == 1:
            return True

        return False

    def rotate(self, N, board, new_list):#board rotation function
        new_board = []
        for i in range(N):
            row = []
            for j in range(N):
                row.append(' ')
            new_board.append(row)

        for i in range(N):
            for j in range(N):
                new_board[j][N - 1 - i] = board[i][j]

        updated_list = {}#Converting the table dictionary to a new dictionary with new locations
        for index in list(new_list):
            old_i = index[0]
            old_j = index[1]
            value = new_list[index]
            new_i = old_j
            new_j = N - old_i + 1
            updated_list[(new_i, new_j)] = value

        new_list.clear()
        new_list.update(updated_list)

        return new_board


    def circle(self, N, board, new_list):#The rotation function in degrees
        while True:
            try:
                rotate_diraction = int(input(f"""
                {1}) Rotate Board Clockwise  
                {2}) Rotate Board Counter - Clockwise
                   >>>>"""))
                print(f">{rotate_diraction}")

                if rotate_diraction not in [1, 2]:
                    print("please enter 1 or 2")
                    continue
                break
            except ValueError:
                print("invalid input. please enter a number (1 or 2)")

        if rotate_diraction == 1:
            while True:
                try:
                    num_rotate = int(input("enter the number rotate: "))
                    while num_rotate < 0:
                        print("you need to enter a positive number, try again")
                        num_rotate = int(input("enter the number rotate: "))
                    break
                except ValueError:
                    print("invalid input. please enter a valid number")

            num_rotates = num_rotate % 4

            if num_rotates == 1:
                return self.rotate(N, board, new_list)
            elif num_rotates == 2:
                return self.rotate(N, self.rotate(N, board, new_list), new_list)
            elif num_rotates == 3:
                return self.rotate(N, self.rotate(N, self.rotate(N, board, new_list), new_list), new_list)
            else:
                return board

        if rotate_diraction == 2:
            while True:
                try:
                    num_rotate1 = int(input("enter the number rotate: "))
                    while num_rotate1 < 0:
                        print("you need to enter a positive number, try again")
                        num_rotate1 = int(input("enter the number rotate: "))
                    break
                except ValueError:
                    print("invalid input. lease enter a valid number")

            num_rotates1 = num_rotate1 % 4

            if num_rotates1 == 1:
                return self.rotate(N, self.rotate(N, self.rotate(N, board, new_list), new_list), new_list)
            elif num_rotates1 == 2:
                return self.rotate(N, self.rotate(N, board, new_list), new_list)
            elif num_rotates1 == 3:
                return self.rotate(N, board, new_list)
            else:
                return board

    def check_number(self, number):#Balanced number check function
        number = str(number)
        checkcondition = False
        if '.' not in number:
            print("invalid number format. the number must contain a 'decimal' point")
            return checkcondition

        if number[0] == '.':
            print("invalid number format. must have digits on both side of the point.")
            return checkcondition

        if number[-1] == '.':
            print("invalid number format. must have digits on both side of the point.")
            return checkcondition

        check_4 = number.split(".")
        int_check_4 = check_4[0]
        if len(int_check_4) > 4:
            print("The number should not exceed 4 digits on each side. try again")
            return checkcondition

        float_check_4 = check_4[1]
        if len(float_check_4) > 4:
            print("the number should not exceed 4 digits on each side. try again")
            return checkcondition

        return True

    def check_base(self, base, number):#Number base check function
        try:
            for char in str(number):
                if char == '.':
                    continue
                if int(char) >= int(base):
                    print("the number- " + number + " is equal or bigger than the base")
                    return False
            return True
        except ValueError:
            print("invalid character in number")
            return False

    def check_rowcol(self, i, j):#Checking that the numbers entered into the table
        if not (1 <= i <= self.N):
            print(f"The number must be between 1 and {self.N}, try again.")
            return False

        elif not (1 <= j <= self.N):
            print(f"The number must be between 1 and {self.N}, try again.")
            return False

        return True

    def create_board(self, N=None):#create the board
        if N is None:
            while True:
                try:
                    N = int(input("Choose your Board size (3-10):  "))
                    break
                except ValueError:
                    print("Invalid input. Please enter a number between 3 and 10")

        while True:
            if N not in range(3, 11):
                print("board size must be between 3 and 10")
                while True:
                    try:
                        N = int(input("Choose your Board size (3-10):  "))
                        break
                    except ValueError:
                        print("Invalid input. Please enter a number")
            else:
                board = []
                for i in range(N):
                    row = []
                    for j in range(N):
                        row.append(' ')
                    board.append(row)
                break

        return board, N

    def print_board(self, board):#print the board
        N = len(board)
        row_state = ("+--------------------" * N) + "+"

        for i in range(N):
            print(row_state)
            row_play = "|"
            for j in range(N):
                cell = board[i][j]
                row_play += f"{str(cell):^20}|"
            print(row_play)
        print(row_state)

    def play_turn(self, board, N, base, player_turn, choose=0):#Player moves
        current_player = self.player1 if player_turn == 1 else self.player2
        print(f" {current_player.get_name()}'s turn")

        while True:#Choosing to order a number or round
            choose = input(f"""
            Choose your action:
                {1}) Insert Number
                {2}) Rotate Board 
                    >>>>""")
            print(f">{choose}")
            if choose == '2':
                board = self.circle(N, board, self.new_list)
                self.print_board(board)
                return board

            elif choose == '1':
                break

            else:
                print("wrong number, try again 1 or 2")

        number = input("choose a number: ")#Enter number

        while self.check_number(number) == False or self.check_base(base, number) == False:#Conditions calling the function
            number = input("choose a number: ")

        while True:
            try:
                i = int(input(f"choose a row (1-{N}): "))#row
                j = int(input(f"choose a column (1-{N}): "))#colmon

                while not self.check_rowcol(i, j):
                    i = int(input(f"choose a row  (1-{N}): "))
                    j = int(input(f"choose a column (1-{N}): "))

                while board[i - 1][j - 1] != ' ' or not self.check_rowcol(i, j):# Setting a busy cell error
                    print("This cell is occupied. Please choose another cell.")
                    i = int(input(f"choose a row  (1-{N}): "))
                    j = int(input(f"choose a column (1-{N}): "))

                break
            except ValueError:
                print("Invalid input. Please enter valid numbers for row and column")
            except IndexError:
                print("Invalid position. Please try again")

        board[i - 1][j - 1] = f"{number}, B:{base}"#Saving data per player
        print(f"put {number} row {i}, column {j}")#Insart into the board #Preserve spaces in the board
        self.print_board(board)

        new_number_10 = self.conversion(number, base)
        self.new_list[(i, j)] = new_number_10

        return board

    def check_if_win(self, player_turn):# check a winner
        is_win = self.check_row_col_diag()
        if is_win:
            winner = self.player1 if player_turn == 1 else self.player2
            loser = self.player2 if player_turn == 1 else self.player1

            print(f"""
                ================================
                   {winner.name} is winner!
                =================================""")

            winner.set_score(3)#Adding points to players or subtracting points
            if loser.get_score() > 0:
                loser.set_score(-1)


            self.winner = winner
            self.loser = loser
            print(f"Scores Updated:")
            print(f"{self.player1.get_name()}: {self.player1.get_score()} points")
            print(f"{self.player2.get_name()}: {self.player2.get_score()} points")


            return True
        return False

    def check_if_draw(self, player_turn):#check draw
        if self.check_board_full() and not self.check_if_win(player_turn):
            print(f"""
              ================================
                            Tie!
              ================================""")


            self.player1.score += 1
            self.player2.score += 1
            self.winner = None
            self.loser = None

            print(f"Scores Updated:")
            print(f"{self.player1.name}: {self.player1.score} points")
            print(f"{self.player2.name}: {self.player2.score} points")

            return True
        return False


    def convert_before(self, before_the_point, base):#conversion a number to base 10- int
        convertsion = 0
        z = 0
        for char in reversed(before_the_point):
            convertsion += int(char) * (base ** z)
            z += 1
        return convertsion


    def convert_after(self, after_the_point, base):#conversion a number to base 10- flout
        convert = 0
        z = -1
        for char in after_the_point:
            convert += int(char) * (base ** z)
            z -= 1
        return convert


    def conversion(self, number, base):#conversion a number to base 10- full the result
        point = number.find(".")
        before_the_point = number[:point]
        after_the_point = number[point + 1:]

        result_before = self.convert_before(before_the_point, base)
        result_after = self.convert_after(after_the_point, base)

        return result_before + result_after

    def main(self):#main function
        print(f""" 
                =============================
                welcome to Spinning Board Game
                =============================

                {self.player1.name} vs {self.player2.name}
                """)

        self.board, self.N = self.create_board()
        self.new_list = {}
        round= 0
        player_turn = 1
        base = 0

        while True:
            if player_turn == 1:
                base = random.randint(2, 10)
                round+= 1
                print(f"""
        ================================ 
             Round {round} - base is  {str(base)} 
        ================================""")
            print(f"""
        ----------------------------
             Player {player_turn} turn
        ----------------------------""")

            self.print_board(self.board)

            self.board = self.play_turn(self.board, self.N, base, player_turn)

            if self.check_if_win(player_turn):
                winner = self.player1 if player_turn == 1 else self.player2
                loser = self.player2 if player_turn == 1 else self.player1
                return winner, loser, round

            if self.check_if_win(player_turn):
                return self.winner, self.loser, round

            elif self.check_if_draw(player_turn):
                return None, None, round

            player_turn = 3 - player_turn

if __name__ == "__main__":
    pass
