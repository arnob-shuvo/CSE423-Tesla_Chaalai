# CSE423 Lab Project: Tesla Chaalai (Section 08, Group 9)
# Step 1: base - Level 1 gramer rasta, chalano jay emon auto-rickshaw
#
# Sudhu Lab 3 / template-e thaka OpenGL function use kora hoyeche:
#   glBegin/glEnd, glVertex3f, glColor3f, glPushMatrix/glPopMatrix, glTranslatef,
#   glRotatef, glScalef, glMatrixMode, glLoadIdentity, glViewport, glClear,
#   gluPerspective, gluLookAt, gluOrtho2D, gluNewQuadric, gluSphere, gluCylinder,
#   glutSolidCube, glRasterPos2f, glutBitmapCharacter, glutKeyboardFunc,
#   glutSpecialFunc, glutMouseFunc, glutIdleFunc, glutDisplayFunc, glutSwapBuffers,
#   glutPostRedisplay, glutInit..., glutMainLoop
#
# Controls:
#   Enter        : khela shuru / porer level
#   W / Up       : jore (chepe dhorle goti bare; chhere dileo goti thake)
#   S / Down     : brake
#   A / Left     : bame ghora
#   D / Right    : dane ghora
#   C            : camera bodlao (pichon / chalok / jatri / upor)
#   V            : chepe dhorle pichone dekho
#   P            : thamao     R : abar shuru     X : cheat (auto chalano)
#
# File-er bhitore sections alada kora ache jate teen jon-er kaj mix na hoy:
#   [SHUVO]  feature 4, 5, 6
#   [EMON]   feature 1, 2, 3
#   [NOWRIN] feature 7, 8, 9

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import time
import random

# ---------------------------------------------------------------- settings
JANALA_W, JANALA_H = 960, 600     # 720p (lab PC) screen-eo puro janala dhore
fovY = 62

RASTA_LOMBA = 3000       # rasta kotodur lomba (Y dik)
RASTA_CHORA = 440        # rasta-r chora (X dik), majhe divider
FUTPATH_CHORA = 60

CAMERA_DURUTTO = 290     # gari theke pichone koto dure
CAMERA_UCHCHOTA = 135    # gari-r upore koto uchu
CAMERA_SAMNE = 320       # gari-r koto samne dike takabe

GARI_MAX_GOTI = 420.0
GARI_TWARON = 220.0      # W dhore rakhle proti second-e koto goti barbe
GARI_BRAKE = 380.0       # S dhore rakhle proti second-e koto goti kombe
GARI_GHARSHON = 6.0      # kichu na chaple khub dhire goti kome (cruise-er moto chole)
GARI_GHURNI_MAX = 32.0   # samner chaka sorbochcho koto degree ghurbe
GARI_GHURNI_GOTI = 140.0  # A/D dhorle chaka proti second-e koto degree ghore
GARI_GHURNI_FERA = 110.0  # chere dile chaka proti second-e koto degree majhe fire
# GLUT-e key chhere dewar khobor (key up) template-e nei. Tai:
# prothom chap -> 0.5s dhore dhori key chepe ache (Windows key repeat shuru hote ~0.5s lage),
# tarpor repeat ashle protibar 0.12s barai. Chhere dile 0.12s por thame.
CHAP_PROTHOM = 0.55
CHAP_REPEAT = 0.12
CHAKA_BASHARDHO = 12

# ---------------------------------------------------------------- khela obostha
ager_somoy = None
quadric = None

# gari
gari_x = 0.0             # shuru-te rastar majhe (Bangladesh-e baam dik diye chola)
gari_y = 300.0
level = 1                # 1 = gramer rasta
gas_baki = 0.0           # W chepe ache dhora hobe aro koto second
brake_baki = 0.0         # S chepe ache dhora hobe aro koto second
ghuri_baki = 0.0         # A/D chepe ache dhora hobe aro koto second
ghuri_dik = 0            # +1 = bam, -1 = dan
shesh_chap = {}          # kon key shesh kobe chapa hoyechilo (repeat bojhar jonno)
camera_dik = 0.0         # camera-r kon (gari-r kon-ke dhire dhire dhore)
cam_x, cam_y = 0.0, 0.0  # camera kothay
DEKHA = 1600             # koto dur porjonto aanka hobe (dhir PC-te nije kome)
fps = 0.0
fps_gona = 0
fps_shuru = 0.0
gari_dik = 0.0           # 0 = +Y dike mukh, bam dike barle positive
gari_goti = 0.0
gari_ghurni = 0.0        # samner chaka-r ghurni (degree)
chaka_ghurni = 0.0       # chaka ghorar angle


def get_quadric():
    global quadric
    if quadric is None:
        quadric = gluNewQuadric()
    return quadric


def samner_dik(kon_degree):
    # gari-r mukh kon degree hole (dx, dy) kon dike
    kon = math.radians(kon_degree)
    return -math.sin(kon), math.cos(kon)


# ---------------------------------------------------------------- text
def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, JANALA_W, 0, JANALA_H)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


# ---------------------------------------------------------------- choto helper
# Lab-e lighting nishedh, tai protita box-er 6 ta mukh alada alada
# halka/garo rong kore "nokol alo-chhaya" dewa hoy (shudhu glBegin/glVertex/glColor).


def rong_gun(rong, k):
    return (rong[0] * k, rong[1] * k, rong[2] * k)


# ---- dhuli / jhapsa bhab (dure jinish akasher rong-er dike jhapsa hoye jay) ----
JHAPSA = (0.84, 0.86, 0.84)
bostu_y = None            # ghurano (local) jinish aankar shomoy tar asol y


def dhuli(rong, y):
    yy = bostu_y if bostu_y is not None else y
    f = (yy - gari_y - 150.0) / 1900.0
    if f <= 0:
        return rong
    if f > 0.72:
        f = 0.72
    return (rong[0] + (JHAPSA[0] - rong[0]) * f,
            rong[1] + (JHAPSA[1] - rong[1]) * f,
            rong[2] + (JHAPSA[2] - rong[2]) * f)


def box(x, y, z, sx, sy, sz, rong, shob=False):
    # (x,y,z) kendro, (sx,sy,sz) size; alo-chhaya shoho.
    # Camera shob somoy pichon-upor theke dekhe, tai samner (+y) ar nicher mukh
    # dekha jay na -> shob=False hole oi duita aanka hoy na (khela taratari chole).
    rong = dhuli(rong, y)
    hx, hy, hz = sx / 2.0, sy / 2.0, sz / 2.0
    x1, x2, y1, y2, z1, z2 = x - hx, x + hx, y - hy, y + hy, z - hz, z + hz
    glBegin(GL_QUADS)
    # upor
    glColor3f(rong[0] * 1.0, rong[1] * 1.0, rong[2] * 1.0)
    glVertex3f(x1, y1, z2); glVertex3f(x2, y1, z2); glVertex3f(x2, y2, z2); glVertex3f(x1, y2, z2)
    # +x (dan pash)
    glColor3f(rong[0] * 0.62, rong[1] * 0.62, rong[2] * 0.62)
    glVertex3f(x2, y1, z1); glVertex3f(x2, y2, z1); glVertex3f(x2, y2, z2); glVertex3f(x2, y1, z2)
    # -x (bam pash, rodh porche)
    glColor3f(rong[0] * 0.80, rong[1] * 0.80, rong[2] * 0.80)
    glVertex3f(x1, y1, z1); glVertex3f(x1, y1, z2); glVertex3f(x1, y2, z2); glVertex3f(x1, y2, z1)
    # -y (pichon, camera-r dike)
    glColor3f(rong[0] * 0.92, rong[1] * 0.92, rong[2] * 0.92)
    glVertex3f(x1, y1, z1); glVertex3f(x2, y1, z1); glVertex3f(x2, y1, z2); glVertex3f(x1, y1, z2)
    if shob:
        # +y (samne)
        glColor3f(rong[0] * 0.70, rong[1] * 0.70, rong[2] * 0.70)
        glVertex3f(x1, y2, z1); glVertex3f(x1, y2, z2); glVertex3f(x2, y2, z2); glVertex3f(x2, y2, z1)
        # nich
        glColor3f(rong[0] * 0.45, rong[1] * 0.45, rong[2] * 0.45)
        glVertex3f(x1, y1, z1); glVertex3f(x1, y2, z1); glVertex3f(x2, y2, z1); glVertex3f(x2, y1, z1)
    glEnd()


def golok(x, y, z, r, rong):
    # golok: niche garo, upore halka ekta chhoto golok = alo porar bhab
    rong = dhuli(rong, y)
    glColor3f(*rong_gun(rong, 0.72))
    glPushMatrix()
    glTranslatef(x, y, z)
    gluSphere(get_quadric(), r, 9, 7)
    glColor3f(*rong)
    glTranslatef(r * 0.18, -r * 0.15, r * 0.22)
    gluSphere(get_quadric(), r * 0.82, 9, 7)
    glPopMatrix()


def dondo(x, y, z, r, uchchota, rong):
    # ulombo cylinder (z dike)
    glColor3f(*dhuli(rong, y))
    glPushMatrix()
    glTranslatef(x, y, z)
    gluCylinder(get_quadric(), r, r, uchchota, 10, 1)
    glPopMatrix()


def quad_aanko(x1, y1, x2, y2, z, rong):
    glColor3f(*dhuli(rong, y1))
    glBegin(GL_QUADS)
    glVertex3f(x1, y1, z)
    glVertex3f(x2, y1, z)
    glVertex3f(x2, y2, z)
    glVertex3f(x1, y2, z)
    glEnd()


def quad_v(x1, y1, x2, y2, z, rong):
    # glBegin(GL_QUADS) er bhitore dakte hoy: onek quad ek sathe (taratari chole)
    glColor3f(*dhuli(rong, y1))
    glVertex3f(x1, y1, z)
    glVertex3f(x2, y1, z)
    glVertex3f(x2, y2, z)
    glVertex3f(x1, y2, z)


def chhaya(x, y, sx, sy, z=1.8, k=0.62):
    # rastar upor chhaya (rastar rong-er garo version)
    quad_aanko(x - sx / 2, y - sy / 2, x + sx / 2, y + sy / 2, z, rong_gun(PITCH_RONG, k))


