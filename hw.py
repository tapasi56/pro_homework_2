import pgzrun
from random import randint

TITLE = "Flappy ball"
WIDTH = 800
HEIGHT = 600

R = randint(0,255)
G = randint(0,255)
B = randint(0,255)
CLR = R,G,B

GRAVITY = 1900.0
GRAVITY_2 = 1000.0
GRAVITY_3 = 500.0

class Ball:
    def __init__(self,inital_x,initial_y):
        self.x = inital_x
        self.y = initial_y
        self.vx = 200
        self.vy = 0
        self.radius = 40
    
    def draw_self(self):
        pos = (self.x, self.y)
        screen.draw.filled_circle(pos, self.radius, CLR)
        

ball = Ball(50,100)
ball_2 = Ball(350,50)
ball_3 = Ball(550,25)

def draw():
    screen.clear()
    ball.draw_self()
    ball_2.draw_self()
    ball_3.draw_self()


def update(dt):
    uy = ball.vy
    ball.vy += GRAVITY * dt 
    ball.y += (uy + ball.vy)* 0.5 * dt

    uy = ball_2.vy
    ball_2.vy += GRAVITY_2 * dt
    ball_2.y += (uy + ball_2.vy)* 0.5 * dt

    uy = ball_3.vy
    ball_3.vy += GRAVITY_3 * dt
    ball_3.y += (uy + ball_3.vy)* 0.5 * dt

    if ball.y > HEIGHT - ball.radius:
        ball.y = HEIGHT - ball.radius
        ball.vy = -ball.vy * 0.5
    
    if ball_2.y > HEIGHT - ball_2.radius:
        ball_2.y = HEIGHT - ball_2.radius
        ball_2.vy = -ball_2.vy * 0.5

    if ball_3.y > HEIGHT - ball_3.radius:
        ball_3.y = HEIGHT - ball_3.radius
        ball_3.vy = -ball_3.vy * 0.5




    ball.x += ball.vx * dt

    ball_2.x += ball_2.vx * dt

    ball_3.x += ball.vx * dt

    if ball.x > WIDTH - ball.radius or ball.x < ball.radius:
        ball.vx = -ball.vx

    if ball_3.x > WIDTH - ball_3.radius or ball_3.x < ball_3.radius:
        ball_3.vx = -ball_3.vx
    
    if ball_2.x > WIDTH - ball_2.radius or ball_2.x < ball_2.radius:
        ball_2.vx = -ball_2.vx

def on_key_down(key):
    if key == keys.SPACE:
        ball.vy = -500
        ball_2.vy = -500
        ball_3.vy = -500


pgzrun.go()