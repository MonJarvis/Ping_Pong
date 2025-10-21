from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 260)
        self.score_player1 = 0
        self.score_player2 = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Player 1: {self.score_player1}  Player 2: {self.score_player2}", align="center", font=("Courier", 24, "normal"))

    def player1_scores(self):
        self.score_player1 += 1
        self.update_scoreboard()

    def player2_scores(self):
        self.score_player2 += 1
        self.update_scoreboard()