def dekha_jay(y, age=1900, pichone=350):
    # camera-r samne-pichone ei range-er jinish-i shudhu aanka hoy (taratari chole).
    # Dhir PC-te DEKHA nije nije kome jay (niche idle() dekho).
    return gari_y - pichone < y < gari_y + min(age, DEKHA)


# ---------------------------------------------------------------- rasta-r map
# Bangladesh-e gari baam dik diye chole. Rasta-r majhe divider.
HALF = RASTA_CHORA / 2
DIVIDER = 14                    # divider-er ordhek chora
PITCH_RONG = (0.40, 0.41, 0.42)
FUTPATH_X = HALF + FUTPATH_CHORA


def pash_tairi():
    random.seed(423)
    deyal_rong = [(0.86, 0.82, 0.74), (0.70, 0.38, 0.30), (0.78, 0.78, 0.75),
                  (0.88, 0.76, 0.56), (0.66, 0.74, 0.70), (0.93, 0.91, 0.87),
                  (0.80, 0.66, 0.62)]
    sign_rong = [(0.85, 0.12, 0.15), (0.10, 0.45, 0.80), (0.10, 0.60, 0.30),
                 (0.95, 0.70, 0.10), (0.55, 0.15, 0.55)]
    bari = []
    y = 0.0
    while y < RASTA_LOMBA:
        for dik in (-1, 1):
            chora = random.choice([90, 110, 130])
            uchcho = random.choice([120, 160, 200, 240, 300])
            x = dik * (FUTPATH_X + 6 + 50)
            bari.append((x, y + chora / 2, chora, 100, uchcho, random.choice(deyal_rong),
                         random.choice(sign_rong), dik))
        y += 135
    gach = []
    y = 60.0
    while y < RASTA_LOMBA:
        gach.append((-(HALF + 18), y + random.randint(-20, 20)))
        gach.append((HALF + 18, y + 90 + random.randint(-20, 20)))
        y += 260
    khuti = []
    y = 30.0
    while y < RASTA_LOMBA:
        khuti.append(y)
        y += 200
    megh = []
    for i in range(10):
        megh.append((random.randint(-1500, 1500), random.randint(300, RASTA_LOMBA + 1500),
                     random.randint(650, 850), random.randint(50, 90)))
    doorer = []
    for i in range(30):
        dik = random.choice([-1, 1])
        doorer.append((dik * random.randint(330, 1300), random.randint(0, RASTA_LOMBA + 900),
                       random.randint(90, 170), random.randint(220, 520),
                       random.choice([(0.70, 0.74, 0.80), (0.76, 0.78, 0.82), (0.64, 0.68, 0.74)])))
    return bari, gach, khuti, megh, doorer


BARI, GACH, KHUTI, MEGH, DOORER = pash_tairi()


# ---------------------------------------------------------------- akash
def akash_aanko():
    # diganter kache jhapsa sada, upore nil (rong-er gradient, per-vertex color)
    R = 3200
    tukra = 24
    glPushMatrix()
    glTranslatef(gari_x, gari_y, 0)
    glBegin(GL_QUADS)
    for i in range(tukra):
        a1 = 2 * math.pi * i / tukra
        a2 = 2 * math.pi * (i + 1) / tukra
        c1, s1 = math.cos(a1) * R, math.sin(a1) * R
        c2, s2 = math.cos(a2) * R, math.sin(a2) * R
        # nicher patti: dhulo-jhapsa
        glColor3f(0.90, 0.88, 0.80)
        glVertex3f(c1, s1, -200); glVertex3f(c2, s2, -200)
        glColor3f(0.78, 0.85, 0.92)
        glVertex3f(c2, s2, 500); glVertex3f(c1, s1, 500)
        # uporer patti: nil
        glColor3f(0.78, 0.85, 0.92)
        glVertex3f(c1, s1, 500); glVertex3f(c2, s2, 500)
        glColor3f(0.50, 0.70, 0.92)
        glVertex3f(c2, s2, 2600); glVertex3f(c1, s1, 2600)
    glEnd()
    # chad
    quad_aanko(-R, -R, R, R, 2600, (0.50, 0.70, 0.92))
    glPopMatrix()
    for (mx, my, mz, mr) in MEGH:
        glColor3f(0.97, 0.97, 0.97)
        for (ox, oz, k) in ((0, 0, 1.0), (mr * 1.1, -10, 0.7), (-mr * 1.1, -12, 0.65), (mr * 0.4, 18, 0.7)):
            glPushMatrix()
            glTranslatef(mx + ox, my, mz + oz)
            glScalef(1.6, 1.0, 0.55)
            gluSphere(get_quadric(), mr * k, 10, 8)
            glPopMatrix()


# ---------------------------------------------------------------- rasta
def shohor_rasta_aanko():
    shuru = max(0.0, gari_y - 400)
    shesh = min(RASTA_LOMBA, gari_y + 2000)
    # mati / ghash (dure)
    quad_aanko(-3000, -400, 3000, RASTA_LOMBA + 3000, 0, (0.55, 0.62, 0.42))
    # pitch
    quad_aanko(-HALF, shuru, HALF, shesh, 1, PITCH_RONG)
    # ektu purono rastar daag (patch)
    y = (int(shuru / 150)) * 150.0
    while y < shesh:
        px = ((y * 37) % (RASTA_CHORA - 60)) - HALF + 30
        quad_aanko(px - 18, y, px + 22, y + 26, 1.2, (0.35, 0.36, 0.37))
        y += 150

    # lane dag (sada, kata kata) dui dikei
    y = (int(shuru / 90)) * 90.0
    while y < shesh:
        for lx in (-HALF / 2 - DIVIDER / 2, HALF / 2 + DIVIDER / 2):
            quad_aanko(lx - 2, y, lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
        y += 90
    # kinarar holud rekha
    quad_aanko(-HALF + 6, shuru, -HALF + 10, shesh, 1.5, (0.95, 0.80, 0.15))
    quad_aanko(HALF - 10, shuru, HALF - 6, shesh, 1.5, (0.95, 0.80, 0.15))

    # futpath: iter tile (dui rong, check pattern)
    y = (int(shuru / 20)) * 20.0
    k = int(shuru / 20)
    while y < shesh:
        for (xa, xb) in ((-FUTPATH_X, -HALF), (HALF, FUTPATH_X)):
            mid = (xa + xb) / 2
            r1 = (0.66, 0.36, 0.28) if k % 2 == 0 else (0.58, 0.30, 0.23)
            r2 = (0.58, 0.30, 0.23) if k % 2 == 0 else (0.66, 0.36, 0.28)
            quad_aanko(xa, y, mid, y + 20, 6, r1)
            quad_aanko(mid, y, xb, y + 20, 6, r2)
        y += 20
        k += 1

    # holud-kalo curb (futpath-er kinara + divider); dure shudhu holud patti
    curb_shesh = min(shesh, gari_y + 1300)
    for cx in (-HALF - 2, HALF + 2, -DIVIDER, DIVIDER):
        box(cx, (curb_shesh + shesh) / 2, 3.5, 5, max(1.0, shesh - curb_shesh), 7, (0.80, 0.66, 0.12))
    y = (int(shuru / 30)) * 30.0
    k = int(shuru / 30)
    while y < curb_shesh:
        rong = (0.95, 0.78, 0.10) if k % 2 == 0 else (0.10, 0.10, 0.10)
        box(-HALF - 2, y + 15, 3.5, 5, 30, 7, rong)
        box(HALF + 2, y + 15, 3.5, 5, 30, 7, rong)
        box(-DIVIDER, y + 15, 4, 4, 30, 8, rong)
        box(DIVIDER, y + 15, 4, 4, 30, 8, rong)
        y += 30
        k += 1
    # divider-er majhe mati + jhop
    quad_aanko(-DIVIDER + 2, shuru, DIVIDER - 2, shesh, 7, (0.45, 0.35, 0.25))
    y = (int(shuru / 45)) * 45.0
    while y < min(shesh, gari_y + 1500):
        golok(0, y, 12, 8, (0.22, 0.48, 0.20))
        y += 45


def bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):
    box(x, y, uchcho / 2, gabhir, chora, uchcho, rong)
    mukh = x - dik * (gabhir / 2)          # rastar dike deyal
    # niche dokan: shutter + signboard + chhauni
    box(mukh - dik * 0.6, y, 22, 1, chora - 16, 40, (0.48, 0.50, 0.52))
    k = 6
    while k < 40:
        box(mukh - dik * 1.2, y, k, 0.6, chora - 18, 1, (0.38, 0.40, 0.42))
        k += 6
    box(mukh - dik * 2, y, 50, 2, chora - 6, 14, sign)
    box(mukh - dik * 2.6, y, 50, 0.6, chora - 30, 4, (0.97, 0.97, 0.95))
    box(mukh - dik * 9, y, 61, 16, chora - 4, 2, rong_gun(sign, 0.8))
    # uporer tola: janala + balcony + AC
    z = 85
    tola = 0
    while z < uchcho - 25:
        for j in (-1, 1):
            jy = y + j * chora / 4
            box(mukh - dik * 0.6, jy, z, 1, 22, 20, (0.30, 0.40, 0.48))
            box(mukh - dik * 0.9, jy, z, 1, 26, 3, (0.85, 0.85, 0.82))
        if tola % 2 == 0:
            box(mukh - dik * 6, y - chora / 4, z - 12, 12, 30, 2, (0.75, 0.74, 0.70))
            box(mukh - dik * 11, y - chora / 4, z - 6, 1.5, 30, 10, (0.55, 0.55, 0.55))
        else:
            box(mukh - dik * 4, y + chora / 4 + 16, z - 6, 8, 12, 9, (0.90, 0.90, 0.88))
        z += 42
        tola += 1
    # chader kinara
    box(x, y, uchcho + 2, gabhir + 4, chora + 4, 4, rong_gun(rong, 0.85))


