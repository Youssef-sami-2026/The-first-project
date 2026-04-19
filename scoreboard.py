from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.highist_score = self.get_highscore()
        self.color('white')
        self.penup()
        self.goto(0, 350)
        self.hideturtle()
        self.update_scoreboard()
    
    def get_highscore(self):
        with open("highscore.txt", "r") as file:
            return int(file.read())
    
    def save_highscore(self):
        with open("highscore.txt", "w") as file:
            file.write(str(self.highist_score))
        
    def update_scoreboard(self):
        self.write(f'Score: {self.score}    Highist Score: {self.highist_score}', align = 'center', font = ('Arial', 24, 'normal'))

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def game_over(self):
        self.clear()
        self.screen.bgcolor('darkred')
        self.goto(0, 0)
        if self.score > self.highist_score:
            self.highist_score = self.score
            self.save_highscore()
        self.write(f'--------Game Over---------\n\nfinal Score: {self.score}\n\nHighist Score: {self.highist_score}', align = 'center', font = {'Arial', 24, 'bold'})