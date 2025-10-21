from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, x_pos, y_pos):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.speed(0)  # Set to fastest speed
        self.goto(x_pos, y_pos)

    def move_up(self):
        new_y = self.ycor() + 20  # Increased from 20 to 40
        self.sety(new_y)

    def move_down(self):
        new_y = self.ycor() - 20  # Increased from 20 to 40
        self.sety(new_y)
