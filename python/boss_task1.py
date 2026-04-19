#1 rock paper scissors
def rock_paper_scissors(player1, player2):
    if player1 == player2:
        return "Draw"
    elif player1 == "rock" and player2 == "scissors":
        return "Player 1 wins"
    elif player1 == "paper" and player2 == "rock":
        return "Player 1 wins"
    elif player1 == "scissors" and player2 == "paper":
        return "Player 1 wins"
    else:
        return "Player 2 wins"
print(rock_paper_scissors("rock", "scissors"))