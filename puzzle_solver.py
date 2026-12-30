import sys
import random


class PuzzeleState:
    def __init__(self, board):
        self.board = board

    def __str__(self):
        for i, tile in enumerate(self.board):
            print(tile, end=" ")
            if (i == 2) or (i == 5) or (i == 8):
                print()

        
def board_builder():
    valid_values = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]
    random.shuffle(valid_values)
    return valid_values


# def show(current_state):
#     for i, tile in enumerate(current_state):
#         print(tile, end=" ")
#         if (i == 2) or (i == 5) or (i == 8):
#             print()


def start_state_validation(start_state):
    valid_values = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]
    if len(start_state) != len(set(start_state)):
        return False
    for number in start_state:
        if number not in valid_values:
            return False
    return True


def main(argv):
    if len(argv) == 1:
        start_state = board_builder()
    elif len(argv) == 10:
        start_state = argv[1:]
        if not start_state_validation(start_state):
            print("Please enter a valid start state")
            return 1
    else:
        print("Please enter a valid start state")
        return 1
    map(int, start_state)
    print(start_state)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