def shohor_flyover_aanko():
    # rasta-r dan pasher upor diye metro / flyover, divider-e pillar
    deck_x = 95
    shuru = max(0.0, gari_y - 400)
    shesh = min(RASTA_LOMBA, gari_y + 2400)
    box(deck_x, (shuru + shesh) / 2, 205, 190, shesh - shuru, 16, (0.78, 0.77, 0.74), True)
    box(deck_x - 92, (shuru + shesh) / 2, 220, 6, shesh - shuru, 14, (0.85, 0.84, 0.80))
    box(deck_x + 92, (shuru + shesh) / 2, 220, 6, shesh - shuru, 14, (0.85, 0.84, 0.80))
    # nicher chhaya (rod bam dik theke ase)
    quad_aanko(30, shuru, 200, shesh, 1.3, rong_gun(PITCH_RONG, 0.70))
    y = 150.0
    k = 0
    while y < RASTA_LOMBA:
        if dekha_jay(y):
            box(0, y, 95, 20, 20, 190, (0.80, 0.79, 0.76))
            box(deck_x - 5, y, 186, 200, 26, 20, (0.76, 0.75, 0.72), True)
            # pillar-e banner
            ban = [(0.85, 0.12, 0.15), (0.10, 0.55, 0.30), (0.95, 0.75, 0.10)][k % 3]
            box(0, y - 10.6, 80, 16, 1, 60, ban)
            box(0, y - 11.2, 92, 12, 1, 10, (0.97, 0.97, 0.95))
            box(0, y - 11.2, 70, 12, 1, 18, rong_gun(ban, 0.6))
        y += 300
        k += 1


def shohor_pash_aanko():
    for (bx, by, bc, bu, br) in DOORER:
        if dekha_jay(by, 3200, 600):
            box(bx, by, bu / 2, bc, bc, bu, br)
    for b in BARI:
        if dekha_jay(b[1], 1900, 250):
            bari_aanko(*b)
    for (gx, gy) in GACH:
        if dekha_jay(gy, 2000, 250):
            box(gx, gy, 20, 6, 6, 40, (0.45, 0.30, 0.18))
            golok(gx, gy, 52, 20, (0.24, 0.50, 0.20))
            golok(gx + 8, gy - 6, 70, 14, (0.30, 0.58, 0.24))
    # bidyut khuti + tarer jot (dui pashei)
    for y in KHUTI:
        if not dekha_jay(y, 2000, 300):
            continue
        for dik in (-1, 1):
            x0 = dik * (HALF + 12)
            box(x0, y, 75, 5, 5, 150, (0.55, 0.55, 0.53))
            box(x0, y, 146, 34, 3, 3, (0.35, 0.35, 0.35))
            box(x0 - dik * 10, y, 128, 10, 10, 14, (0.25, 0.27, 0.25))   # transformer
            # porer khuti porjonto jhola tar (4 ta, protita 4 tukra-y jhule ache)
            for t in range(4):
                dx = (t - 1.5) * 8
                for j in range(4):
                    ya = y + j * 50 + 25
                    jhul = 14 * math.sin(math.pi * (j + 0.5) / 4) + t * 2
                    box(x0 + dx, ya, 146 - jhul, 0.7, 51, 0.7, (0.07, 0.07, 0.07))


# ================================================================ LEVEL 1: GRAMER RASTA
# Bangladesh-er gram: sorumatro aka-baka rasta. Prothome ita bichano (brick soling),
# tarpor kancha matir poth. Dui pashe ghono bashjhar, supari gach, aam-kathal gach,
# kola gach, tiner chaler bari, bansher beda, pukur, gorur khuti, khorer gada.
# Fanke fanke hemonter shonali-sobuj dhan khet.
GRAM_HALF = 52                # rasta-r ordhek chora (sorumatro)
ITA_SHESH = 1500              # ei porjonto ita bichano, tarpor kancha
GRAM_MATI = (0.62, 0.48, 0.32)
GRAM_ITA = (0.66, 0.33, 0.24)
GHASH = (0.34, 0.50, 0.20)


def rasta_kendro(y):
    # rasta aka-baka: y onujayi majher x
    return 70 * math.sin(y * 0.0021) + 30 * math.sin(y * 0.0057 + 1.3)


def gram_tairi():
    random.seed(7)
    jinish = []
    y = -300.0
    while y < RASTA_LOMBA + 800:
        k = rasta_kendro(y)
        for dik in (-1, 1):
            r = random.random()
            x = k + dik * (GRAM_HALF + random.randint(30, 70))
            if r < 0.16:
                jinish.append(("bash", x + dik * 75, y, random.randint(9, 12)))
            elif r < 0.36:
                for i in range(random.randint(3, 5)):
                    jinish.append(("supari", x + dik * random.randint(0, 50), y + i * 26 + random.randint(-8, 8),
                                   random.randint(150, 200)))
            elif r < 0.60:
                jinish.append(("aam", x + dik * 30, y, random.uniform(0.9, 1.3)))
            elif r < 0.74:
                jinish.append(("kola", x, y, random.uniform(0.9, 1.2)))
                jinish.append(("kola", x + dik * 25, y + 30, random.uniform(0.8, 1.1)))
            else:
                # faka jayga: ekhane dhan khet dekha jabe
                jinish.append(("khet_faka", x, y, dik))
        y += random.randint(70, 110)
    # bari-ghor (rastar kachei)
    y = 120.0
    while y < RASTA_LOMBA + 800:
        dik = random.choice([-1, 1])
        k = rasta_kendro(y)
        bx = k + dik * (GRAM_HALF + 115)
        jinish.append(("bari", bx, y, (dik, random.random() < 0.5)))
        jinish.append(("beda", k + dik * (GRAM_HALF + 22), y, dik))
        if random.random() < 0.6:
            jinish.append(("pukur", bx + dik * 60, y + 170, 70))
        if random.random() < 0.7:
            jinish.append(("goru", k + dik * (GRAM_HALF + 40), y - 70, dik))
            jinish.append(("khor", k + dik * (GRAM_HALF + 75), y - 95, 1))
        y += random.randint(330, 450)
    # diganter gach
    digonto = []
    for i in range(70):
        dik = random.choice([-1, 1])
        digonto.append((dik * random.randint(700, 1600), random.randint(-400, RASTA_LOMBA + 2500),
                        random.randint(70, 130)))
    # khet-er rong (hemonto: shonali + sobuj)
    khet = {}
    for sari in range(-10, 60):
        for kolam in range(-6, 6):
            khet[(sari, kolam)] = random.choice([(0.82, 0.70, 0.28), (0.76, 0.66, 0.26), (0.50, 0.66, 0.24),
                                                 (0.86, 0.75, 0.32), (0.42, 0.60, 0.22)])
    return jinish, digonto, khet


GRAM_JINISH, GRAM_DIGONTO, GRAM_KHET = gram_tairi()
gari_x = rasta_kendro(gari_y)    # shuru-te rastar majhe


def gram_rasta_aanko():
    shuru = gari_y - 450
    shesh = gari_y + DEKHA + 600
    # niche-r ghash mati
    quad_aanko(-4000, shuru - 600, 4000, shesh + 3000, -0.5, GHASH)
    gram_matir_rong_aanko()
    # dure dhan khet (tile)
    tile_y, tile_x = 220, 240
    glBegin(GL_QUADS)
    for sari in range(int(math.floor(shuru / tile_y)), int(math.ceil((gari_y + DEKHA + 300) / tile_y))):
        y1 = sari * tile_y
        k = rasta_kendro(y1 + tile_y / 2)
        for kolam in range(-4, 4):
            if kolam >= 0:
                x1 = k + 220 + kolam * tile_x
            else:
                x1 = k - 220 + kolam * tile_x
            rong = GRAM_KHET.get((sari % 70 - 10, kolam), (0.8, 0.7, 0.3))
            quad_v(x1, y1, x1 + tile_x, y1 + tile_y, 0, (0.48, 0.40, 0.26))
            quad_v(x1 + 6, y1 + 6, x1 + tile_x - 6, y1 + tile_y - 6, 0.3, rong)
            if kolam in (-1, 0) and -200 < y1 - gari_y < 800:
                yy = y1 + 14
                while yy < y1 + tile_y - 10:
                    quad_v(x1 + 10, yy, x1 + tile_x - 10, yy + 3, 0.5, rong_gun(rong, 0.84))
                    yy += 13
    glEnd()

    # rasta: 30 unit-er tukra, protita tukra rasta_kendro onujayi sore jay
    tukra = 30
    y = math.floor(shuru / tukra) * tukra
    glBegin(GL_QUADS)
    while y < shesh:
        k1 = rasta_kendro(y)
        k2 = rasta_kendro(y + tukra)
        kache = y < gari_y + DEKHA * 0.7
        ita = y < ITA_SHESH
        mul = GRAM_ITA if ita else GRAM_MATI
        # kinarar ghash-matir pash (rastar cheye chora)
        glColor3f(*dhuli((0.48, 0.44, 0.28), y))
        glVertex3f(k1 - GRAM_HALF - 14, y, 0.6); glVertex3f(k1 + GRAM_HALF + 14, y, 0.6)
        glVertex3f(k2 + GRAM_HALF + 14, y + tukra, 0.6); glVertex3f(k2 - GRAM_HALF - 14, y + tukra, 0.6)
        # mul rasta
        glColor3f(*dhuli(mul, y))
        glVertex3f(k1 - GRAM_HALF, y, 1); glVertex3f(k1 + GRAM_HALF, y, 1)
        glVertex3f(k2 + GRAM_HALF, y + tukra, 1); glVertex3f(k2 - GRAM_HALF, y + tukra, 1)
        n = int(y / tukra)
        h = (n * 2654435761) % 1000
        if kache:
            if ita:
                # ita: 3 sari protita tukray, sari bodle ita sore jay (bond pattern)
                for sari in range(3):
                    yy = y + sari * 10
                    kk = k1 + (k2 - k1) * (sari * 10 / tukra)
                    sor = 11 if (n * 3 + sari) % 2 else 0
                    x = -GRAM_HALF + sor
                    j = 0
                    while x < GRAM_HALF - 4:
                        hh = (h + sari * 31 + j * 17) % 100
                        if hh < 7:
                            # ita uthe geche: matir gorto
                            quad_v(kk + x, yy + 1, kk + x + 20, yy + 9, 1.2, (0.45, 0.33, 0.22))
                        else:
                            kr = 0.88 + (hh % 5) * 0.05
                            quad_v(kk + x + 1, yy + 1, kk + x + 21, yy + 9, 1.2, rong_gun(GRAM_ITA, kr))
                        x += 22
                        j += 1
            else:
                # kancha: chakar dag + majhe ghash + kada
                for cx in (-GRAM_HALF * 0.55, GRAM_HALF * 0.55):
                    glColor3f(*dhuli((0.48, 0.36, 0.23), y))
                    glVertex3f(k1 + cx - 6, y, 1.2); glVertex3f(k1 + cx + 6, y, 1.2)
                    glVertex3f(k2 + cx + 6, y + tukra, 1.2); glVertex3f(k2 + cx - 6, y + tukra, 1.2)
                if h % 3:
                    quad_v(k1 - 6, y + 3, k1 + 6, y + tukra - 3, 1.3, (0.40, 0.56, 0.22))
                if h % 9 == 0:
                    px = k1 + (h % 60) - 30
                    quad_v(px - 22, y + 4, px + 22, y + 26, 1.35, (0.40, 0.30, 0.20))
                    quad_v(px - 18, y + 7, px + 18, y + 23, 1.4, (0.45, 0.45, 0.40))
            # kinare ghash dhuke porche
            for dik in (-1, 1):
                w = 6 + (h * 7) % 14
                ex = (k1 if dik < 0 else k1) + dik * GRAM_HALF
                quad_v(min(ex, ex - dik * w), y, max(ex, ex - dik * w), y + 12 + h % 16, 1.3, (0.38, 0.52, 0.22))
        y += tukra
    glEnd()


