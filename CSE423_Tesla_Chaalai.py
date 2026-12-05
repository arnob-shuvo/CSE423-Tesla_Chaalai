# CSE423 Lab Project: Tesla Chaalai (Section 08, Group 9)
# Step 1: base - Level 1 gramer rasta, chalano jay emon auto-rickshaw
# Step 2: [SHUVO] feature 4 - cholonto traffic + ulta dike asha rickshaw (dhakka lage)
# Step 3: [SHUVO] feature 5 - signal, police chase, dumping yard; feature 6 - pothchari + jonotar tara
# Step 4: [EMON] feature 1-3 - battery/horn, charging, ura; [NOWRIN] feature 7-9 - level porda/rastar kaj,
#         dhakka/ulte jaoa, bidyut-er tar + shock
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
#   E            : charging station-e charge shuru / bondho
#   F            : ura (takeoff) / abar chaple landing
#   H            : horn
#
# File-er bhitore sections alada kora ache jate teen jon-er kaj mix na hoy:
#   [SHUVO]  feature 4, 5, 6
#   [EMON]   feature 1, 2, 3
#   [NOWRIN] feature 7, 8, 9

import OpenGL
# PyOpenGL protita command-er por error check kore -> Python-e onek dhir.
# Eta bondho korle khela onek mosrin chole (eta kono OpenGL function na, shudhu setting).
OpenGL.ERROR_CHECKING = False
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


ek_sathe = False         # True hole box() nije glBegin/glEnd kore na (onek box ek glBegin-e)
ek_pash = False          # True hole shudhu camera-r dike-r pash aanka hoy (drishyer jinish)


def box_shuru():
    global ek_sathe
    ek_sathe = True
    glBegin(GL_QUADS)


def box_shesh():
    global ek_sathe
    ek_sathe = False
    glEnd()


def box(x, y, z, sx, sy, sz, rong, shob=False):
    # (x,y,z) kendro, (sx,sy,sz) size; alo-chhaya shoho.
    # Camera shob somoy pichon-upor theke dekhe, tai samner (+y) ar nicher mukh
    # dekha jay na -> shob=False hole oi duita aanka hoy na (khela taratari chole).
    # ek_pash=True hole dui pasher moddhe shudhu camera-r dike-r pash-ta aanka hoy.
    rong = dhuli(rong, y)
    r0, r1, r2 = rong
    hx, hy, hz = sx / 2.0, sy / 2.0, sz / 2.0
    x1, x2, y1, y2, z1, z2 = x - hx, x + hx, y - hy, y + hy, z - hz, z + hz
    if not ek_sathe:
        glBegin(GL_QUADS)
    # upor
    glColor3f(r0, r1, r2)
    glVertex3f(x1, y1, z2); glVertex3f(x2, y1, z2); glVertex3f(x2, y2, z2); glVertex3f(x1, y2, z2)
    if shob or not ek_pash or cam_x > x:
        # +x (dan pash)
        glColor3f(r0 * 0.62, r1 * 0.62, r2 * 0.62)
        glVertex3f(x2, y1, z1); glVertex3f(x2, y2, z1); glVertex3f(x2, y2, z2); glVertex3f(x2, y1, z2)
    if shob or not ek_pash or cam_x < x:
        # -x (bam pash, rodh porche)
        glColor3f(r0 * 0.80, r1 * 0.80, r2 * 0.80)
        glVertex3f(x1, y1, z1); glVertex3f(x1, y1, z2); glVertex3f(x1, y2, z2); glVertex3f(x1, y2, z1)
    # -y (pichon, camera-r dike)
    glColor3f(r0 * 0.92, r1 * 0.92, r2 * 0.92)
    glVertex3f(x1, y1, z1); glVertex3f(x2, y1, z1); glVertex3f(x2, y1, z2); glVertex3f(x1, y1, z2)
    if shob:
        # +y (samne)
        glColor3f(r0 * 0.70, r1 * 0.70, r2 * 0.70)
        glVertex3f(x1, y2, z1); glVertex3f(x1, y2, z2); glVertex3f(x2, y2, z2); glVertex3f(x2, y2, z1)
        # nich
        glColor3f(r0 * 0.45, r1 * 0.45, r2 * 0.45)
        glVertex3f(x1, y1, z1); glVertex3f(x1, y2, z1); glVertex3f(x2, y2, z1); glVertex3f(x2, y1, z1)
    if not ek_sathe:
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
    for i in range(6):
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
    tukra = 16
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
    tile_y, tile_x = 260, 300
    glBegin(GL_QUADS)
    for sari in range(int(math.floor(shuru / tile_y)), int(math.ceil((gari_y + DEKHA + 300) / tile_y))):
        y1 = sari * tile_y
        k = rasta_kendro(y1 + tile_y / 2)
        for kolam in range(-3, 3):
            if kolam >= 0:
                x1 = k + 220 + kolam * tile_x
            else:
                x1 = k - 220 + kolam * tile_x
            rong = GRAM_KHET.get((sari % 70 - 10, kolam), (0.8, 0.7, 0.3))
            quad_v(x1, y1, x1 + tile_x, y1 + tile_y, 0, (0.48, 0.40, 0.26))
            quad_v(x1 + 6, y1 + 6, x1 + tile_x - 6, y1 + tile_y - 6, 0.3, rong)
            if kolam in (-1, 0) and -200 < y1 - gari_y < 450:
                yy = y1 + 14
                while yy < y1 + tile_y - 10:
                    quad_v(x1 + 10, yy, x1 + tile_x - 10, yy + 4, 0.5, rong_gun(rong, 0.84))
                    yy += 22
    glEnd()

    # rasta: 30 unit-er tukra, protita tukra rasta_kendro onujayi sore jay
    tukra = 30
    y = math.floor(shuru / tukra) * tukra
    glBegin(GL_QUADS)
    while y < shesh:
        k1 = rasta_kendro(y)
        k2 = rasta_kendro(y + tukra)
        kache = y < gari_y + min(700, DEKHA * 0.7)
        ita_kache = gari_y - 220 < y < gari_y + 320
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
        n = int(y / 30)
        h = (n * 2654435761) % 1000
        if kache:
            if ita and ita_kache:
                # ita: protita sarir majhe mortar-er dag, ar kichu ita halka/garo
                # (mul rong-i itar rong, tai shob ita aanka lage na -> kom command)
                for sari in range(3):
                    yy = y + sari * 10
                    kk = k1 + (k2 - k1) * (sari * 10 / tukra)
                    quad_v(kk - GRAM_HALF, yy, kk + GRAM_HALF, yy + 1.2, 1.15, (0.52, 0.40, 0.32))
                    sor = 11 if (n * 3 + sari) % 2 else 0
                    for j in range(5):
                        hh = (h + sari * 31 + j * 17) % 100
                        if hh % 3:
                            continue
                        x = -GRAM_HALF + sor + j * 22
                        if hh < 12:
                            rr = (0.45, 0.33, 0.22)          # ita uthe geche
                        else:
                            rr = rong_gun(GRAM_ITA, 0.84 if hh % 2 else 1.12)
                        quad_v(kk + x + 1, yy + 2, kk + x + 21, yy + 9.5, 1.2, rr)
            elif not ita:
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
        # kache 30, dure 90 unit-er tukra (dure kom quad)
        tukra = 30 if y < gari_y + 700 else 90
    glEnd()


def gol_chhaya(x, y, r, z, rong):
    # matite gol-moto chhaya (8 kona). glBegin-er bhitore dakte hoy.
    glColor3f(*dhuli(rong, y))
    for i in range(0, 8, 2):
        a = [math.radians(45 * (i + j)) for j in range(3)]
        glVertex3f(x, y, z)
        glVertex3f(x + math.cos(a[0]) * r, y + math.sin(a[0]) * r * 0.8, z)
        glVertex3f(x + math.cos(a[1]) * r, y + math.sin(a[1]) * r * 0.8, z)
        glVertex3f(x + math.cos(a[2]) * r, y + math.sin(a[2]) * r * 0.8, z)


def gram_chhaya_aanko():
    # rod bam-upor theke: chhaya dan dike sore pore. Rastar upor pora chhaya
    # rastar-i garo rong (alo-chhaya chhop chhop).
    glBegin(GL_QUADS)
    for (dhoron, x, y, e) in GRAM_JINISH:
        if not dekha_jay(y, 1000, 320):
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
    glEnd()


def gram_matir_rong_aanko():
    # rastar dui pasher ghash-mati: per-vertex rong, tai alo-chhaya mosrin bodlay
    tile = 150
    y0 = math.floor((gari_y - 400) / tile) * tile
    glBegin(GL_QUADS)
    y = y0
    while y < gari_y + DEKHA:
        k1 = rasta_kendro(y)
        k2 = rasta_kendro(y + tile)
        for c in range(-2, 2):
            xa = c * 110
            for (yy, kk, xo) in ((y, k1, xa), (y, k1, xa + 110), (y + tile, k2, xa + 110), (y + tile, k2, xa)):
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
    glBegin(GL_QUADS)
    glColor3f(0.36, 0.58, 0.22)
    while y < gari_y + 420:
        k = rasta_kendro(y)
        n = int(y / 37)
        for dik in (-1, 1):
            gx = k + dik * (GRAM_HALF + 4 + (n * 7) % 12)
            for j in range(3):
                fita(gx + (j - 1) * 2.5, y + j * 3, 0, gx + (j - 1) * 3.5, y + j * 3, 7 + (n + j) % 5, 0.6)
        y += 37
    glEnd()


def fita(ax, ay, az, bx, by, bz, chora):
    # a theke b porjonto patla fita (camera-r dike mukh kora chaarkona). glBegin-er bhitore.
    glVertex3f(ax - chora, ay, az); glVertex3f(ax + chora, ay, az)
    glVertex3f(bx + chora, by, bz); glVertex3f(bx - chora, by, bz)


def pata(px, py, pz, kon, lomba, chora, jhul):
    # (px,py,pz) theke kon dike ekta pata, sesh-e jhule pore. glBegin-er bhitore.
    c, s_ = math.cos(kon), math.sin(kon)
    tx, ty, tz = px + c * lomba, py + s_ * lomba, pz - jhul
    ox, oy = -s_ * chora, c * chora
    glVertex3f(px + ox, py + oy, pz); glVertex3f(px - ox, py - oy, pz)
    glVertex3f(tx - ox * 0.3, ty - oy * 0.3, tz); glVertex3f(tx + ox * 0.3, ty + oy * 0.3, tz)


