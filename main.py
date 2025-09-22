import sys

def print_board(board):
	print("\n")
	for row in board:
		print(" | ".join(row))
		print("-" * 9)

def check_win(board, player):
	# Check rows
	for row in board:
		if all([cell == player for cell in row]):
			return True
	# Check columns
	for col in range(3):
		if all([board[row][col] == player for row in range(3)]):
			return True
	# Check diagonals
	if all([board[i][i] == player for i in range(3)]):
		return True
	if all([board[i][2 - i] == player for i in range(3)]):
		return True
	return False

def check_draw(board):
	return all([cell != ' ' for row in board for cell in row])

def tic_tac_toe():
	board = [[' ' for _ in range(3)] for _ in range(3)]
	current_player = 'X'
	while True:
		print_board(board)
		print(f"Player {current_player}'s turn.")
		try:
			move = input("Enter row and column (e.g. 1 2): ")
			row, col = map(int, move.strip().split())
		except ValueError:
			print("Invalid input. Please enter two numbers separated by a space.")
			continue
		if row < 1 or row > 3 or col < 1 or col > 3:
			print("Row and column must be between 1 and 3.")
			continue
		if board[row - 1][col - 1] != ' ':
			print("Cell already taken. Try again.")
			continue
		board[row - 1][col - 1] = current_player
		if check_win(board, current_player):
			print_board(board)
			print(f"Player {current_player} wins!")
			break
		if check_draw(board):
			print_board(board)
			print("It's a draw!")
			break
		current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
	tic_tac_toe()