def gol_chhaya(x, y, r, z, rong):
    # matite gol-moto chhaya (8 kona)
    glColor3f(*dhuli(rong, y))
    glBegin(GL_QUADS)
    for i in range(0, 8, 2):
        a = [math.radians(45 * (i + j)) for j in range(3)]
        glVertex3f(x, y, z)
        glVertex3f(x + math.cos(a[0]) * r, y + math.sin(a[0]) * r * 0.8, z)
        glVertex3f(x + math.cos(a[1]) * r, y + math.sin(a[1]) * r * 0.8, z)
        glVertex3f(x + math.cos(a[2]) * r, y + math.sin(a[2]) * r * 0.8, z)
    glEnd()


def gram_chhaya_aanko():
    # rod bam-upor theke: chhaya dan dike sore pore. Rastar upor pora chhaya
    # rastar-i garo rong (alo-chhaya chhop chhop).
    for (dhoron, x, y, e) in GRAM_JINISH:
        if not dekha_jay(y, 1300, 320):
            continue
        if dhoron in ("aam", "bash"):
            r = 55 * (e if dhoron == "aam" else 0.9)
        elif dhoron == "bari":
            r = 70
        elif dhoron == "kola":
            r = 22
        elif dhoron == "supari":
            r = 14
        else:
            continue
        cx = x + r * 0.45
        gol_chhaya(cx, y, r, 0.15, (0.22, 0.34, 0.13))
        # rastar upor porle
        k = rasta_kendro(y)
        if abs(cx - k) < GRAM_HALF + r:
            mul = GRAM_ITA if y < ITA_SHESH else GRAM_MATI
            # rastar bhitorei rakhi
            for (ox, oy, rr) in ((0, 0, 0.55), (r * 0.3, r * 0.25, 0.4), (-r * 0.25, -r * 0.2, 0.35)):
                px = max(k - GRAM_HALF + rr * r * 0.5, min(k + GRAM_HALF - rr * r * 0.5, cx + ox))
                if abs(px - (cx + ox)) < r:
                    gol_chhaya(px, y + oy, r * rr, 1.45, rong_gun(mul, 0.62))


def gram_matir_rong_aanko():
    # rastar dui pasher ghash-mati: per-vertex rong, tai alo-chhaya mosrin bodlay
    tile = 60
    y0 = math.floor((gari_y - 400) / tile) * tile
    glBegin(GL_QUADS)
    y = y0
    while y < gari_y + DEKHA:
        k1 = rasta_kendro(y)
        k2 = rasta_kendro(y + tile)
        for c in range(-4, 4):
            xa = c * 55
            for (yy, kk, xo) in ((y, k1, xa), (y, k1, xa + 55), (y + tile, k2, xa + 55), (y + tile, k2, xa)):
                n = math.sin(yy * 0.013 + xo * 0.05) + math.sin(yy * 0.031 - xo * 0.02)
                g = (0.32 + n * 0.035, 0.49 + n * 0.045, 0.19 + n * 0.02)
                if abs(xo) < 110 and int((yy + xo * 3) / 90) % 5 == 0:
                    g = (0.50, 0.44, 0.28)        # khali mati-r chhop
                glColor3f(*dhuli(g, yy))
                glVertex3f(kk + xo, yy, 0.05)
        y += tile
    glEnd()
    # rastar dhare ghash-er gocha (kache)
    y = math.floor((gari_y - 150) / 37) * 37
    while y < gari_y + 650:
        k = rasta_kendro(y)
        n = int(y / 37)
        for dik in (-1, 1):
            gx = k + dik * (GRAM_HALF + 4 + (n * 7) % 12)
            for j in range(3):
                box(gx + (j - 1) * 2.5, y + j * 3, 4, 1.2, 1.2, 7 + (n + j) % 5, (0.36, 0.58, 0.22))
        y += 37


def bash_jhar(x, y, n):
    # bashjhar: onek gula hela patla bash, mathay jhule thaka chhoto chhoto pata
    for i in range(n):
        kon = i * 360.0 / n + (i * 37) % 20
        hel = 10 + (i * 13) % 16
        uchu = 140 + (i * 29) % 70
        glPushMatrix()
        glTranslatef(x + math.cos(math.radians(kon)) * 5, y + math.sin(math.radians(kon)) * 5, 0)
        glRotatef(kon, 0, 0, 1)
        glRotatef(hel, 0, 1, 0)
        glColor3f(*dhuli((0.62, 0.66, 0.34), y))
        gluCylinder(get_quadric(), 1.4, 0.8, uchu, 5, 1)
        # uporer ongshe dui pashe chhoto pata
        for j in range(4):
            glPushMatrix()
            glTranslatef(0, 0, uchu * (0.55 + j * 0.13))
            glRotatef(j * 95, 0, 0, 1)
            glRotatef(55, 1, 0, 0)
            box(0, 7, 0, 3, 16, 0.8, (0.32, 0.56, 0.20) if j % 2 else (0.40, 0.62, 0.24), True)
            box(0, -7, 0, 3, 14, 0.8, (0.36, 0.60, 0.22), True)
            glPopMatrix()
        glPopMatrix()
    golok(x, y, 40, 18, (0.28, 0.48, 0.18))
    golok(x, y, 95, 22, (0.30, 0.52, 0.20))


def supari_gach(x, y, uchu):
    glColor3f(*dhuli((0.58, 0.55, 0.48), y))
    glPushMatrix()
    glTranslatef(x, y, 0)
    gluCylinder(get_quadric(), 2.6, 2.0, uchu, 6, 1)
    glTranslatef(0, 0, uchu)
    for i in range(6):
        glPushMatrix()
        glRotatef(i * 60, 0, 0, 1)
        glRotatef(48, 1, 0, 0)
        box(0, 14, 0, 5, 30, 1.2, (0.24, 0.50, 0.18), True)
        glPopMatrix()
    golok(0, 0, -6, 3.5, (0.55, 0.60, 0.20))
    glPopMatrix()


