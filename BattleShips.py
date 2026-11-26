import random

BOARD_SIZE = 8
SHIP_SIZES = [4, 3, 3, 2]


def create_board():
    return [["~" for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]


def print_board(board, hide_ships=False):
    print("  " + " ".join(str(i) for i in range(BOARD_SIZE)))

    for i in range(BOARD_SIZE):
        row = []
        for cell in board[i]:
            if hide_ships and cell == "S":
                row.append("~")
            else:
                row.append(cell)
        print(f"{i} " + " ".join(row))


def place_ships(board):
    ships = []

    for size in SHIP_SIZES:
        placed = False

        while not placed:
            direction = random.choice(["H", "V"])

            if direction == "H":
                row = random.randint(0, BOARD_SIZE - 1)
                col = random.randint(0, BOARD_SIZE - size)

                if all(board[row][col + i] == "~" for i in range(size)):
                    ship = []
                    for i in range(size):
                        board[row][col + i] = "S"
                        ship.append((row, col + i))
                    ships.append(ship)
                    placed = True

            else:
                row = random.randint(0, BOARD_SIZE - size)
                col = random.randint(0, BOARD_SIZE - 1)

                if all(board[row + i][col] == "~" for i in range(size)):
                    ship = []
                    for i in range(size):
                        board[row + i][col] = "S"
                        ship.append((row + i, col))
                    ships.append(ship)
                    placed = True

    return ships


def all_ships_sunk(ships, hits):
    for ship in ships:
        if not all(pos in hits for pos in ship):
            return False
    return True


player_board = create_board()
enemy_board = create_board()

player_ships = place_ships(player_board)
enemy_ships = place_ships(enemy_board)

player_hits = set()
enemy_hits = set()

ai_shots = set()

print("=== BATTLESHIPS ===")

while True:

    print("\nEnemy Waters")
    print_board(enemy_board, hide_ships=True)

    # PLAYER TURN
    while True:
        try:
            r = int(input("\nRow: "))
            c = int(input("Col: "))
        except ValueError:
            print("Enter numbers only.")
            continue

        if (r, c) not in player_hits:
            break

        print("Already fired there.")

    player_hits.add((r, c))

    if enemy_board[r][c] == "S":
        enemy_board[r][c] = "X"
        print("HIT!")
    else:
        enemy_board[r][c] = "O"
        print("MISS!")

    if all_ships_sunk(enemy_ships, player_hits):
        print("\nYOU WIN!")
        break

    # AI TURN
    while True:
        ai_r = random.randint(0, BOARD_SIZE - 1)
        ai_c = random.randint(0, BOARD_SIZE - 1)

        if (ai_r, ai_c) not in ai_shots:
            ai_shots.add((ai_r, ai_c))
            break

    print(f"\nEnemy fires at {ai_r}, {ai_c}")

    enemy_hits.add((ai_r, ai_c))

    if player_board[ai_r][ai_c] == "S":
        player_board[ai_r][ai_c] = "X"
        print("Enemy HIT your ship!")
    else:
        player_board[ai_r][ai_c] = "O"
        print("Enemy MISSED!")

    print("\nYour Board")
    print_board(player_board)

    if all_ships_sunk(player_ships, enemy_hits):
        print("\nYOU LOSE!")
        break
