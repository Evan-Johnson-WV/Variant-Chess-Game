# Name: Evan Johnson
# GitHub Username: Evan-Johnson-WV
# Date: 5/27/24
# Description: This code will simulate a game of atomic chess

class ChessBoard:
    """ Initializes the board being used in the chess game"""

    def __init__(self):
        self._play_area = [['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8'], ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b8'],
         ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8'], ['d1', 'd2', 'd3', 'd4', 'd5', 'd6', 'd7', 'd8'],
         ['e1', 'e2', 'e3', 'e4', 'e5', 'e6', 'e7', 'e8'], ['f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8'],
         ['g1', 'g2', 'g3', 'g4', 'g5', 'g6', 'g7', 'g8'], ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8']]

    def get_location(self, position):
        """ Returns the coordinates of the chessboard based on the algebraic coordinates """
        for index_r, row in enumerate(self._play_area):
            for index_f, file in enumerate(row):
                if file == position:
                    return [index_r, index_f]

    def get_tile(self, coordinates):
        """ Uses numeric coordinates to find where that spot on the chessboard is """
        return self._play_area[coordinates[0]][coordinates[1]]


class ChessPiece:
    """ Creates a super class for all the chess pieces to fall into """

    def __init__(self, color, position):
        self._color = color
        self._position = position

    def get_color(self):
        """ Returns the color of a piece """
        return self._color

    def get_position(self):
        """ returns the position of a piece """
        return self._position


class Pawn(ChessPiece):
    """ Creates class members that represent and behave like pawns """

    def __init__(self, color, position):
        super().__init__(color, position)
        super().get_color()
        super().get_position()
        self._piece_name = 'Pawn'

    def get_name(self):
        """ Returns that this piece is a Pawn """
        return self._piece_name

    def is_this_move_legal(self, start, end, play_area):
        """ Determines if the move being attempted can be performed by a pawn"""
        start_loc = play_area.get_location(start)
        end_loc = play_area.get_location(end)
        if start_loc[0] - end_loc[0] == 0:
            if self.get_color() == 'white':
                if end_loc[1] - start_loc[1] == 1 and end_loc[0] - start_loc[0] == 0:
                    return True
                if end_loc[1] - start_loc[1] == 2 and end_loc[0] - start_loc[0] == 0:
                    if start_loc[1] == 1:
                        return True
                else:
                    return False
            if self.get_color() == 'black':
                if end_loc[1] - start_loc[1] == -1 and end_loc[0] - start_loc[0] == 0:
                    return True
                if end_loc[1] - start_loc[1] == -2 and end_loc[0] - start_loc[0] == 0:
                    if start_loc[1] == 6:
                        return True
                else:
                    return False
        if abs(end_loc[0] - start_loc[0]) == 1:
            if self.get_color() == 'white':
                if end_loc[1] - start_loc[1] == 1:
                    return True
                else:
                    return False
            if self.get_color() == 'black':
                if end_loc[1] - start_loc[1] == -1:
                    return True
                else:
                    return False
        return False


    def change_position(self, new_position):
        """ Changes a Pawn's position on the board """
        self._position = new_position


class Rook(ChessPiece):
    """ Creates class members that represent and behave like Rooks """

    def __init__(self, color, position):
        super().__init__(color, position)
        super().get_color()
        super().get_position()
        self._piece_name = 'Rook'

    def get_name(self):
        """ Returns that this piece is a Rook """
        return self._piece_name

    def is_this_move_legal(self, start, end, play_area):
        """ Determines if the move being attempted can be performed by a rook """
        start_loc = play_area.get_location(start)                       # Finding coordinates
        end_loc = play_area.get_location(end)                           # If a rook can only move in a straight line,
        if start_loc[0] == end_loc[0] or start_loc[1] == end_loc[1]:    # either the file or column # should be the same
            return True                         # Will need to add more to make sure rook does not pass through
        else:                                   # other pieces
            return False

    def change_position(self, new_position):
        self._position = new_position


class Knight(ChessPiece):
    """ Creates class members representing and behaving like knights """

    def __init__(self, color, position):
        super().__init__(color, position)
        super().get_color()
        super().get_position()
        self._piece_name = 'Knight'

    def get_name(self):
        """ Returns that this is a knight """
        return self._piece_name

    def is_this_move_legal(self, start, end, play_area):
        """ Determines if the move being attempted can be performed by a knight """
        start_loc = play_area.get_location(start)
        end_loc = play_area.get_location(end)

        # Knights move in an L shape. So to be legal the difference in location in one direction must be 2, while
        # the difference in the other must be 1
        if abs(start_loc[0] - end_loc[0]) == 2 and abs(start_loc[1] - end_loc[1]) == 1:
            return True
        elif abs(start_loc[1] - end_loc[1]) == 2 and abs(start_loc[0] - end_loc[0]) == 1:
            return True
        else:
            return False

    def change_position(self, new_position):
        """ Changes the position of the new piece """
        self._position = new_position


class Bishop(ChessPiece):
    """ Creates class members that represent and behave like bishops """

    def __init__(self, color, position):
        super().__init__(color, position)
        super().get_color()
        super().get_position()
        self._piece_name = 'Bishop'

    def get_name(self):
        """ Returns that the piece is a bishop """
        return self._piece_name

    def is_this_move_legal(self, start, end, play_area):
        """ Determines if the move being attempted can be performed by a bishop """
        start_loc = play_area.get_location(start)
        end_loc = play_area.get_location(end)
        if abs(start_loc[0] - end_loc[0]) == abs(start_loc[1] - end_loc[1]):
            return True
        else:
            return False

    def change_position(self, new_position):
        """ Changes the location of the bishop """
        self._position = new_position


class Queen(ChessPiece):
    """ Creates class members that represent and behave like the Queen """

    def __init__(self, color, position):
        super().__init__(color, position)
        super().get_color()
        super().get_position()
        self._piece_name = 'Queen'

    def get_name(self):
        """ Returns that this is the Queen piece """
        return self._piece_name

    def is_this_move_legal(self, start, end, play_area):
        """ Determines if the move being attempted can be performed by the queen """
        start_loc = play_area.get_location(start)
        end_loc = play_area.get_location(end)
        if start_loc[0] == end_loc[0]:
            return True
        elif start_loc[1] == end_loc[1]:
            return True
        elif abs(start_loc[0] - end_loc[0]) == abs(start_loc[1] - end_loc[1]):
            return True
        else:
            return False

    def change_position(self, new_position):
        """ Changes the location of the queen piece """
        self._position = new_position


class King(ChessPiece):
    """ Creates class members that represent and behave like the King piece """

    def __init__(self, color, position):
        super().__init__(color, position)
        super().get_color()
        super().get_position()
        self._piece_name = 'King'

    def get_name(self):
        """ Returns that this is the king piece """
        return self._piece_name

    def is_this_move_legal(self, start, end, play_area):
        """ Determines if the move being attempted can be performed by the king """
        start_loc = play_area.get_location(start)
        end_loc = play_area.get_location(end)
        if abs(start_loc[0] - end_loc[0]) <= 1 and abs(start_loc[1] - end_loc[1]) <= 1:
            return True
        else:
            return False

    def change_position(self, new_position):
        """ Changes the location of the king piece """
        self._position = new_position


class ChessVar:
    """ This class will simulate a game of atomic chess """

    def __init__(self):
        self._turn = 1
        self._game_state = "UNFINISHED"
        self._board = ChessBoard()
        # Now to initialize all the pieces that will be used in the game
        # w = white, b = black, p = pawn, r = rook, h = knight, b = bishop, q = queen, k = king
        # The h for knight signifies horse, do not want to repeat k between the king and knight
        wp1 = Pawn('white', 'a2')
        wp2 = Pawn('white', 'b2')
        wp3 = Pawn('white', 'c2')
        wp4 = Pawn('white', 'd2')
        wp5 = Pawn('white', 'e2')
        wp6 = Pawn('white', 'f2')
        wp7 = Pawn('white', 'g2')
        wp8 = Pawn('white', 'h2')
        wr1 = Rook('white', 'a1')
        wr2 = Rook('white', 'h1')
        wh1 = Knight('white', 'b1')
        wh2 = Knight('white', 'g1')
        wb1 = Bishop('white', 'c1')
        wb2 = Bishop('white', 'f1')
        wq = Queen('white', 'd1')
        wk = King('white', 'e1')

        bp1 = Pawn('black', 'a7')
        bp2 = Pawn('black', 'b7')
        bp3 = Pawn('black', 'c7')
        bp4 = Pawn('black', 'd7')
        bp5 = Pawn('black', 'e7')
        bp6 = Pawn('black', 'f7')
        bp7 = Pawn('black', 'g7')
        bp8 = Pawn('black', 'h7')
        br1 = Rook('black', 'a8')
        br2 = Rook('black', 'h8')
        bh1 = Knight('black', 'b8')
        bh2 = Knight('black', 'g8')
        bb1 = Bishop('black', 'c8')
        bb2 = Bishop('black', 'f8')
        bq = Queen('black', 'd8')
        bk = King('black', 'e8')

        self._list_of_pieces = [wp1, wp2, wp3, wp4, wp5, wp6, wp7, wp8, wr1, wr2, wh1, wh2, wb1, wb2, wq, wk,
                                bp1, bp2, bp3, bp4, bp5, bp6, bp7, bp8, br1, br2, bh1, bh2, bb1, bb2, bq, bk]

    def print_board(self):
        """ Prints the board as it is during that point in the game """
        disp_board = [['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]'],
                      ['[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]', '[__]']]
        for piece in self._list_of_pieces:
            coord = self._board.get_location(piece.get_position())
            if piece.get_color() == 'black':
                if piece.get_name() == 'Pawn':
                    disp_board[coord[1]][coord[0]] = '[bp]'

                if piece.get_name() == 'Rook':
                    disp_board[coord[1]][coord[0]] = '[br]'

                if piece.get_name() == 'Knight':
                    disp_board[coord[1]][coord[0]] = '[bh]'

                if piece.get_name() == 'Bishop':
                    disp_board[coord[1]][coord[0]] = '[bb]'

                if piece.get_name() == 'Queen':
                    disp_board[coord[1]][coord[0]] = '[bq]'

                if piece.get_name() == 'King':
                    disp_board[coord[1]][coord[0]] = '[bk]'

            if piece.get_color() == 'white':
                if piece.get_name() == 'Pawn':
                    disp_board[coord[1]][coord[0]] = '[wp]'

                if piece.get_name() == 'Rook':
                    disp_board[coord[1]][coord[0]] = '[wr]'

                if piece.get_name() == 'Knight':
                    disp_board[coord[1]][coord[0]] = '[wh]'

                if piece.get_name() == 'Bishop':
                    disp_board[coord[1]][coord[0]] = '[wb]'

                if piece.get_name() == 'Queen':
                    disp_board[coord[1]][coord[0]] = '[wq]'

                if piece.get_name() == 'King':
                    disp_board[coord[1]][coord[0]] = '[wk]'

        print('b = Black, w = White, p = Pawn, r = Rook, h = Knight (Horse), b = Bishop, q = Queen, k = King')
        print_board = disp_board[::-1]
        for line in print_board:
            row = ''
            for element in line:
                row = row + element
            print(row)

    def get_game_state(self):
        """ Returns the state of the game: if it is still being played or who won """
        return self._game_state

    def does_piece_have_obstacles(self, start_position, end_position):
        """
        Another check to see if the move is legal. While we checked to see if the piece itself can make the move,
        now we need to check to see if there are any pieces blocking the move from being made. This is concerning
        with the Rook, Bishop, and Queen pieces. As well as Pawns on the first turn.
        """
        start_coord = self._board.get_location(start_position)
        end_coord = self._board.get_location(end_position)

        # These checks will only need to be made for moves that are outside the surrounding tiles, because then
        # the code will just need to check that they do not land on their own piece
        if abs(end_coord[0] - start_coord[0]) == 1 or abs(end_coord[1] - start_coord[1]) == 1:
            return True

        # Checking a diagonal move to see if it passes through any pieces
        if abs(end_coord[0] - start_coord[0]) == abs(end_coord[1] - start_coord[1]):
            # Need to account for each direction the diagonal could go
            # Up and right
            if end_coord[0] - start_coord[0] > 0 and end_coord[1] - start_coord[1] > 0:
                temp_coord = [start_coord[0] + 1, start_coord[1] + 1]
                while temp_coord != end_coord:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile(temp_coord):
                            return False
                    temp_coord[0] += 1
                    temp_coord[1] += 1
                return True

            # Down and right
            if end_coord[0] - start_coord[0] > 0 > end_coord[1] - start_coord[1]:
                temp_coord = [start_coord[0] + 1, start_coord[1] - 1]
                while temp_coord != end_coord:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile(temp_coord):
                            return False
                    temp_coord[0] += 1
                    temp_coord[1] -= 1
                return True

            # Up and left
            if end_coord[0] - start_coord[0] < 0 < end_coord[1] - start_coord[1]:
                temp_coord = [start_coord[0] - 1, start_coord[1] + 1]
                while temp_coord != end_coord:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile(temp_coord):
                            return False
                    temp_coord[0] -= 1
                    temp_coord[1] += 1
                return True

            # Down and left
            if end_coord[0] - start_coord[0] < 0 and end_coord[1] - start_coord[1] < 0:
                temp_coord = [start_coord[0] - 1, start_coord[1] - 1]
                while temp_coord != end_coord:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile(temp_coord):
                            return False
                    temp_coord[0] -= 1
                    temp_coord[1] -= 1
                return True

        # Checking a horizontal move to see if it passes through any pieces
        if start_coord[0] != end_coord[0]:
            # Need to consider both directions
            # Right
            if end_coord[0] > start_coord[0]:
                start = start_coord[0] + 1
                while start < end_coord[0]:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile([start, end_coord[1]]):
                            return False
                    start += 1
                return True

            # Left
            if end_coord[0] < start_coord[0]:
                start = start_coord[0] - 1
                while start > end_coord[0]:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile([start, end_coord[1]]):
                            return False
                    start -= 1
                return True

        # Checking a vertical move to see if it passes through any pieces
        if start_coord[1] != end_coord[1]:
            # Need to consider both directions
            # Up
            if end_coord[1] > start_coord[1]:
                start = start_coord[1] + 1
                while start < end_coord[1]:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile([end_coord[0], start]):
                            return False
                    start += 1
                return True

            # Down
            if end_coord[1] < start_coord[1]:
                start = start_coord[1] - 1
                while start > end_coord[1]:
                    for piece in self._list_of_pieces:
                        if piece.get_position() == self._board.get_tile([end_coord[0], start]):
                            return False
                    start -= 1
                return True

    def is_pawn_move_legal(self, start_position, end_position):
        """
        This function will check to see if a pawn is trying to move diagonally, and if it is, will see if a capture
        is being performed.
        """
        start_coord = self._board.get_location(start_position)
        end_coord = self._board.get_location(end_position)
        if start_coord[0] != end_coord[0]:
            for piece in self._list_of_pieces:
                if piece.get_position() == end_position:
                    return True
            return False
        else:
            for piece in self._list_of_pieces:
                if piece.get_position() == end_position:
                    return False
            return True

    def capture(self, position):
        """
        This function will simulate a capture in atomic chess, which involved the two pieces and any other pieces
        in the surrounding tiles
        """
        # Marking the first capture taking place
        # Making sure if the king is directly captured that the game is marked as over
        for index, piece in enumerate(self._list_of_pieces):
            if piece.get_position() == position:
                if piece.get_name() == 'King':
                    if piece.get_color() == 'white':
                        self._game_state = 'BLACK_WON'
                    if piece.get_color() == 'black':
                        self._game_state = 'WHITE_WON'
                del self._list_of_pieces[index]

        # Making a list of all the surrounding tiles that will be "blown up" after a capture

        # First we find the coordinates of the capture, so we can adjust and turn them into tiles
        capture_position = self._board.get_location(position)
        top_left_coord = [capture_position[0] - 1, capture_position[1] + 1]
        top_coord = [capture_position[0], capture_position[1] + 1]
        top_right_coord = [capture_position[0] + 1, capture_position[1] + 1]
        left_coord = [capture_position[0] - 1, capture_position[1]]
        right_coord = [capture_position[0] + 1, capture_position[1]]
        bottom_left_coord = [capture_position[0] - 1, capture_position[1] - 1]
        bottom_coord = [capture_position[0], capture_position[1] - 1]
        bottom_right_coord = [capture_position[0] + 1, capture_position[1] - 1]

        surrounding_coords = [top_left_coord, top_coord, top_right_coord, left_coord, right_coord, bottom_left_coord,
                              bottom_coord, bottom_right_coord]

        # We need to weed out any coordinates that might extend beyond the boundaries of the chessboard
        for index, coord in enumerate(surrounding_coords):
            if coord[0] == -1:
                del surrounding_coords[index]
            if coord[0] == 8:
                del surrounding_coords[index]
            if coord[1] == -1:
                del surrounding_coords[index]
            if coord[1] == 8:
                del surrounding_coords[index]

        surrounding_tiles = []
        for coord in surrounding_coords:
            surrounding_tiles.append(self._board.get_tile(coord))

        # Now we will search those tiles for any pieces (except pawns) that are on them, and remove them from the board
        # If the "explosion" takes out the king, then the game is marked as over
        for tile in surrounding_tiles:
            for index, piece in enumerate(self._list_of_pieces):
                if piece.get_position() == tile and piece.get_name() == 'King':
                    if piece.get_color() == 'white':
                        self._game_state = 'BLACK_WON'
                    elif piece.get_color() == 'black':
                        self._game_state = 'WHITE_WON'
                    del self._list_of_pieces[index]
                if piece.get_position() == tile and piece.get_name() != 'Pawn' and piece.get_name() != 'King':
                    del self._list_of_pieces[index]

    def make_move(self, start_position, end_position):
        """ This function will allow the player to make a move in the game of chess """
        # Setting base cases for when a move cannot be completed
        # If the game is over
        if self._game_state != "UNFINISHED":
            return False

        # Seeing if the starting tile has a piece on it
        being_played = None
        for piece in self._list_of_pieces:
            if piece.get_position() == start_position:
                being_played = piece

        if being_played is None:
            return False

        # Checking to see if the right color is being played based on the turn
        if being_played.get_color() == 'white' and self._turn % 2 == 0:
            return False
        elif being_played.get_color() == 'black' and self._turn % 2 == 1:
            return False

        # Seeing if the attempted move is legal
        if not being_played.is_this_move_legal(start_position, end_position, self._board):
            return False

        # Checking to see if a pawn if trying to capture
        if being_played.get_name() == 'Pawn':
            if not self.is_pawn_move_legal(start_position, end_position):
                return False

        # Seeing if there are any pieces blocking the path of the move
        if not self.does_piece_have_obstacles(start_position, end_position):
            return False

        # Seeing if there is a piece on the end square
        second_piece = None
        for piece in self._list_of_pieces:
            if piece.get_position() == end_position:
                second_piece = piece

        # If there is no piece being landed on or captured, go to next turn in the game
        if second_piece is None:
            being_played.change_position(end_position)
            self._turn += 1
            return True

        # Making sure a piece cannot land on a tile as a piece of the same color
        if being_played.get_color() == second_piece.get_color():
            return False

        # Making sure a King piece is not trying to make a capture, which is not allowed
        if being_played.get_name() == 'King' and second_piece.get_color() != being_played.get_color():
            return False

        # Making sure a capture takes place when two opposite colored pieces interact
        if being_played.get_color() != second_piece.get_color():
            being_played.change_position(end_position)
            self.capture(end_position)
            self._turn += 1
            return True
    
    def print_game_state(self):
        "Allows user to see game state."
        return print(self._game_state)

def display_menu():
    print("""\nType in the number for what you'd like to do.
    1. Make a move
    2. See the board
    3. Quit the game
    """)

def play_game():
    game = ChessVar()

    print("Welcome to atomic chess, good luck!")
    print("Rule: When making a move, type in the starting and ending sqaure by their alphabetic and numeric coordinates.")
    print("Ex: e2, e4\n")
    game.print_board()

    while True:

        display_menu()
        option = input("What would you like to do?\n")

        if option == "1":
            start = input("Enter the square you are moving from (start square): ")
            end = input("Enter the square you are moving to (end square): ")
            move = game.make_move(start, end)
            if not move:
                print("That move was not allowed, try again.\n")
        elif option == "2":
            game.print_board()
        elif option == "3":
            print("Goodbye.")
            break
        else:
            print("Not a valid option, try again.\n")

        if game.get_game_state() != "UNFINISHED":
            print("\n")
            game.print_game_state()
            print("Good game!")
            break

if __name__ == "__main__":
    play_game()