def aam_gach(x, y, k):
    # aam/kathal gach: mota soru hoye uthe jaoa gura, dal, ghono pata
    glColor3f(*dhuli((0.34, 0.25, 0.17), y))
    glPushMatrix()
    glTranslatef(x, y, 0)
    gluCylinder(get_quadric(), 7 * k, 4 * k, 60 * k, 7, 1)
    glPopMatrix()
    box(x + 12 * k, y, 52 * k, 26 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box(x - 10 * k, y + 4 * k, 56 * k, 22 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    pata = ((0, 0, 78, 36, (0.15, 0.36, 0.12)), (30, 8, 66, 26, (0.17, 0.40, 0.13)),
            (-28, -6, 68, 27, (0.13, 0.33, 0.11)), (4, -14, 100, 24, (0.22, 0.46, 0.16)),
            (-14, 16, 96, 20, (0.19, 0.42, 0.15)), (20, -20, 86, 18, (0.24, 0.48, 0.17)))
    for (ox, oy, oz, r, rong) in pata:
        golok(x + ox * k, y + oy * k, oz * k, r * k, rong)


def kola_gach(x, y, z0, k):
    box(x, y, z0 + 20 * k, 7 * k, 7 * k, 40 * k, (0.46, 0.52, 0.30))
    for i in range(6):
        glPushMatrix()
        glTranslatef(x, y, z0 + 40 * k)
        glRotatef(i * 60 + 15, 0, 0, 1)
        glRotatef(30 + (i % 2) * 20, 1, 0, 0)
        box(0, 16 * k, 4, 13 * k, 34 * k, 1.5, (0.30, 0.60, 0.20) if i % 2 else (0.40, 0.66, 0.24), True)
        glPopMatrix()


def gram_bari(x, y, dik, morcha):
    # uchu matir bhit, bansher/matir deyal, tiner chal (morcha dhora ba rupali)
    box(x, y, 5, 104, 84, 10, (0.60, 0.46, 0.30))                # bhit
    box(x, y, 32, 86, 64, 44, (0.78, 0.68, 0.48))                 # deyal (bansher chatai)
    k = -30
    while k <= 30:
        box(x - dik * 43.5, y + k, 32, 1, 1.4, 42, (0.62, 0.52, 0.34))
        k += 6
    box(x - dik * 43.8, y - 12, 26, 1, 16, 32, (0.28, 0.18, 0.10))  # dorja
    box(x - dik * 43.8, y + 18, 36, 1, 12, 10, (0.15, 0.12, 0.08))  # janala
    chal = (0.62, 0.32, 0.20) if morcha else (0.70, 0.72, 0.74)
    for s in (-1, 1):
        glPushMatrix()
        glTranslatef(x + s * 24, y, 64)
        glRotatef(s * 26, 0, 1, 0)
        box(0, 0, 0, 56, 78, 2.5, chal if s < 0 else rong_gun(chal, 0.82), True)
        glPopMatrix()
    box(x, y, 77, 3, 78, 3, rong_gun(chal, 0.6))
    # uthone dori-te kapor
    box(x - dik * 64, y - 30, 16, 2, 2, 32, (0.40, 0.30, 0.20))
    box(x - dik * 64, y + 30, 16, 2, 2, 32, (0.40, 0.30, 0.20))
    box(x - dik * 64, y, 31, 0.6, 60, 0.6, (0.15, 0.15, 0.15))
    box(x - dik * 64, y - 14, 24, 0.8, 14, 13, (0.85, 0.20, 0.30))
    box(x - dik * 64, y + 6, 24, 0.8, 14, 13, (0.20, 0.45, 0.80))
    box(x - dik * 64, y + 22, 24, 0.8, 10, 13, (0.95, 0.75, 0.15))


def bansher_beda(x, y, dik):
    for k in range(-60, 61, 7):
        box(x, y + k, 18, 1.6, 1.6, 36, (0.70, 0.60, 0.38))
    box(x, y, 30, 1.2, 124, 2, (0.62, 0.52, 0.32))
    box(x, y, 12, 1.2, 124, 2, (0.62, 0.52, 0.32))


def goru(x, y, dik):
    rong = (0.55, 0.36, 0.22)
    box(x, y, 22, 40, 18, 20, rong)                    # shorir (pash firano)
    box(x + 24, y, 30, 12, 12, 12, rong)               # matha
    box(x + 30, y, 26, 6, 9, 6, (0.30, 0.22, 0.16))    # mukh
    box(x + 24, y - 6, 38, 2, 2, 6, (0.90, 0.88, 0.80))  # shing
    box(x + 24, y + 6, 38, 2, 2, 6, (0.90, 0.88, 0.80))
    for (lx, ly) in ((-14, -6), (-14, 6), (14, -6), (14, 6)):
        box(x + lx, y + ly, 6, 4, 4, 12, rong_gun(rong, 0.8))
    box(x - 21, y, 20, 2, 2, 14, rong_gun(rong, 0.7))  # lej
    box(x + 46, y, 10, 2, 2, 20, (0.42, 0.30, 0.20))   # khuti
    box(x + 38, y, 22, 16, 0.5, 0.5, (0.20, 0.15, 0.10))  # dori


def khorer_gada(x, y, z0):
    glColor3f(*dhuli((0.80, 0.66, 0.30), y))
    glPushMatrix()
    glTranslatef(x, y, z0)
    gluCylinder(get_quadric(), 16, 18, 22, 10, 1)
    glTranslatef(0, 0, 22)
    glColor3f(*dhuli((0.88, 0.74, 0.36), y))
    gluCylinder(get_quadric(), 18, 0, 28, 10, 1)
    glPopMatrix()
    dondo(x, y, z0 + 46, 1.2, 10, (0.40, 0.30, 0.20))


def pukur(x, y, z0, r):
    quad_aanko(x - r - 10, y - r * 0.7 - 10, x + r + 10, y + r * 0.7 + 10, z0 + 0.7, (0.46, 0.40, 0.26))
    glBegin(GL_QUADS)
    glColor3f(*dhuli((0.18, 0.36, 0.34), y))
    glVertex3f(x - r, y - r * 0.7, z0 + 1)
    glVertex3f(x + r, y - r * 0.7, z0 + 1)
    glColor3f(*dhuli((0.36, 0.56, 0.58), y))
    glVertex3f(x + r, y + r * 0.7, z0 + 1)
    glVertex3f(x - r, y + r * 0.7, z0 + 1)
    glEnd()
    # kochuripana
    for (ox, oy) in ((0.4, 0.2), (0.55, -0.3), (-0.5, 0.4)):
        golok(x + ox * r, y + oy * r, z0 + 1, 7, (0.30, 0.55, 0.22))
    box(x - r + 12, y, z0 + 3, 28, 12, 3, (0.55, 0.42, 0.28))   # bansher ghat


def majhe_pore(x, y, chora=80):
    # jinish-ta camera ar gari-r majhkhane porle aanka hoy na (nahole gari dheke dey)
    if cam_y < y < gari_y + 10:
        t = (y - cam_y) / max(1.0, gari_y - cam_y)
        lx = cam_x + (gari_x - cam_x) * t
        return abs(x - lx) < chora
    return False


def gram_pash_aanko():
    global bostu_y
    # diganter gach-er sari: camera-r charpashe khaj kata uchu-nichu deyal
    # (dure, tai jhapsa). Dui sari: kacher-ta garo, durer-ta halka.
    for (R, mix, uchu) in ((2300, 0.62, 1.0), (1500, 0.40, 0.8)):
        glBegin(GL_QUADS)
        tukra = 90
        for i in range(tukra):
            a1 = 2 * math.pi * i / tukra
            a2 = 2 * math.pi * (i + 1) / tukra
            h1 = (70 + 28 * math.sin(a1 * 7) + 18 * math.sin(a1 * 17 + 1) + 12 * math.sin(a1 * 41)) * uchu
            h2 = (70 + 28 * math.sin(a2 * 7) + 18 * math.sin(a2 * 17 + 1) + 12 * math.sin(a2 * 41)) * uchu
            nich = (0.20 * (1 - mix) + JHAPSA[0] * mix, 0.34 * (1 - mix) + JHAPSA[1] * mix,
                    0.16 * (1 - mix) + JHAPSA[2] * mix)
            upor = rong_gun(nich, 1.08)
            xa, ya = gari_x + math.cos(a1) * R, gari_y + math.sin(a1) * R
            xb, yb = gari_x + math.cos(a2) * R, gari_y + math.sin(a2) * R
            glColor3f(*nich)
            glVertex3f(xa, ya, -2); glVertex3f(xb, yb, -2)
            glColor3f(*upor)
            glVertex3f(xb, yb, h2); glVertex3f(xa, ya, h1)
        glEnd()
    for (dhoron, x, y, e) in GRAM_JINISH:
        if not dekha_jay(y, 1600, 320):
            continue
        if majhe_pore(x, y):
            continue
        bostu_y = y
        if dhoron == "bash":
            bash_jhar(x, y, e)
        elif dhoron == "supari":
            supari_gach(x, y, e)
        elif dhoron == "aam":
            aam_gach(x, y, e)
        elif dhoron == "kola":
            kola_gach(x, y, 0, e)
        elif dhoron == "bari":
            gram_bari(x, y, e[0], e[1])
        elif dhoron == "beda":
            bansher_beda(x, y, e)
        elif dhoron == "goru":
            goru(x, y, e)
        elif dhoron == "khor":
            khorer_gada(x, y, 0)
        elif dhoron == "pukur":
            pukur(x, y, 0, e)
    bostu_y = None
    # kather bidyut khuti
    y = 0.0
    while y < RASTA_LOMBA + 600:
        kx = rasta_kendro(y) + GRAM_HALF + 18
        if dekha_jay(y, 1600, 300) and not majhe_pore(kx, y, 30):
            box(kx, y, 62, 5, 5, 124, (0.42, 0.33, 0.24))
            box(kx, y, 118, 26, 3, 3, (0.38, 0.30, 0.22))
            kx2 = rasta_kendro(y + 260) + GRAM_HALF + 18
            for t in (-9, 9):
                for j in range(4):
                    f1 = j / 4.0
                    f2 = (j + 1) / 4.0
                    xa = kx + (kx2 - kx) * (f1 + f2) / 2
                    jhul = 12 * math.sin(math.pi * (j + 0.5) / 4)
                    bostu_y = y
                    glPushMatrix()
                    glTranslatef(xa + t, y + 260 * (f1 + f2) / 2, 120 - jhul)
                    glRotatef(-math.degrees(math.atan2(kx2 - kx, 260)), 0, 0, 1)
                    box(0, 0, 0, 0.6, 66, 0.6, (0.08, 0.08, 0.08))
                    glPopMatrix()
                    bostu_y = None
        y += 260



# ---------------------------------------------------------------- level onujayi scene
LEVEL_NAM = ["", "Gramer Rasta", "Local Bazaar", "Uttara", "Mirpur", "Mohammadpur",
             "Gulshan Traffic Zone", "Badda and Flyover", "Roadwork Zone", "300 Feet / Purbachal"]


def rasta_aanko():
    if level == 1:
        gram_rasta_aanko()
        gram_chhaya_aanko()
    else:
        shohor_rasta_aanko()


def pash_aanko():
    if level == 1:
        gram_pash_aanko()
    else:
        shohor_pash_aanko()
        shohor_flyover_aanko()


def rasta_seema():
    # gari x-e kotodur jete parbe
    if level == 1:
        k = rasta_kendro(gari_y)
        return k - GRAM_HALF + 24, k + GRAM_HALF - 24
    return -HALF + 28, -DIVIDER - 26


# ---------------------------------------------------------------- chaka
def chaka_aanko(ghurni_shohoj):
    # chaka-r axle local X dike. Ekta lal daag dewa jate ghorar kotha bojha jay.
    glPushMatrix()
    glRotatef(chaka_ghurni, 1, 0, 0)
    glPushMatrix()
    glRotatef(90, 0, 1, 0)
    glTranslatef(0, 0, -5)
    glColor3f(0.08, 0.08, 0.08)
    gluCylinder(get_quadric(), CHAKA_BASHARDHO, CHAKA_BASHARDHO, 10, 18, 1)
    glPopMatrix()
    # rim (holud) duto pashe
    glColor3f(0.95, 0.8, 0.1)
    glPushMatrix()
    glRotatef(90, 0, 1, 0)
    glTranslatef(0, 0, -6)
    gluCylinder(get_quadric(), CHAKA_BASHARDHO - 4, CHAKA_BASHARDHO - 4, 12, 14, 1)
    glPopMatrix()
    # spoke (lal)
    glColor3f(0.9, 0.15, 0.15)
    glPushMatrix()
    glScalef(14, CHAKA_BASHARDHO * 2 - 3, 3)
    glutSolidCube(1)
    glPopMatrix()
    glPushMatrix()
    glRotatef(90, 1, 0, 0)
    glScalef(14, CHAKA_BASHARDHO * 2 - 3, 3)
    glutSolidCube(1)
    glPopMatrix()
    glPopMatrix()


# ---------------------------------------------------------------- gari
# Dhakar battery auto-rickshaw (easy-bike) - "Baper Rasta" style:
# holud pichoner panel-e poster, lal chad, charpashe rongin LED, jhalor
LED_RONG = [(1.0, 0.2, 0.2), (0.2, 1.0, 0.3), (0.2, 0.5, 1.0), (1.0, 0.9, 0.1),
            (1.0, 0.3, 0.9), (0.1, 1.0, 1.0)]


def led_sari(x1, x2, y, z, dhap=6, shuru=0):
    # x1 theke x2 porjonto choto rongin LED bindu (pichon dike mukh kora chaarkona)
    # sob ek glBegin-e, tai taratari chole
    i = shuru
    x = x1
    glBegin(GL_QUADS)
    while x <= x2 + 0.1:
        glColor3f(*LED_RONG[i % len(LED_RONG)])
        glVertex3f(x - 1.5, y, z - 1.5); glVertex3f(x + 1.5, y, z - 1.5)
        glVertex3f(x + 1.5, y, z + 1.5); glVertex3f(x - 1.5, y, z + 1.5)
        x += dhap
        i += 1
    glEnd()


def led_khara(x, y, z1, z2, dhap=6, shuru=0):
    i = shuru
    z = z1
    glBegin(GL_QUADS)
    while z <= z2 + 0.1:
        glColor3f(*LED_RONG[i % len(LED_RONG)])
        glVertex3f(x - 1.5, y, z - 1.5); glVertex3f(x + 1.5, y, z - 1.5)
        glVertex3f(x + 1.5, y, z + 1.5); glVertex3f(x - 1.5, y, z + 1.5)
        z += dhap
        i += 1
    glEnd()


def rickshaw_aanko():
    glPushMatrix()
    # kancha rastay jhakuni: goti onujayi upor-niche + ektu dol khay
    jhakuni = 0.0
    dol = 0.0
    if level == 1 and gari_goti > 5:
        jor = min(1.0, gari_goti / 250.0)
        jhakuni = (math.sin(gari_y * 0.11) + 0.5 * math.sin(gari_y * 0.37)) * 1.8 * jor
        dol = math.sin(gari_y * 0.07) * 2.5 * jor
    glTranslatef(gari_x, gari_y, CHAKA_BASHARDHO + jhakuni)
    glRotatef(gari_dik, 0, 0, 1)
    glRotatef(dol, 0, 1, 0)

    pichon = -46          # pichoner panel-er y

    # ---- niche chhaya (rod bam theke, tai ektu dane sore)
    quad_aanko(-26, -52, 32, 60, -CHAKA_BASHARDHO + 1.6, rong_gun(PITCH_RONG, 0.55))

    # ---- niche chassis + pa-rakhar jayga
    box(0, -10, 4, 44, 80, 5, (0.15, 0.15, 0.17))
    box(0, 30, 6, 22, 30, 4, (0.85, 0.12, 0.12))

    # ---- jatri bosar box (pichoner ongsho)
    box(0, -22, 26, 50, 48, 36, (0.95, 0.75, 0.10))       # holud dhar
    box(-25.5, -22, 26, 1, 40, 22, (0.85, 0.15, 0.15))    # bam pash lal dag
    box(25.5, -22, 26, 1, 40, 22, (0.85, 0.15, 0.15))     # dan pash lal dag
    box(0, -12, 46, 46, 22, 5, (0.25, 0.45, 0.85))        # nil seat-er gadi
    box(0, -30, 58, 46, 6, 24, (0.25, 0.45, 0.85))        # heln dewar jayga

    # ---- pichoner sajano panel (rastar dike mukh kore)
    box(0, pichon, 40, 52, 2, 64, (1.0, 0.82, 0.10))      # holud board
    box(0, pichon - 1.2, 66, 48, 1, 9, (0.85, 0.10, 0.15)) # upore lal patti
    box(0, pichon - 1.2, 66, 30, 1.2, 4, (1.0, 1.0, 1.0))  # "baper rasta" lekhar jayga
    # poster: duita mukh + majhe lal "dil"
    box(0, pichon - 1.2, 47, 40, 1, 20, (0.98, 0.92, 0.75))
    golok(-11, pichon - 2.5, 48, 5.5, (0.80, 0.55, 0.35))
    box(-11, pichon - 3, 53, 10, 1, 3, (0.1, 0.1, 0.1))   # chul
    golok(11, pichon - 2.5, 48, 5.5, (0.85, 0.62, 0.42))
    box(11, pichon - 3, 53, 12, 1, 4, (0.1, 0.1, 0.1))
    golok(0, pichon - 2.5, 47, 2.8, (0.9, 0.1, 0.15))
    # niche "superhit" lal-sobuj patti
    box(0, pichon - 1.2, 30, 48, 1, 8, (0.85, 0.12, 0.15))
    box(0, pichon - 1.5, 30, 34, 1, 3, (1.0, 0.95, 0.4))
    box(0, pichon - 1.2, 21, 48, 1, 6, (0.10, 0.60, 0.30))
    # pichoner light + number plate
    box(-19, pichon - 1.5, 14, 8, 1.5, 5, (1.0, 0.1, 0.1))
    box(19, pichon - 1.5, 14, 8, 1.5, 5, (1.0, 0.1, 0.1))
    box(0, pichon - 1.5, 13, 18, 1.5, 6, (0.95, 0.95, 0.95))
    # panel-er charpashe LED
    led_sari(-24, 24, pichon - 2, 73)
    led_sari(-24, 24, pichon - 2, 9, shuru=3)
    led_khara(-26, pichon - 2, 10, 72)
    led_khara(26, pichon - 2, 10, 72, shuru=2)

    # ---- chad-er khuti (4 ta) + samner kach-er frame
    for sx in (-24, 24):
        box(sx, pichon + 2, 60, 2.5, 2.5, 40, (0.2, 0.2, 0.22))
        box(sx, 22, 54, 2.5, 2.5, 52, (0.2, 0.2, 0.22))
    box(0, 24, 58, 40, 1, 26, (0.70, 0.88, 0.95))         # windshield

    # ---- lal chad + jhalor
    box(0, -11, 81, 56, 74, 4, (0.85, 0.10, 0.12))
    box(0, -11, 84, 44, 60, 3, (0.95, 0.30, 0.20))
    # jhalor: chader charpashe jhule thaka rongin patti (ek glBegin-e)
    jhalor_rong = [(1.0, 0.85, 0.1), (0.1, 0.8, 0.3), (1.0, 1.0, 1.0), (0.2, 0.5, 1.0)]
    glBegin(GL_QUADS)
    i = 0
    x = -26
    while x <= 26:
        glColor3f(*jhalor_rong[i % 4])                        # pichoner jhalor
        glVertex3f(x - 1.5, pichon - 2, 72.5); glVertex3f(x + 1.5, pichon - 2, 72.5)
        glVertex3f(x + 1.5, pichon - 2, 79.5); glVertex3f(x - 1.5, pichon - 2, 79.5)
        glColor3f(*jhalor_rong[(i + 1) % 4])                  # samner jhalor
        glVertex3f(x - 1.5, 25, 72.5); glVertex3f(x + 1.5, 25, 72.5)
        glVertex3f(x + 1.5, 25, 79.5); glVertex3f(x - 1.5, 25, 79.5)
        x += 5
        i += 1
    y = pichon
    while y <= 25:
        for (sx, j) in ((-28, 0), (28, 2)):                  # dui pasher jhalor
            glColor3f(*jhalor_rong[(i + j) % 4])
            glVertex3f(sx, y - 1.5, 72.5); glVertex3f(sx, y + 1.5, 72.5)
            glVertex3f(sx, y + 1.5, 79.5); glVertex3f(sx, y - 1.5, 79.5)
        y += 6
        i += 1
    glEnd()

    # ---- chalok (rider), samne bose ache (chalok-er chokh camera-te dekhai na)
    if not (camera_dhoron == 1 and pichone_baki <= 0):
        box(0, 14, 40, 16, 12, 8, (0.15, 0.15, 0.6))           # lungi/pa
        box(0, 12, 54, 16, 10, 20, (0.95, 0.95, 0.92))          # sada genji
        golok(0, 12, 70, 7, (0.55, 0.36, 0.22))                 # matha
        box(0, 12, 76, 13, 13, 3, (0.1, 0.1, 0.1))              # chul

    # ---- samner nak (front nose) + headlight
    box(0, 40, 20, 20, 22, 20, (0.85, 0.12, 0.12))
    box(0, 51, 26, 14, 1, 6, (0.95, 0.8, 0.1))
    golok(0, 52, 34, 4.5, (1.0, 1.0, 0.75))

    # ---- pichoner dui chaka
    for sx in (-27, 27):
        glPushMatrix()
        glTranslatef(sx, -32, 0)
        chaka_aanko(0)
        glPopMatrix()

    # ---- samner chaka + handlebar (ek sathe ghure)
    glPushMatrix()
    glTranslatef(0, 50, 0)
    glRotatef(gari_ghurni, 0, 0, 1)
    chaka_aanko(0)
    box(0, -4, 24, 3, 3, 30, (0.75, 0.75, 0.8))
    box(0, -10, 44, 34, 3, 3, (0.15, 0.15, 0.15))
    glPopMatrix()

    glPopMatrix()


# ================================================================ [SHUVO]
# feature 4: Moving Traffic and Wrong-Way Rickshaws
# feature 5: Traffic Signal, Police Chase, Dumping Yard
# feature 6: Pedestrian Collision and Crowd Chase
def traffic_update(dt):
    pass


def traffic_aanko():
    pass


def signal_update(dt):
    pass


def signal_aanko():
    pass


def pedestrian_update(dt):
    pass


def pedestrian_aanko():
    pass


# ================================================================ [EMON]
# feature 1: Driving and Steering (ei file-er driving ta shudhu test-er jonno)
# feature 2: Roadside Charging Sequence
# feature 3: Takeoff, Flight, Landing


# ================================================================ [NOWRIN]
# feature 7: Level Transitions and Roadwork Diversion
# feature 8: Vehicle Collision Response and Rollover
# feature 9: Power-Line Hazards and Electrical Crash Animation


# ================================================================ KHELAR KATHAMO
# obostha: "shuru" (title), "khela", "thama" (pause), "level_shesh", "khela_shesh", "jitse"
GATE_Y = 2800            # ei porjonto gele level shesh (gate)
SHURU_TAKA = 500
obostha = "shuru"
lifespan = 100.0         # protita level-e 100% theke shuru
dhakka = 0               # sadharon dhakka-r shonkha (10 ta hole khela shesh)
taka = SHURU_TAKA        # khelar bhitorer taka
khoti = 0                # "jatiyo khoti" - dhakka diye koto taka-r khoti korle
level_somoy = 0.0        # ei level-e koto second laglo
khobor = ""              # porda-r majhe choto khobor
khobor_baki = 0.0
shesh_karon = ""         # keno khela shesh holo
kapuni_baki = 0.0        # porda kapbe (screen shake) aro koto second
auto_chalano = False     # cheat: X chaple rickshaw nije chole


def khobor_dao(lekha, somoy=2.5):
    global khobor, khobor_baki
    khobor = lekha
    khobor_baki = somoy


def level_shuru(n):
    # notun level: rickshaw shuru-te, lifespan 100%
    global level, gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, camera_dik
    global lifespan, dhakka, level_somoy, obostha, gas_baki, brake_baki, ghuri_baki
    level = n
    gari_y = 300.0
    if level == 1:
        gari_x = rasta_kendro(gari_y)
    else:
        gari_x = -HALF / 2 - DIVIDER / 2
    gari_dik = 0.0
    camera_dik = 0.0
    gari_goti = 0.0
    gari_ghurni = 0.0
    gas_baki = brake_baki = ghuri_baki = 0.0
    lifespan = 100.0
    dhakka = 0
    level_somoy = 0.0
    obostha = "khela"
    khobor_dao("Level %d: %s" % (level, LEVEL_NAM[level]), 3.0)


def abar_shuru():
    # R chaple puro khela notun kore
    global taka, khoti, auto_chalano
    taka = SHURU_TAKA
    khoti = 0
    auto_chalano = False
    level_shuru(1)


def dhakka_khelo(koto, karon, khotir_taka=0):
    # onno feature-gulo (traffic, pothchari...) dhakka lagle eta dakbe
    global lifespan, dhakka, khoti, kapuni_baki
    lifespan = max(0.0, lifespan - koto)
    dhakka += 1
    khoti += khotir_taka
    kapuni_baki = 0.4
    khobor_dao("Dhakka! %s  (%d/10)" % (karon, dhakka))
    if dhakka >= 10 or lifespan <= 0:
        khela_shesh("10 ta dhakka / Lifespan shesh")


def khela_shesh(karon):
    global obostha, shesh_karon, kapuni_baki
    obostha = "khela_shesh"
    shesh_karon = karon
    kapuni_baki = 0.6


def gate_x():
    return rasta_kendro(GATE_Y) if level == 1 else -HALF / 2


def gate_aanko():
    # level-er shesh-e torun (shajano gate): bansher khuti, lal-sobuj banner, gada ful-er mala
    if not dekha_jay(GATE_Y, 2600, 300):
        return
    k = gate_x()
    adh = (GRAM_HALF if level == 1 else HALF / 2) + 22
    y = GATE_Y
    for s in (-1, 1):
        x = k + s * adh
        z = 0
        i = 0
        while z < 150:
            box(x, y, z + 7, 8, 8, 14, (0.85, 0.12, 0.15) if i % 2 == 0 else (0.98, 0.80, 0.10))
            z += 14
            i += 1
    box(k, y, 150, adh * 2 + 30, 6, 34, (0.10, 0.55, 0.28))          # sobuj banner
    box(k, y - 3.5, 150, adh * 2 + 10, 1, 24, (0.85, 0.12, 0.15))    # lal majhe
    box(k, y - 4.2, 150, adh * 1.3, 1, 8, (0.98, 0.95, 0.85))        # lekhar patti
    # gada ful-er mala (jhule ache)
    n = 14
    for i in range(n + 1):
        f = i / float(n)
        x = k - adh + 2 * adh * f
        jhul = 18 * math.sin(math.pi * f)
        golok(x, y - 5, 130 - jhul, 3.5, (1.0, 0.55, 0.05) if i % 2 else (1.0, 0.80, 0.10))
    # rastay sada-kalo shesh dag
    adh_r = adh - 22
    glBegin(GL_QUADS)
    for j in range(int(adh_r * 2 / 12)):
        x1 = k - adh_r + j * 12
        for r in range(2):
            rong = (0.95, 0.95, 0.95) if (j + r) % 2 == 0 else (0.08, 0.08, 0.08)
            quad_v(x1, y - 12 + r * 12, x1 + 12, y + r * 12, 1.6, rong)
    glEnd()


# ---------------------------------------------------------------- update
def auto_chalao(dt):
    # cheat (X): rasta-r majh dhore nije chalay
    global gari_goti, gari_ghurni
    samne = 140.0
    if level == 1:
        lokkho_x = rasta_kendro(gari_y + samne)
    else:
        lokkho_x = -HALF / 2 - DIVIDER / 2
    chai_dik = -math.degrees(math.atan2(lokkho_x - gari_x, samne))
    bhul = chai_dik - gari_dik
    lokkho = max(-GARI_GHURNI_MAX, min(GARI_GHURNI_MAX, bhul * 2.5))
    gari_ghurni += (lokkho - gari_ghurni) * min(1.0, 5 * dt)
    chai_goti = 230.0
    if gari_goti < chai_goti:
        gari_goti = min(chai_goti, gari_goti + GARI_TWARON * dt)


def gari_update(dt):
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, chaka_ghurni
    global gas_baki, brake_baki, ghuri_baki

    sorbochcho = GARI_MAX_GOTI * (0.7 if level == 1 else 1.0)   # kancha rastay kom goti
    if gas_baki > 0:
        gari_goti = min(sorbochcho, gari_goti + GARI_TWARON * dt)
        gas_baki -= dt
    elif brake_baki > 0:
        gari_goti = max(0.0, gari_goti - GARI_BRAKE * dt)
        brake_baki -= dt
    else:
        # W chhere dileo goti thake (cruise), shudhu khub dhire kome
        gari_goti = max(0.0, gari_goti - GARI_GHARSHON * dt)
    if gari_goti > sorbochcho:
        gari_goti = max(sorbochcho, gari_goti - GARI_BRAKE * dt)

    if auto_chalano:
        auto_chalao(dt)
    # samner chaka: A/D dhore thakle mosrin bhabe ghore, chhere dile mosrin bhabe majhe ashe
    elif ghuri_baki > 0:
        lokkho = ghuri_dik * GARI_GHURNI_MAX
        if gari_ghurni < lokkho:
            gari_ghurni = min(lokkho, gari_ghurni + GARI_GHURNI_GOTI * dt)
        else:
            gari_ghurni = max(lokkho, gari_ghurni - GARI_GHURNI_GOTI * dt)
        ghuri_baki -= dt
    elif gari_ghurni > 0:
        gari_ghurni = max(0.0, gari_ghurni - GARI_GHURNI_FERA * dt)
    elif gari_ghurni < 0:
        gari_ghurni = min(0.0, gari_ghurni + GARI_GHURNI_FERA * dt)

    # ghurni onujayi gari-r dik bodlay (goti kom hole kom ghurbe)
    ghurar_shokti = min(1.0, gari_goti / 70.0)
    gari_dik += gari_ghurni * 1.4 * ghurar_shokti * dt

    dx, dy = samner_dik(gari_dik)
    gari_x += dx * gari_goti * dt
    gari_y += dy * gari_goti * dt

    # rasta-r bhitore rakha
    bam_seema, dan_seema = rasta_seema()
    gari_x = max(bam_seema, min(dan_seema, gari_x))
    gari_y = max(20.0, min(RASTA_LOMBA - 20.0, gari_y))

    # chaka ghure
    chaka_ghurni += (gari_goti * dt / CHAKA_BASHARDHO) * 57.2958


def idle():
    global ager_somoy, camera_dik, fps, fps_gona, fps_shuru, DEKHA
    global obostha, level_somoy, khobor_baki, kapuni_baki, pichone_baki
    ekhon = time.time()
    if ager_somoy is None:
        ager_somoy = ekhon
        fps_shuru = ekhon
    dt = min(0.05, ekhon - ager_somoy)
    ager_somoy = ekhon

    # FPS mapa; dhir PC hole kom dur porjonto aanka (DEKHA komao), druto hole barao
    fps_gona += 1
    if ekhon - fps_shuru >= 1.0:
        fps = fps_gona / (ekhon - fps_shuru)
        fps_gona = 0
        fps_shuru = ekhon
        if fps < 32 and DEKHA > 700:
            DEKHA -= 150
        elif fps > 50 and DEKHA < 1600:
            DEKHA += 100

    khobor_baki = max(0.0, khobor_baki - dt)
    kapuni_baki = max(0.0, kapuni_baki - dt)
    pichone_baki = max(0.0, pichone_baki - dt)
    camera_update(dt)

    if obostha == "khela":
        level_somoy += dt
        gari_update(dt)
        traffic_update(dt)
        signal_update(dt)
        pedestrian_update(dt)
        # gate paar holo -> level shesh
        if gari_y >= GATE_Y:
            obostha = "jitse" if level >= 9 else "level_shesh"
    glutPostRedisplay()


# ---------------------------------------------------------------- input
def chap_somoy(nam):
    # ei key ki repeat hocche (chepe dhora) naki prothom chap? sei onujayi koto shomoy
    ekhon = time.time()
    ager = shesh_chap.get(nam, 0.0)
    shesh_chap[nam] = ekhon
    if ekhon - ager < 0.15:
        return CHAP_REPEAT
    return CHAP_PROTHOM


def keyboard_listener(key, x, y):
    global gas_baki, brake_baki, ghuri_baki, ghuri_dik, obostha
    global camera_dhoron, pichone_baki, auto_chalano

    if key in (b'r', b'R'):
        abar_shuru()
        return
    if key == b'\r':
        if obostha == "shuru":
            level_shuru(1)
        elif obostha == "level_shesh":
            level_shuru(level + 1)
        elif obostha in ("khela_shesh", "jitse"):
            abar_shuru()
        return
    if key in (b'p', b'P'):
        if obostha == "khela":
            obostha = "thama"
        elif obostha == "thama":
            obostha = "khela"
        return
    if key in (b'c', b'C'):
        camera_dhoron = (camera_dhoron + 1) % len(CAMERA_DHORON)
        khobor_dao("Camera: " + CAMERA_DHORON[camera_dhoron][4], 1.5)
        return
    if key in (b'v', b'V'):
        pichone_baki = chap_somoy("v")
        return
    if obostha != "khela":
        return

    if key in (b'x', b'X'):
        auto_chalano = not auto_chalano
        khobor_dao("Cheat: auto chalano " + ("CHALU" if auto_chalano else "BONDHO"), 2.0)
    elif key in (b'w', b'W'):
        gas_baki = chap_somoy("w")
        brake_baki = 0.0
    elif key in (b's', b'S'):
        brake_baki = chap_somoy("s")
        gas_baki = 0.0
    elif key in (b'a', b'A'):
        ghuri_baki = chap_somoy("a")
        ghuri_dik = 1
    elif key in (b'd', b'D'):
        ghuri_baki = chap_somoy("d")
        ghuri_dik = -1


def special_key_listener(key, x, y):
    if key == GLUT_KEY_UP:
        keyboard_listener(b'w', x, y)
    elif key == GLUT_KEY_DOWN:
        keyboard_listener(b's', x, y)
    elif key == GLUT_KEY_LEFT:
        keyboard_listener(b'a', x, y)
    elif key == GLUT_KEY_RIGHT:
        keyboard_listener(b'd', x, y)


def mouse_listener(button, state, x, y):
    pass


# ---------------------------------------------------------------- camera
# (pichone koto dur, koto uchu, koto samne takabe, takanor uchchota, nam)
CAMERA_DHORON = [(290, 135, 320, 30, "Pichon theke"),
                 (-30, 78, 400, 45, "Chalok-er chokh"),
                 (20, 70, 400, 40, "Jatri-r seat theke"),
                 (120, 520, 120, 0, "Upor theke")]
PICHONE_DEKHA = (-230, 110, -200, 30)      # V chepe dhorle
camera_dhoron = 0
pichone_baki = 0.0
cam_maan = [290.0, 135.0, 320.0, 30.0]     # ekhonkar camera-r maan (mosrin bodlay)


def camera_update(dt):
    global camera_dik
    # camera-r kon gari-r kon-er dike mosrin bhabe jay
    camera_dik += (gari_dik - camera_dik) * min(1.0, 6.0 * dt)
    lokkho = PICHONE_DEKHA if pichone_baki > 0 else CAMERA_DHORON[camera_dhoron]
    for i in range(4):
        cam_maan[i] += (lokkho[i] - cam_maan[i]) * min(1.0, 7.0 * dt)


def camera_thik_koro():
    global cam_x, cam_y
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, JANALA_W / JANALA_H, 1, 7000)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # bhetorer camera (chalok/jatri) hole gari-r ashol dik, nahole mosrin dik
    kon = gari_dik if camera_dhoron in (1, 2) and pichone_baki <= 0 else camera_dik
    dx, dy = samner_dik(kon)
    pichon, uchu, samne, takano_z = cam_maan
    ex = gari_x - dx * pichon
    ey = gari_y - dy * pichon
    ez = uchu
    if kapuni_baki > 0:
        # dhakka lagle porda kape
        jor = 6.0 * kapuni_baki
        ex += random.uniform(-jor, jor)
        ez += random.uniform(-jor, jor)
    cam_x, cam_y = ex, ey
    tx = gari_x + dx * samne
    ty = gari_y + dy * samne
    gluLookAt(ex, ey, ez, tx, ty, takano_z, 0, 0, 1)


# ---------------------------------------------------------------- HUD (2D)
def hud_shuru():
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, JANALA_W, 0, JANALA_H)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()


