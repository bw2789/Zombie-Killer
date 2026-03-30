from gamelib import *

game = Game(900,700,"zmobie killer")

bg = Image("./images/f1.jpg",game)
bg.resizeTo(game.height, game.width)
game.setBackground(bg)
#--------------------------------------------------------------------------

N1 = Image("./images/attack2.png",game)
N1.resizeBy(-75)
N1.moveTo(130,500)

k = Image("./images/ki.png",game)
k.resizeBy(-75)

zb = Image("./images/zombie1.png",game)
zb.resizeBy(-75)
zb.moveTo(700,490)

zt = Image("./images/zombie1.png",game)
zt.resizeBy(-75)
zt.moveTo(420,490)

cs = Image("./images/crosshair.png", game)
cs.resizeBy(-95)

boss = Animation("./images/boss.png",15,game,1685/5, 597/3)
boss.moveTo(680,490)

lose = Image("./images/u lose.png",game)

win = Image("./images/you win.jpg",game)
win.resizeBy(-70)

logo = Image("./images/logo.png",game)
logo.y -= 210

zb1 = Animation("./images/zombie.png", 20, game ,1440/5,1250/5 )
zb1.resizeBy(-60)
zb1.moveTo(680,500)

zb2 = Animation("./images/zombie.png", 20, game ,1440/5,1250/5 )
zb2.resizeBy(-60)
zb2.moveTo(670,500)
f = Font( red, 48, black, "Comic Sans MS" )
#------------------------------------------------------------------------

def ninja_update():
  N1.draw()
  k.moveTo(N1.x + 65,N1.y)

#----------------------------------------------------------------------
while not game.over:
  game.processInput()
  
  
 
  bg.draw()
  logo.draw()
  N1.draw()
  boss.draw()

  if keys.Pressed[K_SPACE]:
    game.over = True
    
  game.drawText("Pressed[K_SPACE] to Start",250,490,f)
  game.update(30)
game.over = False
#--------------------------------------------------------------------

#--------------------------------------------------------------------

while not game.over:
  game.processInput()
  
  
  bg.draw()
  ninja_update()
  zb1.draw()
  zb2.draw()
  cs.moveTo(mouse.x, mouse.y)

  zb1.x -= randint(1,2)
  zb2.x -= randint(1,3)
  
  if N1.collidedWith(zb1):
    N1.health -= 1
  if N1.collidedWith(zb2):
    N1.health -= 1
  
  if mouse.collidedWith(zb1) and mouse.LeftClick:
    zb1.x += randint(5,15)
    zb1.damage += 10
    print(zb1.damage)
    print("zb1 shot")

  if mouse.collidedWith(zb2) and mouse.LeftClick:
    zb2.x += randint(5,15)
    zb1.damage += 10
    print(zb1.damage)
    print("zb1 shot")
  
    
  game.drawText("Zombie Damage: " + str(zb1.damage), 40,10)
  game.drawText("Ninja Health: " + str(N1.health), 40,25)

  if N1.health <= 0 or zb1.damage >= 1000:
    game.over = True


  game.update(30)
#------------------------------------------------------------------
game.over = False
while not game.over:
  game.processInput()
  
  
  bg.draw()
  ninja_update()
  boss.draw()
  cs.moveTo(mouse.x, mouse.y)

  boss.x -= randint(1,4)
  
  if N1.collidedWith(boss):
    N1.health -= 1
  
  if mouse.collidedWith(boss) and mouse.LeftClick:
    boss.x += randint(5,15)
    boss.damage += 10
    print(boss.damage)
    print("boss shot")
  
    
  game.drawText("Zombie Damage: " + str(boss.damage), 40,10)
  game.drawText("Ninja Health: " + str(N1.health), 40,25)

  if N1.health <= 0 or boss.damage >= 1000:
    game.over = True

  if N1.health <= 0:
    lose.draw()
  if boss.damage >= 1000:
    win.draw()
    
  game.update(30)