def bash_jhar(x, y, n):
    # bashjhar: onek gula hela patla bash, mathay jhule thaka chhoto chhoto pata.
    # Sob ekta glBegin-e (GL command kom -> dhir PC-teo taratari).
    dur = y - gari_y > 700
    golok(x, y, 40, 18, (0.28, 0.48, 0.18))
    golok(x, y, 95, 22, (0.30, 0.52, 0.20))
    if dur:
        n = n // 2
    kando = dhuli((0.62, 0.66, 0.34), y)
    pata1 = dhuli((0.32, 0.56, 0.20), y)
    pata2 = dhuli((0.40, 0.62, 0.24), y)
    glBegin(GL_QUADS)
    for i in range(n):
        kon = math.radians(i * 360.0 / n + (i * 37) % 20)
        hel = math.radians(10 + (i * 13) % 16)
        uchu = 140 + (i * 29) % 70
        dx, dy, dz = math.sin(hel) * math.cos(kon), math.sin(hel) * math.sin(kon), math.cos(hel)
        bx, by = x + math.cos(kon) * 5, y + math.sin(kon) * 5
        glColor3f(*kando)
        fita(bx, by, 0, bx + dx * uchu, by + dy * uchu, dz * uchu, 1.3)
        if dur:
            continue
        for j in range(4):
            t = uchu * (0.55 + j * 0.13)
            glColor3f(*(pata1 if j % 2 else pata2))
            pata(bx + dx * t, by + dy * t, dz * t, kon + j * 1.65, 16, 1.6, 6)
            pata(bx + dx * t, by + dy * t, dz * t, kon + j * 1.65 + 3.14, 14, 1.6, 6)
    glEnd()


def supari_gach(x, y, uchu):
    # supari gach: lomba patla gura (fita) + mathay 6 ta jhule pora pata
    glBegin(GL_QUADS)
    glColor3f(*dhuli((0.58, 0.55, 0.48), y))
    fita(x, y, 0, x, y, uchu, 2.4)
    if y - gari_y < 900:
        glColor3f(*dhuli((0.24, 0.50, 0.18), y))
        for i in range(6):
            pata(x, y, uchu, math.radians(i * 60), 30, 2.5, 18)
        glColor3f(*dhuli((0.55, 0.60, 0.20), y))
        fita(x, y, uchu - 10, x, y, uchu - 2, 3.5)
    glEnd()


