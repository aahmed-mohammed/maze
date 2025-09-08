maze = [
    ["#", "#", "#", "#", "#", "#", "#", "#", "#"],
    ["#", "P", ".", ".", "#", ".", ".", "E", "#"],
    ["#", ".", "#", ".", "#", ".", "#", ".", "#"],
    ["#", ".", "#", ".", ".", ".", "#", ".", "#"],
    ["#", ".", "#", "#", "#", ".", "#", ".", "#"],
    ["#", ".", ".", ".", "#", ".", ".", ".", "#"],
    ["#", "#", "#", ".", "#", "#", "#", ".", "#"],
    ["#", ".", ".", ".", ".", ".", "#", ".", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "#", "#"]


player_pos = (1, 1)

def print_maze():
    for row in maze:
        print(" ".join(row))
def move_player(direction):
    global player_pos
    row, col = player_pos

    if direction == "W":
        new_pos = (row - 1, col)
    elif direction == "S":
        new_pos = (row + 1, col)
    elif direction == "A":
        new_pos = (row, col - 1)
    elif direction == "D":
        new_pos = (row, col + 1)
    else:
        return
    
    if maze[new_pos[0]][new_pos[1]] in [".", "E"]:
        maze[row][col] = "."
        row, col = new_pos
        if maze[row][col] == "E":
            print("Congratulations! You've reached the exit!")
            exit()
        maze[row][col] = "P"
        player_pos = (row, col)

print("Welcome to the maze! Use W A S D to move.")

while True:
    print_maze()

    move = input("Enter 
