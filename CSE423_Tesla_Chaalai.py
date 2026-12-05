# CSE423 Lab Project: Tesla Chaalai (Section 08, Group 9)
# Step 1: base (window, camera, road, drivable rickshaw)
#
# Sudhu Lab 3 / template-e thaka OpenGL function use kora hoyeche:
#   glBegin/glEnd, glVertex3f, glColor3f, glPushMatrix/glPopMatrix, glTranslatef,
#   glRotatef, glScalef, glMatrixMode, glLoadIdentity, glViewport, glClear,
#   gluPerspective, gluLookAt, gluOrtho2D, gluNewQuadric, gluSphere, gluCylinder,
#   glutSolidCube, glRasterPos2f, glutBitmapCharacter, glutKeyboardFunc,
#   glutSpecialFunc, glutMouseFunc, glutIdleFunc, glutDisplayFunc, glutSwapBuffers,
#   glutPostRedisplay, glutInit..., glutMainLoop
#
# Controls (shuru):
#   Enter        : khela shuru
#   W / Up       : gari egiye jay
#   S / Down     : brake
#   A / Left     : bame ghora
#   D / Right    : dane ghora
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
JANALA_W, JANALA_H = 1000, 800
fovY = 65

RASTA_LOMBA = 3000       # rasta kotodur lomba (Y dik)
RASTA_CHORA = 240        # rasta-r chora (X dik)
FUTPATH_CHORA = 40

CAMERA_DURUTTO = 240     # gari theke pichone koto dure
CAMERA_UCHCHOTA = 120    # gari-r upore koto uchu

GARI_MAX_GOTI = 500.0
GARI_GOTI_PRESS = 30.0   # W chaple koto goti barbe
GARI_BRAKE_PRESS = 70.0  # S chaple koto goti komle
GARI_GHARSHON = 60.0     # chal na dile proti second-e koto kombe
GARI_GHURNI_MAX = 35.0   # samner chaka koto degree ghurbe
GARI_GHURNI_PRESS = 7.0  # A/D chaple koto degree
CHAKA_BASHARDHO = 12

# ---------------------------------------------------------------- khela obostha
khela_shuru = False
ager_somoy = None
quadric = None

# gari
gari_x = 0.0
gari_y = 40.0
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
def box(x, y, z, sx, sy, sz, rong):
    # (x,y,z) kendro, (sx,sy,sz) size
    glColor3f(*rong)
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(sx, sy, sz)
    glutSolidCube(1)
    glPopMatrix()


def golok(x, y, z, r, rong, sz=1.0):
    glColor3f(*rong)
    glPushMatrix()
    glTranslatef(x, y, z)
    gluSphere(get_quadric(), r, 14, 10)
    glPopMatrix()


def dondo(x, y, z, r, uchchota, rong):
    # ulombo cylinder (z dike)
    glColor3f(*rong)
    glPushMatrix()
    glTranslatef(x, y, z)
    gluCylinder(get_quadric(), r, r, uchchota, 12, 1)
    glPopMatrix()


# ---------------------------------------------------------------- rasta
def quad_aanko(x1, y1, x2, y2, z, rong):
    glColor3f(*rong)
    glBegin(GL_QUADS)
    glVertex3f(x1, y1, z)
    glVertex3f(x2, y1, z)
    glVertex3f(x2, y2, z)
    glVertex3f(x1, y2, z)
    glEnd()


