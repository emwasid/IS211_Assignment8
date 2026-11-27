import random
import argparse
import time



class Die:
    def roll(self):
        return random.randint(1, 6)

class Player:

    def __init__(self, name):
        self.name = name
        self.score = 0


    def choose(self,  turn_total):
        pass

class RealPlayer(Player):

    def choose(self, turn_total):
        choice = input(f"{self.name} roll or hold? press r or h: ").strip().lower()
        while choice not in ["r", "h"]:
            choice = input("please type r or h: ").strip().lower()
        return choice

class ComputerPlayer(Player):
    def choose(self, turn_total):
        hold_at = min(25, 100 - self.score)
        if turn_total >= hold_at:
            choice = "h"
        else:
            choice = "r"
        print(f"{self.name} roll or hold? the computer picks {choice}")
        return choice

class PlayerFactory:
    def create_player(self, name, player_type):
        if player_type == "computer":
            return ComputerPlayer(name)
        else: return RealPlayer(name)



class Game:
    def __init__(self, player1_type, player2_type):
        factory = PlayerFactory()

        self.players = [factory.create_player("Player 1", player1_type),
                        factory.create_player("Player 2", player2_type)]
        self.die = Die()

    def time_is_up(self):
        return False


    def play_turn(self, player):
        turn_total = 0
        print()
        print(" - " + player.name + "'s turn -" )


        #while True:
        while not self.time_is_up():
            roll = self.die.roll()

            if roll == 1:
                print(player.name + " rolled 1. " + player.name +  "gets no points this turn" + str(roll))
                return

            turn_total = turn_total + roll

            print(player.name, "rolled a", roll)
            print(f"Total this turn: {turn_total} and Total score: {player.score}")

            choice = player.choose(turn_total)
            if choice == "h":
                player.score = player.score + turn_total
                print(f"{player.name} holds this turn. Total score is now {player.score}")
                return
    def show_score(self):
        print(f"{self.players[0].name} score: {self.players[0].score} and {self.players[1].name} score: {self.players[1].score}")

    def play(self):
        current = 0

        #while True:
        while not self.time_is_up():
            player = self.players[current]
            self.play_turn(player)
            self.show_score()

            if player.score >= 100:
                print()
                print(f"{player.name} wins and they have a total of {player.score} points! Hooray!")
                break

            if current == 0:
                current = 1
            else:
                current = 0

class TimedGameProxy(Game):
    def __init__(self, player1, player2):
        super().__init__(player1, player2)
        self.start_time = time.time()

    def time_is_up(self):
        seconds = time.time() - self.start_time
        return seconds >= 60

    def play(self):
        print("Game is Timed! 60s to score 100 points, or most points wins")
        super().play()

        player1 = self.players[0]
        player2 = self.players[1]
        if player1.score < 100 and player2.score < 100:
            print("Times up!")
            if player1.score > player2.score:
                print(f"{player1.name} wins! with {player1.score} ")
            elif player2.score > player1.score:
                print(f"{player2.name} wins! with {player2.score} ")
            else:
                print(f"TIE - Player 1 scores {player1.score} and Player 2 scores {player2.score}")




def start_game():
    parser = argparse.ArgumentParser(description='')
    parser.add_argument( "--player1", choices=["human", "computer"], default="human", help="choose between human and computer" )
    parser.add_argument( "--player2", choices=["human", "computer"], default="human", help="choose between human and computer" )
    parser.add_argument("--timed", action="store_true", help="play timed game" )
    args = parser.parse_args()


    random.seed(0)



    if args.timed:
        game = TimedGameProxy(args.player1, args.player2)
    else:
        game = Game(args.player1, args.player2)

    game.play()



if __name__ == "__main__":
    start_game()
    
