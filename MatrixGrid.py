import pygame, random, math, time
pygame.init()
W, H = 1000, 700
s = pygame.display.set_mode((W,H))
clk = pygame.time.Clock()
t0 = time.time()
BLACK = (0,0,0)
GREEN = (0,255,0)
WHITE = (255,255,255)
cols = 50
rows = 35
cw = W //cols 
ch = H //rows
grid = []
for y in range(rows):
 row = []
for x in range(cols):
    row.append({
        "v":random.random(),
        "p":random.random()*math.tau,
        "s":random.random(),
        "e":random.random()
    })
    grid.append(row)
phase = 0
flux = 0
quake = 0
shiftx = 0
shifty = 0
while True:
    dt = clk.tick(60)/1000
    t = time.time()-t0
    if t > 15:pygame.quit(); exit()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:pygame.quit();exit()
    s.fill(BLACK)
    new_phase = int(t//2)
    if new_phase != phase:
        phase = new_phase
        quake = random.uniform(-1,1) * 5
        shiftx = random.uniform(-1, 1) * 20
        shifty = random.uniform(-1, 1) * 20
    flux += dt *(1 + phase * 0.8)
    quake *= 0.98
    for y in range(rows):
        for x in range(cols):
            c = grid[y][x]
            if phase == 0:
                c["v"] += math.sin(flux + c["p"]) * dt
            elif phase == 1:
                dx = x - cols/2
                dy = y - rows/2
                d = (dx*dx + dy*dy) ** 0.5 + 0.01
                c["v"] += math.sin(d*0.5 - flux) * dt * 2
            elif phase == 2:
                c["p"] += dt*(2 + c["s"]* 4)
                c["v"] += math.cos(c["p"]  + flux) * dt * 3
            elif phase == 3:
                c["v"] *= 0.9
                c["v"] += random.uniform(-1,1) * dt * 4
            else:
                c["p"] += dt * (4 + phase)
                c["v"] += math.sin(c["p"] + c["e"] * 10) * dt * 5
            size = abs(math.sin(c["v"])) * min(cw,ch) * 0.8
            px = x * cw + cw/2 + math.sin(flux + y * 0.2) * shiftx
            py = y * ch + ch/2 + math.cos(flux + x * 0.2) * shifty
            col = GREEN if random.random() > 0.04 else WHITE
            if phase < 2:
                pygame.draw.rect(s,col,(px-size/2, py-size/2, size, size),0)
            elif phase == 2:
                pygame.draw.line(s,col,(px - size/2 ,py),(px + size/2,py),2)
                pygame.draw.line(s,col,(px, py - size/2),(px,py + size/2),2)
            elif phase == 3:
                pts = [
                    (px, py - size),
                    (px - size, py + size),
                    (px + size, py + size)
                ]
                pygame.draw.polygon(s, col, pts)
            else:
                pygame.draw.circle(s,col,(int(px), int(py)), int(size * 0.4))
        if t > 12:
            cx = W/2
            cy = H/2
            for i in range(200):
                a = i/200 *math.tau + flux 
                r = 80 + math.sin(flux + i) * 200
                x = cx + math.cos(a) * r
                y = cy + math.sin(a) * r
                pygame.draw.circle(s,GREEN,(int(x),int(y)),2)
    pygame.display.flip()
