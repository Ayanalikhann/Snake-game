from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(0, 230)
        self.write(f"Score = {self.score}", False, align="center")
        self.speed("fastest")

    def game_over(self):
        self.goto(0,0)
        self.write(f"GAME OVER!", False, align="center")

    def increase_score(self):
        self.clear()
        self.score += 1
        self.write(f"Score = {self.score}", False, align="center")
