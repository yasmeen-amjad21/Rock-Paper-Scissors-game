#!/usr/bin/env python3

"""This program plays a game of Rock, Paper, Scissors between two Players,
and reports both Player's scores each round."""

import random

moves = ['rock', 'paper', 'scissors']


class Player:
    def move(self):
        return 'rock'

    def learn(self, my_move, their_move):
        pass


class RockPlayer(Player):
    pass  # Always plays 'rock' using base class logic


class RandomPlayer(Player):
    def move(self):
        return random.choice(moves)


class ReflectPlayer(Player):
    def __init__(self):
        self.last_opponent_move = None

    def move(self):
        if self.last_opponent_move is None:
            return random.choice(moves)
        return self.last_opponent_move

    def learn(self, my_move, their_move):
        self.last_opponent_move = their_move


class CyclePlayer(Player):
    def __init__(self):
        self.last_move = None

    def move(self):
        if self.last_move is None:
            self.last_move = random.choice(moves)
        else:
            index = moves.index(self.last_move)
            self.last_move = moves[(index + 1) % 3]
        return self.last_move

    def learn(self, my_move, their_move):
        self.last_move = my_move


class HumanPlayer(Player):
    def move(self):
        while True:
            move = input("Enter your move (rock, paper, scissors): ").lower()
            if move in moves:
                return move
            print("Invalid input. Please try again.")


def beats(one, two):
    return ((one == 'rock' and two == 'scissors') or
            (one == 'scissors' and two == 'paper') or
            (one == 'paper' and two == 'rock'))


class Game:
    def __init__(self, p1, p2, rounds=3):
        self.p1 = p1
        self.p2 = p2
        self.p1_score = 0
        self.p2_score = 0
        self.rounds = rounds

    def play_round(self, round_num):
        print(f"\nRound {round_num + 1}")
        move1 = self.p1.move()
        move2 = self.p2.move()
        print(f"Player 1: {move1}  Player 2: {move2}")

        if beats(move1, move2):
            print(" PLAYER ONE WINS THIS ROUND ")
            self.p1_score += 1
        elif beats(move2, move1):
            print("PLAYER TWO WINS THIS ROUND ")
            self.p2_score += 1
        else:
            print(" IT'S A TIE ")

        print(f"SCORE: Player One = {self.p1_score}, "
              f"Player Two = {self.p2_score}")

        self.p1.learn(move1, move2)
        self.p2.learn(move2, move1)

    def play_game(self):
        print("Game start!")
        for round_num in range(self.rounds):
            self.play_round(round_num)
        print("\nGame over!")
        print(f"FINAL SCORE: Player One = {self.p1_score}, "
              f"Player Two = {self.p2_score}")
        if self.p1_score > self.p2_score:
            print(" Player One wins the game!")
        elif self.p2_score > self.p1_score:
            print(" Player Two wins the game!")
        else:
            print(" It's a tie!")


if __name__ == '__main__':
    print("Choose your opponent:")
    print("1. RockPlayer (always plays rock)")
    print("2. RandomPlayer (plays randomly)")
    print("3. ReflectPlayer (copies your last move)")
    print("4. CyclePlayer (cycles through moves)")
    choice = input("Enter 1/2/3/4: ").strip()

    if choice == '1':
        opponent = RockPlayer()
    elif choice == '2':
        opponent = RandomPlayer()
    elif choice == '3':
        opponent = ReflectPlayer()
    elif choice == '4':
        opponent = CyclePlayer()
    else:
        print("Invalid choice. Defaulting to RandomPlayer.")
        opponent = RandomPlayer()

    rounds_input = input("How many rounds would you like to play? ").strip()
    if rounds_input.isdigit() and int(rounds_input) > 0:
        num_rounds = int(rounds_input)
    else:
        print("Invalid input. Defaulting to 3 rounds.")
        num_rounds = 3

    game = Game(HumanPlayer(), opponent, rounds=num_rounds)
    game.play_game()
