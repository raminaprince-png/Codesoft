# Rock Paper Scissors Game
# Author: Prince Ramina
# CodSoft Python Internship - Task 4

import random

CHOICES = ["rock", "paper", "scissors"]

BEATS = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}

def decide_winner(player, computer):
    if player == computer:
        return "draw"
    if BEATS[player] == computer:
        return "player"
    return "computer"

def show_score(p_score, c_score, rounds):
    print(f"\n  Round {rounds} | You: {p_score}  Computer: {c_score}")

def main():
    print("=====================================")
    print("     Rock  Paper  Scissors Game       ")
    print("=====================================")

    p_score = 0
    c_score = 0
    round_num = 0

    while True:
        print("\n  What's your move?")
        print("  1. Rock  ✊")
        print("  2. Paper  ✋")
        print("  3. Scissors  ✌")
        print("  4. Quit game")

        move = input("\n>> ").strip()

        if move == "4":
            print(f"\n  Game over!")
            show_score(p_score, c_score, round_num)
            if p_score > c_score:
                print("  You won overall! Well played.")
            elif c_score > p_score:
                print("  Computer won overall. Try again next time!")
            else:
                print("  It's a tie overall! Close game.")
            break

        if move not in ["1", "2", "3"]:
            print("  Please pick 1, 2, 3 or 4.")
            continue

        round_num += 1
        player_pick = CHOICES[int(move) - 1]
        computer_pick = random.choice(CHOICES)

        print(f"\n  You picked:       {player_pick.upper()}")
        print(f"  Computer picked:  {computer_pick.upper()}")

        outcome = decide_winner(player_pick, computer_pick)

        if outcome == "draw":
            print("  It's a DRAW this round!")
        elif outcome == "player":
            print(f"  {player_pick.capitalize()} beats {computer_pick}. You WIN this round!")
            p_score += 1
        else:
            print(f"  {computer_pick.capitalize()} beats {player_pick}. Computer WINS this round!")
            c_score += 1

        show_score(p_score, c_score, round_num)

if __name__ == "__main__":
    main()
