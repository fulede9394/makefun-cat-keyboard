#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard - one-frame gag, stdlib PNG."""
import os, struct, zlib, math

S = 2048  # render at 2x, downsample to 1024
px = bytearray(S * S * 3)

def put(x, y, c):
    if 0 <= x < S and 0 <= y < S:
        i = (y * S + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0,y0), min(S,y1)):
        row = y * S * 3
        seg = bytes(c) * (min(S,x1) - max(0,x0))
        px[row+max(0,x0)*3:row+min(S,x1)*3] = seg

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy-ry), int(cy+ry)+1):
        if not (0 <= y < S): continue
        t = (y-cy)/ry
        if abs(t) > 1: continue
        w = rx * math.sqrt(1-t*t)
        rect(int(cx-w), y, int(cx+w)+1, y+1, c)

def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)

def tri(p1, p2, p3, c):
    ys = [p1[1], p2[1], p3[1]]
    for y in range(int(min(ys)), int(max(ys))+1):
        xs = []
        for a, b in ((p1,p2),(p2,p3),(p3,p1)):
            if (a[1] <= y < b[1]) or (b[1] <= y < a[1]):
                xs.append(a[0] + (y-a[1])/(b[1]-a[1])*(b[0]-a[0]))
        if len(xs) >= 2:
            rect(int(min(xs)), y, int(max(xs))+1, y+1, c)