def hud_shesh():
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


def chhobi2d(x1, y1, x2, y2, rong, z=-0.5):
    # 2D chaarkona (z=-0.5 -> 3D drishyer samne, kintu lekhar pichone)
    glColor3f(*rong)
    glBegin(GL_QUADS)
    glVertex3f(x1, y1, z)
    glVertex3f(x2, y1, z)
    glVertex3f(x2, y2, z)
    glVertex3f(x1, y2, z)
    glEnd()


def lekha(x, y, text, rong=(1, 1, 1), font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(*rong)
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))


def bar(x, y, w, h, bhag, rong, nam):
    chhobi2d(x - 2, y - 2, x + w + 2, y + h + 2, (0.05, 0.05, 0.05))
    chhobi2d(x, y, x + w, y + h, (0.25, 0.25, 0.25), -0.45)
    chhobi2d(x, y, x + w * max(0.0, min(1.0, bhag)), y + h, rong, -0.4)
    lekha(x, y + h + 6, nam, (1, 1, 1), GLUT_BITMAP_HELVETICA_12)


def porda(lines, rong=(0.08, 0.10, 0.14)):
    # majhkhane boro panel
    w, h = 520, 40 + 30 * len(lines)
    x1 = (JANALA_W - w) / 2
    y1 = (JANALA_H - h) / 2
    chhobi2d(x1 - 4, y1 - 4, x1 + w + 4, y1 + h + 4, (0.98, 0.78, 0.12))
    chhobi2d(x1, y1, x1 + w, y1 + h, rong, -0.45)
    y = y1 + h - 40
    for (text, r, font) in lines:
        lekha(x1 + 30, y, text, r, font)
        y -= 30