# dui pashe bari-ghor, gach, megh egulo ekbar-i ager theke thik kore rakhi
def pash_tairi():
    random.seed(423)
    rong_talika = [(0.93, 0.45, 0.35), (0.98, 0.78, 0.30), (0.40, 0.65, 0.85),
                   (0.92, 0.88, 0.80), (0.65, 0.45, 0.75), (0.95, 0.60, 0.25),
                   (0.55, 0.78, 0.55)]
    bari = []
    gach = []
    batti = []
    y = 40.0
    while y < RASTA_LOMBA:
        for dik in (-1, 1):
            chora = random.choice([70, 90, 110])
            uchcho = random.choice([90, 140, 190, 260])
            x = dik * (RASTA_CHORA / 2 + FUTPATH_CHORA + 20 + chora / 2)
            bari.append((x, y, chora, random.choice([80, 100]), uchcho,
                         random.choice(rong_talika), dik))
        y += 110
    y = 20.0
    while y < RASTA_LOMBA:
        for dik in (-1, 1):
            gach.append((dik * (RASTA_CHORA / 2 + 22), y + random.randint(-15, 15)))
        y += 170
    y = 90.0
    while y < RASTA_LOMBA:
        for dik in (-1, 1):
            batti.append((dik * (RASTA_CHORA / 2 + 8), y))
        y += 240
    megh = []
    for i in range(14):
        megh.append((random.randint(-1100, 1100), random.randint(0, RASTA_LOMBA + 400),
                     random.randint(520, 700), random.randint(40, 70)))
    doorer_bari = []
    for i in range(26):
        doorer_bari.append((random.randint(-1300, 1300), random.randint(600, RASTA_LOMBA + 500),
                            random.randint(70, 140), random.randint(180, 420),
                            random.choice([(0.55, 0.62, 0.78), (0.62, 0.68, 0.82), (0.50, 0.55, 0.70)])))
    return bari, gach, batti, megh, doorer_bari


BARI, GACH, BATTI, MEGH, DOORER_BARI = pash_tairi()


def akash_aanko():
    # akash = camera-r charpashe bishal golok (vitor theke dekha jay)
    glPushMatrix()
    glTranslatef(gari_x, gari_y, 0)
    glColor3f(0.45, 0.72, 0.95)
    gluSphere(get_quadric(), 2800, 16, 12)
    glPopMatrix()
    # megh
    for (mx, my, mz, mr) in MEGH:
        golok(mx, my, mz, mr, (1, 1, 1))
        golok(mx + mr * 0.9, my + 15, mz - 8, mr * 0.75, (0.97, 0.97, 1))
        golok(mx - mr * 0.9, my - 15, mz - 8, mr * 0.7, (0.97, 0.97, 1))


def rasta_aanko():
    half = RASTA_CHORA / 2
    # ghash / mati
    quad_aanko(-2500, -400, 2500, RASTA_LOMBA + 700, 0, (0.42, 0.78, 0.30))
    # futpath: iter (lal-badami) tile
    y = 0
    k = 0
    while y < RASTA_LOMBA:
        rong = (0.70, 0.38, 0.28) if k % 2 == 0 else (0.62, 0.32, 0.24)
        quad_aanko(-half - FUTPATH_CHORA, y, -half, y + 20, 2.5, rong)
        quad_aanko(half, y, half + FUTPATH_CHORA, y + 20, 2.5, rong)
        y += 20
        k += 1
    # kinara: holud-kalo curb (ektu uchu)
    k = 0
    y = 0
    while y < RASTA_LOMBA:
        rong = (0.98, 0.82, 0.10) if k % 2 == 0 else (0.08, 0.08, 0.08)
        box(-half - 3, y + 15, 3, 6, 30, 6, rong)
        box(half + 3, y + 15, 3, 6, 30, 6, rong)
        y += 30
        k += 1
    # pitch
    quad_aanko(-half, 0, half, RASTA_LOMBA, 1, (0.30, 0.30, 0.33))
    # majher dag (holud)
    y = 0
    while y < RASTA_LOMBA:
        quad_aanko(-3, y, 3, y + 40, 1.5, (1.0, 0.85, 0.15))
        y += 80
    # dui pashe sada rekha
    quad_aanko(-half + 6, 0, -half + 10, RASTA_LOMBA, 1.5, (0.95, 0.95, 0.95))
    quad_aanko(half - 10, 0, half - 6, RASTA_LOMBA, 1.5, (0.95, 0.95, 0.95))
    # zebra / lane dag (tinti lane)
    y = 20
    while y < RASTA_LOMBA:
        for lx in (-half / 2, half / 2):
            quad_aanko(lx - 2, y, lx + 2, y + 25, 1.5, (0.85, 0.85, 0.85))
        y += 70