def line(x0, y0, x1, y1, w, c):
    n = max(2, int(math.hypot(x1-x0, y1-y0)))
    for i in range(n+1):
        circle(int(x0+(x1-x0)*i/n), int(y0+(y1-y0)*i/n), w//2, c)

def rrect(x0, y0, x1, y1, r, c):
    rect(x0+r, y0, x1-r, y1, c); rect(x0, y0+r, x1, y1-r, c)
    for cx, cy in ((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):
        circle(cx, cy, r, c)

# palette
WALL=(38,44,74); WALL2=(48,56,92); DESK=(122,84,58); DESK2=(102,68,44)
MON=(24,26,34); SCR=(176,232,255); SCR2=(140,205,245); INK=(30,70,110)
CAT=(244,150,52); CATD=(214,112,32); CREAM=(255,232,196); PINK=(244,140,150)
KEY=(236,238,244); KEYD=(190,196,210); KB=(52,56,72); DARK=(40,32,28)
WHITE=(255,255,255); RED=(226,72,72); TEAL=(64,190,178)

# room
rect(0,0,S,S,WALL)
for i in range(14):
    ellipse(140+i*150, 150+(i%3)*90, 26, 26, WALL2)
rect(0,1500,S,S,DESK); rect(0,1500,S,1545,DESK2)

# monitor behind, tilted gibberish screen
rrect(430,120,1750,1020,46,MON)
rrect(490,180,1690,960,30,SCR)
rect(490,180,1690,300,SCR2)
circle(560,240,26,RED); circle(640,240,26,(250,200,80)); circle(720,240,26,TEAL)
# gibberish squiggle lines typed by cat
rows=[(560,400,1500),(560,500,1620),(560,600,1180),(560,700,1560),(560,800,980)]
for (x0,y,x1) in rows:
    x=x0
    while x < x1:
        wlen = 60 + ((x*7+y) % 90)
        line(x,y,x+min(wlen,x1-x),y,26,INK)
        x += wlen + 46
# cursor block + exclamation-ish alert dot
rect(1040,768,1096,836,INK)
circle(1560,860,54,RED); rect(1544,820,1576,880,WHITE); circle(1560,902,13,WHITE)
# monitor stand
rect(1010,1020,1170,1180,MON); rrect(820,1160,1360,1220,24,MON)

# keyboard trapezoid on desk
tri((180,1980),(1868,1980),(1680,1420),KB)
tri((180,1980),(1680,1420),(368,1420),KB)
# keys rows (perspective-ish)
for r in range(4):
    y = 1480 + r*118
    inset = 330 - r*38
    kw = 118 + r*10
    for k in range(10):
        x = inset + k*(kw+22)
        if x+kw > S-inset+60: break
        c = KEY if (r+k)%5 else KEYD
        rrect(x,y,x+kw,y+84,16,c)
# spacebar
rrect(700,1960-86,1350,1960,18,KEYD)

# cat sitting center on keyboard: tail, body, head
line(560,1560,300,1380,90,CATD); circle(300,1380,58,CAT)
ellipse(1024,1420,430,380,CAT)          # body
ellipse(1024,1520,280,280,CREAM)       # belly
# stripes on body sides
for sx in (660,700,1348,1388):
    line(sx,1240,sx-30,1420,34,CATD)
# hind paws on keys
ellipse(700,1760,150,80,CAT); ellipse(1348,1760,150,80,CAT)
for tx in (640,700,760,1288,1348,1408):
    line(tx,1720,tx,1790,16,CATD)
# head
tri((700,760),(780,380),(940,640),CAT)     # left ear
tri((1348,760),(1268,380),(1108,640),CAT)  # right ear
tri((745,700),(790,480),(890,630),PINK)
tri((1303,700),(1258,480),(1158,630),PINK)
ellipse(1024,880,400,340,CAT)
ellipse(1024,1010,230,160,CREAM)            # muzzle
for sx in (1024,):                  # forehead stripe
    line(sx,566,sx,650,38,CATD)
for sx in (660,1388):
    line(sx,880,sx+(60 if sx<1024 else -60),900,30,CATD)
# innocent eyes glancing sideways (up-left), big whites
ellipse(860,840,105,125,WHITE); ellipse(1188,840,105,125,WHITE)
circle(818,798,52,DARK); circle(1146,798,52,DARK)
circle(800,778,18,WHITE); circle(1128,778,18,WHITE)
# raised brows
line(770,700,940,676,26,CATD); line(1108,676,1278,700,26,CATD)
# nose + small guilty mouth
tri((982,950),(1066,950),(1024,1000),PINK)
line(1024,1000,1024,1036,18,DARK)
line(1024,1036,962,1064,18,DARK); line(1024,1036,1086,1064,18,DARK)
# whiskers
for dy in (-30,10,50):
    line(820,980+dy,560,960+dy*2,14,WHITE)
    line(1228,980+dy,1488,960+dy*2,14,WHITE)
# blush
ellipse(700,980,70,40,PINK); ellipse(1348,980,70,40,PINK)

# front leg planted on key (right side, pressing glowing key)
line(1300,1380,1520,1680,130,CAT)
ellipse(1540,1720,120,76,CAT)
rrect(1420,1760,1660,1860,20,RED)
ellipse(1540,1710,118,74,CAT)
for tx in (1480,1540,1600):
    line(tx,1670,tx,1740,16,CATD)
# other paw raised in denial (left, waving)
line(740,1340,470,1080,130,CAT)
ellipse(440,1030,110,130,CREAM)
for i,dx in enumerate((-70,-24,24,70)):
    line(440+dx,960,440+dx*1.4,860,44,CREAM)
    circle(440+dx*1.4,850,26,PINK)
# guilt sweat drop and denial motion arcs
for arc_r in (190, 260):
    for a_deg in range(-50, 41, 6):
        a = math.radians(a_deg)
        circle(int(440 - arc_r*math.cos(a)), int(1010 + arc_r*math.sin(a)), 13, TEAL)
tri((1580,430),(1500,620),(1660,620),SCR)
circle(1580,620,80,SCR)
circle(1552,600,22,WHITE)

# downsample 2x
out = bytearray(1024*1024*3)
for y in range(1024):
    for x in range(1024):
        o=(y*1024+x)*3
        for ch in range(3):
            s=0
            for dy in (0,1):
                base=((2*y+dy)*S+2*x)*3+ch
                s+=px[base]+px[base+3]
            out[o+ch]=s//4

def chunk(tag, data):
    return struct.pack(">I",len(data))+tag+data+struct.pack(">I",zlib.crc32(tag+data)&0xffffffff)
raw=b"".join(b"\x00"+bytes(out[y*1024*3:(y+1)*1024*3]) for y in range(1024))
png=(b"\x89PNG\r\n\x1a\n"
     +chunk(b"IHDR",struct.pack(">IIBBBBB",1024,1024,8,2,0,0,0))
     +chunk(b"IDAT",zlib.compress(raw,9))
     +chunk(b"IEND",b""))
dest=os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"),"entry.png")
os.makedirs(os.path.dirname(dest),exist_ok=True)
open(dest,"wb").write(png)
print(dest, len(png))