def hud_aanko():
    hud_shuru()
    H, W = JANALA_H, JANALA_W
    boro = GLUT_BITMAP_HELVETICA_18
    choto = GLUT_BITMAP_HELVETICA_12
    holud = (1.0, 0.85, 0.2)
    if obostha == "shuru":
        porda([("TESLA CHAALAI", holud, GLUT_BITMAP_TIMES_ROMAN_24),
               ("Apnar shontan-ke Tesla din: no license, no brake!", (1, 1, 1), choto),
               ("W / Up : jore      S / Down : brake      A D / < > : ghoro", (0.9, 0.9, 0.9), choto),
               ("C : camera bodlao    V : pichone dekho    P : thamao", (0.9, 0.9, 0.9), choto),
               ("X : cheat (auto)     R : abar shuru", (0.9, 0.9, 0.9), choto),
               ("Enter chepe rastay namun", holud, boro)])
    else:
        # upore baame: level, goti, somoy
        chhobi2d(0, H - 92, 330, H, (0.06, 0.07, 0.09))
        lekha(12, H - 26, "Level %d: %s" % (level, LEVEL_NAM[level]), holud, boro)
        lekha(12, H - 50, "Goti: %d km/h   Somoy: %d s" % (int(gari_goti / 6), int(level_somoy)), (1, 1, 1), choto)
        lekha(12, H - 70, "Taka: %d   Jatiyo khoti: %d" % (taka, khoti), (1, 1, 1), choto)
        lekha(12, H - 88, "Dhakka: %d / 10" % dhakka, (1, 0.6, 0.6) if dhakka >= 7 else (1, 1, 1), choto)
        # upore dane: lifespan + doorotto
        lr = (0.2, 0.85, 0.3) if lifespan > 50 else ((0.95, 0.75, 0.1) if lifespan > 25 else (0.95, 0.2, 0.15))
        bar(W - 230, H - 40, 210, 14, lifespan / 100.0, lr, "Lifespan %d%%" % int(lifespan))
        bar(W - 230, H - 82, 210, 14, (gari_y - 300) / (GATE_Y - 300), (0.25, 0.6, 0.95),
            "Gontobbo: %d m baki" % max(0, int((GATE_Y - gari_y) / 4)))
        lekha(W - 70, 12, "FPS %d" % int(fps), (0.8, 0.8, 0.8), choto)
        lekha(12, 12, "Camera: %s  (C)" % CAMERA_DHORON[camera_dhoron][4], (0.85, 0.85, 0.85), choto)
        if auto_chalano:
            lekha(W / 2 - 60, 12, "CHEAT: AUTO", (1, 0.4, 0.4), choto)
        if khobor_baki > 0:
            w = 9 * len(khobor) + 40
            chhobi2d(W / 2 - w / 2, H - 140, W / 2 + w / 2, H - 108, (0.06, 0.07, 0.09))
            lekha(W / 2 - w / 2 + 20, H - 130, khobor, holud, boro)
        if obostha == "thama":
            porda([("THAMANO ACHE", holud, GLUT_BITMAP_TIMES_ROMAN_24),
                   ("P chepe abar cholun", (1, 1, 1), boro)])
        elif obostha == "level_shesh":
            porda([("LEVEL %d SHESH!" % level, (0.4, 1.0, 0.5), GLUT_BITMAP_TIMES_ROMAN_24),
                   ("%s periye gelen" % LEVEL_NAM[level], (1, 1, 1), boro),
                   ("Somoy: %d s    Dhakka: %d    Lifespan: %d%%" % (int(level_somoy), dhakka, int(lifespan)), (1, 1, 1), choto),
                   ("Porer level: %s" % LEVEL_NAM[min(9, level + 1)], holud, boro),
                   ("Enter chepe egiye jan", holud, boro)])
        elif obostha == "khela_shesh":
            porda([("GAME OVER", (1.0, 0.35, 0.3), GLUT_BITMAP_TIMES_ROMAN_24),
                   (shesh_karon, (1, 1, 1), boro),
                   ("Level %d    Jatiyo khoti: %d taka" % (level, khoti), (1, 1, 1), choto),
                   ("R chepe abar shuru korun", holud, boro)], (0.16, 0.05, 0.05))
        elif obostha == "jitse":
            porda([("APNI JITE GECHEN!", (0.4, 1.0, 0.5), GLUT_BITMAP_TIMES_ROMAN_24),
                   ("Purbachal porjonto Tesla chaliye felechen", (1, 1, 1), boro),
                   ("Jatiyo khoti: %d taka" % khoti, (1, 1, 1), choto),
                   ("R chepe abar khelun", holud, boro)])
    hud_shesh()


# ---------------------------------------------------------------- display
def show_screen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, JANALA_W, JANALA_H)

    camera_thik_koro()

    akash_aanko()
    rasta_aanko()
    pash_aanko()
    gate_aanko()
    traffic_aanko()
    signal_aanko()
    pedestrian_aanko()
    rickshaw_aanko()

    hud_aanko()
    glutSwapBuffers()


# ---------------------------------------------------------------- main
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(JANALA_W, JANALA_H)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"Tesla Chaalai")
    # Lab template-e GL_DEPTH_TEST thakle ei line lagbe na; na thakle rakho
    glEnable(GL_DEPTH_TEST)

    glutDisplayFunc(show_screen)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)
    glutIdleFunc(idle)

    glutMainLoop()


if __name__ == "__main__":
    main()
