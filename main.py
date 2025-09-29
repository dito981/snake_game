import pygame as py
import random

py.init()

class Snake:
    def __init__(self, pos, cellsize, color = (100, 255, 100)):
        self.body = [pos]
        self.direction = (cellsize, 0)
        self.cellsize = cellsize
        self.color = color
        self.grow = False
    
    def update(self):
        hx, hy = self.body[0]
        dx, dy = self.direction
        newh = (hx + dx, hy + dy)
        self.body.insert(0, newh)
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def change_direction(self, newd):
        if (newd[0] * -1, newd[1] * -1) != self.direction:
            self.direction = newd
        
    def grow_snake(self):
        self.grow = True
    
    def check_collision(self, width, height):
        head = self.body[0] 
        if head in self.body[1:]:
            return True
        x, y = head
        if x < 0 or x >= width or y < 0 or y >= height:
            return True
        return False

    def draw(self, screen):
        for seg in self.body:
            py.draw.rect(screen, self.color, (*seg, self.cellsize, self.cellsize))

width, height = 600, 600
screen = py.display.set_mode((width, height))
py.display.set_caption('Snake')

clock = py.time.Clock()

c_size = 20
score = 0
    
font = py.font.SysFont('freesansbold', 60)
fonts = py.font.SysFont('freesansbold', 30)

def spawn_food(sbody):
    x = random.randint(0, width // c_size - 1) * c_size
    y = random.randint(0, height // c_size - 1) * c_size
    if (x, y) not in sbody:
        return (x, y)
    else:
        return spawn_food(sbody)

snake = Snake((100, 100), c_size)
food = spawn_food(snake.body)
food2 = spawn_food(snake.body)
last_spawn = 0
food2act = False

run = True
while run:
    clock.tick(10)
    current = py.time.get_ticks()
    screen.fill((255, 255, 255))
    py.draw.rect(screen, (0, 0, 0), (4, 4, 592, 592))
    for event in py.event.get():
        if event.type == py.QUIT or (event.type == py.KEYDOWN and event.key == py.K_ESCAPE):
            run = False
        
    key = py.key.get_pressed()
    if key[py.K_w]:
        snake.change_direction((0, -c_size))
    if key[py.K_s]:
        snake.change_direction((0, c_size))
    if key[py.K_d]:
        snake.change_direction((c_size, 0))
    if key[py.K_a]:
        snake.change_direction((-c_size, 0))
    
    if not food2act and current - last_spawn > 10000:
        if random.randint(0, 100) < 30:
            food2 = spawn_food(snake.body)
        food2act = True
        last_spawn = current

    snake.update()
    if snake.body[0] == food:
        score += 1
        snake.grow_snake()
        food = spawn_food(snake.body)
    elif snake.body[0] == food2:
        score += 5
        snake.grow_snake()
        food2act = False
        food2 = spawn_food(snake.body)

    text = font.render(f'{score}', True, (100, 100, 255))

    snake.draw(screen)
    screen.blit(text, (width // 2 - 10, 40))
    py.draw.rect(screen, (255, 100, 255), (*food, c_size, c_size))

    if food2act:
        py.draw.rect(screen, (100, 255, 255), (*food2, c_size, c_size))
    
    if snake.check_collision(width, height):
        screen.fill((255, 0, 0))
        py.draw.rect(screen, (0, 0, 0), (4, 4, 592, 592))
        over = font.render('Game Over', True, (255, 100, 100))
        screen.blit(over, (width // 2 - 105, height // 2 - 40))
        press = fonts.render('Press \'Esc\' to leave', True, (50, 50, 50))
        screen.blit(press, (width // 2 - 90, height // 2 + 40))
    
    py.display.update()
py.quit()