def pash_aanko():
    # doorer sohor
    for (bx, by, bc, bu, brong) in DOORER_BARI:
        box(bx, by, bu / 2, bc, bc, bu, brong)
    # kache bari-ghor (dukan)
    for (x, y, chora, gabhirota, uchcho, rong, dik) in BARI:
        box(x, y, uchcho / 2, chora, gabhirota, uchcho, rong)
        # dokaner chad (awning) rastar dike
        ax = x - dik * (chora / 2 + 6)
        box(ax, y, 48, 14, gabhirota - 10, 4, (0.85, 0.15, 0.15))
        # janala
        jx = x - dik * (chora / 2 + 0.6)
        zz = 80
        while zz < uchcho - 20:
            box(jx, y, zz, 1.5, 26, 20, (0.25, 0.35, 0.55))
            zz += 45
    # gach
    for (gx, gy) in GACH:
        dondo(gx, gy, 0, 5, 40, (0.45, 0.28, 0.12))
        golok(gx, gy, 62, 26, (0.12, 0.55, 0.15))
        golok(gx + 10, gy, 82, 18, (0.18, 0.65, 0.20))
    # batti (street light) + bidyut khuti
    for (lx, ly) in BATTI:
        dondo(lx, ly, 0, 2.5, 160, (0.35, 0.35, 0.38))
        box(lx, ly, 158, 30, 3, 3, (0.3, 0.3, 0.32))
        golok(lx, ly, 100, 5, (1.0, 0.95, 0.55))
    # tarer jot (dhakar moto): khuti theke khuti, ektu jhule thaka
    for dik in (-1, 1):
        x0 = dik * (RASTA_CHORA / 2 + 8)
        for t in range(4):
            dx = (t - 1.5) * 6
            ucchota = 154 - t * 3
            y = 90.0
            while y + 240 < RASTA_LOMBA:
                # 6 tukra-y ekta jhola tar
                for j in range(6):
                    ya = y + j * 40
                    jhul = 10 * math.sin(math.pi * (j + 0.5) / 6)
                    box(x0 + dx, ya + 20, ucchota - jhul, 0.8, 40, 0.8, (0.08, 0.08, 0.08))
                y += 240
    # rastar opor diye aara-aari tar
    y = 90.0
    while y < RASTA_LOMBA:
        box(0, y, 165, RASTA_CHORA + 20, 0.8, 0.8, (0.08, 0.08, 0.08))
        box(0, y + 3, 160, RASTA_CHORA + 20, 0.8, 0.8, (0.1, 0.1, 0.1))
        y += 240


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
    # x1 theke x2 porjonto choto rongin LED bindu
    i = shuru
    x = x1
    while x <= x2 + 0.1:
        box(x, y, z, 3, 1.5, 3, LED_RONG[i % len(LED_RONG)])
        x += dhap
        i += 1


def led_khara(x, y, z1, z2, dhap=6, shuru=0):
    i = shuru
    z = z1
    while z <= z2 + 0.1:
        box(x, y, z, 1.5, 3, 3, LED_RONG[i % len(LED_RONG)])
        z += dhap
        i += 1


def rickshaw_aanko():
    glPushMatrix()
    glTranslatef(gari_x, gari_y, CHAKA_BASHARDHO)
    glRotatef(gari_dik, 0, 0, 1)

    pichon = -46          # pichoner panel-er y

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
    jhalor_rong = [(1.0, 0.85, 0.1), (0.1, 0.8, 0.3), (1.0, 1.0, 1.0), (0.2, 0.5, 1.0)]
    i = 0
    x = -26
    while x <= 26:
        box(x, pichon - 2, 76, 3, 2, 7, jhalor_rong[i % 4])   # pichoner jhalor
        box(x, 25, 76, 3, 2, 7, jhalor_rong[(i + 1) % 4])     # samner jhalor
        x += 5
        i += 1
    y = pichon
    while y <= 25:
        box(-28, y, 76, 2, 3, 7, jhalor_rong[i % 4])
        box(28, y, 76, 2, 3, 7, jhalor_rong[(i + 2) % 4])
        y += 6
        i += 1

    # ---- chalok (rider), samne bose ache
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