def aam_gach(x, y, k):
    # aam/kathal gach: mota soru hoye uthe jaoa gura, dal, ghono pata
    glColor3f(*dhuli((0.34, 0.25, 0.17), y))
    glPushMatrix()
    glTranslatef(x, y, 0)
    gluCylinder(get_quadric(), 7 * k, 4 * k, 60 * k, 7, 1)
    glPopMatrix()
    box_shuru()
    box(x + 12 * k, y, 52 * k, 26 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box(x - 10 * k, y + 4 * k, 56 * k, 22 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box_shesh()
    if y - gari_y > 900:
        # dure: kom golok
        golok(x, y, 80 * k, 40 * k, (0.16, 0.38, 0.13))
        return
    pata = ((0, 0, 78, 36, (0.15, 0.36, 0.12)), (30, 8, 66, 26, (0.17, 0.40, 0.13)),
            (-28, -6, 68, 27, (0.13, 0.33, 0.11)), (4, -14, 100, 24, (0.22, 0.46, 0.16)),
            (-14, 16, 96, 20, (0.19, 0.42, 0.15)), (20, -20, 86, 18, (0.24, 0.48, 0.17)))
    for (ox, oy, oz, r, rong) in pata:
        golok(x + ox * k, y + oy * k, oz * k, r * k, rong)


def kola_gach(x, y, z0, k):
    # kola gach: sobuj kando + 6 ta boro jhule pora pata (ek glBegin-e)
    box_shuru()
    box(x, y, z0 + 20 * k, 7 * k, 7 * k, 40 * k, (0.46, 0.52, 0.30))
    p1 = dhuli((0.30, 0.60, 0.20), y)
    p2 = dhuli((0.40, 0.66, 0.24), y)
    for i in range(6):
        glColor3f(*(p1 if i % 2 else p2))
        pata(x, y, z0 + 40 * k, math.radians(i * 60 + 15), 34 * k, 6 * k, (12 + (i % 2) * 10) * k)
    box_shesh()


def gram_bari(x, y, dik, morcha):
    # uchu matir bhit, bansher/matir deyal, tiner chal (morcha dhora ba rupali)
    chal = (0.62, 0.32, 0.20) if morcha else (0.70, 0.72, 0.74)
    kache = y - gari_y < 800
    box_shuru()
    box(x, y, 5, 104, 84, 10, (0.60, 0.46, 0.30))                # bhit
    box(x, y, 32, 86, 64, 44, (0.78, 0.68, 0.48))                 # deyal (bansher chatai)
    if kache:
        glColor3f(*dhuli((0.62, 0.52, 0.34), y))
        mukh = x - dik * 43.6
        for k in range(-30, 31, 6):
            fita(mukh, y + k, 11, mukh, y + k, 53, 0.6)
        box(x - dik * 43.8, y - 12, 26, 1, 16, 32, (0.28, 0.18, 0.10))  # dorja
        box(x - dik * 43.8, y + 18, 36, 1, 12, 10, (0.15, 0.12, 0.08))  # janala
    # tiner chal: duita hela pat (hisab kore kona-gulo ber kori, glRotate lage na)
    for s_ in (-1, 1):
        r = dhuli(chal if s_ < 0 else rong_gun(chal, 0.82), y)
        glColor3f(*r)
        xa, za = x + s_ * 50, 50          # chaler nicher kinara
        xb, zb = x, 78                    # chaler upor (majh)
        glVertex3f(xa, y - 39, za); glVertex3f(xa, y + 39, za)
        glVertex3f(xb, y + 39, zb); glVertex3f(xb, y - 39, zb)
    if kache:
        # uthone dori-te kapor
        glColor3f(*dhuli((0.40, 0.30, 0.20), y))
        ux = x - dik * 64
        fita(ux, y - 30, 0, ux, y - 30, 32, 1)
        fita(ux, y + 30, 0, ux, y + 30, 32, 1)
        for (oy, w, r) in ((-14, 14, (0.85, 0.20, 0.30)), (6, 14, (0.20, 0.45, 0.80)), (22, 10, (0.95, 0.75, 0.15))):
            glColor3f(*dhuli(r, y))
            glVertex3f(ux, y + oy - w / 2, 18); glVertex3f(ux, y + oy + w / 2, 18)
            glVertex3f(ux, y + oy + w / 2, 31); glVertex3f(ux, y + oy - w / 2, 31)
    box_shesh()


def bansher_beda(x, y, dik):
    glBegin(GL_QUADS)
    glColor3f(*dhuli((0.70, 0.60, 0.38), y))
    for k in range(-60, 61, 7):
        fita(x, y + k, 0, x, y + k, 36, 0.9)
    glColor3f(*dhuli((0.62, 0.52, 0.32), y))
    for z in (12, 30):
        glVertex3f(x, y - 62, z - 1); glVertex3f(x, y + 62, z - 1)
        glVertex3f(x, y + 62, z + 1); glVertex3f(x, y - 62, z + 1)
    glEnd()


def goru(x, y, dik):
    rong = (0.55, 0.36, 0.22)
    box_shuru()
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
    box_shesh()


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
    global bostu_y, ek_pash
    ek_pash = True
    # diganter gach-er sari: camera-r charpashe khaj kata uchu-nichu deyal
    # (dure, tai jhapsa). Dui sari: kacher-ta garo, durer-ta halka.
    for (R, mix, uchu) in ((2300, 0.62, 1.0), (1500, 0.40, 0.8)):
        glBegin(GL_QUADS)
        tukra = 48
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
    # kather bidyut khuti + jhola tar (sob ek glBegin-e)
    box_shuru()
    y = 0.0
    while y < RASTA_LOMBA + 600:
        kx = rasta_kendro(y) + GRAM_HALF + 18
        if dekha_jay(y, 1600, 300) and not majhe_pore(kx, y, 30):
            box(kx, y, 62, 5, 5, 124, (0.42, 0.33, 0.24))
            box(kx, y, 118, 26, 3, 3, (0.38, 0.30, 0.22))
            kx2 = rasta_kendro(y + 260) + GRAM_HALF + 18
            glColor3f(0.08, 0.08, 0.08)
            for t in (-9, 9):
                ager = (kx + t, y, 120)
                for j in range(1, 5):
                    f = j / 4.0
                    p = (kx + (kx2 - kx) * f + t, y + 260 * f, 120 - 12 * math.sin(math.pi * f))
                    glVertex3f(ager[0], ager[1], ager[2] - 0.5); glVertex3f(p[0], p[1], p[2] - 0.5)
                    glVertex3f(p[0], p[1], p[2] + 0.5); glVertex3f(ager[0], ager[1], ager[2] + 0.5)
                    ager = p
        y += 260
    box_shesh()
    ek_pash = False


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
    glTranslatef(gari_x, gari_y, CHAKA_BASHARDHO + jhakuni + gari_uthano + gari_z + ulta_uchu())
    glRotatef(gari_dik, 0, 0, 1)
    glRotatef(dol, 0, 1, 0)
    glRotatef(ulta_kon(), 0, 1, 0)                         # feature 8: ulte jaoa
    if ura_obostha == "uthche":
        glRotatef(10 * pakha, 1, 0, 0)                     # feature 3: nak upore
    elif ura_obostha == "namche":
        glRotatef(-5 * pakha, 1, 0, 0)

    pichon = -46          # pichoner panel-er y

    # ---- niche chhaya (rod bam theke, tai ektu dane sore)
    if gari_z < 1 and ulta_baki <= 0 and gari_uthano <= 0:
        quad_aanko(-26, -52, 32, 60, -CHAKA_BASHARDHO + 1.6, rong_gun(PITCH_RONG, 0.55))

    # ---- niche chassis + pa-rakhar jayga
    box_shuru()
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
    box_shesh()
    golok(-11, pichon - 2.5, 48, 5.5, (0.80, 0.55, 0.35))
    box(-11, pichon - 3, 53, 10, 1, 3, (0.1, 0.1, 0.1))   # chul
    golok(11, pichon - 2.5, 48, 5.5, (0.85, 0.62, 0.42))
    box(11, pichon - 3, 53, 12, 1, 4, (0.1, 0.1, 0.1))
    golok(0, pichon - 2.5, 47, 2.8, (0.9, 0.1, 0.15))
    box_shuru()
    # niche "superhit" lal-sobuj patti
    box(0, pichon - 1.2, 30, 48, 1, 8, (0.85, 0.12, 0.15))
    box(0, pichon - 1.5, 30, 34, 1, 3, (1.0, 0.95, 0.4))
    box(0, pichon - 1.2, 21, 48, 1, 6, (0.10, 0.60, 0.30))
    # pichoner light + number plate
    box(-19, pichon - 1.5, 14, 8, 1.5, 5, (1.0, 0.1, 0.1))
    box(19, pichon - 1.5, 14, 8, 1.5, 5, (1.0, 0.1, 0.1))
    box(0, pichon - 1.5, 13, 18, 1.5, 6, (0.95, 0.95, 0.95))
    box_shesh()
    # panel-er charpashe LED
    led_sari(-24, 24, pichon - 2, 73, 8)
    led_sari(-24, 24, pichon - 2, 9, 8, shuru=3)
    led_khara(-26, pichon - 2, 10, 72, 8)
    led_khara(26, pichon - 2, 10, 72, 8, shuru=2)

    # ---- chad-er khuti (4 ta) + samner kach-er frame
    box_shuru()
    for sx in (-24, 24):
        box(sx, pichon + 2, 60, 2.5, 2.5, 40, (0.2, 0.2, 0.22))
        box(sx, 22, 54, 2.5, 2.5, 52, (0.2, 0.2, 0.22))
    box(0, 24, 58, 40, 1, 26, (0.70, 0.88, 0.95))         # windshield

    # ---- lal chad + jhalor
    box(0, -11, 81, 56, 74, 4, (0.85, 0.10, 0.12))
    box(0, -11, 84, 44, 60, 3, (0.95, 0.30, 0.20))
    box_shesh()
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
        x += 6.5
        i += 1
    y = pichon
    while y <= 25:
        for (sx, j) in ((-28, 0), (28, 2)):                  # dui pasher jhalor
            glColor3f(*jhalor_rong[(i + j) % 4])
            glVertex3f(sx, y - 1.5, 72.5); glVertex3f(sx, y + 1.5, 72.5)
            glVertex3f(sx, y + 1.5, 79.5); glVertex3f(sx, y - 1.5, 79.5)
        y += 8.5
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

    pakha_aanko()            # feature 3
    bidyut_gari_aanko()      # feature 9

    glPopMatrix()


# ================================================================ [SHUVO]
# feature 4: Moving Traffic and Wrong-Way Rickshaws
# feature 5: Traffic Signal, Police Chase, Dumping Yard
# feature 6: Pedestrian Collision and Crowd Chase
# ---- feature 4: cholonto traffic + ulta dike asha rickshaw ----
# Protita gari: dict(dhoron, lane, lokkho (jei lane-e jete chay), y, goti, rong, thama, dhakka_baki, sotorko)
#   goti > 0 hole +Y dike (amar sathe ek dike), goti < 0 hole ulta dike (amar dike ashche)
#   lane = rastar majh theke x-er offset (level 1-e aka-baka rasta, tai offset)
# (chora x, lomba y) - dhakka mapar jonno
TRAFFIC_MAP = {"rickshaw": (30, 70), "van": (34, 80), "cng": (36, 64),
               "car": (46, 90), "bus": (60, 210), "truck": (62, 170), "bike": (16, 40)}
GARI_ADH_CHORA, GARI_ADH_LOMBA = 28, 56     # amar auto-rickshaw-er ordhek map
traffic = []
traffic_level = 0                           # kon level-er traffic bana ache


def traffic_x(t):
    if level == 1:
        return rasta_kendro(t["y"]) + t["lane"]
    return t["lane"]


def pasher_durotto(t):
    # gari ar amar majhe pasher (x) durotto. Level 1-e rasta beka, tai rastar majh
    # theke dujoner sore thaka (offset) tulona kori - beka jaygay bhul dhakka hoy na.
    if level == 1:
        return abs(t["lane"] - (gari_x - rasta_kendro(gari_y)))
    return abs(t["lane"] - gari_x)


def traffic_onno_lane(lane):
    if level == 1:
        return 20 if lane < 0 else -22
    if lane > 0:
        return lane                                     # divider-er opare: bodlay na
    return -HALF + 45 if lane > -HALF / 2 - DIVIDER / 2 else -DIVIDER - 45


def traffic_notun(samne=True):
    # gari-r samne (ba pichone) ekta notun gari banao
    rongin = [(0.85, 0.12, 0.15), (0.10, 0.45, 0.80), (0.95, 0.95, 0.95), (0.15, 0.15, 0.17),
              (0.70, 0.72, 0.74), (0.95, 0.70, 0.10)]
    ulta_bhag = min(0.65, 0.30 + 0.04 * level)          # level barle ulta rickshaw bare
    r = random.random()
    if level == 1:
        # sorumatro rasta: bam dike (-22) amar lane, dan dike (+20) odik theke asar lane.
        # Duita lane-er majhe amar gari gole jete pare, tai shob somoy pash kata jay.
        if r < ulta_bhag:
            d = ("rickshaw", random.choice([-22, 20, 20]), -random.uniform(80, 130))
        elif r < ulta_bhag + 0.25:
            d = ("van", -24, random.uniform(70, 110))
        else:
            d = ("rickshaw", -22, random.uniform(60, 100))
    else:
        bam_lane = (-HALF + 45, -DIVIDER - 45)          # amar dike-r duita lane (majhe amar jayga)
        dan_lane = (DIVIDER + 50, HALF - 50)            # odik theke asha lane (divider-er opare)
        if r < ulta_bhag * 0.55:
            d = ("rickshaw", random.choice(bam_lane) + random.uniform(-10, 10), -random.uniform(80, 130))
        elif r < ulta_bhag * 0.55 + 0.20:
            d = (random.choice(["car", "bus", "cng", "truck", "bike"]), random.choice(dan_lane), -random.uniform(180, 260))
        else:
            d = (random.choice(["car", "car", "cng", "bus", "rickshaw", "truck", "bike"]), random.choice(bam_lane),
                 random.uniform(90, 200))
    dhoron, lane, goti = d
    if dhoron == "rickshaw" and goti > 0:
        goti = min(goti, 110.0)
    if samne:
        y = gari_y + random.uniform(1300, 1900)
    else:
        y = gari_y - random.uniform(380, 450)
    return {"dhoron": dhoron, "lane": lane, "lokkho": lane, "y": y, "goti": goti,
            "rong": random.choice(rongin), "thama": 0.0, "dhakka_baki": 0.0, "sotorko": False}


def traffic_shuru():
    # level shuru-te rastay kichu gari bichiye dao
    global traffic, traffic_level
    traffic = []
    traffic_level = level
    n = 5 + level * 2
    for i in range(n):
        t = traffic_notun()
        t["y"] = gari_y + 450 + i * (1450.0 / n) + random.uniform(-40, 40)
        traffic.append(t)


def traffic_update(dt):
    global gari_goti, gari_y
    if traffic_level != level or not traffic:
        traffic_shuru()
    n = 5 + level * 2
    for t in traffic:
        if t["thama"] > 0:
            t["thama"] -= dt
        else:
            goti = t["goti"]
            # same lane-e samne dhir gari thakle tar pichone thamo (gadagadi na kore)
            if goti > 0:
                for o in traffic:
                    # (ulta dike asha gari samne porle o thame: goti 0)
                    if o is not t and abs(o["lane"] - t["lane"]) < 30 \
                            and 0 < o["y"] - t["y"] < 160:
                        goti = min(goti, max(0.0, o.get("ekhon", o["goti"])))
                chora, lomba = TRAFFIC_MAP[t["dhoron"]]
                # lal/holud batti-te stop line-er aage thame (feature 5)
                if samner_signal(t["y"] + lomba / 2, 70) is not None:
                    goti = 0.0
                # samne pothchari rasta paar hole thame (feature 6)
                if samne_pothchari(traffic_x(t), t["y"] + lomba / 2, chora / 2 + 12, 80):
                    goti = 0.0
                # amar pichone thakle amake dhakka na diye amar gotite chole
                if pasher_durotto(t) < GARI_ADH_CHORA + chora / 2 and \
                        0 < gari_y - t["y"] < GARI_ADH_LOMBA + lomba / 2 + 40:
                    goti = min(goti, gari_goti)
            else:
                # ulta rickshaw amake samne dekhle onno pash diye jete chay;
                # sekhaneo jayga na thakle thame (amar gari theme thakle dhakka dey na,
                # dhakka lage jokhon ami cholte giye mukhomukhi pori)
                chora = TRAFFIC_MAP[t["dhoron"]][0]
                fak = GARI_ADH_CHORA + chora / 2
                amar_off = gari_x - rasta_kendro(gari_y) if level == 1 else gari_x
                if abs(t["lokkho"] - amar_off) < fak and 0 < t["y"] - gari_y < 260 and not t.get("dhare"):
                    onno = traffic_onno_lane(t["lokkho"])
                    if abs(onno - amar_off) >= fak:
                        t["lokkho"] = onno
                if pasher_durotto(t) < fak - 4 and 0 < t["y"] - gari_y < 130:
                    goti = 0.0
                    # beshikkhon dariye thakle (gramer sorumatro rastay dui rickshaw pashapashi)
                    # rastar dhare ghash-e neme jayga kore dey
                    t["opekkha"] = t.get("opekkha", 0.0) + dt
                    if level == 1 and t["opekkha"] > 1.2:
                        t["lokkho"] = 74 if t["lane"] >= 0 else -74
                # ulta gari: samne kono gari mukhomukhi porle onno lane-e sore jay
                # (kintu lane bodlate giye amar gari-r samne diye arapari gele na; tokhon thame)
                for o in traffic:
                    if o is not t and abs(o["lane"] - t["lokkho"]) < 30 and 0 < t["y"] - o["y"] < 140                             and not t.get("dhare"):
                        onno = traffic_onno_lane(t["lokkho"])
                        majhe_ami = min(t["lane"], onno) - fak < amar_off < max(t["lane"], onno) + fak
                        if majhe_ami and -120 < t["y"] - gari_y < 450:
                            if t["y"] - o["y"] < 100:
                                goti = 0.0
                        else:
                            t["lokkho"] = onno
                        break
                # ulta gari-o pothchari-r gaye uthe jay na (feature 6)
                tx = traffic_x(t)
                samne_y = t["y"] - TRAFFIC_MAP[t["dhoron"]][1] / 2
                for p in pothchari:
                    if p["pora"] <= 0 and pothchari_rastay(p) and 0 < samne_y - p["y"] < 80 \
                            and abs(pothchari_x(p) - tx) < chora / 2 + 12:
                        goti = 0.0
            if bondho_traffic(t, dt) == "thamo":
                goti = 0.0                          # bondho jaygar aage opekkha (feature 7/9)
            # shohore ulta rickshaw beshikkhon atke thakle rastar ek dhare (footpath/divider ghneshe)
            # sore jay, jate onno gari ar ami pash diye jete pari
            if t["goti"] < 0 and goti == 0 and level >= 2 and t["lane"] < 0:
                t["chepe"] = t.get("chepe", 0.0) + dt
                if t["chepe"] > 2.5 and not t.get("dhare"):
                    t["dhare"] = True
                    t["lokkho"] = -DIVIDER - 12 if t["lane"] > -HALF / 2 - DIVIDER / 2 else -HALF + 12
            t["y"] += goti * dt
            t["ekhon"] = goti
            # jot (jam) chhutano: onekkhon atke thaka gari amar theke dure thakle
            # pash-er goli diye beriye jay (rasta theke shoriye dei)
            t["atke"] = t.get("atke", 0.0) + dt if goti == 0 else 0.0
            dy_ami = t["y"] - gari_y
            if t["atke"] > (3.0 if t["goti"] < 0 else 10.0) and (dy_ami > 320 or dy_ami < -220):
                t["bad"] = True
            # lane bodlale dhire dhire sore (lafiye na)
            if t["lane"] < t["lokkho"]:
                t["lane"] = min(t["lokkho"], t["lane"] + 80 * dt)
            elif t["lane"] > t["lokkho"]:
                t["lane"] = max(t["lokkho"], t["lane"] - 80 * dt)
        t["dhakka_baki"] = max(0.0, t["dhakka_baki"] - dt)

        # ulta dike rickshaw amar lane-e ashle sotorko kore dao (ekbar)
        if t["dhoron"] == "truck" and not t["sotorko"] and 0 < t["y"] - gari_y < 500 \
                and pasher_durotto(t) < 70:
            t["sotorko"] = True
            khobor_dao("Samne truck! Dhakka dile khela shesh", 1.8)
        if t["goti"] < 0 and not t["sotorko"] and 0 < t["y"] - gari_y < 600 \
                and pasher_durotto(t) < 60:
            t["sotorko"] = True
            khobor_dao("Shabdhan! Ulta dike " + ("rickshaw" if t["dhoron"] == "rickshaw" else t["dhoron"]) + " ashche", 1.8)

        # dhakka mapa (dui chaarkona mile gele)
        chora, lomba = TRAFFIC_MAP[t["dhoron"]]
        if bondho_traffic(t, dt) == "bad":
            t["bad"] = True
        if t["dhakka_baki"] <= 0 and not ure_ache() and ulta_baki <= 0 and pasher_durotto(t) < GARI_ADH_CHORA + chora / 2 - 4 \
                and abs(t["y"] - (gari_y + 4)) < GARI_ADH_LOMBA + lomba / 2 - 6:
            t["dhakka_baki"] = 2.0
            t["thama"] = 1.2
            mukhomukhi = t["goti"] < 0
            if t["dhoron"] == "truck":
                # truck-er sathe dhakka = sathe sathe khela shesh (spec)
                dhakka_khelo(40, "Truck-er sathe dhakka", 2000)
                khela_shesh("Truck-er sathe dhakka!")
                return
            boro = t["dhoron"] in ("bus", "car")
            koto = (18 if mukhomukhi else 10) + (8 if boro else 0)
            nam = {"rickshaw": "Rickshaw", "van": "Van", "cng": "CNG", "car": "Gari", "bus": "Bus",
                   "bike": "Motorcycle"}[t["dhoron"]]
            age_goti = gari_goti + max(0.0, -t["goti"])
            dhakka_khelo(koto, nam + "-er sathe dhakka", 300 if boro else 120)
            if boro and age_goti > 300 and obostha == "khela":
                ulte_jao(nam + "-er dhakkay auto ulte gelo!", False)   # feature 8
            # dhakka lagle amar goti kome, ektu pichone thele dey
            gari_goti *= 0.25
            if t["y"] > gari_y:
                gari_y = min(gari_y - 14, t["y"] - lomba / 2 - GARI_ADH_LOMBA - 2)
            else:
                gari_y = max(gari_y + 14, t["y"] + lomba / 2 + GARI_ADH_LOMBA + 2)

    # dure chole gele bad, notun banao (samne ba pichone)
    traffic[:] = [t for t in traffic if gari_y - 480 < t["y"] < gari_y + 2100 and t["y"] < GATE_Y + 100
                  and not t.get("bad")]
    while len(traffic) < n:
        t = traffic_notun()
        if t["y"] > GATE_Y - 60:
            break
        traffic.append(t)


def traffic_chaka(x, y, z=6, w=4, r=12):
    # sohoj chaka: kalo choto box (onek gari, tai quadric na)
    box(x, y, z, w, r, r, (0.08, 0.08, 0.08))


def traffic_ek_aanko(t):
    global bostu_y
    x = traffic_x(t)
    y = t["y"]
    if level == 1:
        k1 = rasta_kendro(y - 10)
        k2 = rasta_kendro(y + 10)
        kon = -math.degrees(math.atan2(k2 - k1, 20))
    else:
        kon = 0.0
    if t["goti"] < 0:
        kon += 180
    rong = t["rong"]
    bostu_y = y            # dhuli()-te asol y lagbe (local y na)
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(kon, 0, 0, 1)
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    if y - gari_y > 750:
        # dure: shudhu ekta rongin box (kom GL command, dhir PC-teo taratari)
        uchu = {"bus": 80, "truck": 80, "car": 34, "cng": 46, "bike": 40}.get(t["dhoron"], 60)
        box(0, 0, uchu / 2, chora, lomba, uchu, rong)
        glPopMatrix()
        bostu_y = None
        return
    # matite chhaya
    quad_aanko(-chora / 2 + 3, -lomba / 2, chora / 2 + 8, lomba / 2, 1.7,
               rong_gun(GRAM_MATI if level == 1 else PITCH_RONG, 0.6))
    box_shuru()
    d = t["dhoron"]
    if d == "rickshaw":
        # cycle rickshaw: pichone jatri seat + hood, samne chalok
        traffic_chaka(-13, -18, 9, 2, 18)
        traffic_chaka(13, -18, 9, 2, 18)
        traffic_chaka(0, 26, 9, 2, 18)
        box(0, -16, 22, 28, 22, 8, rong)                          # seat-er box
        box(0, -12, 30, 26, 14, 4, (0.85, 0.12, 0.40))            # gadi
        box(0, -24, 48, 30, 4, 36, (0.10, 0.10, 0.12))            # hood (pichone)
        box(0, -16, 66, 30, 18, 3, (0.10, 0.10, 0.12))            # hood-er chad
        box(0, -27, 40, 24, 1, 18, (0.95, 0.80, 0.15))            # hood-e rongin chhobi
        box(0, 8, 14, 4, 40, 3, (0.40, 0.40, 0.42))               # frame
        box(0, 22, 40, 10, 8, 14, (0.95, 0.95, 0.90))             # chalok-er shorir
        box(0, 22, 30, 10, 8, 8, (0.20, 0.30, 0.65))              # lungi
        box(0, 22, 52, 8, 8, 8, (0.55, 0.36, 0.22))               # matha
        box(0, 30, 36, 20, 2, 2, (0.15, 0.15, 0.15))              # handle
    elif d == "van":
        traffic_chaka(-15, -20, 9, 2, 18)
        traffic_chaka(15, -20, 9, 2, 18)
        traffic_chaka(0, 30, 9, 2, 18)
        box(0, -12, 20, 34, 50, 3, (0.55, 0.40, 0.25))            # kather pata-tan
        box(-8, -18, 30, 14, 20, 16, (0.85, 0.80, 0.70))          # bosta
        box(8, -6, 28, 12, 16, 12, (0.30, 0.55, 0.25))            # sobji-r jhuri
        box(0, 26, 40, 10, 8, 14, (0.90, 0.85, 0.80))
        box(0, 26, 52, 8, 8, 8, (0.55, 0.36, 0.22))
    elif d == "cng":
        for (cx, cy) in ((-16, -18), (16, -18), (0, 26)):
            traffic_chaka(cx, cy, 7, 4, 14)
        box(0, -6, 26, 36, 56, 32, (0.10, 0.55, 0.25))           # sobuj shorir
        box(0, -6, 46, 34, 52, 10, (0.12, 0.12, 0.12))           # kalo chad
        box(0, 18, 30, 30, 2, 18, (0.70, 0.88, 0.95))            # samner kach
        box(0, -33, 20, 28, 1, 10, (0.95, 0.95, 0.95))           # number plate
    elif d == "car":
        for (cx, cy) in ((-22, -28), (22, -28), (-22, 28), (22, 28)):
            traffic_chaka(cx, cy, 7, 4, 14)
        box(0, 0, 16, 46, 90, 18, rong)                          # nicher shorir
        box(0, -6, 32, 40, 48, 16, rong_gun(rong, 0.9))          # cabin
        box(0, 19, 32, 36, 1.5, 12, (0.30, 0.42, 0.52))           # samner kach
        box(0, -31, 32, 36, 1.5, 12, (0.30, 0.42, 0.52))          # pichoner kach
        box(-15, 45, 16, 10, 1.5, 5, (1.0, 1.0, 0.8))             # headlight
        box(15, 45, 16, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(-15, -45, 16, 10, 1.5, 5, (0.95, 0.1, 0.1))           # pichoner light
        box(15, -45, 16, 10, 1.5, 5, (0.95, 0.1, 0.1))
    elif d == "bus":
        for (cx, cy) in ((-28, -70), (28, -70), (-28, 70), (28, 70)):
            traffic_chaka(cx, cy, 9, 5, 18)
        box(0, 0, 44, 60, 210, 70, rong)                         # shorir
        box(0, 0, 58, 61, 190, 18, (0.25, 0.35, 0.45))            # janala-r sari
        box(0, 0, 80, 56, 200, 4, rong_gun(rong, 0.8))            # chad
        box(0, 105, 50, 52, 1.5, 30, (0.30, 0.42, 0.52))          # samner kach
        box(0, -105, 30, 40, 1.5, 12, (0.95, 0.95, 0.90))         # pichone lekha
    elif d == "truck":
        for (cx, cy) in ((-28, -55), (28, -55), (-28, 55), (28, 55)):
            traffic_chaka(cx, cy, 9, 5, 18)
        box(0, 60, 40, 58, 50, 56, (0.15, 0.45, 0.25))           # samner cabin (sobuj)
        box(0, 86, 52, 52, 1.5, 22, (0.30, 0.42, 0.52))           # samner kach
        box(0, -25, 52, 62, 120, 76, (0.95, 0.55, 0.10))          # pichoner mal-er body (komla)
        box(0, -25, 92, 60, 116, 4, (0.85, 0.15, 0.15))           # tirpal
        box(0, -86, 40, 50, 1.5, 20, (0.95, 0.85, 0.20))          # "SABDHAN" pata
    elif d == "bike":
        traffic_chaka(0, -14, 7, 3, 14)
        traffic_chaka(0, 14, 7, 3, 14)
        box(0, 0, 16, 8, 30, 8, rong)                            # shorir
        box(0, 12, 26, 16, 2, 2, (0.15, 0.15, 0.15))             # handle
        box(0, -2, 34, 12, 8, 18, (0.25, 0.30, 0.55))             # chalok
        box(0, -2, 48, 10, 10, 10, (0.85, 0.15, 0.15))            # helmet
    box_shesh()
    glPopMatrix()
    bostu_y = None


def traffic_aanko():
    if obostha == "shuru":
        return
    for t in traffic:
        if dekha_jay(t["y"], 1900, 350) and not majhe_pore(traffic_x(t), t["y"], 40):
            traffic_ek_aanko(t)


# ---- feature 5: traffic signal, police chase, dumping yard ----
# Shohorer level-e (2+) rastay signal. Lal batti-te stop line paar korle police tara kore.
# Police dhorte parle rickshaw dumping yard-e: jorimana dite hoy, tarpor signal-er aage theke abar.
# Gramer rastay (level 1) signal nei.
SIGNAL_SABUJ, SIGNAL_HOLUD, SIGNAL_LAL = 6.0, 1.5, 5.0
SIGNAL_CHOKRO = SIGNAL_SABUJ + SIGNAL_HOLUD + SIGNAL_LAL
POLICE_GOTI = 330.0          # amar sorbochcho goti 420, tai jore chalale palano jay
POLICE_SOMOY = 14.0          # eto second dhorte na parle police chere dey
JORIMANA = 300
DUMP_X, DUMP_Y = 0.0, -1800.0   # dumping yard (rastar shuru-r onek pichone, khelay dekha jay na)
DUMP_SOMOY = 4.5

signals = []                 # [y, somoy (chokro-te kothay)]
signal_level = 0
signal_ager_y = 0.0
police = None                # dict(x, y, somoy) ba None
dump_baki = 0.0              # dumping yard-e aro koto second
dump_fera_y = 300.0          # dumping theke fere kothay namabe
gari_uthano = 0.0            # crane gari-ke koto uchute tule ache (dumping-e)


def signal_rong(s):
    # 0 = sabuj, 1 = holud, 2 = lal
    t = s[1] % SIGNAL_CHOKRO
    if t < SIGNAL_SABUJ:
        return 0
    if t < SIGNAL_SABUJ + SIGNAL_HOLUD:
        return 1
    return 2


def signal_shuru():
    global signals, signal_level, signal_ager_y, police
    signal_level = level
    signal_ager_y = gari_y
    police = None
    signals = []
    if level >= 2:
        for y in [800, 1600, 2400][:min(3, level)]:
            signals.append([float(y), random.uniform(0, SIGNAL_CHOKRO)])


def samner_signal(y, dur=150):
    # y-er samne dur-er moddhe lal/holud signal thakle tar stop line-er y, nahole None
    for s in signals:
        if 0 < s[0] - y < dur and signal_rong(s) != 0:
            return s[0]
    return None


def dumping_e_pathao():
    global obostha, dump_baki, police, gari_x, gari_y, gari_goti, gari_dik, gari_ghurni
    global taka, gari_uthano
    obostha = "dumping"
    dump_baki = DUMP_SOMOY
    police = None
    taka -= JORIMANA
    gari_x, gari_y = DUMP_X + 40, DUMP_Y
    gari_goti = 0.0
    gari_dik = 0.0
    gari_ghurni = 0.0
    gari_uthano = 140.0
    khobor_dao("Police dhore fello! Jorimana %d taka" % JORIMANA, DUMP_SOMOY)


def dumping_update(dt):
    # crane gari-ke niche namay, tarpor somoy shesh hole rastay ferot
    global dump_baki, obostha, gari_x, gari_y, gari_uthano, signal_ager_y, camera_dik
    dump_baki -= dt
    gari_uthano = max(0.0, gari_uthano - 70 * dt)
    if dump_baki <= 0:
        gari_uthano = 0.0
        if taka < 0:
            obostha = "khela"
            khela_shesh("Taka shesh - rickshaw dumping yard-e roye gelo")
            return
        obostha = "khela"
        gari_y = dump_fera_y
        gari_x = -HALF / 2 - DIVIDER / 2
        camera_dik = 0.0
        signal_ager_y = gari_y
        khobor_dao("Jorimana dilen. Ebar niyom mene cholun!", 2.5)


def signal_update(dt):
    global signal_ager_y, police, dump_fera_y
    if signal_level != level:
        signal_shuru()
    for s in signals:
        s[1] += dt
    # lal batti-te stop line paar korle police
    for s in signals:
        if signal_ager_y < s[0] <= gari_y:
            if signal_rong(s) == 2 and not ure_ache():
                if police is None:
                    police = {"x": gari_x, "y": gari_y - 420, "somoy": 0.0}
                    dump_fera_y = s[0] - 160
                    khobor_dao("Lal batti bhenggechen! Police tara korche!", 2.5)
                else:
                    police["somoy"] = 0.0
        elif 0 < s[0] - gari_y < 260 and signal_rong(s) == 2 and gari_goti > 60 and not ure_ache():
            khobor_dao("Lal batti! Thamun", 0.6)
    signal_ager_y = gari_y

    if police is not None:
        police["somoy"] += dt
        dy = gari_y - police["y"]
        goti = POLICE_GOTI if dy > 140 else min(POLICE_GOTI, gari_goti + 60)
        police["y"] += goti * dt
        police["x"] += (gari_x - police["x"]) * min(1.0, 2.5 * dt)
        if abs(gari_y - police["y"]) < 95 and abs(gari_x - police["x"]) < 55 and not ure_ache():
            dumping_e_pathao()
        elif police["somoy"] > POLICE_SOMOY or dy > 1300:
            police = None
            khobor_dao("Police-ke fanki dilen!", 2.0)


def signal_khuti(x, y, s, dik):
    # khuti + upore hat (rastar upor) + 3 ta batti (camera-r dike mukh)
    rong = signal_rong(s)
    box(x, y, 90, 6, 6, 180, (0.25, 0.27, 0.28))
    hat_x = x + dik * 70
    box(x + dik * 35, y, 176, 76, 4, 4, (0.25, 0.27, 0.28))
    box(hat_x, y, 150, 18, 10, 52, (0.10, 0.10, 0.10))
    for (i, z) in enumerate((166, 150, 134)):          # upor lal, majhe holud, niche sabuj
        jole = (i == 0 and rong == 2) or (i == 1 and rong == 1) or (i == 2 and rong == 0)
        r = [(1.0, 0.12, 0.10), (1.0, 0.80, 0.10), (0.15, 1.0, 0.35)][i]
        box(hat_x, y - 5.5, z, 11, 1, 11, r if jole else rong_gun(r, 0.22), True)


def signal_aanko():
    global bostu_y
    if level < 2:
        return
    for s in signals:
        y = s[0]
        if not dekha_jay(y, 1900, 300):
            continue
        # stop line + zebra crossing (rastar upor)
        glBegin(GL_QUADS)
        quad_v(-HALF, y - 4, -DIVIDER, y, 1.6, (0.95, 0.95, 0.95))
        x = -HALF + 6
        while x < HALF - 10:
            if abs(x) > DIVIDER + 2:
                quad_v(x, y + 40, x + 12, y + 72, 1.6, (0.93, 0.93, 0.90))
            x += 22
        glEnd()
        box_shuru()
        signal_khuti(-HALF - 30, y, s, 1)
        box_shesh()
    if police is not None:
        police_aanko()


def police_aanko():
    global bostu_y
    x, y = police["x"], police["y"]
    if not dekha_jay(y, 1900, 600):
        return
    bostu_y = y
    glPushMatrix()
    glTranslatef(x, y, 0)
    quad_aanko(-20, -45, 28, 45, 1.7, rong_gun(PITCH_RONG, 0.6))
    box_shuru()
    for (cx, cy) in ((-22, -28), (22, -28), (-22, 28), (22, 28)):
        box(cx, cy, 7, 4, 14, 14, (0.08, 0.08, 0.08))
    box(0, 0, 16, 46, 90, 18, (0.95, 0.95, 0.95))               # sada shorir
    box(0, 0, 18, 47, 60, 5, (0.10, 0.25, 0.65))                # nil patti
    box(0, -6, 32, 40, 48, 16, (0.92, 0.92, 0.92))              # cabin
    box(0, 19, 32, 36, 1.5, 12, (0.30, 0.42, 0.52))
    box(0, -31, 32, 36, 1.5, 12, (0.30, 0.42, 0.52))
    # chader batti: lal-nil palakrome jole
    jole = int(time.time() * 6) % 2
    box(-9, -6, 42, 16, 8, 5, (1.0, 0.1, 0.1) if jole else (0.35, 0.05, 0.05), True)
    box(9, -6, 42, 16, 8, 5, (0.1, 0.3, 1.0) if not jole else (0.05, 0.1, 0.35), True)
    box_shesh()
    glPopMatrix()
    bostu_y = None


def dumping_yard_aanko():
    # Police-er dhora gari rakhar jayga: deyal, gate-e board, pile kora rickshaw, crane
    global bostu_y
    if obostha != "dumping":
        return
    x0, y0 = DUMP_X, DUMP_Y
    quad_aanko(x0 - 3000, y0 - 2500, x0 + 3000, y0 + 1500, 0.4, (0.45, 0.42, 0.38))   # dhulo mati
    box_shuru()
    # deyal (charpashe)
    for (cx, cy, sx, sy) in ((x0 - 260, y0 + 150, 8, 700), (x0 + 260, y0 + 150, 8, 700),
                             (x0, y0 + 500, 528, 8)):
        box(cx, cy, 30, sx, sy, 60, (0.62, 0.60, 0.56))
    # gate-er board
    box(x0 - 150, y0 + 495, 110, 6, 4, 100, (0.30, 0.30, 0.32))
    box(x0 + 150, y0 + 495, 110, 6, 4, 100, (0.30, 0.30, 0.32))
    box(x0, y0 + 492, 150, 320, 3, 50, (0.10, 0.25, 0.65))
    box(x0, y0 + 490, 150, 280, 1, 10, (0.97, 0.97, 0.95))
    # dhora pora rickshaw-er stup (rongin box, hela kore rakha)
    random.seed(99)
    for i in range(14):
        sx = x0 + (-200 if i % 2 == 0 else 120) + (i % 3) * 30
        sy = y0 + 120 + (i // 2) * 48
        z = 20 + (i % 3) * 34
        rong = [(0.95, 0.75, 0.10), (0.85, 0.12, 0.15), (0.10, 0.55, 0.30), (0.20, 0.45, 0.85)][i % 4]
        box(sx, sy, z, 50, 40, 34, rong)
        box(sx, sy, z + 18, 44, 34, 3, (0.85, 0.12, 0.12))
    random.seed()
    # crane: khuti + hat, hat theke dori gari porjonto
    box(x0 + 140, y0 - 20, 130, 14, 14, 260, (0.95, 0.70, 0.10))
    box(x0 + 90, y0 - 20, 254, 120, 10, 10, (0.95, 0.70, 0.10))
    box(x0 + 40, y0 - 20, 254 - (254 - 95 - gari_uthano) / 2, 1.5, 1.5, 254 - 95 - gari_uthano,
        (0.10, 0.10, 0.10))
    # police daroga (dariye ache)
    box(x0 - 60, y0 + 40, 22, 14, 10, 40, (0.30, 0.32, 0.25))
    box(x0 - 60, y0 + 40, 50, 10, 10, 10, (0.55, 0.36, 0.22))
    box(x0 - 60, y0 + 40, 57, 12, 12, 4, (0.15, 0.20, 0.30))
    box_shesh()


# ---- feature 6: pothchari-ke dhakka + jonotar tara ----
# Pothchari rasta paar hoy (shohore zebra crossing-e lal batti hole, ba jekhane sekhane).
# Dhakka dile se pore jay, ar ragi jonota lathi niye tara kore. Dhore felle gonopituni.
JONOTA_GOTI = 175.0          # ~29 km/h; tar beshi gotite chalale palano jay
JONOTA_SOMOY = 15.0
pothchari = []
pothchari_level = 0
jonota = []                  # tara kora manush: dict(x, y, goti, rong, dol)
jonota_somoy = 0.0
JAMA_RONG = [(0.85, 0.20, 0.25), (0.20, 0.45, 0.80), (0.95, 0.95, 0.92), (0.95, 0.75, 0.15),
             (0.30, 0.60, 0.35), (0.55, 0.30, 0.60), (0.90, 0.50, 0.20)]


def rastar_majh(y):
    return rasta_kendro(y) if level == 1 else 0.0


def rastar_adh():
    return GRAM_HALF if level == 1 else HALF


def pothchari_notun(samne=True):
    # rastar ek pash theke onno pashe hete jabe
    dik = random.choice([-1, 1])
    adh = rastar_adh() + 25
    zebra = None
    if level >= 2 and signals and random.random() < 0.6:
        s = random.choice(signals)
        y = s[0] + 56 + random.uniform(-10, 10)
        zebra = s
    else:
        y = gari_y + random.uniform(700, 1700) if samne else gari_y + random.uniform(400, 1700)
    return {"off": -dik * adh, "y": y, "dik": dik, "goti": random.uniform(35, 55),
            "opekkha": random.uniform(0.0, 3.0), "jama": random.choice(JAMA_RONG),
            "lungi": random.choice([(0.20, 0.30, 0.60), (0.30, 0.30, 0.32), (0.45, 0.25, 0.20)]),
            "zebra": zebra, "pora": 0.0, "dhakka": False, "pa": random.uniform(0, 6)}


def pothchari_x(p):
    return rastar_majh(p["y"]) + p["off"]


def pothchari_rastay(p):
    return abs(p["off"]) < rastar_adh() + 4


def pothchari_shuru():
    global pothchari, pothchari_level, jonota
    pothchari_level = level
    jonota = []
    pothchari = [pothchari_notun(False) for i in range(3 + level)]


def samne_pothchari(x, y, chora, age):
    # (x, y) theke samne age-r moddhe kono pothchari rastay chora-r bhitore ache?
    for p in pothchari:
        if p["pora"] <= 0 and pothchari_rastay(p) and 0 < p["y"] - y < age \
                and abs(pothchari_x(p) - x) < chora:
            return True
    return False


def jonota_shuru(x, y):
    global jonota, jonota_somoy
    jonota_somoy = 0.0
    if jonota:
        return
    for i in range(7 + level):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(30, 110)
        jonota.append({"x": x + math.cos(a) * r, "y": y + math.sin(a) * r,
                       "goti": JONOTA_GOTI * random.uniform(0.85, 1.1),
                       "jama": random.choice(JAMA_RONG), "pa": random.uniform(0, 6),
                       "lathi": random.random() < 0.6})


def pedestrian_update(dt):
    global jonota, jonota_somoy, lifespan, taka, kapuni_baki
    if pothchari_level != level or not pothchari:
        pothchari_shuru()
    for p in pothchari:
        if p["pora"] > 0:
            # pore ache; kichukkhon por uthe abar hate
            p["pora"] -= dt
            continue
        if p["opekkha"] > 0 and not pothchari_rastay(p):
            p["opekkha"] -= dt
            continue
        # zebra-te: sabuj batti-te (gari cholche) rastay name na
        if p["zebra"] is not None and not pothchari_rastay(p) and signal_rong(p["zebra"]) != 2:
            continue
        # hantar pothe amar gari-r gaye lagle dariye jay; gari theme thakle
        # gari-r samne diye ghure (age egiye) tarpor rasta paar kore
        px = pothchari_x(p)
        samne_ami = -20 < gari_y - p["y"] < 40 + GARI_ADH_LOMBA and abs(gari_x - (px + p["dik"] * 20)) < GARI_ADH_CHORA + 8
        if samne_ami:
            if gari_goti < 15 and p["y"] < gari_y + GARI_ADH_LOMBA + 16:
                p["y"] += 45 * dt
                p["pa"] += dt * 7
            continue
        # rastay namar aage dekhe nay: druto gari kache ashle kinaray opekkha kore
        # (kintu rastay neme gele hatte thake - tokhon chalok-ke brake/pash katte hobe)
        if not pothchari_rastay(p) and -GARI_ADH_LOMBA - 20 < p["y"] - gari_y < 120 + gari_goti * 0.9 \
                and gari_goti > 40:
            continue
        p["off"] += p["dik"] * p["goti"] * dt
        p["pa"] += dt * 7
        # dhakka?
        # (rastar baire ghash-e dariye thaka manush gari dekhe sore jay, dhakka khay na)
        if gari_goti > 25 and not ure_ache() and abs(gari_x - px) < GARI_ADH_CHORA + 3 \
                and abs(p["off"]) < rastar_adh() + 8 \
                and abs(p["y"] - (gari_y + 4)) < GARI_ADH_LOMBA + 6:
            p["pora"] = 3.5
            p["dhakka"] = True
            dhakka_khelo(22, "Pothchari-ke dhakka dilen", 1000)
            if obostha == "khela":
                jonota_shuru(px, p["y"])
                khobor_dao("Jonota khepe geche! Palan!", 2.5)
    # rasta paar hoye gele ba pichone pore gele notun
    adh = rastar_adh() + 30
    pothchari[:] = [p for p in pothchari if abs(p["off"]) <= adh and p["y"] > gari_y - 450]
    while len(pothchari) < 3 + level:
        pothchari.append(pothchari_notun())

    # jonota-r tara
    if jonota:
        jonota_somoy += dt
        dhorlo = False
        for j in jonota:
            dx, dy = gari_x - j["x"], gari_y - j["y"]
            d = math.hypot(dx, dy)
            if d > 1:
                j["x"] += dx / d * j["goti"] * dt
                j["y"] += dy / d * j["goti"] * dt
            j["pa"] += dt * 12
            if d < 48:
                dhorlo = True
        dure = min(gari_y - j["y"] for j in jonota)
        if dhorlo:
            jonota = []
            lifespan = max(0.0, lifespan - 25)
            taka -= 200
            kapuni_baki = 0.8
            khobor_dao("Gonopituni! Lifespan -25, taka -200", 3.0)
            if lifespan <= 0:
                khela_shesh("Jonota-r hate gonopituni")
        elif jonota_somoy > JONOTA_SOMOY or dure > 700:
            jonota = []
            khobor_dao("Jonota-ke pichone fele palalen!", 2.0)


def manush_aanko(x, y, kon, pa, jama, lungi, ragi=False, lathi=False):
    # ekjon manush: pa (dol khay), lungi/pant, jama, hat, matha + chul
    global bostu_y
    bostu_y = y
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(kon, 0, 0, 1)
    dol = math.sin(pa) * 25
    for s in (-1, 1):
        glPushMatrix()
        glTranslatef(s * 3.5, 0, 16)
        glRotatef(dol * s, 1, 0, 0)
        box(0, 0, -8, 3.5, 3.5, 16, (0.45, 0.30, 0.20))
        glPopMatrix()
    box_shuru()
    box(0, 0, 20, 12, 7, 12, lungi)                        # lungi
    box(0, 0, 33, 13, 7, 16, jama)                         # jama
    box(0, 0, 44, 7, 7, 7, (0.58, 0.40, 0.26))             # matha
    box(0, 0, 48.5, 7.5, 7.5, 2.5, (0.08, 0.08, 0.08))    # chul
    box_shesh()
    for s in (-1, 1):
        glPushMatrix()
        glTranslatef(s * 8.5, 0, 39)
        if ragi and s == 1:
            glRotatef(160 + math.sin(pa * 1.5) * 20, 1, 0, 0)   # hat upore tola (ghushi)
        else:
            glRotatef(-dol * s, 1, 0, 0)
        box(0, 0, -7, 3, 3, 14, jama)
        if ragi and s == 1 and lathi:
            box(0, 0, -22, 1.6, 1.6, 34, (0.45, 0.30, 0.15))   # lathi
        glPopMatrix()
    glPopMatrix()
    bostu_y = None


def pedestrian_aanko():
    if obostha == "shuru":
        return
    for p in pothchari:
        if not dekha_jay(p["y"], 1500, 300):
            continue
        x = pothchari_x(p)
        if p["pora"] > 0:
            # pore ache (shuye)
            glPushMatrix()
            glTranslatef(x, p["y"], 3)
            glRotatef(90, 1, 0, 0)
            glTranslatef(-x, -p["y"], 0)
            manush_aanko(x, p["y"], 0, 0, p["jama"], p["lungi"])
            glPopMatrix()
            continue
        kon = -90 if p["dik"] > 0 else 90
        if majhe_pore(x, p["y"], 20):
            continue
        manush_aanko(x, p["y"], kon, p["pa"], p["jama"], p["lungi"])
    for j in jonota:
        if dekha_jay(j["y"], 1500, 400):
            kon = -math.degrees(math.atan2(gari_x - j["x"], gari_y - j["y"]))
            manush_aanko(j["x"], j["y"], kon, j["pa"], j["jama"], (0.30, 0.30, 0.32), True, j["lathi"])


# ---- feature 6 (Mohammadpur, level 5): motorcycle chhintai ----
# Pichon theke motorcycle-e duijon ashe, pashe ese 1.5 second thakle taka chhine palay.
# Tar aage H (horn) dile lokjon jore jay, chhintaikari palay.
chhintai = None              # dict(x, y, dosha, somoy) ba None
chhintai_shesh = False       # ei level-e ekbar hoye geche kina


def chhintai_update(dt):
    global chhintai, chhintai_shesh, taka, kapuni_baki
    if level != 5:
        return
    if chhintai is None:
        if not chhintai_shesh and gari_y > 900:
            chhintai = {"x": gari_x + 60, "y": gari_y - 320, "dosha": "ashche", "somoy": 0.0}
            khobor_dao("Pichone motorcycle! Chhintaikari hote pare - H chapun!", 2.5)
        return
    c = chhintai
    if c["dosha"] == "ashche":
        c["y"] += (gari_goti + 170) * dt
        c["x"] += (gari_x + 38 - c["x"]) * min(1.0, 3 * dt)
        if c["y"] >= gari_y - 8:
            c["dosha"] = "pashe"
    elif c["dosha"] == "pashe":
        c["y"], c["x"] = gari_y, gari_x + 38
        c["somoy"] += dt
        if c["somoy"] > 1.5:
            hari = min(taka, 250)
            taka -= hari
            kapuni_baki = 0.5
            khobor_dao("Chhintai! %d taka niye palalo!" % hari, 2.5)
            c["dosha"] = "palacche"
    else:
        c["y"] += 520 * dt
        c["x"] += 30 * dt
        if c["y"] - gari_y > 1500:
            chhintai = None
            chhintai_shesh = True


def chhintai_horn():
    # horn_bajao() theke dake
    if chhintai is not None and chhintai["dosha"] != "palacche" and abs(chhintai["y"] - gari_y) < 350:
        chhintai["dosha"] = "palacche"
        khobor_dao("Horn shune lokjon elo, chhintaikari palalo!", 2.0)


def chhintai_aanko():
    if chhintai is None or not dekha_jay(chhintai["y"], 1900, 400):
        return
    glPushMatrix()
    glTranslatef(chhintai["x"], chhintai["y"], 0)
    box_shuru()
    box(0, -14, 7, 3, 14, 14, (0.08, 0.08, 0.08))                # chaka
    box(0, 14, 7, 3, 14, 14, (0.08, 0.08, 0.08))
    box(0, 0, 16, 9, 32, 8, (0.10, 0.10, 0.12))                  # kalo motorcycle
    box(0, 2, 34, 12, 8, 18, (0.20, 0.20, 0.22))                  # chalok
    box(0, 2, 48, 10, 10, 10, (0.10, 0.10, 0.10))                 # kalo helmet
    box(0, -8, 32, 12, 8, 18, (0.55, 0.15, 0.15))                 # pichoner jon
    box(0, -8, 46, 9, 9, 9, (0.55, 0.36, 0.22))                   # matha
    box(-0.5, -8, 42, 10, 1, 4, (0.85, 0.10, 0.10))               # mukh dhaka lal gamchha
    if chhintai["dosha"] == "pashe":
        box(-12, -8, 38, 14, 3, 3, (0.55, 0.36, 0.22))            # hat barano
    box_shesh()
    glPopMatrix()


# ================================================================ [EMON]
# feature 1-3: battery/horn, charging, ura (Emon jog korbe)
battery = 100.0
CHARGE_DAM = 2
charge_obostha = None
horn_baki = 0.0
ura_obostha = None
gari_z = 0.0
pakha = 0.0


def battery_update(dt):
    pass


def charge_kache():
    return None


def charge_shuru():
    pass


def charge_thamao():
    pass


def charge_update(dt):
    pass


def horn_bajao():
    chhintai_horn()


def ura_shuru():
    pass


def ura_update(dt):
    pass


def ure_ache():
    return False


def charge_station_aanko():
    pass


def pakha_aanko():
    pass


def ura_chhaya_aanko():
    pass


def emon_shuru_level():
    pass


# ================================================================ [NOWRIN]
# feature 7-9: level porda/rastar kaj, dhakka/ulte jaoa, bidyut-er tar (Nowrin jog korbe)
ulta_baki = 0.0
bidyut_baki = 0.0
dhakka_ghurni = 0.0


def level_bodol(n):
    level_shuru(n)


def porda_update(dt):
    pass


def porda_aanko(W, H):
    pass


def bondho_jayga():
    return []


def khola_majh(oa, ob):
    return (oa + ob) / 2


def uchu_tar():
    return []


def gari_atka():
    return False


def ulte_jao(karon, dhakka_dao=True):
    pass


def ulta_kon():
    return 0.0


def ulta_uchu():
    return 0.0


def nowrin_update(dt):
    pass


def bondho_traffic(t, dt):
    return None


def rastar_kaj_aanko():
    pass


def tar_aanko():
    pass


def bidyut_gari_aanko():
    pass


def ulta_shahajjo_aanko():
    pass


def nowrin_shuru_level():
    pass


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
    global traffic_level, signal_level, pothchari_level, police, jonota, gari_uthano
    global chhintai, chhintai_shesh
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
    traffic_level = 0        # notun level / abar shuru: traffic notun kore bichano hobe
    signal_level = 0         # signal, pothchari-o notun kore
    pothchari_level = 0
    police = None
    jonota = []
    gari_uthano = 0.0
    chhintai = None
    chhintai_shesh = False
    emon_shuru_level()
    nowrin_shuru_level()
    khobor_dao("Level %d: %s" % (level, LEVEL_NAM[level]), 3.0)


def abar_shuru():
    # R chaple puro khela notun kore
    global taka, khoti, auto_chalano, battery
    taka = SHURU_TAKA
    battery = 100.0
    khoti = 0
    auto_chalano = False
    level_shuru(1)


def dhakka_khelo(koto, karon, khotir_taka=0):
    # onno feature-gulo (traffic, pothchari...) dhakka lagle eta dakbe
    global lifespan, dhakka, khoti, kapuni_baki
    global dhakka_ghurni
    lifespan = max(0.0, lifespan - koto)
    dhakka += 1
    # feature 8: dhakka-r dhakkay gari jhakuni diye ektu ghure jay
    if ulta_baki <= 0:
        dhakka_ghurni = random.choice([-1, 1]) * random.uniform(60, 120)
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
    global gari_goti, gari_ghurni, gari_x
    samne = 140.0 if level != 1 else 100.0
    if level == 1:
        lokkho_x = rasta_kendro(gari_y + samne)
    else:
        lokkho_x = -HALF / 2 - DIVIDER / 2
    # samne traffic thakle pash kete jao (feature 4).
    # Ulta dike asha gari beshi bipod (druto kache ashe), tai age oder theke sori;
    # ek dike chola gari-r pichone porle tar gotite dhire jai.
    ulta_bam = ulta_dan = soja_bam = soja_dan = False
    samner_goti = None
    for t in traffic:
        dy = t["y"] - gari_y
        bam = (t["lane"] < 0) if level == 1 else (traffic_x(t) < lokkho_x)
        if t["goti"] < 0 and -40 < dy < 260 + (gari_goti - t["goti"]) * 1.6:
            if bam:
                ulta_bam = True
            else:
                ulta_dan = True
        elif t["goti"] >= 0 and -60 < dy < 260:
            if bam:
                soja_bam = True
            else:
                soja_dan = True
            if dy < 200 and (samner_goti is None or t["goti"] < samner_goti):
                samner_goti = t["goti"]
    sore = 26 if level == 1 else 0
    if ulta_bam and not ulta_dan:
        lokkho_x += sore
    elif ulta_dan and not ulta_bam:
        lokkho_x -= sore
    elif soja_bam and not soja_dan:
        lokkho_x += sore
    elif soja_dan and not soja_bam:
        lokkho_x -= sore
    pash_bondho = level == 1 and ((ulta_bam and ulta_dan) or (soja_bam and soja_dan)
                                  or (ulta_bam and soja_dan) or (ulta_dan and soja_bam))
    # rastar kaj / chhera tar (feature 7, 9): aage thekei khola pashe chole jao
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        if y1 - 420 < gari_y < y2 + GARI_ADH_LOMBA + 20:
            samne = max(45.0, min(samne, y1 - gari_y))       # kache ese gele beshi kore ghuro
            lokkho_x = rastar_majh(gari_y + samne) + khola_majh(oa, ob)
            pash_bondho = False
            break
    # pashe kono gari thakle oi dike sori na (lane bodlate giye pash theke dhakka na lage)
    amar_k = rasta_kendro(gari_y) if level == 1 else 0.0
    lokkho_k = rasta_kendro(gari_y + samne) if level == 1 else 0.0
    amar, chai = gari_x - amar_k, lokkho_x - lokkho_k
    for t in traffic:
        chora, lomba = TRAFFIC_MAP[t["dhoron"]]
        dy = t["y"] - gari_y
        if t["goti"] >= 0 and dy < -(lomba / 2 + GARI_ADH_LOMBA) + 8:
            continue                       # puro pichoner gari amar pichone thame / dhire chole
        kache_ashe = max(0.0, gari_goti - t.get("ekhon", t["goti"])) * 0.8 if dy > 0 else 0.0
        if abs(dy) < lomba / 2 + GARI_ADH_LOMBA + 25 + kache_ashe or (level >= 2 and t["goti"] < 0 and 0 < dy < 300):
            fak = GARI_ADH_CHORA + chora / 2 + 10
            # samner ulta gari theke dure sore jao; pasher gari-r dike shudhu na gelei holo
            sora = level >= 2 and t["goti"] < 0 and dy > lomba / 2 + GARI_ADH_LOMBA
            if t["lane"] > amar:
                chai = min(chai, t["lane"] - fak if sora else max(amar, t["lane"] - fak))
            else:
                chai = max(chai, t["lane"] + fak if sora else min(amar, t["lane"] + fak))
    lokkho_x = chai + lokkho_k
    chai_dik = -math.degrees(math.atan2(lokkho_x - gari_x, samne))
    bhul = chai_dik - gari_dik
    lokkho = max(-GARI_GHURNI_MAX, min(GARI_GHURNI_MAX, bhul * 2.5))
    gari_ghurni += (lokkho - gari_ghurni) * min(1.0, 5 * dt)
    chai_goti = 230.0
    # lal/holud batti-te stop line-er aage thamo (feature 5)
    thamar_dur = gari_goti * gari_goti / (2 * GARI_BRAKE) + 90
    line = samner_signal(gari_y, thamar_dur + GARI_ADH_LOMBA)
    if line is not None and (line - (gari_y + GARI_ADH_LOMBA) > 8 or gari_goti < 20):
        # (samner ongsho line perie theme thakle-o lal batti-te ar egoi na)
        chai_goti = 0.0 if line - gari_y < 140 else 90.0
    # bondho jaygar samne esheo khola pashe jete na parle (pashe gari) thame opekkha koro;
    # jete parle dhire cholo jate ghurte pari
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        dur = y1 - (gari_y + GARI_ADH_LOMBA)
        if -GARI_ADH_LOMBA < dur < gari_goti * gari_goti / (2 * GARI_BRAKE) + 140                 and amar + 26 > oa and amar - 26 < ob:
            if chai + 26 > oa and chai - 26 < ob:
                chai_goti = min(chai_goti, 0.0 if dur < 110 else 60.0)
            else:
                chai_goti = min(chai_goti, 0.0 if dur < 12 else max(25.0, min(70.0, dur)))
                if dur < 120 and gari_goti < 90:
                    # cheat-er subidha: dhire cholle pashe ektu "slide" kore khola pashe jay
                    sorbe = max(-45 * dt, min(45 * dt, chai - amar))
                    gari_x += sorbe
                    amar += sorbe
    # samne pothchari rasta paar korle thamo (feature 6)
    for p in pothchari:
        dy = p["y"] - gari_y
        if p["pora"] > 0 or not pothchari_rastay(p) or not 0 < dy < 140 + gari_goti * 0.8:
            continue
        # pothchari amar kache pouchhanor somoy kothay thakbe
        # amar pouchhate koto somoy (theme thakle - twaron diye shuru korle)
        if gari_goti > 60:
            somoy = (dy + GARI_ADH_LOMBA) / gari_goti
        else:
            somoy = math.sqrt(2 * (dy + 2 * GARI_ADH_LOMBA) / GARI_TWARON)
        porer_x = pothchari_x(p) + p["dik"] * p["goti"] * somoy
        if min(abs(pothchari_x(p) - gari_x), abs(porer_x - gari_x)) < GARI_ADH_CHORA + 16 or                 (pothchari_x(p) - gari_x) * (porer_x - gari_x) < 0:
            chai_goti = 0.0
    # thik samne kono gari thakle tar gotite cholo / ulta gari hole thamo
    pash_kato = False
    for t in traffic:
        dy = t["y"] - gari_y
        fak = GARI_ADH_CHORA + TRAFFIC_MAP[t["dhoron"]][0] / 2 + (-2 if level == 1 else 4)
        if pasher_durotto(t) < fak or (level >= 2 and abs(t["lane"] - chai) < fak):
            lomba = TRAFFIC_MAP[t["dhoron"]][1]
            if t["goti"] >= 0 and 0 < dy < lomba / 2 + GARI_ADH_LOMBA + 60 + gari_goti * 0.3:
                if t.get("ekhon", t["goti"]) < 5 and abs(t["lane"] - chai) >= fak + 4:
                    # theme thaka gari-r pash kete jao
                    pash_kato = True
                    chai_goti = min(chai_goti, 45.0 if dy > lomba / 2 + GARI_ADH_LOMBA + 30 else 0.0)
                else:
                    chai_goti = min(chai_goti, max(0.0, t.get("ekhon", t["goti"]) - 15))
            elif t["goti"] < 0 and 0 < dy < lomba / 2 + GARI_ADH_LOMBA + 140:
                if t.get("ekhon", t["goti"]) == 0 and abs(t["lane"] - chai) >= fak:
                    pash_kato = True                     # theme thaka gari-r pash diye dhire beriye jao
                    chai_goti = min(chai_goti, 45.0 if dy > lomba / 2 + GARI_ADH_LOMBA + 30 else 0.0)
                else:
                    chai_goti = 0.0
    if pash_kato and gari_goti < 50:
        # cheat-er subidha: dhire cholle pashe "slide" kore jayga kore nay
        gari_x += max(-40 * dt, min(40 * dt, chai - amar))
    if pash_bondho:
        # dui pashei gari: thamo / samner gari-r gotite cholo
        chai_goti = min(chai_goti, 0.0 if (ulta_bam or ulta_dan) else max(0.0, (samner_goti or 0.0) - 10))
    if gari_goti > chai_goti:
        gari_goti = max(chai_goti, gari_goti - GARI_BRAKE * dt)
    elif gari_goti < chai_goti:
        gari_goti = min(chai_goti, gari_goti + GARI_TWARON * dt)


def gari_update(dt):
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, chaka_ghurni
    global gas_baki, brake_baki, ghuri_baki

    if gari_atka():
        # charge / ulte jaoa / shock: chalok kichu korte pare na, gari theme jay
        gas_baki = ghuri_baki = 0.0
        brake_baki = 0.05
        gari_ghurni = 0.0
    sorbochcho = GARI_MAX_GOTI * (0.7 if level == 1 else 1.0)   # kancha rastay kom goti
    if ure_ache():
        sorbochcho = GARI_MAX_GOTI                 # akashe rasta kharap na
    elif battery <= 0:
        sorbochcho = 50.0                          # battery shesh: thele thele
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

    if auto_chalano and not gari_atka():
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
        battery_update(dt)
        charge_update(dt)
        ura_update(dt)
        gari_update(dt)
        nowrin_update(dt)
        traffic_update(dt)
        signal_update(dt)
        pedestrian_update(dt)
        chhintai_update(dt)
        # gate paar holo -> level shesh
        if gari_y >= GATE_Y:
            obostha = "jitse" if level >= 9 else "level_shesh"
    elif obostha == "dumping":
        dumping_update(dt)
    elif obostha == "porda":
        porda_update(dt)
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
            level_bodol(1)
        elif obostha == "level_shesh":
            level_bodol(level + 1)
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

    if key in (b'e', b'E'):
        if charge_obostha is None:
            charge_shuru()
        else:
            charge_thamao()
        return
    if key in (b'h', b'H'):
        horn_bajao()
        return
    if key in (b'w', b'W') and charge_obostha is not None:
        charge_thamao()
        return
    if gari_atka():
        return
    if key in (b'f', b'F'):
        ura_shuru()
    elif key in (b'x', b'X'):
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
    ez = uchu + gari_z * 0.9
    takano_z += gari_z * 0.9
    if kapuni_baki > 0:
        # dhakka lagle porda kape
        jor = 6.0 * kapuni_baki
        ex += random.uniform(-jor, jor)
        ez += random.uniform(-jor, jor)
    cam_x, cam_y = ex, ey
    tx = gari_x + dx * samne
    ty = gari_y + dy * samne
    if obostha == "dumping":
        # dumping yard: ek kona theke puro yard dekha jay emon sthir camera
        ex, ey, ez = DUMP_X - 330, DUMP_Y - 330, 300
        cam_x, cam_y = ex, ey
        gluLookAt(ex, ey, ez, DUMP_X + 20, DUMP_Y + 110, 30, 0, 0, 1)
        return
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
               ("E : charge    F : ura / landing    H : horn", (0.9, 0.9, 0.9), choto),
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
        br = (0.2, 0.85, 0.3) if battery > 40 else ((0.95, 0.75, 0.1) if battery > 20 else (0.95, 0.2, 0.15))
        bar(W - 230, H - 124, 210, 14, battery / 100.0, br, "Battery %d%%%s" % (int(battery),
            "  (urche!)" if ura_obostha is not None else ""))
        # chhoto nirdesh: charge / ura / bipod
        if obostha == "khela":
            if charge_obostha is not None:
                lekha(W / 2 - 150, 40, "CHARGE HOCCHE... (W / E chaple thamun)", (0.5, 1.0, 0.6), boro)
            elif charge_kache() is not None and gari_goti < 15 and battery < 99:
                lekha(W / 2 - 150, 40, "E chepe charge korun (%d taka / %%)" % CHARGE_DAM, (0.5, 1.0, 0.6), boro)
            elif ure_ache():
                samne_tar = [y for y in uchu_tar() if 0 < y - gari_y < 700]
                if samne_tar and int(time.time() * 4) % 2 == 0:
                    lekha(W / 2 - 170, 40, "SAMNE UCHU TAR! F chepe neme jan", (1.0, 0.4, 0.3), boro)
                else:
                    lekha(W / 2 - 110, 40, "F chaple landing", (0.8, 0.9, 1.0), choto)
            elif ulta_baki > 0:
                lekha(W / 2 - 110, 40, "AUTO ULTE GECHE!", (1.0, 0.4, 0.3), boro)
            elif bidyut_baki > 0:
                lekha(W / 2 - 60, 40, "SHOCK!", (0.6, 0.85, 1.0) if int(time.time() * 8) % 2 else (1, 1, 1),
                      GLUT_BITMAP_TIMES_ROMAN_24)
        lekha(W - 70, 12, "FPS %d" % int(fps), (0.8, 0.8, 0.8), choto)
        lekha(12, 12, "Camera: %s  (C)" % CAMERA_DHORON[camera_dhoron][4], (0.85, 0.85, 0.85), choto)
        if auto_chalano:
            lekha(W / 2 - 60, 12, "CHEAT: AUTO", (1, 0.4, 0.4), choto)
        # police / jonota tara korle upore majhe jhilmil sotorkota + koto pichone
        jhilik = int(time.time() * 4) % 2 == 0
        if police is not None and obostha == "khela":
            d = max(0, int((gari_y - police["y"]) / 4))
            chhobi2d(W / 2 - 185, H - 100, W / 2 + 185, H - 66, (0.10, 0.15, 0.55) if jhilik else (0.55, 0.08, 0.08))
            lekha(W / 2 - 170, H - 89, "POLICE TARA KORCHE!  %d m pichone" % d, (1, 1, 1), boro)
        elif jonota and obostha == "khela":
            d = max(0, int(min(gari_y - j["y"] for j in jonota) / 4))
            chhobi2d(W / 2 - 185, H - 100, W / 2 + 185, H - 66, (0.55, 0.30, 0.05) if jhilik else (0.35, 0.15, 0.05))
            lekha(W / 2 - 170, H - 89, "JONOTA TARA KORCHE!  %d m pichone" % d, (1, 1, 1), boro)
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
        elif obostha == "dumping":
            # niche choto panel (yard-ta jate dekha jay)
            chhobi2d(W / 2 - 260, 30, W / 2 + 260, 128, (0.98, 0.78, 0.12))
            chhobi2d(W / 2 - 256, 34, W / 2 + 256, 124, (0.12, 0.10, 0.06), -0.45)
            lekha(W / 2 - 236, 98, "DUMPING YARD - police rickshaw dhore niyeche", (1.0, 0.6, 0.3), boro)
            lekha(W / 2 - 236, 72, "Jorimana: %d taka    Baki taka: %d" % (JORIMANA, taka), (1, 1, 1), boro)
            lekha(W / 2 - 236, 48, "%d second por signal-er aage theke abar..." % (int(dump_baki) + 1), holud, choto)
        elif obostha == "jitse":
            porda([("APNI JITE GECHEN!", (0.4, 1.0, 0.5), GLUT_BITMAP_TIMES_ROMAN_24),
                   ("Purbachal porjonto Tesla chaliye felechen", (1, 1, 1), boro),
                   ("Jatiyo khoti: %d taka" % khoti, (1, 1, 1), choto),
                   ("R chepe abar khelun", holud, boro)])
    if obostha == "porda":
        porda_aanko(W, H)          # feature 7: level bodol-er shutter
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
    chhintai_aanko()
    dumping_yard_aanko()
    charge_station_aanko()
    rastar_kaj_aanko()
    tar_aanko()
    ura_chhaya_aanko()
    ulta_shahajjo_aanko()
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
