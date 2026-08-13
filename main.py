from turtle import Screen,Turtle
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time
screen=Screen()
screen.tracer(0)

screen.bgcolor("black")
screen.setup(800,600)
screen.title("PONG GAME")

# Center line
divider = Turtle()
divider.color("white")
divider.penup()
divider.goto(0, 300)
divider.setheading(270)

for _ in range(15):
    divider.pendown()
    divider.forward(20)
    divider.penup()
    divider.forward(20)

divider.hideturtle()

r_paddle=Paddle((350,0),"red")
l_paddle=Paddle((-350,0),"blue")
ball=Ball()
scoreboard=Scoreboard()

screen.listen()
screen.onkeypress(r_paddle.move_forward,"Up")
screen.onkeypress(r_paddle.move_downward,"Down")

screen.onkeypress(l_paddle.move_forward,"w")
screen.onkeypress(l_paddle.move_downward,"s")

game_continue=True
while game_continue:
    time.sleep(0.1)
    screen.update()
    ball.move()

#     Detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

# Detect collision with paddle
    if (ball.distance(r_paddle) < 50 and  ball.xcor()>320) or (ball.distance(l_paddle) < 50 and ball.xcor()<-320):
        ball.speed("fastest")
        ball.bounce_x()


# Detect r paddle misses
    if ball.xcor()>380 :
       ball.reset_position()
       scoreboard.l_point()

# Detect l paddle misses
    if ball.xcor()<-380 :
       ball.reset_position()
       scoreboard.r_point()



screen.exitonclick()