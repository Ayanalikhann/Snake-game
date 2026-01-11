from turtle import Turtle

move_distance = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        x = 0
        y = 0
        self.snakes_box = []
        for i in range(3):
            self.add_snake(x,y)
        self.head = self.snakes_box[0]

    def add_snake(self,x,y):
        snake = Turtle()
        snake.shape("square")
        snake.color("white")
        snake.penup()
        snake.goto(x, y)
        self.snakes_box.append(snake)
        x -= 20
        y = 0

    def extend(self):
        last_segment = self.snakes_box[-1]
        x = last_segment.xcor()
        y = last_segment.ycor()
        self.add_snake(x, y)

    def move(self):
        for snakes in range(len(self.snakes_box) - 1, 0, -1):
            new_x = self.snakes_box[snakes - 1].xcor()
            new_y = self.snakes_box[snakes - 1].ycor()
            self.snakes_box[snakes].goto(new_x, new_y)
        self.snakes_box[0].forward(move_distance)

    def up(self):
        if self.snakes_box[0].heading() != DOWN:
            self.snakes_box[0].setheading(UP)
    def down(self):
        if self.snakes_box[0].heading() != UP:
            self.snakes_box[0].setheading(DOWN)
    def left(self):
        if self.snakes_box[0].heading() != RIGHT:
            self.snakes_box[0].setheading(LEFT)
    def right(self):
        if self.snakes_box[0].heading() != LEFT:
            self.snakes_box[0].setheading(RIGHT)