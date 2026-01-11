from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Score

screen = Screen()
screen.setup(width=500,height=500)
screen.bgcolor("black")
screen.title("Snake Game made by Ayan")
screen.tracer(0)

score = Score()
snake = Snake()
food = Food()


screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        score.increase_score()
        snake.extend()

    # Detect collision with wall
    if snake.head.xcor() > 240 or snake.head.xcor() < -240 or snake.head.ycor() > 240 or snake.head.ycor() < -240:
        score.game_over()
        game_is_on = False

    # Detect collision with tail
    for segment in snake.snakes_box[1:]:
        if snake.head.distance(segment)<10:
            score.game_over()
            game_is_on = False





screen.exitonclick()