from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time
game_on = True
screen = Screen()
screen.setup(width=800, height=600)
screen.title("Ping Pong")
screen.bgcolor("black")
screen.tracer(0)

paddle_player1 = Paddle(350,0)
paddle_player2 = Paddle(-350,0)
ball = Ball()
score = Scoreboard()
# Setup keyboard bindings
screen.listen()
screen.onkeypress(paddle_player1.move_up, "Up")
screen.onkeypress(paddle_player1.move_down, "Down")
screen.onkeypress(paddle_player2.move_up, "w")
screen.onkeypress(paddle_player2.move_down, "s")

while game_on:
    time.sleep(ball.move_speed)  # Approximately 60 FPS for smoother movement 
    screen.update()# Approximately 60 FPS for smoother movement

    ball.move()
    # Detect collision with top and bottom walls
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    # Detect collision with paddles
    if ball.distance(paddle_player1) < 50 and ball.xcor() > 320 or ball.distance(paddle_player2) < 50 and ball.xcor() < -320:
        ball.bounce_x()
  
    # Detect if ball goes out of bounds
    if ball.xcor() > 380:
        ball.reset_position()
        score.player2_scores()
    if ball.xcor() < -380:
        ball.reset_position()
        score.player1_scores()


screen.exitonclick()