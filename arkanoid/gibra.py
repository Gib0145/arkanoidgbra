import pygame
pygame.init()

back = (0,150,0)  # warna latar belakang

mw = pygame.display.set_mode((500,500))
mw.fill(back)
jam = pygame.time.Clock()

# -------------------- KELAS --------------------
class Area():
    def __init__(self,x=0,y=0,width=10,height=10,color=None) :
        self.rect=pygame.Rect(x,y,width,height)
        self.fill_color=back
        if color:
            self.fill_color=color
    def color(self,new_color):
        self.fill_color=new_color
    def fill(self):
        pygame.draw.rect(mw, self.fill_color,self.rect)
    def outline(self,frame_color,thickness) :
        pygame.draw.rect(mw, frame_color,self.rect,thickness)
    def collidepoint(self,x,y):
        return self.rect.collidepoint(x,y)
    def colliderect(self,x,y):
        return self.rect.colliderect(rect)

class Label(Area):
    def set_text(self,text,fsize=12,text_color=(0,0,0)):
        self.image = pygame.font.SysFont('verdana',fsize).render(text, True, text_color)
    def draw(self, shift_x=0,shift_y=0):
        mw.blit(self.image,(self.rect.x +shift_x,self.rect.y+shift_y))

class Picture(Area):
    def __init__(self,filename,x=0,y=0,width=10,height=10):
        Area.__init__(self,x=x,y=y,width=width,height=height,color=None)
        self.image=pygame.image.load(filename)
    def draw(self):
        mw.blit(self.image,(self.rect.x,self.rect.y))

# -------------------- OBJEK GAME --------------------
ball = Picture('pngimg.com - football_PNG52729 (4).png',160,200,20,50)
platform = Picture('Cristiano-Ronaldo-PNG-Photo (3).png',200,330,200,30)

start_x = 3
start_y = 3
banyak = 9

monsters = []
for j in range(3):
    y = start_y + (55*j)
    x = start_x + (27.5*j)
    for i in range(banyak):
        d = Picture('fcb_logo_PNG22 (4).png',x,y,70,70)
        monsters.append(d)
        x += 55
    banyak -= 1

dx = 3
dy = 3
game_over = False
move_right = False
move_left = False

# Warna teks
RED = (255,0,0)
GREEN = (0,255,0)
WHITE = (255,255,255)
BLACK = (0,0,0)

# -------------------- SISTEM POINS & NYAWA --------------------
score = 0
lives = 3

# -------------------- GAME LOOP --------------------
while not game_over:
    mw.fill(back)

    # --- event ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                move_right = True
            if event.key == pygame.K_LEFT:
                move_left = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                move_right = False
            if event.key == pygame.K_LEFT:
                move_left = False

    # --- gerak platform ---
    if move_right:
        platform.rect.x += 5
    if move_left:
        platform.rect.x -= 5
    # batas kiri-kanan
    if platform.rect.x < 0:
        platform.rect.x = 0
    if platform.rect.x > 300:
        platform.rect.x = 300

    # --- gerak bola ---
    ball.rect.x += dx
    ball.rect.y += dy

    # pantulan dinding
    if ball.rect.y < 0:
        dy *= -1
    if ball.rect.x < 0 or ball.rect.x > 450:
        dx *= -1

    # pantulan platform
    if ball.rect.colliderect(platform.rect):
        dy *= -1

    # jatuh ke bawah → kehilangan nyawa
    if ball.rect.y > 450:
        lives -= 1
        if lives > 0:
            # reset posisi bola & platform
            ball.rect.x, ball.rect.y = 160, 200
            platform.rect.x, platform.rect.y = 200, 330
            dy *= -1
        else:
            # kalau nyawa habis, kalah
            time_text = Label(130,200,50,50,back)
            time_text.set_text('KALAH',70,RED)
            time_text.draw()
            pygame.display.update()
            pygame.time.delay(2000)
            game_over = True

    # --- tabrakan bola & monster ---
    for m in monsters[:]:
        m.draw()
        if m.rect.colliderect(ball.rect):
            monsters.remove(m)
            dy *= -1
            score += 10

    # --- menang ---
    if len(monsters) == 0:
        time_text = Label(130,200,50,50,back)
        time_text.set_text('GOLAZO!!!!!',60,GREEN)
        time_text.draw()
        pygame.display.update()
        pygame.time.delay(2000)
        game_over = True

    # --- gambar objek ---
    platform.draw()
    ball.draw()

    # --- tampilkan teks skor & nyawa di bawah layar ---
    font = pygame.font.SysFont('verdana', 20)
    score_text = font.render(f"Skor: {score}", True, WHITE)
    lives_text = font.render(f"Nyawa: {lives}", True, WHITE)

    mw.blit(lives_text, (10, 470))     # kiri bawah
    mw.blit(score_text, (400, 470))    # kanan bawah

    pygame.display.update()
    jam.tick(40)
