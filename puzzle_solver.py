import sys
import math
import random
import heapq
import itertools
from typing import NamedTuple


class NewIndex(NamedTuple):
    new_row: int
    new_column: int


class MovesNewIndex(NamedTuple):
    row_up: NewIndex
    row_down: NewIndex
    column_right: NewIndex
    column_left: NewIndex


class PuzzleState:
    def __init__(self, current_state: tuple, parent):
        self.current_state = current_state
        self.parent = parent
        self.h = self.manhattan_distance()
        if self.parent:
            self.g = self.parent.g + 1
        else:
            self.g = 0

    def dimension(self):
        return math.isqrt(len(self.current_state))

    def next_level(self):
        new_states = []
        blank_index = self.current_state.index(0)
        row = blank_index // self.dimension()
        column = blank_index % self.dimension()
        moves = MovesNewIndex(
            (row - 1, column), (row + 1, column), (row, column + 1), (row, column - 1)
        )
        for move in moves:
            if (
                (move[0] > (self.dimension() - 1))
                or (move[0] < 0)
                or (move[1] > (self.dimension() - 1))
                or (move[1] < 0)
            ):
                continue
            new_blank_index = (move[0] * self.dimension()) + move[1]
            new_state = list(self.current_state)
            new_state[blank_index], new_state[new_blank_index] = (
                new_state[new_blank_index],
                new_state[blank_index],
            )
            new_states.append(PuzzleState(tuple(new_state), self))
        return new_states

    def is_solvable(self):
        count = 0
        for i, tile in enumerate(self.current_state):
            if tile == 0:
                continue
            for next_tile in self.current_state[i + 1 :]:
                if next_tile == 0:
                    continue
                elif tile > next_tile:
                    count += 1
        if self.dimension() % 2 == 0:
            row_from_bottom = self.dimension() - (
                self.current_state.index(0) // self.dimension()
            )
            return (count + row_from_bottom) % 2 != 0
        return count % 2 == 0

    def manhattan_distance(self):
        total = 0
        for tile in self.current_state:
            if tile == 0:
                continue
            row, column = divmod(self.current_state.index(tile), self.dimension())
            goal_row, goal_column = divmod(tile - 1, self.dimension())
            total += abs(goal_row - row) + abs(goal_column - column)
        return total

    def f(self):
        return self.h + self.g

    def __str__(self):
        s = ""
        n = math.isqrt(len(self.current_state))
        for i, tile in enumerate(self.current_state):
            s += str(tile)
            if i == (n * n) - 1:
                continue
            elif (i % n) == (n - 1):
                s += "\n"
            else:
                s += " "
        return s


def board_builder(n=3):
    if n < 3:
        return False
    valid_values = [i for i in range(n * n)]
    random.shuffle(valid_values)
    return tuple(valid_values)


def start_state_validation(start_state: tuple):
    n = math.isqrt(len(start_state))
    if (n < 3) or ((n * n) != len(start_state)):
        return False
    if len(start_state) != len(set(start_state)):
        return False
    valid_values = [i for i in range(n * n)]
    for number in start_state:
        if number not in valid_values:
            return False
    return True


def A_star(start_state: PuzzleState):
    open_list = []
    close_list = set()
    counter = itertools.count()
    heapq.heappush(open_list, (start_state.f(), next(counter), start_state))
    while len(open_list) > 0:
        _, _, current_node = heapq.heappop(open_list)
        if current_node.h == 0:
            return current_node
        elif current_node.current_state in close_list:
            continue
        close_list.add(current_node.current_state)
        for state in current_node.next_level():
            if state.current_state in close_list:
                continue
            heapq.heappush(open_list, (state.f(), next(counter), state))


def find_path(goal_node: PuzzleState):
    path = []
    temp = goal_node
    while temp.parent != None:
        path.append(temp)
        temp = temp.parent
    path.reverse()
    return path


def solve(start_state: tuple):
    board = PuzzleState(start_state, None)
    print(f"Initial state of the puzzle:\n{board}{2 * '\n'}Solving the puzzle...")
    if not board.is_solvable():
        print("\nPuzzle is unsolvable!")
        return 1
    goal_node = A_star(board)
    path = find_path(goal_node)
    print(f"Solution found in {len(path)} steps.\n")
    for i, node in enumerate(path, 1):
        print(f"Step {i}:\n{node}")
        if i != len(path):
            print()
    return 0


def main(argv: list[str]):
    try:
        if len(argv) == 1:
            start_state = board_builder()
        elif len(argv) == 2:
            start_state = board_builder(int(argv[1]))
            if not start_state:
                print("Please enter a valid board size.")
                return 1
        elif len(argv) >= 3:
            start_state = tuple(map(int, argv[1:]))
            if not start_state_validation(start_state):
                print("Please enter a valid start state.")
                return 1
    except ValueError:
        print("Please enter a valid tile values.")
        return 1
    return solve(start_state)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