# ---------------------------------------------------------------- update
def gari_update(dt):
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, chaka_ghurni

    # chal na dile goti dhire dhire kombe
    gari_goti = max(0.0, gari_goti - GARI_GHARSHON * dt)

    # samner chaka dhire dhire majhe fire ashe
    if gari_ghurni > 0:
        gari_ghurni = max(0.0, gari_ghurni - 40.0 * dt)
    elif gari_ghurni < 0:
        gari_ghurni = min(0.0, gari_ghurni + 40.0 * dt)

    # ghurni onujayi gari-r dik bodlay (goti kom hole kom ghurbe)
    ghurar_shokti = min(1.0, gari_goti / 100.0)
    gari_dik += gari_ghurni * 1.8 * ghurar_shokti * dt

    dx, dy = samner_dik(gari_dik)
    gari_x += dx * gari_goti * dt
    gari_y += dy * gari_goti * dt

    # rasta-r bhitore rakha
    seema_x = RASTA_CHORA / 2 - 30
    gari_x = max(-seema_x, min(seema_x, gari_x))
    gari_y = max(20.0, min(RASTA_LOMBA - 20.0, gari_y))

    # chaka ghure
    chaka_ghurni += (gari_goti * dt / CHAKA_BASHARDHO) * 57.2958


def idle():
    global ager_somoy
    ekhon = time.time()
    if ager_somoy is None:
        ager_somoy = ekhon
    dt = min(0.05, ekhon - ager_somoy)
    ager_somoy = ekhon

    if khela_shuru:
        gari_update(dt)
        traffic_update(dt)
        signal_update(dt)
        pedestrian_update(dt)
    glutPostRedisplay()


# ---------------------------------------------------------------- input
def keyboard_listener(key, x, y):
    global khela_shuru, gari_goti, gari_ghurni

    if key == b'\r':
        khela_shuru = True
        return
    if not khela_shuru:
        return

    if key in (b'w', b'W'):
        gari_goti = min(GARI_MAX_GOTI, gari_goti + GARI_GOTI_PRESS)
    elif key in (b's', b'S'):
        gari_goti = max(0.0, gari_goti - GARI_BRAKE_PRESS)
    elif key in (b'a', b'A'):
        gari_ghurni = min(GARI_GHURNI_MAX, gari_ghurni + GARI_GHURNI_PRESS)
    elif key in (b'd', b'D'):
        gari_ghurni = max(-GARI_GHURNI_MAX, gari_ghurni - GARI_GHURNI_PRESS)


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
def camera_thik_koro():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, JANALA_W / JANALA_H, 0.1, 5000)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    dx, dy = samner_dik(gari_dik)
    ex = gari_x - dx * CAMERA_DURUTTO
    ey = gari_y - dy * CAMERA_DURUTTO
    ez = CAMERA_UCHCHOTA
    gluLookAt(ex, ey, ez, gari_x, gari_y, 40, 0, 0, 1)


# ---------------------------------------------------------------- display
def show_screen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, JANALA_W, JANALA_H)

    camera_thik_koro()

    akash_aanko()
    rasta_aanko()
    pash_aanko()
    traffic_aanko()
    signal_aanko()
    pedestrian_aanko()
    rickshaw_aanko()

    if not khela_shuru:
        draw_text(390, 450, "TESLA CHAALAI")
        draw_text(360, 410, "Enter chaple khela shuru hobe")
    else:
        draw_text(10, 770, "Goti: %d" % int(gari_goti))
        draw_text(10, 745, "W/S = egao/brake   A/D = ghoro")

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
