import pgzrun
import random
#screen dimensions
WIDTH = 1200
HEIGHT = 600

#defining colours
WHITE = (255,255,255)
BLUE = (0,0,255)

#create a ship
ship = Actor('galaga')
bug = Actor('bug')

ship.pos = (WIDTH//2, HEIGHT-60)

speed = 5

#list for bullets
bullets = []

#list for enemies
enemies = []

enemies.append(Actor('bug'))
#enemies in a straight line
enemies[-1].x = 10
#starting off the screen
#slowly enemy comes down
enemies[-1].y = -100

score = 0

#updating score
def displayScore():
    screen.draw.text(str(score), (50,30))

def on_key_down(key):
    if key == keys.SPACE:
        bullets.append(Actor('bullet'))
        #the last bullet added, set its position
        bullets[-1].x = ship.x
        bullets[-1].y = ship.y -50


def update():
    global score
    #move ship left/right with arrow keys
    if keyboard.left:
        ship.x -= speed
        if ship.x <= 0:
            ship.x = 0

    elif keyboard.right:
        ship.x += speed
        if ship.x >= WIDTH:
            ship.x = WIDTH
    #to fire bullets
    #it should not be while your on hold space key event
    #rather it should be on space key down event
    
    for bullet in bullets:
        #if bullet reaches top of screen it gets removed
        #else the list will become huge
        if bullets.y <=0 :
            bullets.remove(bullet)
        else:
            bullet.y -= 10

    for enemy in enemies:
        enemy.y += 5
        #as bug touches bottom, make it go back up
        if enemy.y >= HEIGHT:
            enemy.y = -100
            enemy.x = random.randint(50,WIDTH-50)
        #checking if enemey hits a bullet while moving down
        #iterate over all the bullets and check for a collision
        for bullet in bullets :
            if enemy.colliderect(bullet):
                score +=100
                #we also want to destroy the bullet
                bullets.remove(bullet)
                #destroy the bug
                enemies.remove(enemy)

def draw():
    screen.clear()
    screen.fill(BLUE)
    #ship.draw()
    for bullet in bullets:
        bullet.draw()
    for enemy in enemies:
        enemy.draw()
    #ship to be drawn last
    ship.draw()
    displayScore()

pgzrun.go()




    