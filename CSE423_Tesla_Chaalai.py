# CSE423 Lab Project: TESLA CHAALAI  (Section 08, Group 9) - ekta file-ei puro khela
#   Shuvo Datta (21101241): Feature 4, 5, 6
#   Md Asraful Islam Emon (21301012): Feature 1, 2, 3
#   Nowrin Tanhiad (23301677): Feature 7, 8, 9
#
# Battery auto-rickshaw chaliye gram theke 300 Feet (Purbachal) porjonto 9 ta elaka.
# Sudhu Lab 3 template-e thaka OpenGL/GLU/GLUT function use kora hoyeche (glEnable nei):
#   glBegin/glEnd, glVertex3f, glColor3f, glPushMatrix/glPopMatrix, glTranslatef, glRotatef,
#   glScalef, glMatrixMode, glLoadIdentity, glViewport, glClear, gluPerspective, gluLookAt,
#   gluOrtho2D, gluNewQuadric, gluSphere, gluCylinder, glutSolidCube, glRasterPos2f,
#   glutBitmapCharacter, glutInit..., glutKeyboardFunc, glutSpecialFunc, glutMouseFunc,
#   glutIdleFunc, glutDisplayFunc, glutSwapBuffers, glutPostRedisplay, glutMainLoop
#
# Controls:
#   Enter : shuru          W / Up : gas            S / Down : brake (theme gele pichone)
#   Space : shokto brake   A / Left, D / Right : ghora
#   C : camera bodlao      V : pichone dekho       H : horn       P : thamao
#   R : abar shuru         X : cheat (nije chole)
#   Charging zone-e S diye thamlei nije charge hoy;  F : (shudhu 300 Feet) ura / landing
#
# File-er kon jaygay ki (protita feature nijer block-e, sob kichu ek jaygay):
#   line   50  SADHARON 1 settings ar khelar sadharon obostha (shob feature-i
#   line  109  SADHARON 2 aankar kram - "painter's algorithm"
#   line  554  SADHARON 3 aankar choto helper (box, golok, lekha, manush, phul
#   line  993  SADHARON 4 drishyo / scenery - rasta, bari-ghor, gach, akash, e
#   line 2122  FEATURE 1  Rickshaw Driving and Steering  [Md Asraful Islam Emon]
#   line 2876  FEATURE 2  Roadside Charging Sequence  [Md Asraful Islam Emon]
#   line 3079  FEATURE 3  Rickshaw Takeoff, Flight, and Landing  [Md Asraful Islam Emon]
#   line 3197  FEATURE 4  Moving Traffic and Wrong-Way Rickshaws  [Shuvo Datta]
#   line 3698  FEATURE 5  Traffic Signal, Police Chase, and Battery Wire Cut  [Shuvo Datta]
#   line 4150  FEATURE 6  Pedestrian Collision and Crowd Chase  [Shuvo Datta]
#   line 4743  FEATURE 7  Level Transitions and Roadwork Diversion  [Nowrin Tanhiad]
#   line 5227  FEATURE 8  Vehicle Collision Response and Rollover  [Nowrin Tanhiad]
#   line 5387  FEATURE 9  Power-Line Hazards and Electrical Crash Animation  [Nowrin Tanhiad]
#   line 5601  SADHARON 5 khelar kathamo - protita frame-e update (idle), key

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


# ##############################################################################################
# SADHARON 1: settings ar khelar sadharon obostha (shob feature-i eta use kore)
# ##############################################################################################

JANALA_W, JANALA_H = 1280, 720    # boro janala (16:9); template-er glutInitWindowSize diyei
# Depth test (GL_DEPTH_TEST): buX Lab Plan, Lab Projects niyom 5 -
# "if you need better visualization, you can use GL_Depth() if you want." Tai eta chalu.
# Kache-r jinish dur-er jinish-ke shothik bhabe dheke dey (painter's kram-er bhul thake na).
# False korle age-r moto shudhu painter's algorithm.
GOBHIRATA_CHALU = True
fovY = 62
RASTA_LOMBA = 4600       # rasta kotodur lomba (Y dik); gate-er porew rasta chole (notun elakay dhoka)
RASTA_CHORA = 760        # rasta-r chora (X dik), majhe divider
FUTPATH_CHORA = 60
ager_somoy = None
quadric = None
level = 1                # 1 = gramer rasta
cam_x, cam_y = 0.0, 0.0  # camera kothay
cam_dekha = (0.0, -100.0, 100.0, 0.0, 0.0, 0.0)  # camera (chokh x,y,z, takano x,y,z)
DEKHA = 1600             # koto dur porjonto aanka hobe (dhir PC-te nije kome)
DEKHA_LOKKHO = 1600      # DEKHA dhire dhire ei dike jay
HALKA = False            # G: graphics LOW (kom dur, dure kom khutinati) - dhir PC-te beshi FPS
LOD_DUR = 900.0          # er beshi dure gari/police shudhu mota box (LOW-e 450)
CHHOTO_DUR, CHHOTO_ANUPAT = 450.0, 0.012   # dure-r chhoto jinish bad (LOW-e 250, 0.02)
fps = 0.0
fps_gona = 0
fps_shuru = 0.0


def get_quadric():
    global quadric
    if quadric is None:
        quadric = gluNewQuadric()
    return quadric


def gari_atka():
    # ei somoy chalok gari chalate pare na
    return ulta_baki > 0 or bidyut_baki > 0 or truck_shesh_baki > 0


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
lal_baki = 0.0           # dhakka-r por porda-r dhare lal frame aro koto second
auto_chalano = False     # cheat: X chaple rickshaw nije chole
# Level 9 shesh hole: B = bari firi (hishab dekhe shesh), K = arek khep (abar gram theke,
# DIN 2, DIN 3 ... protita din-e ektu kothin). Din 1 sokal, Din 2 bikel, Din 3 raat, abar sokal.
din = 1                  # kotodin (khep) cholche
mot_somoy = 0.0          # shob mile koto second chalalam
mot_jatri = 0            # shob mile koyjon jatri pouchhe dilam
din_banner = 0.0         # "DIN 2 - BIKEL" boro lekha koto second dekhabe


def khobor_dao(lekha, somoy=2.5):
    global khobor, khobor_baki
    khobor = lekha
    khobor_baki = somoy


def khela_shesh(karon):
    global obostha, shesh_karon, kapuni_baki
    obostha = "khela_shesh"
    shesh_karon = karon
    kapuni_baki = 0.6


# ##############################################################################################
# SADHARON 2: aankar kram - "painter's algorithm"
#   Lab template-e glEnable(GL_DEPTH_TEST) nei, tai OpenGL nije jane na kon jinish samne. Tai
#   ek frame-er shob jinish age list-e jomai, tarpor camera theke DUR-er jinish age, KACHER
#   jinish pore aanki (shilpi jemon age pahar, tarpor samner gach aanke).
#   Ekhaner choto function-gulo template-er function-i dake:
#     mat_dhoro / mat_chharo = glPushMatrix / glPopMatrix,  sorao = glTranslatef,
#     ghorao = glRotatef,  boro_koro = glScalef,  aanka_shuru / aanka_shesh = glBegin / glEnd,
#     bindu = glVertex3f,  rong_dao = glColor3f,  gol_aanko = gluSphere,
#     nol_aanko = gluCylinder,  ghonok_aanko = glutSolidCube
# ##############################################################################################

# Lab-er 3D template-e glEnable(GL_DEPTH_TEST) nei, tai OpenGL nije bujhe na kon jinish
# samne ar kon jinish pichone. Tai "painter's algorithm": ek frame-er shob jinish age
# ekta list-e jomai, tarpor camera theke DUR theke KACHE kore aanki (shilpi jemon age
# pichoner pahar, tarpor samner gach aanke). Shudhu template-er function-i use hoy:
# glPushMatrix/glPopMatrix, glTranslatef, glRotatef, glScalef, glBegin/glEnd,
# glColor3f, glVertex3f, gluSphere, gluCylinder, glutSolidCube.
#
# rekord = False thakle nicher function-gulo shoja OpenGL dake (HUD/akash-er jonno).
rekord = False
kaj_list = []            # (gobhirota, [kaj...], sajao) - ek ekta jinish (gach, bari, gari)
dol = None               # ekhon je jinish aanka hocche tar kaj-gulo (likhar kram-e thake)
dol_gobhir = 0
dol_sajao = False
guchchho_na = False      # True hole puro jinish ek guchchho (bhag kora hoy na)
dol_ek = False
dol_bondho = False
lagano = False           # True hole notun kaj ager kaj-er gaye lagano (tar thik pore aanka hoy)       # True hole jinish-er ongsho-gulo alada alada sajano (camera jinish-er bhitore)
bhitore_sajao = False    # True hole jinish-er bhitorer kaj-o dur theke kache sajano hoy
pichon_list = []         # diganter deyal: shobar age
mati_list = []           # rasta/matir stor: likhar kram-ei age aanka hoy
upor_mati_list = []      # flyover-er rasta: matir porer stor
mati_jor = False         # True hole jinish-ta jor kore matir stor-e jay (jemon flyover-er rasta)
cur_ops = ()             # ekhon porjonto kon kon translate/rotate/scale hoyeche
cur_M = (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0)   # local -> world
loc_cam = (0.0, 0.0, 0.0)  # camera local hisebe kothay (box-er kon mukh dekha jay)
mat_stack = []
cur_rong = (1.0, 1.0, 1.0)
cur_block = None
chokh = (0.0, 0.0, 0.0)  # camera (world)
drishti = (0.0, 1.0, 0.0)  # camera kon dike takiye ache (matir somantorale)
drishti3 = (0.0, 1.0, 0.0)
dol_ref = None           # gari-r nijer frame (gari hele gele-o tar bhitorer kram thik rakhte)


def painter_shuru(ex, ey, ez, tx, ty, tz):
    # frame-er shuru-te: camera kothay, kon dike dekhche
    global rekord, kaj_list, mati_list, pichon_list, upor_mati_list, cur_ops, cur_M, loc_cam, mat_stack, chokh, drishti
    global dol, dol_gobhir, drishti3
    dx, dy, dz = tx - ex, ty - ey, tz - ez
    chokh = (ex, ey, ez)
    l3 = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0
    drishti3 = (dx / l3, dy / l3, dz / l3)
    lh = math.sqrt(dx * dx + dy * dy)
    if lh > 1.6 * abs(dz):
        # shudhu matir somantorale durotto: deyal-er gaye lagano jinish (poster, light)
        # upore-niche thakleo deyal-er age aanka hoy
        drishti = (dx / lh, dy / lh, 0.0)
    else:
        l = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0     # upor theke dekha camera
        drishti = (dx / l, dy / l, dz / l)
    rekord = True
    kaj_list = []
    mati_list = []
    pichon_list = []
    upor_mati_list = []
    cur_ops = ()
    cur_M = (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0)
    loc_cam = chokh
    mat_stack = []
    dol = None
    dol_gobhir = 0


def dol_shuru():
    # ekta jinish (gach/bari/gari) shuru: er bhitorer shob kaj ek sathe thakbe
    global dol, dol_gobhir, dol_sajao, dol_ref, dol_ek
    dol_gobhir += 1
    if dol_gobhir == 1 and not dol_bondho:
        dol = []
        dol_sajao = bhitore_sajao
        dol_ek = guchchho_na
        dol_ref = None


def dol_shesh():
    global dol, dol_gobhir
    dol_gobhir -= 1
    if dol_gobhir == 0:
        if dol and dol_sajao:
            g = 0.0
            for k in dol:
                g += k[0]
            dol.sort(key=lambda k: k[4], reverse=True)
            kaj_list.append((g / len(dol), dol))
        elif dol and dol_ek:
            kaj_list.append((guchchho_gobhir(dol), dol))
        elif dol:
            # likhar kram-e pashapashi ar kache-kache thaka kaj-gulo ek guchchho
            # (board + tar lekha ek sathe), dure-dure thaka ongsho alada guchchho
            guchchho = [dol[0]]
            nongor = dol[0][0]
            for k in dol[1:]:
                if abs(k[0] - nongor) > 80:
                    kaj_list.append((guchchho_gobhir(guchchho), guchchho))
                    guchchho = []
                    nongor = k[0]
                guchchho.append(k)
            kaj_list.append((guchchho_gobhir(guchchho), guchchho))
        dol = None


def guchchho_gobhir(g):
    t = 0.0
    for k in g:
        t += k[0]
    return t / len(g)


def mat_dhoro():
    if not rekord:
        glPushMatrix()
        return
    mat_stack.append((cur_ops, cur_M, loc_cam))
    dol_shuru()


def mat_chharo():
    global cur_ops, cur_M, loc_cam
    if not rekord:
        glPopMatrix()
        return
    cur_ops, cur_M, loc_cam = mat_stack.pop()
    dol_shesh()


def sorao(x, y, z):
    global cur_ops, cur_M, loc_cam
    if not rekord:
        glTranslatef(x, y, z)
        return
    a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
    cur_M = (a, b, c, d, e, f, g, h, i,
             tx + a * x + b * y + c * z, ty + d * x + e * y + f * z, tz + g * x + h * y + i * z)
    cur_ops = cur_ops + ((0, x, y, z),)
    loc_cam = (loc_cam[0] - x, loc_cam[1] - y, loc_cam[2] - z)


def ghorao(kon, ax, ay, az):
    global cur_ops, cur_M, loc_cam
    if not rekord:
        glRotatef(kon, ax, ay, az)
        return
    if kon == 0:
        return
    l = math.sqrt(ax * ax + ay * ay + az * az)
    ax, ay, az = ax / l, ay / l, az / l
    r = math.radians(kon)
    co, si = math.cos(r), math.sin(r)
    t = 1 - co
    # rotation matrix (OpenGL-er glRotatef-er motoi)
    r00 = t * ax * ax + co;      r01 = t * ax * ay - si * az; r02 = t * ax * az + si * ay
    r10 = t * ax * ay + si * az; r11 = t * ay * ay + co;      r12 = t * ay * az - si * ax
    r20 = t * ax * az - si * ay; r21 = t * ay * az + si * ax; r22 = t * az * az + co
    a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
    cur_M = (a * r00 + b * r10 + c * r20, a * r01 + b * r11 + c * r21, a * r02 + b * r12 + c * r22,
             d * r00 + e * r10 + f * r20, d * r01 + e * r11 + f * r21, d * r02 + e * r12 + f * r22,
             g * r00 + h * r10 + i * r20, g * r01 + h * r11 + i * r21, g * r02 + h * r12 + i * r22,
             tx, ty, tz)
    cur_ops = cur_ops + ((1, kon, ax, ay, az),)
    px, py, pz = loc_cam
    # ulta ghuriye camera-ke local-e ana (rotation-er transpose)
    loc_cam = (r00 * px + r10 * py + r20 * pz, r01 * px + r11 * py + r21 * pz, r02 * px + r12 * py + r22 * pz)


def boro_koro(sx, sy, sz):
    global cur_ops, cur_M, loc_cam
    if not rekord:
        glScalef(sx, sy, sz)
        return
    a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
    cur_M = (a * sx, b * sy, c * sz, d * sx, e * sy, f * sz, g * sx, h * sy, i * sz, tx, ty, tz)
    cur_ops = cur_ops + ((2, sx, sy, sz),)
    loc_cam = (loc_cam[0] / sx, loc_cam[1] / sy, loc_cam[2] / sz)


def world_bindu(x, y, z):
    a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
    return (tx + a * x + b * y + c * z, ty + d * x + e * y + f * z, tz + g * x + h * y + i * z)


def gobhirota(wx, wy, wz):
    # camera theke samner dike koto dur (dur = boro)
    return (wx - chokh[0]) * drishti[0] + (wy - chokh[1]) * drishti[1] + (wz - chokh[2]) * drishti[2]


def kaj_rakho(cx, cy, cz, dhoron, data, mati=False):
    wx, wy, wz = world_bindu(cx, cy, cz)
    if mati_jor:
        upor_mati_list.append((0.0, cur_ops, dhoron, data, 0.0))
        return
    if mati:
        # matir stor
        mati_list.append((0.0, cur_ops, dhoron, data, 0.0))
        return
    g = gobhirota(wx, wy, wz)
    if dol is not None:
        if dol_sajao and lagano and dol:
            # ager jinish-er gaye lagano (chaka-r hub/bolt): thik tar porei aanka
            g2 = dol[-1][4] - 0.001
        elif dol_sajao:
            g2 = gari_frame_gobhir(wx, wy, wz)
        else:
            g2 = g
        dol.append((g, cur_ops, dhoron, data, g2))
    else:
        kaj_list.append((g, [(g, cur_ops, dhoron, data, g)]))


def gari_frame_gobhir(wx, wy, wz):
    # gari-r nijer frame-e (gari hele/ulte gele-o) camera theke samner dike durotto
    global dol_ref
    if dol_ref is None:
        a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
        # frame-er tin aksh (scale bad diye)
        ax = (a, d, g); ay = (b, e, h); az = (c, f, i)
        def norm(v):
            l = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) or 1.0
            return (v[0] / l, v[1] / l, v[2] / l)
        ax, ay, az = norm(ax), norm(ay), norm(az)
        vx = drishti3[0] * ax[0] + drishti3[1] * ax[1] + drishti3[2] * ax[2]
        vy = drishti3[0] * ay[0] + drishti3[1] * ay[1] + drishti3[2] * ay[2]
        vz = drishti3[0] * az[0] + drishti3[1] * az[1] + drishti3[2] * az[2]
        l = math.sqrt(vx * vx + vy * vy)
        if l < 1.6 * abs(vz):
            # upor theke dekha: 3D durotto
            dol_ref = drishti3
        else:
            vx, vy = vx / l, vy / l
            # gari-r frame-er "matir somantorale" dik, world-e firiye
            dol_ref = (ax[0] * vx + ay[0] * vy, ax[1] * vx + ay[1] * vy, ax[2] * vx + ay[2] * vy)
    return (wx - chokh[0]) * dol_ref[0] + (wy - chokh[1]) * dol_ref[1] + (wz - chokh[2]) * dol_ref[2]


def block_kato():
    # khola glBegin block-er majhe box/golok ele: ekhon porjonto-r quad alada kaj hoye jay,
    # jate likhar kram thik thake
    global cur_block
    if cur_block is not None and len(cur_block) > 1:
        rong = cur_rong
        aanka_shesh()
        cur_block = [rong + (0,)]


def rong_dao(r, g, b):
    global cur_rong
    if not rekord:
        glColor3f(r, g, b)
        return
    cur_rong = (r, g, b)
    if cur_block is not None:
        cur_block.append((r, g, b, 0))


def aanka_shuru(mode):
    global cur_block
    if not rekord:
        glBegin(mode)
        return
    cur_block = [cur_rong + (0,)]


def bindu(x, y, z):
    if not rekord:
        glVertex3f(x, y, z)
        return
    cur_block.append((x, y, z))


def aanka_shesh():
    global cur_block
    if not rekord:
        glEnd()
        return
    data = cur_block
    cur_block = None
    n = 0
    sx = sy = sz = 0.0
    zmin, zmax = 1e9, -1e9
    xmin, xmax, ymin, ymax = 1e9, -1e9, 1e9, -1e9
    for p in data:
        if len(p) == 3:
            n += 1
            sx += p[0]; sy += p[1]; sz += p[2]
            if p[2] < zmin: zmin = p[2]
            if p[2] > zmax: zmax = p[2]
            if p[0] < xmin: xmin = p[0]
            if p[0] > xmax: xmax = p[0]
            if p[1] < ymin: ymin = p[1]
            if p[1] > ymax: ymax = p[1]
    if n == 0:
        return
    if xmax - xmin > 2000 and ymax - ymin > 2000 and zmax - zmin > 1.0:
        # camera-r charpashe diganter deyal (pahar/gach-er sari): shobar pichone
        pichon_list.append((0.0, cur_ops, 0, data, 0.0))
        return
    cx, cy, cz = sx / n, sy / n, sz / n
    # chapta ar matir kache (rasta, dag, chhaya) -> matir stor
    mati = zmax - zmin < 1.0 and world_bindu(cx, cy, cz)[2] < 16.0
    if dol is None and not mati and not mati_jor and (xmax - xmin > 300 or ymax - ymin > 300):
        # lomba jinish (divider, tar, deyal): protita quad alada, nahole majhkhaner
        # durotto diye sajale kacher jinish-er upor chole ase
        rong = data[0]
        tukra = [rong]
        gona = 0
        for p in data[1:]:
            if len(p) == 4:
                rong = p
                tukra.append(p)
                continue
            tukra.append(p)
            gona += 1
            if gona == 4:
                quad_tukra(tukra)
                tukra = [rong]
                gona = 0
        return
    kaj_rakho(cx, cy, cz, 0, data, mati)


def quad_tukra(tukra):
    # ekta quad (rong shoho); 300-er beshi lomba hole 200-er tukra kore alada kaj
    v = [q for q in tukra if len(q) == 3]
    rongs = [q for q in tukra if len(q) == 4]
    rong = rongs[-1]
    v0, v1, v2, v3 = v
    def dur(a, b):
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)
    def lerp(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)
    l01, l12 = dur(v0, v1), dur(v1, v2)
    L = max(l01, l12)
    zs = (v0[2], v1[2], v2[2], v3[2])
    cx, cy, cz = (v0[0] + v1[0] + v2[0] + v3[0]) / 4, (v0[1] + v1[1] + v2[1] + v3[1]) / 4, sum(zs) / 4
    if max(zs) - min(zs) < 1.0 and world_bindu(cx, cy, cz)[2] < 16.0:
        kaj_rakho(cx, cy, cz, 0, tukra, True)          # chapta nichu: matir stor
        return
    if L <= 300:
        kaj_rakho(cx, cy, cz, 0, tukra)
        return
    n = int(L / 200) + 1
    for i in range(n):
        t0, t1 = i / float(n), (i + 1) / float(n)
        if l01 >= l12:
            a, b, c, d = lerp(v0, v1, t0), lerp(v0, v1, t1), lerp(v3, v2, t1), lerp(v3, v2, t0)
        else:
            a, b, c, d = lerp(v0, v3, t0), lerp(v1, v2, t0), lerp(v1, v2, t1), lerp(v0, v3, t1)
        kaj_rakho((a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4,
                  (a[2] + b[2] + c[2] + d[2]) / 4, 0, [rong, a, b, c, d])


def gol_aanko(r, slices, stacks):
    if not rekord:
        gluSphere(get_quadric(), r, slices, stacks)
        return
    block_kato()
    kaj_rakho(0.0, 0.0, 0.0, 1, (cur_rong, r, slices, stacks))


def nol_aanko(r1, r2, h, slices, stacks):
    if not rekord:
        gluCylinder(get_quadric(), r1, r2, h, slices, stacks)
        return
    block_kato()
    kaj_rakho(0.0, 0.0, h * 0.5, 2, (cur_rong, r1, r2, h, slices, stacks))


def ghonok_aanko(s):
    if not rekord:
        glutSolidCube(s)
        return
    block_kato()
    kaj_rakho(0.0, 0.0, 0.0, 3, (cur_rong, s))


def ops_lagao(ops):
    for op in ops:
        if op[0] == 0:
            glTranslatef(op[1], op[2], op[3])
        elif op[0] == 1:
            glRotatef(op[1], op[2], op[3], op[4])
        else:
            glScalef(op[1], op[2], op[3])


def painter_shesh():
    # shob jinish dur theke kache aanka (mati age, tarpor baki shob)
    global rekord
    rekord = False
    kaj_list.sort(key=lambda k: k[0], reverse=True)
    shob = pichon_list + mati_list + upor_mati_list
    for (_, kaj) in kaj_list:
        shob.extend(kaj)
    age_ops = None
    quad_cholche = False
    bindu_gl, rong_gl, lomba = glVertex3f, glColor3f, len      # local nam: Python-e druto
    if True:
        for (_, ops, dhoron, data, _g) in shob:
            if ops is not age_ops:
                if quad_cholche:
                    glEnd()
                    quad_cholche = False
                if age_ops:
                    glPopMatrix()
                if ops:
                    glPushMatrix()
                    ops_lagao(ops)
                age_ops = ops
            if dhoron == 0:
                if not quad_cholche:
                    glBegin(GL_QUADS)
                    quad_cholche = True
                for p in data:
                    if lomba(p) == 3:
                        bindu_gl(*p)
                    else:
                        rong_gl(p[0], p[1], p[2])
                continue
            if quad_cholche:
                glEnd()
                quad_cholche = False
            glColor3f(*data[0])
            if dhoron == 1:
                gluSphere(get_quadric(), data[1], data[2], data[3])
            elif dhoron == 2:
                gluCylinder(get_quadric(), data[1], data[2], data[3], data[4], data[5])
            else:
                glutSolidCube(data[1])
    if quad_cholche:
        glEnd()
    if age_ops:
        glPopMatrix()


# ##############################################################################################
# SADHARON 3: aankar choto helper (box, golok, lekha, manush, phuliki ...) - shob feature-er kaje lage
# ##############################################################################################


def samner_dik(kon_degree):
    # gari-r mukh kon degree hole (dx, dy) kon dike
    kon = math.radians(kon_degree)
    return -math.sin(kon), math.cos(kon)


def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    rong_dao(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    mat_dhoro()
    glLoadIdentity()
    gluOrtho2D(0, JANALA_W, 0, JANALA_H)
    glMatrixMode(GL_MODELVIEW)
    mat_dhoro()
    glLoadIdentity()
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    mat_chharo()
    glMatrixMode(GL_PROJECTION)
    mat_chharo()
    glMatrixMode(GL_MODELVIEW)


def rong_gun(rong, k):
    return (rong[0] * k, rong[1] * k, rong[2] * k)


JHAPSA = (0.84, 0.86, 0.84)
bostu_y = None            # ghurano (local) jinish aankar shomoy tar asol y
cam_pichone = False       # camera pichone takiye ache (V)
cam_pash = False          # camera onekta pashe takiye ache (gari ghuriye BRAC gate-e dhukle)


def dhuli(rong, y):
    yy = bostu_y if bostu_y is not None else y
    f = (yy - gari_y - 150.0) / (DEKHA + 250.0)
    if f <= 0:
        return rong
    f = f * 1.05
    if f > 0.86:
        f = 0.86                      # aanka-r shesh shimanay prai kuasha-r rong: hothat gayeb dekhay na
    return (rong[0] + (JHAPSA[0] - rong[0]) * f,
            rong[1] + (JHAPSA[1] - rong[1]) * f,
            rong[2] + (JHAPSA[2] - rong[2]) * f)


ek_sathe = False         # True hole box() nije glBegin/glEnd kore na (onek box ek glBegin-e)
mat_gobhir = 0           # koyta glPushMatrix-er bhitore achi (0 = jogot-er x,y,z)
ek_pash = False          # True hole shudhu camera-r dike-r pash aanka hoy (drishyer jinish)


def box_shuru():
    global ek_sathe
    if rekord:
        dol_shuru()             # painter: ek box_shuru..box_shesh = ekta jinish
        aanka_shuru(GL_QUADS)   # box() nije alada kaj hoy, baki quad ei block-e
        return
    ek_sathe = True
    glBegin(GL_QUADS)


def box_shesh():
    global ek_sathe
    if rekord:
        aanka_shesh()
        dol_shesh()
        return
    ek_sathe = False
    glEnd()


def box(x, y, z, sx, sy, sz, rong, shob=False):
    # (x,y,z) kendro, (sx,sy,sz) size; alo-chhaya shoho.
    # Camera shob somoy pichon-upor theke dekhe, tai samner (+y) ar nicher mukh
    # dekha jay na -> shob=False hole oi duita aanka hoy na (khela taratari chole).
    # ek_pash=True hole dui pasher moddhe shudhu camera-r dike-r pash-ta aanka hoy.
    if not rekord:
        # dure-r chhoto jinish (bolt, batti, jhalor, janala) dekha-i jay na: aanki na
        by = bostu_y if bostu_y is not None else (y if mat_gobhir == 0 else None)
        if by is not None:
            dur = by - gari_y
            if dur > CHHOTO_DUR and max(sx, sy, sz) < dur * CHHOTO_ANUPAT:
                return
            if mat_gobhir == 0:
                if cam_pichone:
                    if y - sy / 2.0 > cam_y + 60:
                        return                          # pichone takale camera-r "pichon" ulta dike
                elif y + sy / 2.0 < cam_y - 60 and not cam_pash:
                    return                              # camera-r pichone
    rong = dhuli(rong, y)
    r0, r1, r2 = rong
    hx, hy, hz = sx / 2.0, sy / 2.0, sz / 2.0
    x1, x2, y1, y2, z1, z2 = x - hx, x + hx, y - hy, y + hy, z - hz, z + hz
    if rekord:
        # dure-r khub chhoto jinish (bolt, batti, jhalor) dekha-i jay na: aanki na (taratari chole)
        if bostu_y is not None:
            dur = bostu_y - gari_y
            if dur > 650 and max(sx, sy, sz) < dur * 0.011:
                return
        # painter: shudhu camera-r dike-r mukh-gulo (box-er pichoner mukh aanka hoy na)
        lx, ly, lz = loc_cam
        d = []
        if lz > z2:
            d += [(r0, r1, r2, 0), (x1, y1, z2), (x2, y1, z2), (x2, y2, z2), (x1, y2, z2)]
        if lx > x2:
            d += [(r0 * 0.62, r1 * 0.62, r2 * 0.62, 0), (x2, y1, z1), (x2, y2, z1), (x2, y2, z2), (x2, y1, z2)]
        elif lx < x1:
            d += [(r0 * 0.80, r1 * 0.80, r2 * 0.80, 0), (x1, y1, z1), (x1, y1, z2), (x1, y2, z2), (x1, y2, z1)]
        if ly < y1:
            d += [(r0 * 0.92, r1 * 0.92, r2 * 0.92, 0), (x1, y1, z1), (x2, y1, z1), (x2, y1, z2), (x1, y1, z2)]
        elif ly > y2:
            d += [(r0 * 0.70, r1 * 0.70, r2 * 0.70, 0), (x1, y2, z1), (x1, y2, z2), (x2, y2, z2), (x2, y2, z1)]
        if lz < z1:
            d += [(r0 * 0.45, r1 * 0.45, r2 * 0.45, 0), (x1, y1, z1), (x1, y2, z1), (x2, y2, z1), (x2, y1, z1)]
        block_kato()
        if d:
            # rastar dhare lomba nichu slab (footpath, kerb) ba matite lege thaka
            # nichu jinish (sinri) matir stor-e
            mati = not cur_ops and z2 <= 18 and (sx > 80 or sy > 80 or (z1 < 1 and z2 <= 16))
            if dol is None and not mati and not mati_jor and (sx > 300 or sy > 300):
                box_tukra(x1, x2, y1, y2, z1, z2, d)
            else:
                kaj_rakho(x, y, z, 0, d, mati)
        return
    bindu = glVertex3f                              # ekhane rekord nei: soja GL (Python-er ek dhap kom)
    if TINT_ON and ((r0 >= 0.99 and r1 >= 0.9) or (r0 >= 0.94 and r1 <= 0.16 and r2 <= 0.16)):
        rong_dao = glColor3f                        # batti: bikel/raate-o ujjol (tint chara)
    else:
        rong_dao = RONG_EKHON
    if mat_gobhir == 0 and GOBHIRATA_CHALU:
        # jogot-er x,y,z: camera je mukh-gulo dekhte pay shudhu segulo (depth test baki samlay)
        cz = cam_dekha[2]
        if not ek_sathe:
            glBegin(GL_QUADS)
        if cz > z2:
            rong_dao(r0, r1, r2)
            bindu(x1, y1, z2); bindu(x2, y1, z2); bindu(x2, y2, z2); bindu(x1, y2, z2)
        if cam_x > x2:
            rong_dao(r0 * 0.62, r1 * 0.62, r2 * 0.62)
            bindu(x2, y1, z1); bindu(x2, y2, z1); bindu(x2, y2, z2); bindu(x2, y1, z2)
        elif cam_x < x1:
            rong_dao(r0 * 0.80, r1 * 0.80, r2 * 0.80)
            bindu(x1, y1, z1); bindu(x1, y1, z2); bindu(x1, y2, z2); bindu(x1, y2, z1)
        if cam_y < y1:
            rong_dao(r0 * 0.92, r1 * 0.92, r2 * 0.92)
            bindu(x1, y1, z1); bindu(x2, y1, z1); bindu(x2, y1, z2); bindu(x1, y1, z2)
        elif cam_y > y2:
            rong_dao(r0 * 0.70, r1 * 0.70, r2 * 0.70)
            bindu(x1, y2, z1); bindu(x1, y2, z2); bindu(x2, y2, z2); bindu(x2, y2, z1)
        if cz < z1:
            rong_dao(r0 * 0.45, r1 * 0.45, r2 * 0.45)
            bindu(x1, y1, z1); bindu(x1, y2, z1); bindu(x2, y2, z1); bindu(x2, y1, z1)
        if not ek_sathe:
            aanka_shesh()
        return
    if GOBHIRATA_CHALU:
        # ghurano/sorano jinish: camera-ke local-e ene (loc_cam) shudhu dekha mukh-gulo
        lx, ly, lz = loc_cam
        if not ek_sathe:
            glBegin(GL_QUADS)
        if lz > z2:
            rong_dao(r0, r1, r2)
            bindu(x1, y1, z2); bindu(x2, y1, z2); bindu(x2, y2, z2); bindu(x1, y2, z2)
        if lx > x2:
            rong_dao(r0 * 0.62, r1 * 0.62, r2 * 0.62)
            bindu(x2, y1, z1); bindu(x2, y2, z1); bindu(x2, y2, z2); bindu(x2, y1, z2)
        elif lx < x1:
            rong_dao(r0 * 0.80, r1 * 0.80, r2 * 0.80)
            bindu(x1, y1, z1); bindu(x1, y1, z2); bindu(x1, y2, z2); bindu(x1, y2, z1)
        if ly < y1:
            rong_dao(r0 * 0.92, r1 * 0.92, r2 * 0.92)
            bindu(x1, y1, z1); bindu(x2, y1, z1); bindu(x2, y1, z2); bindu(x1, y1, z2)
        elif ly > y2:
            rong_dao(r0 * 0.70, r1 * 0.70, r2 * 0.70)
            bindu(x1, y2, z1); bindu(x1, y2, z2); bindu(x2, y2, z2); bindu(x2, y2, z1)
        if lz < z1:
            rong_dao(r0 * 0.45, r1 * 0.45, r2 * 0.45)
            bindu(x1, y1, z1); bindu(x1, y2, z1); bindu(x2, y2, z1); bindu(x2, y1, z1)
        if not ek_sathe:
            aanka_shesh()
        return
    if not ek_sathe:
        glBegin(GL_QUADS)
    # upor
    rong_dao(r0, r1, r2)
    bindu(x1, y1, z2); bindu(x2, y1, z2); bindu(x2, y2, z2); bindu(x1, y2, z2)
    if shob or not ek_pash or cam_x > x:
        # +x (dan pash)
        rong_dao(r0 * 0.62, r1 * 0.62, r2 * 0.62)
        bindu(x2, y1, z1); bindu(x2, y2, z1); bindu(x2, y2, z2); bindu(x2, y1, z2)
    if shob or not ek_pash or cam_x < x:
        # -x (bam pash, rodh porche)
        rong_dao(r0 * 0.80, r1 * 0.80, r2 * 0.80)
        bindu(x1, y1, z1); bindu(x1, y1, z2); bindu(x1, y2, z2); bindu(x1, y2, z1)
    # -y (pichon, camera-r dike)
    rong_dao(r0 * 0.92, r1 * 0.92, r2 * 0.92)
    bindu(x1, y1, z1); bindu(x2, y1, z1); bindu(x2, y1, z2); bindu(x1, y1, z2)
    if shob:
        # +y (samne)
        rong_dao(r0 * 0.70, r1 * 0.70, r2 * 0.70)
        bindu(x1, y2, z1); bindu(x1, y2, z2); bindu(x2, y2, z2); bindu(x2, y2, z1)
        # nich
        rong_dao(r0 * 0.45, r1 * 0.45, r2 * 0.45)
        bindu(x1, y1, z1); bindu(x1, y2, z1); bindu(x2, y2, z1); bindu(x2, y1, z1)
    if not ek_sathe:
        aanka_shesh()


def box_tukra(x1, x2, y1, y2, z1, z2, d):
    # lomba box (deyal, building): 200 unit-er tukra kore alada alada sajano
    rongs = [p for p in d if len(p) == 4]
    lx, ly, lz = loc_cam
    lomba_x = x2 - x1 >= y2 - y1
    L = (x2 - x1) if lomba_x else (y2 - y1)
    n = int(L / 200) + 1
    for i in range(n):
        if lomba_x:
            a1, a2, b1, b2 = x1 + L * i / n, x1 + L * (i + 1) / n, y1, y2
        else:
            a1, a2, b1, b2 = x1, x2, y1 + L * i / n, y1 + L * (i + 1) / n
        dd = []
        j = 0
        # d-te je kram-e mukh chilo (upor, +-x, +-y, nich), sei kram-e rong
        if lz > z2:
            dd += [rongs[j], (a1, b1, z2), (a2, b1, z2), (a2, b2, z2), (a1, b2, z2)]
            j += 1
        if lx > x2:
            if not lomba_x or i == n - 1:
                dd += [rongs[j], (a2, b1, z1), (a2, b2, z1), (a2, b2, z2), (a2, b1, z2)]
            j += 1
        elif lx < x1:
            if not lomba_x or i == 0:
                dd += [rongs[j], (a1, b1, z1), (a1, b1, z2), (a1, b2, z2), (a1, b2, z1)]
            j += 1
        if ly < y1:
            if lomba_x or i == 0:
                dd += [rongs[j], (a1, b1, z1), (a2, b1, z1), (a2, b1, z2), (a1, b1, z2)]
            j += 1
        elif ly > y2:
            if lomba_x or i == n - 1:
                dd += [rongs[j], (a1, b2, z1), (a1, b2, z2), (a2, b2, z2), (a2, b2, z1)]
            j += 1
        if lz < z1:
            dd += [rongs[j], (a1, b1, z1), (a1, b2, z1), (a2, b2, z1), (a2, b1, z1)]
        if dd:
            kaj_rakho((a1 + a2) / 2, (b1 + b2) / 2, (z1 + z2) / 2, 0, dd)


def golok_bhag(y):
    # kache-r golok beshi tukra (mosrin gol, konar khaj nei), dure-r golok kom tukra (taratari)
    dur = abs(y - gari_y)
    if dur < 700:
        return 18, 12
    if dur < 1300:
        return 12, 9
    return 9, 7


def golok(x, y, z, r, rong):
    # golok: niche garo, upore halka ekta chhoto golok = alo porar bhab
    rong = dhuli(rong, y)
    if alo_rong(rong[0], rong[1]) and kal() != 0:
        glColor3f(*rong)                           # batti: raate-o ujjol
    else:
        rong_dao(*rong_gun(rong, 0.72))
    mat_dhoro()
    sorao(x, y, z)
    sl, st = golok_bhag(y)
    gol_aanko(r, sl, st)
    rong_dao(*rong)
    sorao(r * 0.18, -r * 0.15, r * 0.22)
    gol_aanko(r * 0.82, sl, st)
    mat_chharo()


def dondo(x, y, z, r, uchchota, rong):
    # ulombo cylinder (z dike)
    rong_dao(*dhuli(rong, y))
    mat_dhoro()
    sorao(x, y, z)
    nol_aanko(r, r, uchchota, 14, 1)
    mat_chharo()


def quad_aanko(x1, y1, x2, y2, z, rong):
    rong_dao(*dhuli(rong, y1))
    aanka_shuru(GL_QUADS)
    bindu(x1, y1, z)
    bindu(x2, y1, z)
    bindu(x2, y2, z)
    bindu(x1, y2, z)
    aanka_shesh()


def quad_v(x1, y1, x2, y2, z, rong):
    # glBegin(GL_QUADS) er bhitore dakte hoy: onek quad ek sathe (taratari chole)
    rong_dao(*dhuli(rong, y1))
    bindu(x1, y1, z)
    bindu(x2, y1, z)
    bindu(x2, y2, z)
    bindu(x1, y2, z)


def chhaya(x, y, sx, sy, z=1.8, k=0.62):
    # rastar upor chhaya (rastar rong-er garo version)
    quad_aanko(x - sx / 2, y - sy / 2, x + sx / 2, y + sy / 2, z, rong_gun(PITCH_RONG, k))


CLIP_NICHE, CLIP_UPOR = -1e9, 1e9   # ei y-seemar baire aanka hoy na (gate-er opare porer elaka dekhate)


def dekha_jay(y, age=1900, pichone=350):
    # camera-r samne-pichone ei range-er jinish-i shudhu aanka hoy (taratari chole).
    # Dhir PC-te DEKHA nije nije kome jay (niche idle() dekho).
    nich = gari_y - pichone
    if not cam_pichone and cam_y - 80 < nich:
        nich = cam_y - 80                  # camera aro pichone thakle (police/ura camera) oi porjonto-o aanki
    return nich < y < gari_y + min(age, DEKHA) and CLIP_NICHE <= y <= CLIP_UPOR


def gol_chhaya(x, y, r, z, rong):
    # matite gol-moto chhaya (8 kona, duita quad). glBegin-er bhitore dakte hoy.
    rong_dao(*dhuli(rong, y))
    a, b = r * 0.92, r * 0.38
    bindu(x - a, y - b * 0.8, z); bindu(x + a, y - b * 0.8, z)
    bindu(x + a, y + b * 0.8, z); bindu(x - a, y + b * 0.8, z)
    bindu(x - b, y - a * 0.8, z); bindu(x + b, y - a * 0.8, z)
    bindu(x + b, y + a * 0.8, z); bindu(x - b, y + a * 0.8, z)


def fita(ax, ay, az, bx, by, bz, chora):
    # a theke b porjonto patla fita (camera-r dike mukh kora chaarkona). glBegin-er bhitore.
    bindu(ax - chora, ay, az); bindu(ax + chora, ay, az)
    bindu(bx + chora, by, bz); bindu(bx - chora, by, bz)


def pata(px, py, pz, kon, lomba, chora, jhul):
    # (px,py,pz) theke kon dike ekta pata, sesh-e jhule pore. glBegin-er bhitore.
    c, s_ = math.cos(kon), math.sin(kon)
    tx, ty, tz = px + c * lomba, py + s_ * lomba, pz - jhul
    ox, oy = -s_ * chora, c * chora
    bindu(px + ox, py + oy, pz); bindu(px - ox, py - oy, pz)
    bindu(tx - ox * 0.3, ty - oy * 0.3, tz); bindu(tx + ox * 0.3, ty + oy * 0.3, tz)


# Rastar pashe (shohore rastar upore) sobuj board-e elakar nam, jemon "UTTARA".
# Lekha banano hoyeche 5x7 "pixel" diye: protita akkhor 7 ta sari, '#' mane rong.
# Pashapashi '#' gula ek-i quad-e aanki, tai GL command kom lage.
AKKHOR = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "V": ["10001", "10001", "10001", "10001", "01010", "01010", "00100"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00001", "01110"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    ",": ["00000", "00000", "00000", "00000", "00110", "00100", "01000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "00110", "00110"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
}


LEKHA_CACHE = {}


def lekha_tukra(text):
    tukra = LEKHA_CACHE.get(text)
    if tukra is not None:
        return tukra
    # lekhar pixel-gulo ekbar-i hishab kori (sari-te pashapashi "1" gulo joda), porer bar shudhu aanki
    tukra = []
    for i, ch in enumerate(text):
        noksha = AKKHOR.get(ch)
        if noksha is None:
            continue
        for sari in range(7):
            row = noksha[sari]
            j = 0
            while j < 5:
                if row[j] == "1":
                    k = j
                    while k < 5 and row[k] == "1":
                        k += 1
                    tukra.append((i * 6 + j, i * 6 + k, 6 - sari))
                    j = k
                else:
                    j += 1
    LEKHA_CACHE[text] = tukra
    return tukra


LEKHA_CHOUKO = {}


def lekha_chouko(text):
    # lekha_tukra-r upor-niche eki (a, b) tukra jora diye boro choukona: kom quad, eki chehara
    ch = LEKHA_CHOUKO.get(text)
    if ch is not None:
        return ch
    khola = {}                                   # (a, b) -> [r_niche, r_upor]
    ch = []
    for (a, b, r) in sorted(lekha_tukra(text), key=lambda t: (t[0], t[1], t[2])):
        k = khola.get((a, b))
        if k is not None and k[1] + 1 == r:
            k[1] = r
        else:
            if k is not None:
                ch.append((a, b, k[0], k[1] + 1))
            khola[(a, b)] = [r, r]
    for (a, b), k in khola.items():
        ch.append((a, b, k[0], k[1] + 1))
    LEKHA_CHOUKO[text] = ch
    return ch


def lekha_3d(text, cx, y, z_niche, pixel, rong):
    # y tole (camera-r dike mukh kore) lekha aanki. cx = lekhar majh, z_niche = nicher kinara.
    # glBegin(GL_QUADS) er bhitore dakte hoy.
    by = bostu_y if bostu_y is not None else (y if mat_gobhir == 0 else None)
    if by is not None and (by - gari_y > 950 or (by - gari_y > 600 and pixel < 2.5)):
        return                            # dure-r chhoto lekha pora jay na: aanki na
    rong_dao(*rong)
    x0 = cx - len(text) * 6 * pixel / 2
    for (a, b, r1, r2) in lekha_chouko(text):
        z1, z2 = z_niche + r1 * pixel, z_niche + r2 * pixel
        xa, xb = x0 + a * pixel, x0 + b * pixel
        bindu(xa, y, z1)
        bindu(xb, y, z1)
        bindu(xb, y, z2)
        bindu(xa, y, z2)


def lekha_pashe(text, x, cy, z_niche, pixel, rong):
    # lekha_3d-er moto, kintu x tole (rastar dike mukh kore) lekha: akkhor +y dike agay
    rong_dao(*rong)
    y0 = cy - len(text) * 6 * pixel / 2
    for (a, b, r1, r2) in lekha_chouko(text):
        z1, z2 = z_niche + r1 * pixel, z_niche + r2 * pixel
        ya, yb = y0 + a * pixel, y0 + b * pixel
        bindu(x, ya, z1)
        bindu(x, yb, z1)
        bindu(x, yb, z2)
        bindu(x, ya, z2)


def gol_chhaya_ekta(x, y):
    aanka_shuru(GL_QUADS)
    gol_chhaya(x + 4, y, 14, 1.7, rong_gun(PITCH_RONG, 0.6))
    aanka_shesh()


def manush_aanko(x, y, kon, pa, jama, lungi, ragi=False, lathi=False):
    # ekjon manush: pa (dol khay), lungi/pant, jama, hat, matha + chul
    global bostu_y
    if y - gari_y > 450 or (y < gari_y - 250 and not cam_pichone):
        # dure (ba pichone): hat-pa alada na, 3 ta box-ei manush (choto dekhay, farak bojha jay na)
        box_shuru()
        box(x, y, 9, 9, 5, 18, (0.45, 0.30, 0.20) if lungi is None else lungi)
        box(x, y, 33, 14, 7, 22, jama)
        box(x, y, 46, 7, 7, 9, (0.58, 0.40, 0.26))
        box_shesh()
        return
    bostu_y = y
    mat_dhoro()
    sorao(x, y, 0)
    ghorao(kon, 0, 0, 1)
    dol = math.sin(pa) * 25
    for s in (-1, 1):
        mat_dhoro()
        sorao(s * 3.5, 0, 16)
        ghorao(dol * s, 1, 0, 0)
        box(0, 0, -8, 3.5, 3.5, 16, (0.45, 0.30, 0.20))
        mat_chharo()
    box_shuru()
    box(0, 0, 20, 12, 7, 12, lungi)                        # lungi
    box(0, 0, 33, 13, 7, 16, jama)                         # jama
    box(0, 0, 44, 7, 7, 7, (0.58, 0.40, 0.26))             # matha
    box(0, 0, 48.5, 7.5, 7.5, 2.5, (0.08, 0.08, 0.08))    # chul
    box_shesh()
    for s in (-1, 1):
        mat_dhoro()
        sorao(s * 8.5, 0, 39)
        if ragi and s == 1:
            ghorao(160 + math.sin(pa * 1.5) * 20, 1, 0, 0)   # hat upore tola (ghushi / slogan)
        else:
            ghorao(-dol * s, 1, 0, 0)
        box(0, 0, -7, 3, 3, 14, jama)
        if ragi and s == 1 and lathi:
            box(0, 0, -22, 1.6, 1.6, 34, (0.45, 0.30, 0.15))   # lathi
        mat_chharo()
    mat_chharo()
    bostu_y = None


def cone(x, y, uchu=20):
    rong_dao(*dhuli((1.0, 0.45, 0.05), y))
    mat_dhoro()
    sorao(x, y, 0)
    nol_aanko(6, 1, uchu, 12, 1)
    sorao(0, 0, uchu * 0.45)
    rong_dao(*dhuli((0.97, 0.97, 0.95), y))
    nol_aanko(3.8, 2.6, uchu * 0.18, 12, 1)
    mat_chharo()


def jhilik_rekha(ax, ay, az, bx, by, bz, n=6, chora=0.9):
    # a theke b porjonto aka-baka bidyut-er rekha (glBegin-er bhitore)
    px, py, pz = ax, ay, az
    for i in range(1, n + 1):
        f = i / float(n)
        qx = ax + (bx - ax) * f + (random.uniform(-6, 6) if i < n else 0)
        qy = ay + (by - ay) * f + (random.uniform(-6, 6) if i < n else 0)
        qz = az + (bz - az) * f + (random.uniform(-5, 5) if i < n else 0)
        bindu(px - chora, py, pz); bindu(px + chora, py, pz)
        bindu(qx + chora, qy, qz); bindu(qx - chora, qy, qz)
        px, py, pz = qx, qy, qz


def phuliki(x, y, z, n, r):
    # chhoto holud-sada agun-er kona
    aanka_shuru(GL_QUADS)
    for i in range(n):
        rong_dao(1.0, random.uniform(0.7, 1.0), random.uniform(0.2, 0.9))
        sx = x + random.uniform(-r, r)
        sy = y + random.uniform(-r, r)
        sz = z + random.uniform(0, r)
        s = random.uniform(0.8, 2.0)
        bindu(sx - s, sy, sz - s); bindu(sx + s, sy, sz - s)
        bindu(sx + s, sy, sz + s); bindu(sx - s, sy, sz + s)
    aanka_shesh()


# ##############################################################################################
# SADHARON 4: drishyo / scenery - rasta, bari-ghor, gach, akash, elakar board, BRAC, U-loop, Mirpur metro
#   (spec: "decent scenery in the background"). Kon level-e ki drishyo, sheta `level` dekhe.
# ##############################################################################################

# Bangladesh-e gari baam dik diye chole. Rasta-r majhe divider.
HALF = RASTA_CHORA / 2
DIVIDER = 14                    # divider-er ordhek chora
PITCH_RONG = (0.40, 0.41, 0.42)
FUTPATH_X = HALF + FUTPATH_CHORA
LANE_CHORA = 163                # ekta lane-er chora (~3.5 m)


def rastar_map_thik_koro():
    # level 9 (300 feet expressway): onek chora rasta (dui dike 5 ta kore lane), majhe chora median
    # (asol chhobi dekhe) 300 Feet: majhe chora median, dui dike 4 lane-er main rasta (rickshaw
    # ekhane chole), tarpor sobuj fali (FUTPATH_X porjonto), tarpor 3 lane-er service road,
    # hatar rasta, ar sobar baire khal. Mot 14 lane.
    global HALF, DIVIDER, FUTPATH_X, LANE_X_9
    if level == 9:
        HALF, DIVIDER = 70 + 4 * LANE_CHORA, 70
    else:
        HALF, DIVIDER = RASTA_CHORA / 2, 14
    FUTPATH_X = HALF + FUTPATH_CHORA
    LANE_X_9 = HALF


# 300 Feet (July 36 Expressway)-er interchange (asol chhobi dekhe): main rasta (4+4 lane)
# dhal beye matir niche underpass-e neme jay, upore matir somane gol roundabout-er ring
# (majhe gol futo diye niche dekha jay). Underpass-er mukh-e (portal) sonali lekhay
# "JULY 36 EXPRESSWAY" ar lane nombor. Service road matir upor diyei chole.
# Rickshaw, traffic, camera shobai dhal beye name, abar uthe ase (uchu-nichu).
J_SHURU, J_NICH, J_UTHA, J_SHESH = 800.0, 1350.0, 2650.0, 3200.0   # dhal shuru, niche, uthte shuru, shesh
J_Y = 2000.0                         # roundabout-er kendro
J_GOBHIR = 250.0                     # underpass koto niche
J_RING = (300.0, 640.0)              # roundabout ring-er bhitor/baire bahu
LANE_X_9 = 70 + 4 * LANE_CHORA       # underpass-er baire-r deyal (|x|) = main rasta-r kinara
SERVICE_CHORA = 3 * LANE_CHORA       # service road (3 lane)


def j_dhal(y):
    # underpass-er tol koto niche (0 = matir somane)
    if y <= J_SHURU or y >= J_SHESH:
        return 0.0
    if J_NICH <= y <= J_UTHA:
        return J_GOBHIR
    f = (y - J_SHURU) / (J_NICH - J_SHURU) if y < J_NICH else (J_SHESH - y) / (J_SHESH - J_UTHA)
    return J_GOBHIR * f * f * (3 - 2 * f)


def j_niche(x, y):
    # (x, y)-te rasta-r uchchota: level 9-er underpass lane-e minus, baki shob jaygay 0
    if level == 9 and DIVIDER - 4 < abs(x) < LANE_X_9 + 4:
        return -j_dhal(y)
    return 0.0


def urar_bhag():
    # 0 = mati-te (underpass-er dhal mene chole), 1 = akashe (dhal mane na, nijer uchchotay ure).
    # Takeoff-er prothom 50 unit-e dhire dhire dhal theke chhute jay, tai lafiye othe na.
    return min(1.0, gari_z / 50.0)


def gari_jomi_z():
    # rickshaw-er niche jomi koto niche: underpass-e mati-te thakle -250 porjonto, urle 0-er dike
    return j_niche(gari_x, gari_y) * (1.0 - urar_bhag())


def ring_er_niche(x, y):
    # 300 Feet-er roundabout ring-er thik nich (underpass-er bhitor): ekhane ura/landing hoy na
    return level == 9 and j_dhal(y) > 60 and math.hypot(x, y - J_Y) < J_RING[1] + 60


def j_baad(ta, tb):
    # level 9-e [ta, tb] theke underpass-er gorto-r angsho bad diye baki tukra
    if level != 9 or tb <= J_SHURU or ta >= J_SHESH:
        return [(ta, tb)]
    out = []
    if ta < J_SHURU:
        out.append((ta, J_SHURU))
    if tb > J_SHESH:
        out.append((J_SHESH, tb))
    return out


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


TARA = [((i * 1373) % 5200 - 2600, (i * 2711) % 5200 - 2600) for i in range(60)]


def akash_aanko():
    # diganter kache jhapsa sada, upore nil (rong-er gradient, per-vertex color)
    ak = AKASH_RONG[kal()]
    R = 3200
    tukra = 16
    mat_dhoro()
    sorao(gari_x, gari_y, 0)
    aanka_shuru(GL_QUADS)
    for i in range(tukra):
        a1 = 2 * math.pi * i / tukra
        a2 = 2 * math.pi * (i + 1) / tukra
        c1, s1 = math.cos(a1) * R, math.sin(a1) * R
        c2, s2 = math.cos(a2) * R, math.sin(a2) * R
        # nicher patti: dhulo-jhapsa (bikel-e komla, raate gaDh nil)
        glColor3f(*ak[0])
        bindu(c1, s1, -200); bindu(c2, s2, -200)
        glColor3f(*ak[1])
        bindu(c2, s2, 500); bindu(c1, s1, 500)
        # uporer patti: nil
        glColor3f(*ak[1])
        bindu(c1, s1, 500); bindu(c2, s2, 500)
        glColor3f(*ak[2])
        bindu(c2, s2, 2600); bindu(c1, s1, 2600)
    aanka_shesh()
    # chad
    glColor3f(*ak[2])
    aanka_shuru(GL_QUADS)
    bindu(-R, -R, 2600); bindu(R, -R, 2600); bindu(R, R, 2600); bindu(-R, R, 2600)
    aanka_shesh()
    if raat():
        # tara (chhoto sada bindu-r moto quad)
        aanka_shuru(GL_QUADS)
        glColor3f(0.95, 0.95, 0.85)
        for (tx, ty) in TARA:
            bindu(tx, ty, 2590); bindu(tx + 14, ty, 2590); bindu(tx + 14, ty + 14, 2590); bindu(tx, ty + 14, 2590)
        aanka_shesh()
    mat_chharo()
    if raat():
        return                                       # raate megh na
    for (mx, my, mz, mr) in MEGH:
        rong_dao(0.97, 0.97, 0.97)
        for (ox, oz, k) in ((0, 0, 1.0), (mr * 1.1, -10, 0.7), (-mr * 1.1, -12, 0.65), (mr * 0.4, 18, 0.7)):
            mat_dhoro()
            sorao(mx + ox, my, mz + oz)
            boro_koro(1.6, 1.0, 0.55)
            gol_aanko(mr * k, 14, 10)
            mat_chharo()


# Gulshan (level 6, VIP traffic zone)-e protita signal-er pore char rastar matha (chourasta):
# ara-ari ekta rasta amar rasta-ke kete jay. Ami shoja jai; amar lal batti hole pasher rastar
# gari ara-ari paar hoy.
CR_ADH = 105.0                # chourastar ara-ari rastar ordhek chora


def chourasta_gulo():
    if level != 6:
        return []
    return [sg[0] + 85 + CR_ADH for sg in signals]


def chourastay(y, pad=0.0):
    for c in chourasta_gulo():
        if abs(y - c) < CR_ADH + pad:
            return True
    return False


def tukra_kato(a, b, pad=0.0):
    # a..b-ke chourastar jayga bad diye tukra kore dey (footpath, divider, curb-er jonno)
    tukra = [(a, b)]
    for c in chourasta_gulo():
        notun = []
        for (p, q) in tukra:
            lo, hi = c - CR_ADH - pad, c + CR_ADH + pad
            if q <= lo or p >= hi:
                notun.append((p, q))
                continue
            if p < lo:
                notun.append((p, lo))
            if q > hi:
                notun.append((hi, q))
        tukra = notun
    return tukra


def chourasta_aanko():
    # ara-ari rasta: pitch, dui pashe futpath, majhe lane dag, opare zebra
    for c in chourasta_gulo():
        if not dekha_jay(c, 1900, 300):
            continue
        quad_v(-2600, c - CR_ADH, 2600, c + CR_ADH, 7.6, PITCH_RONG)
        for (ya, yb) in ((c - CR_ADH - 30, c - CR_ADH), (c + CR_ADH, c + CR_ADH + 30)):
            quad_v(-2600, ya, -FUTPATH_X, yb, 7.8, (0.62, 0.33, 0.25))
            quad_v(FUTPATH_X, ya, 2600, yb, 7.8, (0.62, 0.33, 0.25))
        x = -2600.0
        while x < 2600:
            if abs(x) > HALF + 10:
                quad_v(x, c - 2, x + 40, c + 2, 7.9, (0.88, 0.88, 0.86))
            x += 90
        # opar-er zebra (amar rasta-r upor) + ara-ari rastar dui mukhe zebra
        x = -HALF + 6
        while x < HALF - 10:
            quad_v(x, c + CR_ADH - 34, x + 12, c + CR_ADH - 4, 7.9, (0.93, 0.93, 0.90))
            x += 22
        for dik in (-1, 1):
            yy = c - CR_ADH + 6
            while yy < c + CR_ADH - 8:
                xa = dik * (FUTPATH_X + 10)
                quad_v(min(xa, xa + dik * 32), yy, max(xa, xa + dik * 32), yy + 12, 7.9, (0.93, 0.93, 0.90))
                yy += 22


def shohor_rasta_aanko():
    shuru = max(0.0, gari_y - 400, CLIP_NICHE)
    shesh = min(RASTA_LOMBA, gari_y + 2000, CLIP_UPOR)
    # mati / ghash (dure)
    g1, g2 = max(-400, CLIP_NICHE), min(RASTA_LOMBA + 3000, CLIP_UPOR)
    if level == 9 and g1 < J_SHESH and g2 > J_SHURU:
        # underpass-er gorto-r upor mati nei
        for (ya, yb) in ((g1, J_SHURU), (J_SHESH, g2)):
            if ya < yb:
                quad_aanko(-3000, ya, 3000, yb, 0, (0.55, 0.62, 0.42))
        a, b = max(g1, J_SHURU), min(g2, J_SHESH)
        quad_aanko(-3000, a, -LANE_X_9, b, 0, (0.55, 0.62, 0.42))
        quad_aanko(LANE_X_9, a, 3000, b, 0, (0.55, 0.62, 0.42))
    else:
        quad_aanko(-3000, g1, 3000, g2, 0, (0.55, 0.62, 0.42))
    # pitch (300 Feet-er underpass-er jaygay matir pitch nei, sekhane gorto)
    if level == 9 and shuru < J_SHESH and shesh > J_SHURU:
        a, b = max(shuru, J_SHURU), min(shesh, J_SHESH)
        if shuru < a:
            quad_aanko(-HALF, shuru, HALF, a, 1, PITCH_RONG)
        if b < shesh:
            quad_aanko(-HALF, b, HALF, shesh, 1, PITCH_RONG)
        for (xa, xb) in ((-HALF, -LANE_X_9), (-DIVIDER, DIVIDER), (LANE_X_9, HALF)):
            quad_aanko(xa, a, xb, b, 1, PITCH_RONG)
    else:
        quad_aanko(-HALF, shuru, HALF, shesh, 1, PITCH_RONG)
    # ektu purono rastar daag (patch)
    aanka_shuru(GL_QUADS)
    y = (int(shuru / 150)) * 150.0
    while y < min(shesh, gari_y + 900):
        px = ((y * 37) % (2 * HALF - 60)) - HALF + 30
        if j_niche(px, y) < 0 or j_niche(px + 22, y) < 0:
            y += 150
            continue
        quad_v(px - 18, y, px + 22, y + 26, 1.2, (0.35, 0.36, 0.37))
        y += 150

    # lane dag (sada, kata kata) dui dikei
    y = (int(shuru / 90)) * 90.0
    lane_sonkha = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
    while y < shesh:
        if chourastay(y + 20, 5):
            y += 90
            continue
        for i in range(1, lane_sonkha):
            lx = DIVIDER + (HALF - DIVIDER) * i / lane_sonkha
            if j_niche(lx, y) < 0 or j_niche(lx, y + 40) < 0:
                continue                    # underpass-er lane dag underpass-e aanka hoy
            quad_v(-lx - 2, y, -lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
            quad_v(lx - 2, y, lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
        y += 90
    # kinarar holud rekha
    for (ta0, tb0) in tukra_kato(shuru, shesh):
        for (ta, tb) in j_baad(ta0, tb0):
            quad_v(-HALF + 6, ta, -HALF + 10, tb, 1.5, (0.95, 0.80, 0.15))
            quad_v(HALF - 10, ta, HALF - 6, tb, 1.5, (0.95, 0.80, 0.15))

    # futpath: iter tile (dui rong, check pattern) kache; dure ek rong
    tile_shesh = min(shesh, gari_y + 450)
    y = (int(shuru / 40)) * 40.0
    k = int(shuru / 40)
    while y < tile_shesh:
        if chourastay(y + 20, 22):
            y += 40
            k += 1
            continue
        for (xa, xb) in ((-FUTPATH_X, -HALF), (HALF, FUTPATH_X)):
            mid = (xa + xb) / 2
            r1 = (0.66, 0.36, 0.28) if k % 2 == 0 else (0.58, 0.30, 0.23)
            r2 = (0.58, 0.30, 0.23) if k % 2 == 0 else (0.66, 0.36, 0.28)
            if level == 9:
                r1, r2 = (0.36, 0.56, 0.26), (0.40, 0.60, 0.29)      # 300 Feet: sobuj ghash-er fali
            quad_v(xa, y, mid, y + 40, 6, r1)
            quad_v(mid, y, xb, y + 40, 6, r2)
        y += 40
        k += 1
    for (ta, tb) in tukra_kato(y, shesh, 2):
        for (xa, xb) in ((-FUTPATH_X, -HALF), (HALF, FUTPATH_X)):
            quad_v(xa, ta, xb, tb, 6, (0.38, 0.58, 0.27) if level == 9 else (0.62, 0.33, 0.25))
    if khola_rasta():
        # divider nei: majhkhane sada kata kata dag (dui dikei gari)
        y = (int(shuru / 70)) * 70.0
        while y < shesh:
            quad_v(-2.5, y, 2.5, y + 36, 1.5, (0.95, 0.95, 0.92))
            y += 70
    else:
        # divider-er majhe mati
        for (ta, tb) in tukra_kato(shuru, shesh):
            quad_v(-DIVIDER + 2, ta, DIVIDER - 2, tb, 7, (0.45, 0.35, 0.25))
    chourasta_aanko()
    aanka_shesh()

    # holud-kalo curb (futpath-er kinara + divider); dure shudhu holud patti
    box_shuru()
    curb_shesh = min(shesh, gari_y + 500)
    curb_x = (-HALF - 2, HALF + 2) if khola_rasta() else (-HALF - 2, HALF + 2, -DIVIDER, DIVIDER)
    for (ta, tb) in tukra_kato(curb_shesh, shesh):
        for cx in curb_x:
            box(cx, (ta + tb) / 2, 3.5, 5, max(1.0, tb - ta), 7, (0.80, 0.66, 0.12))
    y = (int(shuru / 40)) * 40.0
    k = int(shuru / 40)
    while y < curb_shesh:
        if chourastay(y + 20, 22):
            y += 40
            k += 1
            continue
        rong = (0.95, 0.78, 0.10) if k % 2 == 0 else (0.10, 0.10, 0.10)
        for cx in curb_x:
            box(cx, y + 20, 3.5, 5, 40, 7, rong)
        y += 40
        k += 1
    # divider-er jhop (choto sobuj box)
    jhop = []
    y = (int(shuru / 60)) * 60.0
    while y < min(shesh, gari_y + 900) and not khola_rasta():
        if chourastay(y, 15):
            pass
        elif y < gari_y + 400:
            jhop.append(y)
        else:
            box(0, y, 11, 14, 14, 10, (0.22, 0.48, 0.20))
        y += 60
    box_shesh()
    for y in jhop:
        golok(0, y, 12, 8, (0.22, 0.48, 0.20))


def bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):
    # dure: shudhu deyal + signboard (kom GL command). Kache: dokan, janala, balcony.
    box(x, y, uchcho / 2, gabhir, chora, uchcho, rong)
    mukh = x - dik * (gabhir / 2)          # rastar dike deyal
    box(mukh - dik * 2, y, 50, 2, chora - 6, 14, sign)
    dur = y - gari_y
    if dur > 520:
        return
    # niche dokan: shutter + signboard-er lekha + chhauni
    box(mukh - dik * 0.6, y, 22, 1, chora - 16, 40, (0.48, 0.50, 0.52))
    box(mukh - dik * 2.6, y, 50, 0.6, chora - 30, 4, (0.97, 0.97, 0.95))
    box(mukh - dik * 9, y, 61, 16, chora - 4, 2, rong_gun(sign, 0.8))
    # uporer tola: protita tolay ekta janala-r sari; kache hole balcony / AC
    z = 85
    tola = 0
    while z < uchcho - 25:
        box(mukh - dik * 0.6, y, z, 1, chora * 0.78, 20,
            ((1.0, 0.92, 0.62) if (tola + int(y)) % 3 and not load_shedding(y) else (0.30, 0.40, 0.48))
            if raat() else (0.30, 0.40, 0.48))
        if dur < 350:
            if tola % 2 == 0:
                box(mukh - dik * 6, y - chora / 4, z - 12, 12, 30, 2, (0.75, 0.74, 0.70))
            else:
                box(mukh - dik * 4, y + chora / 4 + 16, z - 6, 8, 12, 9, (0.90, 0.90, 0.88))
        z += 42
        tola += 1


# Gulshan (level 6): ovijato elaka - uchu kach-er tower (nil/sobuj-nil/rupali kach, protita
# tolay sada slab-er dag, niche showroom-er kach-er podium), chourastar konay gol bagan +
# khejur/pam gach, ar signal-er age sobuj gantry board "GULSHAN-2 CIRCLE".
KACH_RONG = [(0.30, 0.50, 0.62), (0.22, 0.38, 0.52), (0.56, 0.66, 0.72), (0.20, 0.30, 0.36),
             (0.42, 0.58, 0.55), (0.62, 0.70, 0.76)]


def gulshan_bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):
    H = 260 + uchcho * 1.6
    kach = KACH_RONG[int(y / 7 + (dik > 0) * 3) % len(KACH_RONG)]
    box(x, y, H / 2, gabhir, chora - 4, H, kach)
    mukh = x - dik * (gabhir / 2)
    box(x, y, 31, gabhir + 6, chora + 2, 62, (0.86, 0.86, 0.84))         # podium
    box(mukh - dik * 3.6, y, 30, 1, chora - 12, 44, (0.72, 0.82, 0.86))   # showroom kach
    box(mukh - dik * 3.8, y, 56, 1.2, chora - 24, 6, sign)                # podium-er nam-er patti
    box(x, y, H + 8, gabhir - 24, chora - 28, 16, (0.30, 0.32, 0.34))     # chhader machine ghor
    dur = y - gari_y
    if dur > (300 if HALKA else 560) or dur < -260:
        return                              # dure / pichone: shudhu kach-er tower (kom box)
    raate = raat()
    z = 84.0
    tola = 0
    while z < H - 10:
        if raate:
            r = (1.0, 0.93, 0.70) if (tola * 7 + int(y)) % 4 and not load_shedding(y) else (0.20, 0.26, 0.32)
            box(mukh - dik * 0.7, y, z + 10, 1, chora - 14, 14, r)
        box(mukh - dik * 0.9, y, z, 1.2, chora - 2, 3, (0.88, 0.90, 0.90))   # tolar sada slab dag
        z += 42 if dur < 260 else 84            # dure ek tola por por (dekhte eki, box ordhek)
        tola += 1
    if 0 < dur < 380:
        for o in (-0.5, 0.5):                                              # konar ulombo fin
            box(mukh - dik * 1.2, y + o * (chora - 8), H / 2, 2.5, 4, H, (0.82, 0.84, 0.86))


def mohammadpur_bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):
    # Mohammadpur: purono ghinji bari - rong moyla-fikka, deyale onek signboard (upor-niche),
    # chhade kalo panir tank, balcony-te rongin kapor shukay, dokan-er samne rongin tirpal
    moyla = (rong[0] * 0.80, rong[1] * 0.78, rong[2] * 0.74)
    bari_aanko(x, y, chora, gabhir, min(uchcho, 220), moyla, sign, dik)
    H = min(uchcho, 220)
    mukh = x - dik * (gabhir / 2)
    dur = y - gari_y
    if dur > (250 if HALKA else 450) or dur < -150:
        return
    box(x + dik * 15, y + chora / 4, H + 12, 18, 18, 24, (0.10, 0.10, 0.11))     # panir tank
    k = int(y) % 5
    s2 = [(0.95, 0.75, 0.10), (0.10, 0.55, 0.30), (0.85, 0.15, 0.15), (0.10, 0.40, 0.80),
          (0.95, 0.95, 0.92)][k]
    box(mukh - dik * 2.5, y - chora / 5, 76, 2, chora * 0.5, 16, s2)              # 2nd signboard
    box(mukh - dik * 2.5, y + chora / 4, 98, 2, chora * 0.4, 12, sign)            # 3rd (uporer)
    box(mukh - dik * 12, y, 47, 22, chora - 8, 2, s2)                             # dokan-er tirpal
    if 0 < dur < 300:
        for i in range(4):                                                        # shukano kapor
            kr = [(0.85, 0.20, 0.30), (0.20, 0.45, 0.85), (0.95, 0.85, 0.20), (0.30, 0.65, 0.35)][(i + k) % 4]
            box(mukh - dik * 9, y - chora / 4 + i * 9, 120, 1, 7, 12, kr)


def cha_dokan_aanko():
    # Mohammadpur-er futpath-e chayer dokan: chhoto tong, kettle-er chula theke dhoa uthe,
    # bench-e manush boshe cha khay
    global bostu_y
    for y in (1240.0, 2600.0, 3050.0):          # station, signal, breaker-er pash bad diye
        if not dekha_jay(y, 1200, 200):
            continue
        x = -(HALF + 42)
        bostu_y = y
        box_shuru()
        box(x, y, 20, 30, 50, 40, (0.55, 0.40, 0.22))                  # tong (kather)
        box(x, y, 42, 36, 58, 3, (0.20, 0.45, 0.70))                   # chal
        box(x + 12, y - 14, 44, 8, 8, 6, (0.75, 0.75, 0.76))           # kettle
        box(x + 12, y - 14, 39, 10, 10, 4, (0.25, 0.20, 0.18))         # chula
        for i in range(4):                                             # bayam (biscuit-er boyam)
            box(x + 12, y + 2 + i * 7, 45, 5, 5, 8, (0.85, 0.88, 0.80))
        box(x + 22, y + 45, 8, 10, 60, 3, (0.45, 0.30, 0.18))          # bench
        t = level_somoy
        for i in range(4):                                             # dhoa (dhusor, uthe chhoriye jay)
            f = ((t * 0.6 + i * 0.25) % 1.0)
            sz = 4 + 10 * f
            box(x + 12 + math.sin(t + i) * 4 * f, y - 14, 52 + 40 * f, sz, sz, sz,
                (0.70 + 0.2 * f, 0.70 + 0.2 * f, 0.72 + 0.2 * f))
        box_shesh()
        bostu_y = None
        if y - gari_y < 450:
            manush_aanko(x + 22, y + 35, 90, 0, (0.95, 0.95, 0.92), (0.30, 0.35, 0.50))


def gulshan_circle_aanko():
    gulo = chourasta_gulo()
    if len(gulo) < 2:
        return
    c = gulo[1]
    sg = c - 85 - CR_ADH                   # signal-er y
    global bostu_y
    if dekha_jay(c, 1300, 300):
        bostu_y = c
        box_shuru()
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = sx * (FUTPATH_X + 85), c + sy * (CR_ADH + 95)
                for i in range(6):                                     # gol nichu deyal
                    a = i * math.pi / 3
                    box(cx + math.cos(a) * 44, cy + math.sin(a) * 44, 5, 34, 34, 10, (0.85, 0.84, 0.80))
                box(cx, cy, 6, 80, 80, 8, (0.28, 0.55, 0.24))          # bhitore ghash
                box(cx, cy, 52, 7, 7, 92, (0.50, 0.38, 0.24))          # pam gach-er kando
                for i in range(3):                                     # pata (chhoriye)
                    a = i * 2.094
                    box(cx + math.cos(a) * 16, cy + math.sin(a) * 16, 96, 30, 30, 4, (0.20, 0.52, 0.22))
                box(cx - sx * 30, cy - sy * 30, 14, 18, 18, 14, (0.85, 0.30, 0.45))   # ful-er tob
        box_shesh()
        bostu_y = None
    gy = sg - 420                          # area board ar AI camera board-ke dheke na
    if dekha_jay(gy, 1900, 200) and abs(gy - cam_y) > 70:   # camera-r gaye lagle (pash diye jacche) aanki na
        bostu_y = gy
        box_shuru()
        for d in (-1, 1):
            box(d * (HALF + 18), gy, 150, 10, 10, 300, (0.55, 0.57, 0.58))
        box(0, gy, 296, 2 * HALF + 46, 10, 10, (0.55, 0.57, 0.58))
        box(-HALF / 2, gy - 6, 274, 330, 3, 44, (0.05, 0.42, 0.25))
        box(-HALF / 2, gy - 6.5, 274, 324, 3, 38, (0.96, 0.96, 0.94))
        box(-HALF / 2, gy - 7, 274, 318, 3, 34, (0.05, 0.42, 0.25))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("GULSHAN-2 CIRCLE", -HALF / 2, gy - 9, 265, 2.4, (1.0, 1.0, 0.96))   # raate-o jole
        aanka_shesh()
        bostu_y = None


# Mirpur-er MRT line 6: Shewrapara station (asol chhobi dekhe: rastar majhkhaner khutir upor
# lomba uchu station, dui pashe platform, kach-er deyal-e sada ulombo frame, upore sada chhad
# jeta dui pashe beriye thake, futpath theke sirir tower). Station-er duijon mathay sobuj
# board-e nam. 6 bogir train (sada shorir, kalo janalar sari, lal-sobuj dag) dui line-e dui
# dike chole, station-e eshe dhire thame, kichukkhon dariye abar chole jay.
STN_Y1, STN_Y2 = 1700.0, 2300.0
METRO_DECK_Z = 213.0
BOGI_LOMBA, BOGI_SHONKHA = 260.0, 6
METRO_GOTI = 330.0


def metro_obostha(dik):
    # dik=+1: uttore jay (amar dike, bam line x=50), dik=-1: dokkhine (dan line x=140)
    # fire: samner mathar y (ba None jodi rastar kache na)
    lomba = BOGI_SHONKHA * BOGI_LOMBA
    if dik > 0:
        y0, ys, y1 = -2200.0, STN_Y2 - 10, RASTA_LOMBA + lomba + 1600
    else:
        y0, ys, y1 = RASTA_LOMBA + 2200.0, STN_Y1 + 10, -lomba - 1600
    d1, d2 = abs(ys - y0), abs(y1 - ys)
    t1, t2 = 1.45 * d1 / METRO_GOTI, 1.45 * d2 / METRO_GOTI
    thama, fak = 7.0, 5.0
    chokro = t1 + thama + t2 + fak
    t = (level_somoy + (0.0 if dik > 0 else chokro * 0.47)) % chokro
    if t < t1:
        u = t / t1
        return y0 + (ys - y0) * (1 - math.cos(math.pi * u)) / 2 * 1.0 if u < 1 else ys
    if t < t1 + thama:
        return ys
    if t < t1 + thama + t2:
        u = (t - t1 - thama) / t2
        return ys + (y1 - ys) * (1 - math.cos(math.pi * u)) / 2
    return None


def metro_train_aanko():
    sada, janala = (0.93, 0.94, 0.95), ((1.0, 0.95, 0.78) if raat() else (0.12, 0.16, 0.22))
    lal, sobuj = (0.82, 0.10, 0.12), (0.05, 0.55, 0.30)
    for dik, tx in ((1, 50.0), (-1, 140.0)):
        samne = metro_obostha(dik)
        if samne is None:
            continue
        z0 = METRO_DECK_Z + 6
        for i in range(BOGI_SHONKHA):
            cy = samne - dik * (BOGI_LOMBA / 2 + i * BOGI_LOMBA)
            if not dekha_jay(cy, 2400, 450):
                continue
            L = BOGI_LOMBA - 8
            box(tx, cy, z0 + 38, 56, L, 64, sada)                          # shorir
            if abs(cy - gari_y) > 900:
                box(tx, cy, z0 + 46, 57, L - 30, 24, janala)               # dure: shudhu janala
                continue
            box(tx, cy, z0 + 48, 57, L - 30, 20, janala)                   # janalar sari
            box(tx, cy, z0 + 33, 57.5, L - 4, 4, lal)                      # lal dag
            box(tx, cy, z0 + 27, 57.5, L - 4, 3, sobuj)                    # sobuj dag
            box(tx, cy, z0 + 72, 44, L - 20, 4, (0.72, 0.74, 0.76))        # chhad
            box(tx, cy, z0 + 3, 40, L - 50, 6, (0.20, 0.20, 0.22))         # niche chaka/bogie
            for dorja in (-0.25, 0.25):                                    # dorja (dui pashe)
                box(tx, cy + dorja * L, z0 + 36, 57.2, 16, 46, (0.70, 0.72, 0.75))
            if i == 0:
                # samner nak: kalo kach, niche lal, headlight
                ny = cy + dik * (L / 2 + 6)
                box(tx, ny, z0 + 34, 54, 12, 58, sada)
                box(tx, ny + dik * 4, z0 + 50, 46, 6, 22, janala)
                box(tx, ny + dik * 6, z0 + 26, 50, 2, 6, lal)
                for hx in (-17, 17):
                    box(tx + hx, ny + dik * 6.5, z0 + 18, 7, 2, 4, (1.0, 0.98, 0.85))


def shewrapara_aanko():
    if not (dekha_jay(STN_Y1, 2600, 500) or dekha_jay(STN_Y2, 2600, 500) or STN_Y1 < gari_y < STN_Y2):
        return
    global bostu_y
    my = (STN_Y1 + STN_Y2) / 2
    L = STN_Y2 - STN_Y1
    kach = (0.55, 0.68, 0.74)
    sada = (0.92, 0.92, 0.90)
    dhusor = (0.72, 0.72, 0.70)
    box_shuru()
    box(95, my, 200, 260, L, 14, (0.80, 0.79, 0.76), True)            # platform-er slab (choora)
    box(95, my, 168, 220, L - 40, 30, dhusor)                         # concourse tola (nicher)
    box(95, my, 168, 224, L - 44, 12, (0.38, 0.48, 0.55))             # concourse-er kach-er sari
    for d in (-1, 1):
        x = 95 + d * 128
        box(x, my, 248, 3, L, 56, kach)                               # platform-er kach-er deyal
        k = STN_Y1 + 20
        while k < STN_Y2:
            box(x + d * 1.5, k, 248, 3, 3, 56, sada)                  # ulombo frame
            k += 40
        box(x + d * 2, my, 222, 4, L, 6, sada)                        # nicher patti
    box(95, my, 282, 300, L + 40, 8, sada)                            # boro chhad (dui pashe beriye)
    box(95, my, 289, 200, L + 20, 6, (0.84, 0.85, 0.86))              # chhader kuj (bak bhab)
    box(95, my, 277, 304, L + 44, 3, (0.55, 0.58, 0.62))              # chhader dhar
    # futpath theke siri-r tower (dan futpath-e, dui mathay) + concourse-e jawar bridge
    for sy in (STN_Y1 + 60, STN_Y2 - 60):
        box(HALF + 40, sy, 88, 46, 70, 176, (0.80, 0.80, 0.78))
        box(HALF + 40, sy, 140, 47, 50, 60, kach)
        box((HALF + 40 + 205) / 2, sy, 176, HALF + 40 - 205, 40, 16, dhusor)
    box_shesh()
    # nam-er board (sobuj, sada lekha) duijon mathay, rastar dike mukh
    bostu_y = STN_Y1
    box_shuru()
    box(95, STN_Y1 - 26, 262, 170, 3, 30, (0.05, 0.42, 0.25))
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d("SHEWRAPARA", 95, STN_Y1 - 28, 254, 2.2, (1.0, 1.0, 0.96))
    aanka_shesh()
    bostu_y = None


def shohor_flyover_aanko():
    # Mirpur: rasta-r dan pasher upor diye metro rail (MRT line 6), divider-e pillar
    deck_x = 95
    shuru = max(0.0, gari_y - 400, CLIP_NICHE)
    shesh = min(RASTA_LOMBA, gari_y + 2400, CLIP_UPOR)
    if shesh <= shuru:
        return
    box(deck_x, (shuru + shesh) / 2, 205, 190, shesh - shuru, 16, (0.78, 0.77, 0.74), True)
    box(deck_x - 92, (shuru + shesh) / 2, 220, 6, shesh - shuru, 14, (0.85, 0.84, 0.80))
    box(deck_x + 92, (shuru + shesh) / 2, 220, 6, shesh - shuru, 14, (0.85, 0.84, 0.80))
    # nicher chhaya (rod bam dik theke ase)
    quad_aanko(30, shuru, 200, shesh, 1.3, rong_gun(PITCH_RONG, 0.70))
    y = 150.0
    k = 0
    while y < RASTA_LOMBA:
        if dekha_jay(y) and not chourastay(y, 20):
            box(0, y, 95, 20, 20, 190, (0.80, 0.79, 0.76))
            box(deck_x - 5, y, 186, 200, 26, 20, (0.76, 0.75, 0.72), True)
            # pillar-e banner
            ban = [(0.85, 0.12, 0.15), (0.10, 0.55, 0.30), (0.95, 0.75, 0.10)][k % 3]
            box(0, y - 10.6, 80, 16, 1, 60, ban)
            box(0, y - 11.2, 92, 12, 1, 10, (0.97, 0.97, 0.95))
            box(0, y - 11.2, 70, 12, 1, 18, rong_gun(ban, 0.6))
        y += 300
        k += 1
    shewrapara_aanko()
    box_shuru()
    metro_train_aanko()
    box_shesh()


def shohor_pash_aanko():
    global ek_pash
    ek_pash = True
    box_shuru()
    for (bx, by, bc, bu, br) in DOORER:
        if dekha_jay(by, 3200, 600) and not (bx < 0 and brac_kache(by)) and not chourastay(by, bc / 2 + 40):
            box(bx, by, bu / 2, bc, bc, bu, br)
    for b in BARI:
        if dekha_jay(b[1], 1900, 250) and not (b[0] < 0 and brac_kache(b[1])) and not chourastay(b[1], b[2] / 2 + 32):
            (gulshan_bari_aanko if level == 6 else mohammadpur_bari_aanko if level == 5 else bari_aanko)(*b)
    kacher_gach = []
    for (gx, gy) in GACH:
        if dekha_jay(gy, 2000, 250) and not (gx < 0 and brac_kache(gy)) and not chourastay(gy, 40):
            box(gx, gy, 20, 6, 6, 40, (0.45, 0.30, 0.18))
            if gy - gari_y < 700:
                kacher_gach.append((gx, gy))          # kache: gol pata (niche aanka)
            else:
                box(gx, gy, 58, 40, 40, 36, (0.24, 0.50, 0.20))
    # bidyut khuti + tar (protita tar ek tukra, kache-i shudhu)
    raat_ekhon = raat()
    bati_pul = []
    for y in KHUTI:
        if not dekha_jay(y, 1400, 300) or brac_kache(y) or chourastay(y, 40):
            continue
        for dik in (-1, 1):
            x0 = dik * (HALF + 12)
            box(x0, y, 75, 5, 5, 150, (0.55, 0.55, 0.53))
            box(x0, y, 146, 34, 3, 3, (0.35, 0.35, 0.35))
            if y - gari_y < 1300:
                # rastar dike beriye thaka street light-er hat + mathay sodium batti (raate holud jole)
                box(x0 - dik * 26, y, 156, 52, 3, 3, (0.50, 0.50, 0.50))
                box(x0 - dik * 52, y, 153, 16, 9, 5, (1.0, 0.90, 0.55) if raat_ekhon else (0.70, 0.70, 0.66))
                if raat_ekhon and y - gari_y < 1000:
                    bati_pul.append((x0 - dik * 60, y))
            if y - gari_y < 800:
                box(x0 - dik * 10, y, 128, 10, 10, 14, (0.25, 0.27, 0.25))   # transformer
                for t in range(9 if level == 5 and y - gari_y < 450 else 4):   # Mohammadpur-e tar-er jot
                    box(x0 + (t - 1.5) * (8 if t < 4 else 5), y + 100, 138 - t * 2 - (t % 3) * 4,
                        0.7, 200, 0.7, (0.07, 0.07, 0.07))
                if level == 5:
                    box(x0 - dik * 4, y + 40, 122, 9, 9, 9, (0.07, 0.07, 0.07))   # tar-er dola
    box_shesh()
    ek_pash = False
    if bati_pul:
        # raate street light-er niche rastay holdete alor gol "pool" (dui staro: baire halka, bhitore ujjol)
        aanka_shuru(GL_QUADS)
        for (bx, by) in bati_pul:
            for (r, rg, z) in ((95, (0.26, 0.22, 0.12), 1.62), (55, (0.40, 0.33, 0.16), 1.66)):
                glColor3f(*rg)
                for i in range(6):
                    a1, a2 = i * math.pi / 3, (i + 1) * math.pi / 3
                    bindu(bx, by, z)
                    bindu(bx + math.cos(a1) * r, by + math.sin(a1) * r * 0.8, z)
                    bindu(bx + math.cos(a2) * r, by + math.sin(a2) * r * 0.8, z)
                    bindu(bx, by, z)
        aanka_shesh()
    for (gx, gy) in kacher_gach:
        golok(gx, gy, 52, 20, (0.24, 0.50, 0.20))
        if gy - gari_y < 350:
            golok(gx + 8, gy - 6, 70, 14, (0.30, 0.58, 0.24))


# Bangladesh-er gram: sorumatro aka-baka rasta. Prothome ita bichano (brick soling),
# tarpor kancha matir poth. Dui pashe ghono bashjhar, supari gach, aam-kathal gach,
# kola gach, tiner chaler bari, bansher beda, pukur, gorur khuti, khorer gada.
# Fanke fanke hemonter shonali-sobuj dhan khet.
GRAM_HALF = 170                # gramer rasta-r ordhek chora (ek rasta, dui dikei gari)
ITA_SHESH = 1500              # ei porjonto ita bichano, tarpor kancha
GRAM_MATI = (0.62, 0.48, 0.32)
GRAM_ITA = (0.66, 0.33, 0.24)
GHASH = (0.34, 0.50, 0.20)


def rastar_dik(y):
    # ei jaygay rasta kon dike gese (degree, gari_dik-er moto): gramer aka-baka rastay
    # bake, shohore soja (0)
    if level != 1:
        return 0.0
    dhal = (rasta_kendro(y + 20) - rasta_kendro(y - 20)) / 40.0
    return -math.degrees(math.atan(dhal))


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


def gram_rasta_aanko():
    shuru = gari_y - 450
    shesh = min(gari_y + DEKHA + 600, CLIP_UPOR)
    # niche-r ghash mati
    quad_aanko(-4000, shuru - 600, 4000, min(shesh + 3000, CLIP_UPOR), -0.5, GHASH)
    gram_matir_rong_aanko()
    # dure dhan khet (tile)
    tile_y, tile_x = 260, 300
    aanka_shuru(GL_QUADS)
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
            if kolam in (-1, 0) and -200 < y1 - gari_y < 300:
                yy = y1 + 14
                while yy < y1 + tile_y - 10:
                    quad_v(x1 + 10, yy, x1 + tile_x - 10, yy + 5, 0.5, rong_gun(rong, 0.84))
                    yy += 40
    aanka_shesh()

    # rasta: 30 unit-er tukra, protita tukra rasta_kendro onujayi sore jay
    tukra = 30
    y = math.floor(shuru / tukra) * tukra
    aanka_shuru(GL_QUADS)
    while y < shesh:
        k1 = rasta_kendro(y)
        k2 = rasta_kendro(y + tukra)
        kache = y < gari_y + 350
        ita_kache = gari_y - 150 < y < gari_y + 200
        ita = y < ITA_SHESH
        mul = GRAM_ITA if ita else GRAM_MATI
        # kinarar ghash-matir pash (rastar cheye chora)
        rong_dao(*dhuli((0.48, 0.44, 0.28), y))
        bindu(k1 - GRAM_HALF - 14, y, 0.6); bindu(k1 + GRAM_HALF + 14, y, 0.6)
        bindu(k2 + GRAM_HALF + 14, y + tukra, 0.6); bindu(k2 - GRAM_HALF - 14, y + tukra, 0.6)
        # mul rasta
        rong_dao(*dhuli(mul, y))
        bindu(k1 - GRAM_HALF, y, 1); bindu(k1 + GRAM_HALF, y, 1)
        bindu(k2 + GRAM_HALF, y + tukra, 1); bindu(k2 - GRAM_HALF, y + tukra, 1)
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
                    for j in range(int(GRAM_HALF * 2 / 22)):
                        hh = (h + sari * 31 + j * 17) % 100
                        if hh % 4:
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
                    rong_dao(*dhuli((0.48, 0.36, 0.23), y))
                    bindu(k1 + cx - 6, y, 1.2); bindu(k1 + cx + 6, y, 1.2)
                    bindu(k2 + cx + 6, y + tukra, 1.2); bindu(k2 + cx - 6, y + tukra, 1.2)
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
        tukra = 30 if y < gari_y + 350 else 90
    aanka_shesh()


def gram_chhaya_aanko():
    # rod bam-upor theke: chhaya dan dike sore pore. Rastar upor pora chhaya
    # rastar-i garo rong (alo-chhaya chhop chhop).
    aanka_shuru(GL_QUADS)
    for (dhoron, x, y, e) in GRAM_JINISH:
        if not dekha_jay(y, 600, 320):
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
            for (ox, oy, rr) in ((0, 0, 0.55),):
                px = max(k - GRAM_HALF + rr * r * 0.5, min(k + GRAM_HALF - rr * r * 0.5, cx + ox))
                if abs(px - (cx + ox)) < r:
                    gol_chhaya(px, y + oy, r * rr, 1.45, rong_gun(mul, 0.62))
    aanka_shesh()


def gram_matir_rong_aanko():
    # rastar dui pasher ghash-mati: per-vertex rong, tai alo-chhaya mosrin bodlay
    tile = 150
    y0 = math.floor((gari_y - 400) / tile) * tile
    aanka_shuru(GL_QUADS)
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
                rong_dao(*dhuli(g, yy))
                bindu(kk + xo, yy, 0.05)
        y += tile
    aanka_shesh()
    # rastar dhare ghash-er gocha (kache)
    y = math.floor((gari_y - 150) / 37) * 37
    aanka_shuru(GL_QUADS)
    rong_dao(0.36, 0.58, 0.22)
    while y < gari_y + 250:
        k = rasta_kendro(y)
        n = int(y / 37)
        for dik in (-1, 1):
            gx = k + dik * (GRAM_HALF + 4 + (n * 7) % 12)
            for j in range(2):
                fita(gx + (j - 1) * 2.5, y + j * 3, 0, gx + (j - 1) * 3.5, y + j * 3, 7 + (n + j) % 5, 0.6)
        y += 37
    aanka_shesh()


def camerar_kache(x, y, r=110):
    # camera-r ekdom kache / camera ar rickshaw-er majhe pora gach: aanki na (camera-r chokh dhake)
    if abs(x - cam_x) < r and abs(y - cam_y) < r:
        return True
    if cam_y < y < gari_y - 30:
        t = (y - cam_y) / max(1.0, gari_y - cam_y)
        lx = cam_x + (gari_x - cam_x) * t
        return abs(x - lx) < 70
    return False


def bash_jhar(x, y, n):
    if camerar_kache(x, y):
        return
    # bashjhar: onek gula hela patla bash, mathay jhule thaka chhoto chhoto pata.
    # Sob ekta glBegin-e (GL command kom -> dhir PC-teo taratari).
    dur = y - gari_y > 400
    golok(x, y, 40, 18, (0.28, 0.48, 0.18))
    if not dur:
        golok(x, y, 95, 22, (0.30, 0.52, 0.20))
    if dur:
        n = n // 2
    kando = dhuli((0.62, 0.66, 0.34), y)
    pata1 = dhuli((0.32, 0.56, 0.20), y)
    pata2 = dhuli((0.40, 0.62, 0.24), y)
    aanka_shuru(GL_QUADS)
    for i in range(n):
        kon = math.radians(i * 360.0 / n + (i * 37) % 20)
        hel = math.radians(10 + (i * 13) % 16)
        uchu = 140 + (i * 29) % 70
        dx, dy, dz = math.sin(hel) * math.cos(kon), math.sin(hel) * math.sin(kon), math.cos(hel)
        bx, by = x + math.cos(kon) * 5, y + math.sin(kon) * 5
        rong_dao(*kando)
        fita(bx, by, 0, bx + dx * uchu, by + dy * uchu, dz * uchu, 1.3)
        if dur:
            continue
        for j in range(2):
            t = uchu * (0.62 + j * 0.22)
            rong_dao(*(pata1 if j % 2 else pata2))
            pata(bx + dx * t, by + dy * t, dz * t, kon + j * 1.65, 16, 1.6, 6)
            pata(bx + dx * t, by + dy * t, dz * t, kon + j * 1.65 + 3.14, 14, 1.6, 6)
    aanka_shesh()


def supari_gach(x, y, uchu):
    if camerar_kache(x, y):
        return
    # supari gach: lomba patla gura (fita) + mathay 6 ta jhule pora pata
    aanka_shuru(GL_QUADS)
    rong_dao(*dhuli((0.58, 0.55, 0.48), y))
    fita(x, y, 0, x, y, uchu, 2.4)
    if y - gari_y < 500:
        rong_dao(*dhuli((0.24, 0.50, 0.18), y))
        for i in range(6):
            pata(x, y, uchu, math.radians(i * 60), 30, 2.5, 18)
        rong_dao(*dhuli((0.55, 0.60, 0.20), y))
        fita(x, y, uchu - 10, x, y, uchu - 2, 3.5)
    aanka_shesh()


def aam_gach(x, y, k):
    if camerar_kache(x, y):
        return
    # aam/kathal gach: mota soru hoye uthe jaoa gura, dal, ghono pata
    rong_dao(*dhuli((0.34, 0.25, 0.17), y))
    mat_dhoro()
    sorao(x, y, 0)
    nol_aanko(7 * k, 4 * k, 60 * k, 10, 1)
    mat_chharo()
    box_shuru()
    box(x + 12 * k, y, 52 * k, 26 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box(x - 10 * k, y + 4 * k, 56 * k, 22 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box_shesh()
    if y - gari_y > 450:
        # dure: kom golok
        golok(x, y, 80 * k, 40 * k, (0.16, 0.38, 0.13))
        return
    pata = ((0, 0, 78, 36, (0.15, 0.36, 0.12)), (30, 8, 66, 26, (0.17, 0.40, 0.13)),
            (-28, -6, 68, 27, (0.13, 0.33, 0.11)), (4, -14, 100, 24, (0.22, 0.46, 0.16)),
            (-14, 16, 96, 20, (0.19, 0.42, 0.15)), (20, -20, 86, 18, (0.24, 0.48, 0.17)))
    for (ox, oy, oz, r, rong) in pata:
        golok(x + ox * k, y + oy * k, oz * k, r * k, rong)


def kola_gach(x, y, z0, k):
    if camerar_kache(x, y):
        return
    # kola gach: sobuj kando + 6 ta boro jhule pora pata (ek glBegin-e)
    box_shuru()
    box(x, y, z0 + 20 * k, 7 * k, 7 * k, 40 * k, (0.46, 0.52, 0.30))
    p1 = dhuli((0.30, 0.60, 0.20), y)
    p2 = dhuli((0.40, 0.66, 0.24), y)
    for i in range(6 if y - gari_y < 400 else 3):
        rong_dao(*(p1 if i % 2 else p2))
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
        rong_dao(*dhuli((0.62, 0.52, 0.34), y))
        mukh = x - dik * 43.6
        for k in range(-30, 31, 6):
            fita(mukh, y + k, 11, mukh, y + k, 53, 0.6)
        box(x - dik * 43.8, y - 12, 26, 1, 16, 32, (0.28, 0.18, 0.10))  # dorja
        box(x - dik * 43.8, y + 18, 36, 1, 12, 10, (0.15, 0.12, 0.08))  # janala
    # tiner chal: duita hela pat (hisab kore kona-gulo ber kori, glRotate lage na)
    for s_ in (-1, 1):
        r = dhuli(chal if s_ < 0 else rong_gun(chal, 0.82), y)
        rong_dao(*r)
        xa, za = x + s_ * 50, 50          # chaler nicher kinara
        xb, zb = x, 78                    # chaler upor (majh)
        bindu(xa, y - 39, za); bindu(xa, y + 39, za)
        bindu(xb, y + 39, zb); bindu(xb, y - 39, zb)
    if kache:
        # uthone dori-te kapor
        rong_dao(*dhuli((0.40, 0.30, 0.20), y))
        ux = x - dik * 64
        fita(ux, y - 30, 0, ux, y - 30, 32, 1)
        fita(ux, y + 30, 0, ux, y + 30, 32, 1)
        for (oy, w, r) in ((-14, 14, (0.85, 0.20, 0.30)), (6, 14, (0.20, 0.45, 0.80)), (22, 10, (0.95, 0.75, 0.15))):
            rong_dao(*dhuli(r, y))
            bindu(ux, y + oy - w / 2, 18); bindu(ux, y + oy + w / 2, 18)
            bindu(ux, y + oy + w / 2, 31); bindu(ux, y + oy - w / 2, 31)
    box_shesh()


def bansher_beda(x, y, dik):
    aanka_shuru(GL_QUADS)
    rong_dao(*dhuli((0.70, 0.60, 0.38), y))
    for k in range(-60, 61, 7):
        fita(x, y + k, 0, x, y + k, 36, 0.9)
    rong_dao(*dhuli((0.62, 0.52, 0.32), y))
    for z in (12, 30):
        bindu(x, y - 62, z - 1); bindu(x, y + 62, z - 1)
        bindu(x, y + 62, z + 1); bindu(x, y - 62, z + 1)
    aanka_shesh()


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
    rong_dao(*dhuli((0.80, 0.66, 0.30), y))
    mat_dhoro()
    sorao(x, y, z0)
    nol_aanko(16, 18, 22, 16, 1)
    sorao(0, 0, 22)
    rong_dao(*dhuli((0.88, 0.74, 0.36), y))
    nol_aanko(18, 0, 28, 16, 1)
    mat_chharo()
    dondo(x, y, z0 + 46, 1.2, 10, (0.40, 0.30, 0.20))


def pukur(x, y, z0, r):
    quad_aanko(x - r - 10, y - r * 0.7 - 10, x + r + 10, y + r * 0.7 + 10, z0 + 0.7, (0.46, 0.40, 0.26))
    aanka_shuru(GL_QUADS)
    rong_dao(*dhuli((0.18, 0.36, 0.34), y))
    bindu(x - r, y - r * 0.7, z0 + 1)
    bindu(x + r, y - r * 0.7, z0 + 1)
    rong_dao(*dhuli((0.36, 0.56, 0.58), y))
    bindu(x + r, y + r * 0.7, z0 + 1)
    bindu(x - r, y + r * 0.7, z0 + 1)
    aanka_shesh()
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
        aanka_shuru(GL_QUADS)
        tukra = 24
        for i in range(tukra):
            a1 = 2 * math.pi * i / tukra
            a2 = 2 * math.pi * (i + 1) / tukra
            h1 = (70 + 28 * math.sin(a1 * 7) + 18 * math.sin(a1 * 17 + 1) + 12 * math.sin(a1 * 5)) * uchu
            h2 = (70 + 28 * math.sin(a2 * 7) + 18 * math.sin(a2 * 17 + 1) + 12 * math.sin(a2 * 5)) * uchu
            nich = (0.20 * (1 - mix) + JHAPSA[0] * mix, 0.34 * (1 - mix) + JHAPSA[1] * mix,
                    0.16 * (1 - mix) + JHAPSA[2] * mix)
            upor = rong_gun(nich, 1.08)
            xa, ya = gari_x + math.cos(a1) * R, gari_y + math.sin(a1) * R
            xb, yb = gari_x + math.cos(a2) * R, gari_y + math.sin(a2) * R
            rong_dao(*nich)
            bindu(xa, ya, -2); bindu(xb, yb, -2)
            rong_dao(*upor)
            bindu(xb, yb, h2); bindu(xa, ya, h1)
        aanka_shesh()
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
            rong_dao(0.08, 0.08, 0.08)
            for t in (-9, 9):
                ager = (kx + t, y, 120)
                for j in range(1, 5):
                    f = j / 4.0
                    p = (kx + (kx2 - kx) * f + t, y + 260 * f, 120 - 12 * math.sin(math.pi * f))
                    bindu(ager[0], ager[1], ager[2] - 0.5); bindu(p[0], p[1], p[2] - 0.5)
                    bindu(p[0], p[1], p[2] + 0.5); bindu(ager[0], ager[1], ager[2] + 0.5)
                    ager = p
        y += 260
    box_shesh()
    ek_pash = False


LEVEL_NAM = ["", "Gramer Rasta", "Local Bazaar", "Uttara", "Mirpur", "Mohammadpur",
             "Gulshan Traffic Zone", "Badda and U-Loop", "Progoti Soroni Roadwork", "300 Feet / Purbachal"]
BOARD_Y = (350.0, 1700.0)          # protita level-e duita board


def nam_board_aanko():
    text = LEVEL_NAM[level].upper().replace(" AND ", " ")
    # Badda-y 2nd board U-loop-er pore (loop-er deck-er sathe jate na lage)
    for by in ((350.0, 3400.0) if level == 7 else (350.0, 3800.0) if level == 9 else BOARD_Y):
        if not dekha_jay(by, 1500, 150):
            continue
        if level == 1:
            # gramer rastar bam pashe kather khuti-te board
            cx = rasta_kendro(by) - GRAM_HALF - 70
            chora, uchu, z_niche = 190.0, 46.0, 70.0
            box_shuru()
            box(cx - 80, by + 3, 55, 5, 5, 110, (0.42, 0.33, 0.24))
            box(cx + 80, by + 3, 55, 5, 5, 110, (0.42, 0.33, 0.24))
            box_shesh()
        else:
            # rastar upore (amar dike-r lane gular upor) gantry: duita khuti + beam
            x1, x2 = -HALF - 8, -DIVIDER - 6
            cx = (x1 + x2) / 2
            chora, uchu, z_niche = (x2 - x1) - 40, 62.0, 160.0
            box_shuru()
            box(x1, by + 3, 115, 7, 7, 230, (0.60, 0.60, 0.58))
            box(x2, by + 3, 115, 7, 7, 230, (0.60, 0.60, 0.58))
            box(cx, by + 3, 226, x2 - x1, 6, 6, (0.55, 0.55, 0.53))
            box_shesh()
        # sobuj board + sada kinara
        box_shuru()
        box(cx, by + 1.5, z_niche + uchu / 2, chora + 6, 2, uchu + 6, (0.95, 0.95, 0.95))
        box(cx, by, z_niche + uchu / 2, chora, 2.4, uchu, (0.05, 0.42, 0.20))
        box_shesh()
        pixel = min(uchu * 0.6 / 7, (chora - 16) / (len(text) * 6))
        aanka_shuru(GL_QUADS)
        lekha_3d(text, cx, by - 1.5, z_niche + (uchu - 7 * pixel) / 2, pixel, (1.0, 1.0, 1.0))
        aanka_shesh()


# Merul Badda-r notun campus (asol chhobi dekhe): 13 tolar grid building, sobuj deyal,
# khola nicher tola, solar panel-er beriye thaka chhad. Rastar dike-r deyale "BRAC UNIVERSITY".
BRAC_Y = 1250.0                 # campus-er majh (rastar dhare)
BRAC_X = -HALF - FUTPATH_CHORA - 355   # rastar bam pashe (samne gate + gari-r uthon)
BRAC_KHOLA = 72.0              # gate-er gari dhokar khola jaygar ordhek chora (y)
brac_boom = 0.0                # gate-er boom barrier koto degree uthse
BRAC_UTHON_ADH = 165.0         # bhitorer uthon-er ordhek chora (y)


def brac_kache(y):
    return level == 7 and abs(y - BRAC_Y) < 480


def brac_aanko():
    # asol campus (WOHA design): 13 tolar grid-er moto building, deyale sobuj gach o louvre,
    # nicher tola khola (khutir upor), upore solar panel-er boro chhad jeta charpashe beriye thake.
    if level != 7 or not dekha_jay(BRAC_Y, 2200, 400):
        return
    x, y = BRAC_X, BRAC_Y
    G, L, TOLA, UCHU = 250.0, 500.0, 12, 26.0          # gabhir, lomba, tola, protita tolar uchchota
    mukh = x + G / 2                                    # rastar dike-r deyal
    upor = 40 + TOLA * UCHU
    global guchchho_na
    guchchho_na = True       # puro building ekta jinish: likhar kram-ei aanka (deyal, tarpor lekha)
    box_shuru()
    box(x, y, 3, G + 80, L + 120, 6, (0.38, 0.55, 0.30))               # nicher campus park (ghash)
    box(mukh + 25, y + 120, 4, 30, 160, 2, (0.30, 0.55, 0.75))          # choto pukur
    for j in range(-2, 3):                                              # khola nicher tolar khuti
        box(mukh - 15, y + j * 110, 20, 10, 10, 40, (0.80, 0.80, 0.78))
    box(x - 20, y, upor / 2 + 20, G - 60, L - 40, upor - 40, (0.42, 0.55, 0.62))   # bhitorer kach
    for tola in range(TOLA + 1):
        z = 40 + tola * UCHU
        box(x, y, z, G, L, 3, (0.90, 0.90, 0.87))                       # tolar slab (grid-er aanuvumik)
        if tola < TOLA and (tola + 1) % 3:
            box(mukh - 2, y, z + 8, 6, L - 8, 6, (0.22, 0.52, 0.24))     # sobuj gach-er sari
    k = -L / 2
    while k <= L / 2:
        box(mukh, y + k, 40 + TOLA * UCHU / 2, 5, 6, TOLA * UCHU, (0.86, 0.86, 0.83))  # ulombo grid
        k += 50
    # chhader upor "sky park" + solar panel-er beriye thaka chhad
    box(x, y, upor + 4, G, L, 6, (0.30, 0.60, 0.28))
    for (cx, cy) in ((-80, -200), (-80, 200), (80, -200), (80, 200)):
        box(x + cx, y + cy, upor + 25, 6, 6, 42, (0.75, 0.75, 0.72))
    box(x, y, upor + 48, G + 90, L + 110, 5, (0.13, 0.19, 0.36))        # solar chhad (garo nil)
    box_shesh()
    guchchho_na = False
    brac_gate_aanko()


def brac_gate_aanko():
    # Merul Badda campus-er rastar dike-r probesh (WOHA-r tola asol chhobi dekhe): dui pashe
    # terracotta iter moto pylon, majhe CHORA khola probesh (gari dhukte pare), upore iter lintel-e
    # sada "BRAC UNIVERSITY", chhade sobuj gach ar jhule thaka lota. Probesh-er samne lal-sada
    # boom barrier (gari ashle uthe jay), bhitore security booth + guard, dui pashe hatar choto gate,
    # tarpor nichu iter deyal + sobuj rail. Bhitore pakka uthon (gari ghurano jay), ekta BRAC bus parked.
    global guchchho_na, brac_boom, bostu_y
    gx, y = -FUTPATH_X - 18, BRAC_Y
    K = BRAC_KHOLA
    it = (0.64, 0.33, 0.22)                  # terracotta it
    it_garo = (0.52, 0.25, 0.17)
    sobuj = (0.24, 0.52, 0.22)
    pata = (0.18, 0.44, 0.18)
    lohar = (0.22, 0.24, 0.26)
    mukh = gx + 14                           # rastar dike-r deyal
    bhitor = gx - 26
    # boom: amar rickshaw ba kono gari gate-er kache ashle uthe (dhire dhire)
    kache = abs(gari_y - BRAC_Y) < 170 and gari_x < -HALF + 140
    brac_boom += ((82.0 if kache else 0.0) - brac_boom) * 0.12
    guchchho_na = True
    bostu_y = y
    box_shuru()
    # rastar futpath kete gari dhokar pakka dhal (apron) + bhitorer uthon
    box((-HALF + mukh) / 2, y, 3.4, mukh + HALF, 2 * K, 6.8, (0.42, 0.42, 0.43))
    box(gx - 6, y, 3.4, 40, 2 * K, 6.8, (0.48, 0.48, 0.48))
    ux1, ux2 = bhitor, -FUTPATH_X - 205
    box((ux1 + ux2) / 2, y, 3.3, ux1 - ux2, 2 * (BRAC_UTHON_ADH + 85), 6.6, (0.62, 0.62, 0.60))
    for k in (-1, 1):                                          # uthon-er majhe sada dag (ghurar jayga)
        box((ux1 + ux2) / 2, y + k * 40, 6.8, ux1 - ux2 - 30, 2, 0.4, (0.92, 0.92, 0.88))
    for d in (-1, 1):
        # iter pylon
        box(gx - 6, y + d * (K + 40), 60, 40, 80, 120, it)
        for z in (20, 40, 60, 80):                             # iter sari-r halka dag
            box(mukh + 0.6, y + d * (K + 40), z, 1, 78, 2, it_garo)
        for o in (12, 34, 58):                                 # pylon-er gaye jhule thaka lota
            box(mukh + 3, y + d * (K + o), 80, 1.5, 9, 22, sobuj)
        # hatar choto gate (lohar grill) + upore chhoto chhad
        py = y + d * (K + 100)
        for b in range(-3, 4):
            box(gx + 4, py + b * 5.5, 26, 1.5, 1.5, 52, lohar)
        box(gx + 4, py, 52, 4, 42, 3, lohar)
        box(gx - 2, py, 64, 26, 48, 3, it_garo)
        # nichu iter deyal + sobuj rail (campus-er shima)
        wl = 470.0 - (K + 120)
        wy = y + d * (K + 120 + wl / 2)
        box(gx - 6, wy, 17, 12, wl, 34, it)
        box(gx - 6, wy, 36, 14, wl, 3, (0.80, 0.78, 0.74))
        box(gx - 6, wy, 54, 3, wl, 2, (0.20, 0.45, 0.28))
        k = -wl / 2 + 10
        while k < wl / 2:
            box(gx - 6, wy + k, 46, 2, 2, 18, (0.20, 0.45, 0.28))
            k += 22
        box(gx - 18, wy, 44, 10, wl, 18, pata)                 # deyaler pichone jhop
    # khola probesh-er upore iter lintel + chhader bagan
    box(gx - 6, y, 112, 40, 2 * K + 160, 28, it)
    box(mukh + 0.6, y, 99, 1, 2 * K + 156, 2, it_garo)
    box(gx - 6, y, 129, 46, 2 * K + 172, 6, sobuj)
    for o in (-118, -60, 0, 60, 118):
        box(gx - 10, y + o, 140, 4, 4, 22, (0.40, 0.28, 0.18))
        box(gx - 10, y + o, 158, 30, 34, 20, pata)
    box(gx - 22, y, 1.0, 2.5, 2 * K + 110, 1.6, lohar)         # slide gate-er rail (gate khola, pylon-er pichone)
    lekha_pashe("BRAC UNIVERSITY", mukh + 1, y, 103, 2.6, (0.97, 0.96, 0.92))
    # boom barrier (futpath-er dike): khuti + lal-sada dandi, kon brac_boom
    bx, by0 = mukh + 8, y - K + 6
    box(bx, by0, 17, 7, 7, 34, (0.92, 0.80, 0.15))
    a = math.radians(brac_boom)
    L, n = 2 * K - 14, 8
    for i in range(n):
        f1, f2 = i / n, (i + 1) / n
        y1, z1 = by0 + L * f1 * math.cos(a), 32 + L * f1 * math.sin(a)
        y2, z2 = by0 + L * f2 * math.cos(a), 32 + L * f2 * math.sin(a)
        box(bx, (y1 + y2) / 2, (z1 + z2) / 2, 2.6, abs(y2 - y1) + 2.6, abs(z2 - z1) + 2.6,
            (0.90, 0.12, 0.10) if i % 2 else (0.96, 0.96, 0.96))
    # security booth (bhitore, bam pylon-er pichone)
    sx, sy = gx - 48, y - K - 30
    box(sx, sy, 22, 26, 30, 44, (0.92, 0.92, 0.90))
    box(sx + 13.2, sy, 30, 0.6, 20, 14, (0.25, 0.38, 0.50))     # janala
    box(sx, sy, 46, 32, 36, 4, (0.10, 0.20, 0.45))              # nil chhad
    # parked BRAC bus (uthon-er ek pashe)
    bcx, bcy = -FUTPATH_X - 135, y + BRAC_UTHON_ADH + 50
    nil = (0.12, 0.16, 0.42)
    for (wx, wy) in ((-50, -29), (50, -29), (-50, 29), (50, 29)):
        box(bcx + wx, bcy + wy, 9, 18, 4, 18, (0.08, 0.08, 0.08))
    box(bcx, bcy, 44, 150, 58, 64, (0.90, 0.91, 0.92))
    box(bcx, bcy, 60, 140, 59, 18, (0.16, 0.19, 0.24))
    box(bcx, bcy, 16, 150, 59.5, 4, nil)
    box(bcx + 75.5, bcy, 54, 1.5, 48, 26, (0.25, 0.32, 0.40))   # samner kach (rastar dike)
    if gari_y > BRAC_Y - 700:
        lekha_3d("BRAC UNIVERSITY", bcx, bcy - 29.8, 24, 1.1, nil)
    box_shesh()
    bostu_y = None
    guchchho_na = False
    if abs(gari_y - BRAC_Y) < 900:
        manush_aanko(sx + 18, sy + 18, -90, 0, (0.20, 0.30, 0.55), (0.15, 0.18, 0.25))   # guard


def brac_bam(bam, ager_x):
    # Badda-y BRAC gate-er khola probesh diye rickshaw campus-er uthon-e dhukte pare (ar beriye
    # ashte pare). Shudhu khola jaygar bhitore diye; baki jaygay futpath/deyal (aager moto).
    global gari_x, gari_y
    dhar = -HALF + 28
    if ager_x >= dhar - 0.5 and abs(gari_y - BRAC_Y) > BRAC_KHOLA + 60:
        return bam
    pichon = -FUTPATH_X - 44                 # gate-er bhitorer dhar
    shesh = -FUTPATH_X - 190                 # uthon-er shesh (building-er age)
    band = BRAC_KHOLA - GARI_ADH_CHORA - 4
    if ager_x >= dhar - 0.5:
        # rastay chhilam: khola jaygar shamne thakle bhitore jete pari
        return shesh if abs(gari_y - BRAC_Y) <= band else bam
    if ager_x > pichon:
        # gate-er majh diye jacchi: dui pasher pylon-e atke thaki
        gari_y = max(BRAC_Y - band, min(BRAC_Y + band, gari_y))
    else:
        # uthon-e: gate-er deyal bhed kore beriye jawa jay na, uthon-er shimar bhitore thaki
        if gari_x > pichon and abs(gari_y - BRAC_Y) > band:
            gari_x = pichon
        gari_y = max(BRAC_Y - BRAC_UTHON_ADH, min(BRAC_Y + BRAC_UTHON_ADH, gari_y))
    return shesh


# Badda (Progoti Sarani)-r U-loop (Merul Badda, BRAC-er ektu pore) - asol chhobi dekhe banano:
#  * divider-er dui pashe (median-er gaye-r lane-e) duita shoru ramp, shoja upore uthe;
#  * ramp-er mathay rasta-r cheye-o boro ekta gol (bulb/chabi-r gortor moto) loop:
#    ramp baire-r dike beke boro britto hoye PURO rastar upor diye ghure ulta ramp-e neme ashe.
#    Tai upor theke dekhle "bulb" akar; loop-er niche diye shob lane-er gari jay.
#  * dhushor concrete deck, dui pashe nichu concrete parapet + sobuj rong-er rail patti,
#    gol pillar (mathay cap) - ramp-er niche divider-e, loop-er niche shudhu rastar baire
#    (futpath-e) ar ekdom samne majhe. Deck-er dhare dhare street light.
# Rickshaw ete othe na: ramp-er pash diye jay, loop-er niche diye pere jay.
U_SHURU = 1750.0                                    # ramp shuru (matite) - BRAC gate (1250)-er beshh kichuta samne
U_UTHA = 450.0                                      # koto doirgho-te purapuri uchu hoy
U_UCHU = 175.0                                      # deck-er uchota (~7 m; bus-o niche diye jay)
U_BHITOR = DIVIDER + 2                              # ramp-er bhitor dhar (divider-er gaye)
U_BAIRE = DIVIDER + 56                              # ramp-er baire-r dhar
U_BAHU = (U_BHITOR + U_BAIRE) / 2                   # ramp-er majh-rekha-r x
U_ADH = (U_BAIRE - U_BHITOR) / 2                    # deck-er ordhek chora
U_GOLA = 400.0                                      # boro loop-er bahu (majh-rekha) - rastar cheye boro
U_BAK = 120.0                                       # ramp theke loop-e jawar bak-er bahu
U_GOLA_Y = U_SHURU + 400.0 + math.sqrt((U_GOLA + U_BAK) ** 2 - (U_BAHU + U_BAK) ** 2)
U_LOOP = U_SHURU + 400.0                            # ramp-er shoja ongsho ekhane shesh (bak shuru)
U_SHESH = U_GOLA_Y + U_GOLA + U_ADH                 # loop-er shobcheye dur dhar


def uloop_uchu(s):
    # ramp-er shuru theke s doirgho pore deck koto uchu (mosrin dhal)
    if s <= 0:
        return 0.0
    if s >= U_UTHA:
        return U_UCHU
    f = s / U_UTHA
    return U_UCHU * f * f * (3 - 2 * f)


def uloop_poth():
    # dan pasher ramp-er majh-rekha: shoja -> bak (dan dike) -> boro britto (ulta ghori) loop-er matha porjonto
    # protita bindu: (x, y, s)
    pt = []
    a, yb = U_BAHU, U_LOOP
    y = U_SHURU
    while y < yb:
        pt.append((a, y))
        y += 40.0
    fx, fy = a + U_BAK, yb                       # bak-er kendro
    cx, cy = 0.0, U_GOLA_Y                        # boro britto-r kendro
    fe = math.atan2(cy - fy, cx - fx)             # bak shesh (kendro-r dike)
    n = 6
    for i in range(n):
        f = math.pi + (fe - math.pi) * i / n
        pt.append((fx + U_BAK * math.cos(f), fy + U_BAK * math.sin(f)))
    g0 = math.atan2(fy - cy, fx - cx)
    n = 22
    for i in range(n + 1):
        g = g0 + (math.pi / 2 - g0) * i / n
        pt.append((cx + U_GOLA * math.cos(g), cy + U_GOLA * math.sin(g)))
    out = []
    s = 0.0
    for i, (x, y) in enumerate(pt):
        if i:
            s += math.hypot(x - pt[i - 1][0], y - pt[i - 1][1])
        # dhar-er dik (normal): ager-porer bindu theke
        x0, y0 = pt[max(0, i - 1)]
        x1, y1 = pt[min(len(pt) - 1, i + 1)]
        l = math.hypot(x1 - x0, y1 - y0) or 1.0
        out.append((x, y, uloop_uchu(s), -(y1 - y0) / l, (x1 - x0) / l))
    return out


U_POTH = uloop_poth()
U_POTH_S = [0.0]
for _i in range(1, len(U_POTH)):
    U_POTH_S.append(U_POTH_S[-1] + math.hypot(U_POTH[_i][0] - U_POTH[_i - 1][0], U_POTH[_i][1] - U_POTH[_i - 1][1]))
uloop_jan_somoy = 0.0       # U-loop theke porer battery rickshaw kokhon namabe


def uloop_bindu(s):
    # amar dike-r (bam) ramp-e s doirgho-r jaygay: (x, y, z, mukh-er kon, nak-er dhal) - nemar dike mukh
    s = max(0.0, min(U_POTH_S[-1], s))
    i = 0
    while i < len(U_POTH_S) - 2 and U_POTH_S[i + 1] < s:
        i += 1
    l = (U_POTH_S[i + 1] - U_POTH_S[i]) or 1.0
    f = (s - U_POTH_S[i]) / l
    a, b = U_POTH[i], U_POTH[i + 1]
    x = -(a[0] + (b[0] - a[0]) * f)
    y = a[1] + (b[1] - a[1]) * f
    z = a[2] + (b[2] - a[2]) * f + 1.0
    dx, dy = -(a[0] - b[0]), a[1] - b[1]                    # s kome jawar dik (bam pash: x ulto)
    kon = math.degrees(math.atan2(-dx, dy))
    hel = -math.degrees(math.atan2(b[2] - a[2], l))         # nambar somoy nak niche
    return x, y, z, kon, hel


def uloop_jan_update(dt):
    # Badda U-loop: ghure asha battery rickshaw ("Tesla") amar dike-r ramp diye neme ulta dike
    # (amar dike mukh kore) amar rastay chole ashe. Ek ek kore (2.5-4.5 s por por), shorbochcho 4 ta
    # ramp-e; jonmay aanka-r shimar opare (DEKHA-r pore), tai chokher samne hothat udoy hoy na.
    global uloop_jan_somoy
    uloop_jan_somoy -= dt
    if uloop_jan_somoy > 0:
        return
    if sum(1 for t in traffic if "ramp_s" in t) >= 4:
        return
    uloop_jan_somoy = random.uniform(2.5, 4.5)
    seema = gari_y + 2050
    i = len(U_POTH) - 1
    while i > 0 and U_POTH[i][1] > seema:
        i -= 1
    if U_POTH[i][1] - gari_y < DEKHA + 60:
        return                          # loop-er matha chokher samne: ekhon notun keu ashe na
    t = traffic_notun()
    t.update(dhoron="auto", goti=-95.0, ramp_s=U_POTH_S[i], sotorko=False)
    uloop_jan_chalao(t, 0.0)
    traffic.append(t)


def uloop_jan_chalao(t, dt):
    t["ramp_s"] -= 95.0 * dt
    if t["ramp_s"] <= 0:
        # matite namlam: ebar sadharon ulta gari (feature 4-er moto dhakka, sotorko shob)
        del t["ramp_s"]
        t["z"], t["ramp_kon"], t["ramp_hel"] = 0.0, None, 0.0
        t["lane"] = -U_BAHU
        n_lane = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
        t["lokkho"] = -(DIVIDER + (HALF - DIVIDER) * 0.5 / n_lane)
        t["y"] = U_SHURU
        t["goti"] = -random.uniform(85, 115)
        return
    x, y, z, kon, hel = uloop_bindu(t["ramp_s"])
    t["lane"] = t["lokkho"] = x
    t["y"], t["z"], t["ramp_kon"], t["ramp_hel"] = y, z, kon, hel
    t["ekhon"] = t["goti"]


def uloop_aanko():
    if not dekha_jay(U_SHURU, 3000, 300) and not (U_SHURU - 300 < gari_y < U_SHESH + 300):
        return
    deck = (0.50, 0.50, 0.50)       # pich-dhala deck
    pet = (0.55, 0.55, 0.53)        # nicher pet
    dhar = (0.80, 0.79, 0.76)       # concrete parapet/fascia
    rail = (0.22, 0.55, 0.35)       # sobuj rail patti
    khuti = (0.74, 0.73, 0.70)
    w = U_ADH
    for dik in (-1, 1):
        P = U_POTH
        for i in range(len(P) - 1):
            x1, y1, z1, nx1, ny1 = P[i]
            x2, y2, z2, nx2, ny2 = P[i + 1]
            x1 *= dik; x2 *= dik; nx1 *= dik; nx2 *= dik
            ym = (y1 + y2) / 2
            if not dekha_jay(ym, 2600, 300):
                continue
            # bam/dan dhar
            e1 = ((x1 + nx1 * w, y1 + ny1 * w), (x1 - nx1 * w, y1 - ny1 * w))
            e2 = ((x2 + nx2 * w, y2 + ny2 * w), (x2 - nx2 * w, y2 - ny2 * w))
            b1, b2 = max(0.3, z1 - 12), max(0.3, z2 - 12)
            box_shuru()
            rong_dao(*dhuli(pet, ym))                                   # nicher pet
            bindu(*e1[0], b1); bindu(*e1[1], b1); bindu(*e2[1], b2); bindu(*e2[0], b2)
            rong_dao(*dhuli(deck, ym))                                  # deck
            bindu(*e1[0], z1 + 1); bindu(*e1[1], z1 + 1); bindu(*e2[1], z2 + 1); bindu(*e2[0], z2 + 1)
            if i % 2 == 0 and z1 > 3:                                   # majhe sada dag
                mx1, my1, mx2, my2 = x1, y1, (x1 + x2) / 2, (y1 + y2) / 2
                rong_dao(*dhuli((0.92, 0.92, 0.88), ym))
                bindu(mx1 + nx1 * 1.5, my1 + ny1 * 1.5, z1 + 1.4); bindu(mx1 - nx1 * 1.5, my1 - ny1 * 1.5, z1 + 1.4)
                bindu(mx2 - nx2 * 1.5, my2 - ny2 * 1.5, (z1 + z2) / 2 + 1.4); bindu(mx2 + nx2 * 1.5, my2 + ny2 * 1.5, (z1 + z2) / 2 + 1.4)
            for k in (0, 1):                                            # dui pasher fascia + parapet + rail
                (ax, ay), (bx, by) = e1[k], e2[k]
                rong_dao(*dhuli(dhar, ym))
                bindu(ax, ay, b1); bindu(bx, by, b2); bindu(bx, by, z2 + 7); bindu(ax, ay, z1 + 7)
                rong_dao(*dhuli(rail, ym))
                bindu(ax, ay, z1 + 7); bindu(bx, by, z2 + 7); bindu(bx, by, z2 + 10); bindu(ax, ay, z1 + 10)
            box_shesh()
            # pillar: ramp-er niche (divider-er pashe), loop-er niche shudhu rastar baire
            if i % 3 == 1 and z1 > 40 and (y1 < U_LOOP or abs(x1) > HALF + 15):
                box_shuru()
                box(x1, y1, (z1 - 12) / 2, 15, 15, z1 - 12, khuti)
                box(x1, y1, z1 - 16, 34, 26, 8, khuti)                  # pillar-er cap
                box_shesh()
            # street light: deck-er baire-r dhare
            if i % 4 == 2 and z1 > 60:
                if y1 < U_LOOP:
                    baire = abs(e1[0][0]) > abs(e1[1][0])
                else:
                    baire = math.hypot(e1[0][0], e1[0][1] - U_GOLA_Y) > math.hypot(e1[1][0], e1[1][1] - U_GOLA_Y)
                lx, ly = e1[0] if baire else e1[1]
                box_shuru()
                box(lx, ly, z1 + 30, 2.5, 2.5, 46, (0.45, 0.46, 0.48))
                box(lx, ly, z1 + 54, 12, 5, 3, (0.95, 0.93, 0.75))
                box_shesh()
    # loop-er matha-y (rastar majhe divider-er upor) ekta pillar
    if dekha_jay(U_GOLA_Y + U_GOLA, 2600, 300):
        box_shuru()
        box(0, U_GOLA_Y + U_GOLA, (U_UCHU - 12) / 2, 17, 17, U_UCHU - 12, khuti)
        box(0, U_GOLA_Y + U_GOLA, U_UCHU - 16, 30, 36, 8, khuti)
        box_shesh()


def jonction_aanko():
    # 300 Feet-er underpass + roundabout ring + portal-er lekha
    if not (gari_y - 500 < J_SHESH and gari_y + DEKHA > J_SHURU):
        return
    tol = (0.36, 0.37, 0.38)
    deyal = (0.80, 0.78, 0.72)
    sada = (0.92, 0.92, 0.90)
    aanka_shuru(GL_QUADS)
    y = J_SHURU
    while y < J_SHESH:
        y2 = y + 50.0
        if gari_y - 450 < y < gari_y + 3000:          # dure-o aanki, nahole gorto-te futo dekha jay
            z1, z2 = -j_dhal(y), -j_dhal(y2)
            for dik in (-1, 1):
                xa, xb = sorted((dik * DIVIDER, dik * LANE_X_9))
                rong_dao(*dhuli(tol, y))                               # underpass-er tol
                bindu(xa, y, z1 + 1); bindu(xb, y, z1 + 1); bindu(xb, y2, z2 + 1); bindu(xa, y2, z2 + 1)
                if int(y / 50) % 2 == 0:                                # lane-er majher dag
                    rong_dao(*dhuli(sada, y))
                    for k in (1, 2, 3):
                        lx = dik * (DIVIDER + LANE_CHORA * k)
                        bindu(lx - 2, y, z1 + 1.5); bindu(lx + 2, y, z1 + 1.5); bindu(lx + 2, y2, z2 + 1.5); bindu(lx - 2, y2, z2 + 1.5)
                bx = dik * LANE_X_9                                     # baire-r deyal + parapet
                rong_dao(*dhuli(deyal, y))
                bindu(bx, y, z1); bindu(bx, y2, z2); bindu(bx, y2, 12); bindu(bx, y, 12)
                rong_dao(*dhuli((0.70, 0.68, 0.62), y))
                bindu(bx, y, 12); bindu(bx, y2, 12); bindu(bx + dik * 6, y2, 12); bindu(bx + dik * 6, y, 12)
                mx = dik * DIVIDER                                      # majher (median) deyal
                rong_dao(*dhuli((0.72, 0.70, 0.65), y))
                bindu(mx, y, z1); bindu(mx, y2, z2); bindu(mx, y2, 7); bindu(mx, y, 7)
        y = y2
    # roundabout ring (matir cheye ektu uchu, majhe gol futo)
    r1, r2 = J_RING
    n = 32
    if dekha_jay(J_Y, 2400, 400):
        for i in range(n):
            a1 = 2 * math.pi * i / n
            a2 = 2 * math.pi * (i + 1) / n
            c1, s1, c2, s2 = math.cos(a1), math.sin(a1), math.cos(a2), math.sin(a2)
            rong_dao(*dhuli((0.42, 0.43, 0.44), J_Y))                   # ring-er rasta
            bindu(c1 * r1, J_Y + s1 * r1, 12); bindu(c1 * r2, J_Y + s1 * r2, 12)
            bindu(c2 * r2, J_Y + s2 * r2, 12); bindu(c2 * r1, J_Y + s2 * r1, 12)
            rong_dao(*dhuli(deyal, J_Y))                                # baire-r mukh
            bindu(c1 * r2, J_Y + s1 * r2, -24); bindu(c2 * r2, J_Y + s2 * r2, -24)
            bindu(c2 * r2, J_Y + s2 * r2, 12); bindu(c1 * r2, J_Y + s1 * r2, 12)
            rong_dao(*dhuli(deyal, J_Y))                                # bhitorer mukh + railing
            bindu(c1 * r1, J_Y + s1 * r1, -24); bindu(c2 * r1, J_Y + s2 * r1, -24)
            bindu(c2 * r1, J_Y + s2 * r1, 22); bindu(c1 * r1, J_Y + s1 * r1, 22)
            rong_dao(*dhuli((0.55, 0.56, 0.56), J_Y))                   # niche
            bindu(c1 * r1, J_Y + s1 * r1, -24); bindu(c1 * r2, J_Y + s1 * r2, -24)
            bindu(c2 * r2, J_Y + s2 * r2, -24); bindu(c2 * r1, J_Y + s2 * r1, -24)
            if i % 2 == 0:                                              # majher sobuj bagan-er dhar
                rong_dao(*dhuli((0.30, 0.55, 0.28), J_Y))
                rm = r1 + 14
                bindu(c1 * r1, J_Y + s1 * r1, 13); bindu(c1 * rm, J_Y + s1 * rm, 13)
                bindu(c2 * rm, J_Y + s2 * rm, 13); bindu(c2 * r1, J_Y + s2 * r1, 13)
    aanka_shesh()
    # portal: underpass-er mukh-er upor beam, sonali lekha, lane nombor
    py = J_Y - r2 - 4
    if dekha_jay(py, 2400, 300):
        box_shuru()
        for dik in (-1, 1):
            cx = dik * (DIVIDER + LANE_X_9) / 2
            box(cx, py, -12, LANE_X_9 - DIVIDER, 10, 48, (0.86, 0.82, 0.70), True)
            for k in range(4):
                nom = str(4 - k) if dik < 0 else str(k + 1)
                lx = dik * (DIVIDER + LANE_CHORA * (k + 0.5))
                box(lx, py - 6, -52, 22, 2, 22, (0.96, 0.96, 0.95))
                lekha_3d(nom, lx, py - 7.5, -48, 2.2, (0.85, 0.12, 0.12))
            # dui pashe gol chinho (sobuj-lal)
            ex = dik * (LANE_X_9 - 22)
            box(ex, py - 6, -2, 20, 2, 20, (0.10, 0.45, 0.25))
            box(ex, py - 7.5, -2, 9, 1, 9, (0.85, 0.15, 0.15))
        for dik in (-1, 1):
            lekha_3d("JULY 36 EXPRESSWAY", dik * (DIVIDER + LANE_X_9) / 2, py - 6, -26, 4.0, (1.0, 0.90, 0.36))   # sonali, raate jole
        box_shesh()
    underpass_bati_aanko(py)


def underpass_bati_aanko(py):
    # asol 300 Feet-er moto: portal-er lekhar niche LED-er sari (jhilmil kore choltey thake),
    # ring-er chhader niche lane-er upor sada alor panel, deyale shari kore holdeta bati
    global bostu_y
    t = time.time()
    r1, r2 = J_RING
    if dekha_jay(py, 2400, 300):
        bostu_y = py
        box_shuru()
        k = 0
        for dik in (-1, 1):
            x = dik * (DIVIDER + 6)
            while abs(x) < LANE_X_9 - 4:
                jole = (int(t * 10) + k) % 7 != 0                       # chalti jhilik (chase)
                box(x, py - 7, -34, 6, 2, 4, (1.0, 0.95, 0.70) if jole else (0.55, 0.45, 0.25))
                x += dik * 11
                k += 1
            # lekha-r upore-o patla alor patti
            box(dik * (DIVIDER + LANE_X_9) / 2, py - 6.5, 9, LANE_X_9 - DIVIDER - 10, 1.5, 2.5,
                (1.0, 0.98, 0.88) if int(t * 2) % 2 else (0.95, 0.80, 0.40))
        box_shesh()
    if not (gari_y - 500 < J_Y + r2 and J_Y - r2 < gari_y + 2200):
        return
    bostu_y = None
    box_shuru()
    for (ya, yb) in ((J_Y - r2 + 10, J_Y - r1 - 6), (J_Y + r1 + 6, J_Y + r2 - 10)):
        y = ya
        while y < yb:
            if dekha_jay(y, 2200, 300):
                bostu_y = y
                for dik in (-1, 1):
                    for kk in range(4):
                        lx = dik * (DIVIDER + LANE_CHORA * (kk + 0.5))
                        box(lx, y, -26, 16, 7, 2, (1.0, 0.98, 0.90))     # chhader alor panel
            y += 45
    # deyal-er bati (gobhir ongshe, dui pashe)
    y = J_NICH
    k = 0
    while y < J_UTHA:
        if dekha_jay(y, 1800, 300):
            bostu_y = y
            z = -J_GOBHIR + 70
            jole = (int(t * 3) + k) % 2 == 0
            for dik in (-1, 1):
                box(dik * (LANE_X_9 - 1.5), y, z, 2, 18, 5, (1.0, 0.85, 0.40) if jole else (0.95, 0.70, 0.25))
                box(dik * (DIVIDER + 1.5), y, z - 30, 2, 12, 4, (0.70, 0.90, 1.0))
        y += 60
        k += 1
    box_shesh()
    bostu_y = None


# ---- Speed breaker (rastar upor uchu "hump", kalo-holud dag) ----
# Bazar, school, mor-er kache. 300 Feet-er main rastay nei (expressway).
SPEED_BREAKER = {1: [700, 1650, 2700], 2: [500, 1250, 2050], 3: [1150, 2900], 4: [1200, 2900],
                 5: [700, 2000, 2850], 6: [1200], 7: [450], 8: [600, 3500]}
SB_ADH = 13.0            # breaker-er y-dike adhek chora (dhal shoho)
SB_UCHU = 5.0            # koto uchu
bump_baki = 0.0          # breaker-e lafanor bakir somoy
bump_jor = 0.0           # lafano koto jore


def speed_breaker_gulo():
    return SPEED_BREAKER.get(level, [])


def breaker_uchu(y):
    # (y)-te rastar upor breaker koto uchu (chaka breaker-er upor diye uthe-name)
    for by in speed_breaker_gulo():
        d = abs(y - by)
        if d < SB_ADH:
            return SB_UCHU * (1.0 if d < 5 else (SB_ADH - d) / (SB_ADH - 5))
    return 0.0


def speed_breaker_aanko():
    # kalo-holud dag: samner dhal, upor, pichoner dhal - protita dag 3 ta quad
    gulo = speed_breaker_gulo()
    if not gulo:
        return
    aanka_shuru(GL_QUADS)
    for by in gulo:
        if not dekha_jay(by, 1300, 100):
            continue
        m = rastar_majh(by)
        a = rastar_adh() - 2
        n = int(2 * a / 28) + 1
        w = 2 * a / n
        z0, z1 = 1.3, 1.3 + SB_UCHU
        for i in range(n):
            xa = m - a + i * w
            xb = xa + w
            rong = (0.95, 0.78, 0.10) if i % 2 == 0 else (0.10, 0.10, 0.10)
            r0, r1, r2 = dhuli(rong, by)
            rong_dao(r0 * 0.92, r1 * 0.92, r2 * 0.92)               # samner dhal
            bindu(xa, by - SB_ADH, z0); bindu(xb, by - SB_ADH, z0); bindu(xb, by - 5, z1); bindu(xa, by - 5, z1)
            rong_dao(r0, r1, r2)                                    # upor
            bindu(xa, by - 5, z1); bindu(xb, by - 5, z1); bindu(xb, by + 5, z1); bindu(xa, by + 5, z1)
            rong_dao(r0 * 0.7, r1 * 0.7, r2 * 0.7)                  # pichoner dhal
            bindu(xa, by + 5, z1); bindu(xb, by + 5, z1); bindu(xb, by + SB_ADH, z0); bindu(xa, by + SB_ADH, z0)
    aanka_shesh()
    # rastar dhare sotorkota board: "SPEED BREAKER" (holud tin-er board, kalo lekha)
    for by in gulo:
        if not dekha_jay(by - 90, 1000, 100):
            continue
        bx = rastar_majh(by) - rastar_adh() - 16
        box_shuru()
        box(bx, by - 90, 22, 2.5, 2.5, 44, (0.45, 0.45, 0.45))
        box(bx, by - 90, 50, 30, 2, 16, (0.98, 0.82, 0.10))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("SPEED", bx, by - 91.3, 51.5, 0.9, (0.08, 0.08, 0.08))
        lekha_3d("BREAKER", bx, by - 91.3, 43.5, 0.7, (0.08, 0.08, 0.08))
        aanka_shesh()


def speed_breaker_update(ager_y, dt):
    # breaker paar holo? jore gele lafiye uthe, goti kome, camera kape
    global bump_baki, bump_jor, gari_goti, kapuni_baki
    if bump_baki > 0:
        bump_baki = max(0.0, bump_baki - dt)
    if gari_z > 1 or ure_ache():
        return
    for by in speed_breaker_gulo():
        if (ager_y < by <= gari_y) or (ager_y > by >= gari_y):
            jor = min(1.0, abs(gari_goti) / GARI_MAX_GOTI)
            bump_baki = 0.4
            bump_jor = 2.0 + 14.0 * jor * jor
            if abs(gari_goti) > 160:
                gari_goti *= 0.6                       # jore gele dhakka kheye goti kome
                kapuni_baki = max(kapuni_baki, 0.15 + 0.3 * jor)
                khobor_dao("Dhopash! Speed breaker - aste chalan", 1.2)


def bump_uchu():
    # breaker-e lafano: chhoto bounce (sin), plus chaka breaker-er upor
    z = breaker_uchu(gari_y)
    if bump_baki > 0:
        f = 1.0 - bump_baki / 0.4
        z += math.sin(math.pi * f) * bump_jor * (1.0 - f * 0.5)
    return z


def rasta_aanko():
    if level == 1:
        gram_rasta_aanko()
        gram_chhaya_aanko()
    else:
        shohor_rasta_aanko()
        if level == 7:
            uloop_aanko()
        if level == 9:
            jonction_aanko()
    speed_breaker_aanko()


def purbachal_pash_aanko():
    # 300 Feet (Purbachal / July 36 Expressway), asol chhobi dekhe:
    #   [khal] [hatar rasta] [service road 3 lane] [sobuj fali] [main 4 lane] [median] [main 4 lane] ...
    # khaler dhalu concrete par, khaler upor sada arch bridge, rastar upor neel-sada foot overbridge,
    # median-e uchu dui-hater street light, sobuj fali-teo light. Dokan/bari nei, khola math.
    global ek_pash
    shuru = max(gari_y - 500, CLIP_NICHE)
    shesh = min(gari_y + DEKHA + 600, CLIP_UPOR)
    KHAL = 420                                            # khaler chora
    S_IN = FUTPATH_X                                      # service road shuru (|x|)
    S_OUT = FUTPATH_X + SERVICE_CHORA                     # service road shesh
    H_OUT = S_OUT + 50                                    # hatar rasta shesh, erpor khal
    PANI = -34
    aanka_shuru(GL_QUADS)
    for dik in (-1, 1):
        def q(xa, xb, z, rong):
            quad_v(min(dik * xa, dik * xb), shuru, max(dik * xa, dik * xb), shesh, z, rong)
        q(S_IN, S_OUT, 1, PITCH_RONG)                                     # service road
        q(S_IN + 4, S_IN + 8, 1.5, (0.95, 0.80, 0.15))                    # kinarar holud dag
        q(S_OUT - 8, S_OUT - 4, 1.5, (0.95, 0.80, 0.15))
        q(S_OUT, H_OUT, 4, (0.72, 0.70, 0.66))                            # hatar rasta (concrete)
        q(H_OUT + 40, H_OUT + KHAL - 40, PANI, (0.30, 0.48, 0.55))        # khal-er pani
        q(H_OUT + KHAL + 50, 4000, 0.2, (0.66, 0.70, 0.46))               # opar-er khola math
        q(H_OUT + KHAL, H_OUT + KHAL + 50, 3, (0.70, 0.68, 0.62))         # opar-er hatar rasta
        # khaler dhalu par (concrete block)
        for (x1, x2) in ((H_OUT, H_OUT + 40), (H_OUT + KHAL, H_OUT + KHAL - 40)):
            rong_dao(*dhuli((0.62, 0.60, 0.55), shuru))
            bindu(dik * x1, shuru, 3); bindu(dik * x1, shesh, 3)
            bindu(dik * x2, shesh, PANI); bindu(dik * x2, shuru, PANI)
    # service road-er lane dag
    y = math.floor(shuru / 90) * 90
    while y < min(shesh, gari_y + 1400):
        for dik in (-1, 1):
            for k in (1, 2):
                lx = dik * (S_IN + LANE_CHORA * k)
                quad_v(lx - 2, y, lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
        y += 90
    aanka_shesh()
    ek_pash = True
    box_shuru()
    # service road-er chhoto traffic (shudhu dekhano, chola-fera somoy dhore)
    for i in range(8):
        dik = -1 if i % 2 == 0 else 1
        goti = 120 + 25 * (i % 3)
        ly = (i * 523 + dik * goti * level_somoy) % 4400 - 200
        if not dekha_jay(ly, 1800, 300):
            continue
        lx = dik * (S_IN + LANE_CHORA * (0.5 + (i // 2) % 3))
        rong = [(0.85, 0.12, 0.15), (0.95, 0.95, 0.95), (0.10, 0.45, 0.80), (0.15, 0.55, 0.25)][i % 4]
        if i % 4 == 3:                                   # CNG (sobuj)
            box(lx, ly, 22, 36, 60, 40, rong)
            box(lx, ly, 46, 38, 62, 6, (0.20, 0.20, 0.20))
        else:                                            # car
            box(lx, ly, 16, 60, 120, 24, rong)
            box(lx, ly - 6, 36, 52, 62, 18, (0.30, 0.38, 0.45))
    # sobuj fali-te gach + street light
    y = math.floor(shuru / 240) * 240
    while y < shesh:
        if dekha_jay(y, 2000, 300):
            # median-e uchu dui-hater street light
            box(0, y + 120, 85, 5, 5, 170, (0.70, 0.70, 0.70))
            box(0, y + 120, 168, 80, 4, 4, (0.65, 0.65, 0.65))
            for dik in (-1, 1):
                box(dik * 42, y + 120, 165, 14, 8, 4, (1.0, 0.95, 0.75))
            for dik in (-1, 1):
                fx = dik * (HALF + FUTPATH_CHORA / 2)
                box(fx, y, 70, 4, 4, 140, (0.70, 0.70, 0.70))
                box(fx + dik * 16, y, 138, 32, 4, 4, (0.65, 0.65, 0.65))
                box(fx + dik * 30, y, 135, 12, 8, 4, (1.0, 0.95, 0.75))
                if y < gari_y + 1200:
                    box(fx, y + 120, 18, 10, 10, 36, (0.45, 0.32, 0.20))
                    box(fx, y + 120, 50, 34, 34, 34, (0.24, 0.50, 0.22))
        y += 240
    # kashful khaler opar-e
    y = math.floor(shuru / 80) * 80
    while y < min(shesh, gari_y + 1000):
        n = int(y / 80)
        for dik in (-1, 1):
            fx = dik * (H_OUT + KHAL + 80 + (n * 13) % 40)
            box(fx, y, 10, 16, 16, 20, (0.55, 0.62, 0.38))
            box(fx, y, 24, 14, 14, 8, (0.95, 0.95, 0.92))
        y += 80
    # khaler upor sada arch bridge (protiti 700 unit por por)
    y = 450.0
    while y < RASTA_LOMBA:
        if dekha_jay(y, 2000, 300):
            for dik in (-1, 1):
                mx = dik * (H_OUT + KHAL / 2)
                box(mx, y, 8, KHAL + 20, 40, 4, (0.90, 0.90, 0.88))            # pul-er pat
                for t in range(-3, 4):
                    h = 22 + 14 * math.cos(t / 3.5 * 1.57)
                    box(mx + t * KHAL / 7.5, y - 20, h, KHAL / 7, 3, 6, (0.96, 0.96, 0.95))  # arch
        y += 700
    # rastar upor foot overbridge (asol chhobi dekhe): rupali steel, protita rastar (service,
    # main, main, service) upor ekta kore nichu arch (bowstring) span, majhe majhe khaRa
    # danda; median ar sobuj fali-te V-moto pillar; dui mathay rastar pashapashi siri.
    for fy in (700.0, 3450.0):
        if not dekha_jay(fy, 2400, 300):
            continue
        RUPA = (0.78, 0.80, 0.82)
        GHOR = (0.62, 0.64, 0.66)
        DZ = 190
        w = S_OUT
        box(0, fy, DZ, 2 * w, 34, 8, (0.86, 0.86, 0.84), True)              # deck
        for side in (-1, 1):
            box(0, fy + side * 17, DZ + 14, 2 * w, 3, 4, RUPA)                # railing-er upor-er rel
        thaam = (-w, -(HALF + FUTPATH_CHORA / 2), 0.0, HALF + FUTPATH_CHORA / 2, w)
        for j in range(4):                                                   # 4 ta arch span
            xa, xb = thaam[j], thaam[j + 1]
            n = 8
            for i in range(n):
                t0, t1 = i / n, (i + 1) / n
                xm = xa + (xb - xa) * (t0 + t1) / 2
                h = DZ + 22 + 60 * math.sin(math.pi * (t0 + t1) / 2)
                for side in (-1, 1):
                    box(xm, fy + side * 17, h, (xb - xa) / n + 3, 5, 6, RUPA)  # arch-er rel
                    box(xa + (xb - xa) * t1, fy + side * 17, (DZ + h) / 2, 3, 3, h - DZ, GHOR)  # khaRa danda
        for x in thaam[1:4]:                                                 # V pillar
            for k in (-1, 1):
                box(x + k * 10, fy, DZ / 2, 9, 12, DZ, (0.80, 0.80, 0.78))
            box(x, fy, DZ - 8, 40, 30, 10, (0.80, 0.80, 0.78))
        for dik in (-1, 1):                                                  # siri (rastar pashapashi)
            sx = dik * (w + 22)
            box(sx, fy, DZ, 44, 40, 8, (0.86, 0.86, 0.84))                    # landing
            for st in range(10):
                z = DZ - (st + 1) * DZ / 10
                box(sx, fy + 30 + st * 22, z + 4, 40, 22, 8, (0.84, 0.84, 0.82))
            box(sx + dik * 22, fy + 120, DZ / 2 + 10, 3, 260, 4, RUPA)       # siri-r railing
            box(sx, fy + 250, DZ / 2, 12, 12, DZ, (0.80, 0.80, 0.78))         # siri-r khuti
    # dure Purbachal-er building
    for (bx, by, bu) in ((-2300, 900, 320), (-2050, 1500, 260), (-2500, 2300, 420),
                         (2200, 1200, 300), (2450, 2000, 380), (2100, 2800, 340)):
        if dekha_jay(by, 3200, 600):
            box(bx, by, bu / 2, 140, 140, bu, (0.80, 0.80, 0.78))
    box_shesh()
    ek_pash = False


# Local Bazaar (level 2): futpath-er bairer dhare sobji ar macher dokan (asol kancha bazar-er
# chhobi dekhe): bansh/kather choki, upore tirpal (nil/kamla), chokite rongin sobji-r stup
# (tomato lal, alu badami, lau/shak sobuj, begun beguni, gajor kamla, morich), niche bansher
# jhuri. Macher dokan-e kolapata-r upor ruplali thala-y mach (ilish, rui), bilai-er moto boshe
# thaka bikreta, boti, nil balti. Kache kichu kretao dariye.
SOBJI_RONG = [(0.85, 0.12, 0.10), (0.62, 0.45, 0.25), (0.30, 0.62, 0.22), (0.42, 0.16, 0.45),
              (0.95, 0.50, 0.12), (0.18, 0.48, 0.14), (0.88, 0.80, 0.30), (0.95, 0.95, 0.88)]
TIRPAL_RONG = [(0.15, 0.35, 0.75), (0.90, 0.45, 0.10), (0.20, 0.55, 0.45), (0.70, 0.15, 0.15)]
_bazar_dokan = None


def bazar_dokan_gulo():
    # (x, y, dhoron, dik, rong-er bij) ekbar-i banao: gach/khuti/station/signal-er gaye na
    global _bazar_dokan
    if _bazar_dokan is None:
        bad = [(y, 150) for y in CHARGE_STATION_Y] + [(800, 130), (1600, 130)] + \
              [(y - 90, 70) for y in SPEED_BREAKER.get(2, [])]
        d = []
        for dik, shuru in ((-1, 190.0), (1, 280.0)):
            y, k = shuru, 0
            while y < GATE_Y - 280:
                if y > 380 and all(abs(y - by) > r for (by, r) in bad):
                    d.append((dik * (HALF + 44), y, "mach" if k % 3 == 2 else "sobji", dik, k * 7 + (dik > 0)))
                    k += 1
                y += 260
        _bazar_dokan = d
    return _bazar_dokan


def bazar_dokan_aanko():
    global bostu_y, ek_pash
    kretar = []
    ek_pash = True                  # sthir jinish: shudhu camera-r dike-r pash aanko
    for (x, y, dhoron, dik, bij) in bazar_dokan_gulo():
        if not dekha_jay(y, 1300, 250):
            continue
        bostu_y = y
        dur = y - gari_y
        kath = (0.50, 0.34, 0.20)
        bansh = (0.72, 0.60, 0.35)
        box_shuru()
        tr = TIRPAL_RONG[bij % len(TIRPAL_RONG)]
        if dur > 900:
            # dure: shudhu choki + tirpal (2 ta box)
            box(x, y, 9, 32, 110, 18, kath)
            box(x - dik * 2, y, 66, 40, 122, 6, tr)
            box_shesh()
            continue
        box(x, y, 12, 32, 110, 5, kath)                              # choki
        if dur < 450:
            for (lx, ly) in ((-12, -48), (12, -48), (-12, 48), (12, 48)):
                box(x + lx, y + ly, 5, 3, 3, 10, kath)
        for ly in (-54, 54):                                         # samner bansher khuti
            box(x - dik * 16, y + ly, 32, 2.5, 2.5, 64, bansh)
            box(x + dik * 16, y + ly, 36, 2.5, 2.5, 72, bansh)
        box(x - dik * 2, y, 68, 40, 122, 2, tr)                      # tirpal (chhaoni)
        box(x - dik * 21, y, 63, 2, 122, 10, (tr[0] * 0.8, tr[1] * 0.8, tr[2] * 0.8))   # jhule thaka dhar
        if dur > 550:
            for i in range(3):                                       # majh-dure: 3 ta rongin stup
                box(x, y - 36 + i * 36, 19, 26, 26, 8, SOBJI_RONG[(bij + i * 3) % len(SOBJI_RONG)]
                    if dhoron == "sobji" else (0.78, 0.80, 0.84))
        else:
            if dhoron == "sobji":
                for i in range(6):
                    r = SOBJI_RONG[(bij + i * 3) % len(SOBJI_RONG)]
                    sy = y - 45 + i * 18
                    box(x, sy, 18, 24, 15, 6, r)                     # stup
                    box(x, sy, 22.5, 14, 9, 4, (r[0] * 1.08 if r[0] < 0.9 else r[0], r[1], r[2]))
                for i in range(3):                                   # niche bansher jhuri
                    box(x - dik * 24, y - 30 + i * 30, 5, 12, 12, 10, bansh)
                    box(x - dik * 24, y - 30 + i * 30, 10.5, 9, 9, 2,
                        SOBJI_RONG[(bij + i) % len(SOBJI_RONG)])
            else:
                box(x, y, 15, 30, 100, 1, (0.22, 0.55, 0.20))        # kolapata
                for i in range(3):
                    ty = y - 32 + i * 32
                    box(x, ty, 16.5, 26, 26, 2, (0.74, 0.76, 0.78))  # thala
                    for j in range(3):                               # mach (shorir + lej)
                        mr = (0.82, 0.84, 0.88) if (i + j + bij) % 2 else (0.62, 0.48, 0.45)
                        box(x - 6 + j * 6, ty, 19, 4, 16, 3, mr)
                        box(x - 6 + j * 6, ty + 9.5, 19, 3, 3, 2.5, (0.45, 0.47, 0.50))
                box(x, y + 47, 20, 10, 26, 5, (0.80, 0.82, 0.86))   # boro ilish
                box(x - dik * 22, y + 40, 8, 12, 12, 16, (0.15, 0.40, 0.80))   # nil balti
                box(x - dik * 22, y + 40, 16.5, 10, 10, 1, (0.55, 0.70, 0.80))  # pani
                box(x - dik * 14, y - 40, 6, 4, 14, 2, (0.45, 0.30, 0.18))     # boti-r kath
                box(x - dik * 14, y - 38, 11, 1, 3, 10, (0.70, 0.72, 0.75))    # boti-r dhar
            # bikreta: chokir pichone boshe ache (lungi, genji, matha)
            bx = x + dik * 24
            box(bx, y, 9, 14, 16, 10, (0.30, 0.42, 0.30) if bij % 2 else (0.40, 0.25, 0.20))
            box(bx, y, 24, 12, 9, 18, (0.92, 0.92, 0.88) if bij % 3 else (0.85, 0.55, 0.20))
            box(bx, y, 38, 8, 8, 9, (0.55, 0.38, 0.25))
            box(bx, y, 43, 8.5, 8.5, 2.5, (0.08, 0.08, 0.08))
            if dur < 450:
                t = level_somoy + bij * 1.7
                # bikreta-r hat: jinish tule kreta-r dike bariye dey, abar fire ashe (dhire dhire)
                h = max(0.0, math.sin(t * 1.3))
                hx = bx - dik * (6 + 26 * h)
                box((bx + hx) / 2, y + 6, 27 + 4 * h, abs(hx - bx) + 3, 3.5, 3.5, (0.55, 0.38, 0.25))
                box(hx, y + 6, 28 + 4 * h, 5, 5, 4, (0.30, 0.65, 0.20) if dhoron == "sobji" else (0.82, 0.84, 0.88))
                if dhoron == "sobji" and bij % 2:
                    for (ax, ay, az) in ((0, 0, 0), (5, 3, 0), (-4, 4, 0), (1, -4, 0), (2, 1, 4), (-2, -1, 4), (0, 2, 7)):
                        box(x + ax, y + 45 + ay, 21.5 + az, 5, 5, 4, (0.62, 0.45, 0.25))   # alu-r stup
                # daripalla (dari-palla): tirpal theke jhule, dui palla dhire dhire upor-niche
                if dhoron != "sobji" or bij % 2:
                    dx, dy = x - dik * 8, y - 8
                    kh = math.sin(t * 2.0) * 2.5
                    box(dx, dy, 58, 1, 1, 18, (0.25, 0.25, 0.25))                   # dori
                    box(dx, dy, 49, 2, 26, 1.5, (0.35, 0.25, 0.15))                 # dandi
                    for (o, dz) in ((-12, kh), (12, -kh)):
                        box(dx, dy + o, 44 + dz, 1, 1, 9, (0.25, 0.25, 0.25))
                        box(dx, dy + o, 39.5 + dz, 9, 9, 1.2, (0.72, 0.62, 0.30))   # pital-er palla
        box_shesh()
        if dur < (250 if HALKA else 380):
            # kreta: 1-2 jon dokan-er dike mukh kore dariye kinche (hate bajar-er byag)
            kon = 90 if dik < 0 else -90
            kretar.append((x - dik * 30, y + 22, kon, bij, True))
            if bij % 2 == 0 and not HALKA:
                kretar.append((x - dik * 32, y - 26, kon, bij + 3, False))
    bostu_y = None
    ek_pash = False
    for (kx, ky, kon, bij, byag) in kretar:
        manush_aanko(kx, ky, kon, 0, JAMA_RONG[bij % len(JAMA_RONG)], (0.25, 0.30, 0.45))
        t = level_somoy + bij * 1.3
        s_ = 1 if kon > 0 else -1                     # dokan-er dik (x)
        bostu_y = ky
        box_shuru()
        if byag:
            # patner bajar-er byag (hate jhule) + byag-e shobji-r matha
            box(kx, ky - 9, 22, 8, 4, 10, (0.80, 0.68, 0.40) if bij % 2 else (0.20, 0.55, 0.30))
            box(kx, ky - 9, 27.5, 5, 3, 2, (0.30, 0.65, 0.20))
        # hat bariye jinish dhore / taka dey (dhire samne-pichone)
        r = max(0.0, math.sin(t * 1.1 + 1.5))
        ax = kx + s_ * (8 + 12 * r)
        box((kx + ax) / 2, ky + 5, 44, abs(ax - kx) + 3, 3.5, 3.5, JAMA_RONG[bij % len(JAMA_RONG)])
        if r > 0.6 and bij % 3 == 0:
            box(ax, ky + 5, 45, 5, 3, 1, (0.35, 0.65, 0.40))         # taka-r note
        box_shesh()
    bostu_y = None


def pash_aanko():
    if level == 1:
        gram_pash_aanko()
    elif level == 9:
        purbachal_pash_aanko()
    else:
        shohor_pash_aanko()
        if level == 4:
            shohor_flyover_aanko()          # shudhu Mirpur-e mathar upor diye metro rail
        elif level == 2:
            bazar_dokan_aanko()
        elif level == 6:
            gulshan_circle_aanko()
        elif level == 5:
            cha_dokan_aanko()


def khola_rasta():
    # bazar-er rasta (level 2): divider nei, ek rastay dui dikei gari (Baper Rasta-r moto)
    return level == 2


def rastar_majh(y):
    return rasta_kendro(y) if level == 1 else 0.0


def rastar_adh():
    return GRAM_HALF if level == 1 else HALF


# ##############################################################################################
# FEATURE 1: Rickshaw Driving and Steering                         [Md Asraful Islam Emon]
#   Keys: W / Up = gas (chepe dhorle goti bare, chhere dileo cholte thake)
#         S / Down = brake; theme gele dhore rakhle aste aste pichone jay (max ~12 km/h)
#         Space = shokto brake,  A / Left = bame,  D / Right = dane
#         C = camera bodlao, V = pichone dekho, H = horn, X = cheat (nije chole)
#   Tin chaka ghore, samner chaka + handle ek sathe ghore; pichon theke camera gari-ke dhore.
#   Template-e key chhere dewar callback nei - tai chap_somoy() diye bujhi key chepe dhora ache
#   kina (Windows-er key repeat). A/D chhere dile gari jototuku ghurechilo totuku-i thake
#   (nije soja hoy na); ek-bar toka = halka ghora, chepe dhorle beshi ghore.
# ##############################################################################################

CAMERA_DURUTTO = 290     # gari theke pichone koto dure
CAMERA_UCHCHOTA = 135    # gari-r upore koto uchu
CAMERA_SAMNE = 320       # gari-r koto samne dike takabe
GARI_MAX_GOTI = 420.0
GARI_TWARON = 220.0      # W dhore rakhle proti second-e koto goti barbe
GARI_BRAKE = 380.0       # S dhore rakhle proti second-e koto goti kombe
GARI_GHARSHON = 6.0      # kichu na chaple khub dhire goti kome (cruise-er moto chole)
PICHONE_SORBOCHCHO = 150.0   # pichone jaoar sorbochcho goti (~12 km/h)
PICHONE_TWARON = 130.0       # S/nicher arrow dhore rakhle pichone koto druto goti barbe
JOR_BRAKE = 900.0            # Space: shokto brake
GARI_GHURNI_MAX = 32.0   # samner chaka sorbochcho koto degree ghurbe
GARI_GHURNI_GOTI = 95.0   # A/D dhorle chaka proti second-e koto degree ghore (mosrin)
GARI_GHURNI_FERA = 170.0  # chere dile chaka proti second-e koto degree majhe fire (druto thame)
GARI_TOKA_GHURNI = 0.5    # ek-bar halka chap (toka) dile chaka sorbochcho-r ordhek ghore;
                          # chepe dhorle (key repeat ashle) puro ghore -> lane-e mapa ghora jay
# GLUT-e key chhere dewar khobor (key up) template-e nei. Tai:
# prothom chap -> 0.5s dhore dhori key chepe ache (Windows key repeat shuru hote ~0.5s lage),
# tarpor repeat ashle protibar 0.12s barai. Chhere dile 0.12s por thame.
CHAP_PROTHOM = 0.55
CHAP_REPEAT = 0.12
CHAKA_BASHARDHO = 12
GARI_MAP = 0.55          # amar rickshaw-er map (model-er 55%; Baper Rasta-r moto choto, rasta boro)
# gari
gari_x = 0.0             # shuru-te rastar majhe (Bangladesh-e baam dik diye chola)
gari_y = 300.0
gas_baki = 0.0           # W chepe ache dhora hobe aro koto second
brake_baki = 0.0         # S chepe ache dhora hobe aro koto second
ghuri_baki = 0.0         # A/D chepe ache dhora hobe aro koto second
ghuri_dik = 0            # +1 = bam, -1 = dan
ghuri_dhora = False      # A/D ki chepe dhora (repeat eseche) naki shudhu ek-bar toka
shesh_chap = {}          # kon key shesh kobe chapa hoyechilo (repeat bojhar jonno)
camera_dik = 0.0         # camera-r kon (gari-r kon-ke dhire dhire dhore)
gari_dik = 0.0           # 0 = +Y dike mukh, bam dike barle positive
gari_goti = 0.0
jor_brake_baki = 0.0      # Space chepe rakhle koto shomoy shokto brake
gari_ghurni = 0.0        # samner chaka-r ghurni (degree)
chaka_ghurni = 0.0       # chaka ghorar angle


def rasta_seema():
    # gari x-e kotodur jete parbe
    if level == 1:
        k = rasta_kendro(gari_y)
        return k - GRAM_HALF + 24, k + GRAM_HALF - 24
    if khola_rasta():
        return -HALF + 28, HALF - 28
    if level == 7 and U_SHURU - 30 < gari_y < U_LOOP + 40:
        # Badda-r U-loop-er ramp divider-er gaye: rickshaw tar bam pashe thake
        return -HALF + 28, -U_BAIRE - GARI_ADH_CHORA - 4
    return -HALF + 28, -DIVIDER - 26


def chaka_aanko(ghurni_shohoj):
    # battery rickshaw-er chaka: patla (cycle-er moto) kalo tyre, rupali rim, patla spoke.
    # chaka-r axle local X dike. Ekta lal daag dewa jate ghorar kotha bojha jay.
    mat_dhoro()
    ghorao(chaka_ghurni, 1, 0, 0)
    mat_dhoro()
    ghorao(90, 0, 1, 0)
    sorao(0, 0, -1.8)
    rong_dao(0.08, 0.08, 0.08)
    nol_aanko(CHAKA_BASHARDHO, CHAKA_BASHARDHO, 3.6, 24, 1)      # tyre
    rong_dao(0.78, 0.78, 0.80)
    sorao(0, 0, -0.3)
    nol_aanko(CHAKA_BASHARDHO - 2.5, CHAKA_BASHARDHO - 2.5, 4.2, 20, 1)  # rim
    mat_chharo()
    # spoke (patla) + majher hub
    rong_dao(0.85, 0.85, 0.85)
    for kon in (0, 60, 120):
        mat_dhoro()
        ghorao(kon, 1, 0, 0)
        boro_koro(1.0, CHAKA_BASHARDHO * 2 - 5, 0.8)
        ghonok_aanko(1)
        mat_chharo()
    rong_dao(0.9, 0.15, 0.15)
    mat_dhoro()
    boro_koro(4, 4, 4)
    ghonok_aanko(1)
    mat_chharo()
    mat_chharo()


# Dhakar battery auto-rickshaw (easy-bike) - "Baper Rasta" style:
# holud pichoner panel-e poster, lal chad, charpashe rongin LED, jhalor
LED_RONG = [(1.0, 0.2, 0.2), (0.2, 1.0, 0.3), (0.2, 0.5, 1.0), (1.0, 0.9, 0.1),
            (1.0, 0.3, 0.9), (0.1, 1.0, 1.0)]


def led_sari(x1, x2, y, z, dhap=6, shuru=0):
    # x1 theke x2 porjonto choto rongin LED bindu (pichon dike mukh kora chaarkona)
    # sob ek glBegin-e, tai taratari chole
    i = shuru
    x = x1
    aanka_shuru(GL_QUADS)
    while x <= x2 + 0.1:
        rong_dao(*LED_RONG[i % len(LED_RONG)])
        bindu(x - 1.5, y, z - 1.5); bindu(x + 1.5, y, z - 1.5)
        bindu(x + 1.5, y, z + 1.5); bindu(x - 1.5, y, z + 1.5)
        x += dhap
        i += 1
    aanka_shesh()


def led_khara(x, y, z1, z2, dhap=6, shuru=0):
    i = shuru
    z = z1
    aanka_shuru(GL_QUADS)
    while z <= z2 + 0.1:
        rong_dao(*LED_RONG[i % len(LED_RONG)])
        bindu(x - 1.5, y, z - 1.5); bindu(x + 1.5, y, z - 1.5)
        bindu(x + 1.5, y, z + 1.5); bindu(x - 1.5, y, z + 1.5)
        z += dhap
        i += 1
    aanka_shesh()


def raat_alo_aanko():
    # raate rickshaw-er headlight rastay holdete alo fele (ekta chhoto trapezium, tint chara)
    if not raat() or gari_z > 5:
        return
    dx, dy = samner_dik(gari_dik)
    px, py = -dy, dx
    z = 1.8 + gari_jomi_z()
    glColor3f(0.55, 0.52, 0.34)
    aanka_shuru(GL_QUADS)
    for (d, w) in ((40, 14), (40, -14), (330, -80), (330, 80)):
        bindu(gari_x + dx * d + px * w, gari_y + dy * d + py * w, z)
    aanka_shesh()


GAMCHHA_RONG = ((0.86, 0.12, 0.16), (0.97, 0.93, 0.90), (0.86, 0.12, 0.16), (0.12, 0.45, 0.25))


def chalok_gamchha():
    # Bangladesh-er rickshawala-r moto (chhobi dekhe): lal-sada chekh-kata gamchha kopal ar mathar
    # charpashe pechiye bandha, pichone gint, gint theke duita lej jhule thake (gotite pichone ure).
    # Shathe pichon theke dekhar jonno genji-r pith, ghar, dui hat handle-er dike.
    box_shuru()
    n = 10
    for i in range(n):                                     # mathar charpashe chekh-kata bandh
        a = 2 * math.pi * i / n
        cx, cy = 7.3 * math.sin(a), 12 + 7.3 * math.cos(a)
        r = GAMCHHA_RONG[i % 4]
        box(cx, cy, 72, 4.6, 4.6, 2.6, r)
        box(cx * 0.97, 12 + (cy - 12) * 0.97, 74.4, 4.4, 4.4, 2.4, GAMCHHA_RONG[(i + 1) % 4])
    box(0, 4.3, 73.5, 5, 3, 5, (0.80, 0.10, 0.14))         # pichoner gint
    ure = min(1.0, abs(gari_goti) / 200.0)
    for (k, sx) in ((0, -1.6), (1, 1.6)):                  # duita lej (hawa-y pichone ure, ektu dole)
        dol = math.sin(time.time() * 6 + k * 1.7) * (0.6 + 1.6 * ure)
        for j in range(3):
            f = (j + 0.5) / 3
            box(sx + dol * f, 4 - ure * 5 * f, 70 - 7 * f * (1 - 0.5 * ure), 2.0, 1.2 + ure * 1.5, 3.0,
                GAMCHHA_RONG[(j + k) % 4])
    # pith: genji-r garo seam, ghar, hat (handle dhore)
    box(0, 6.8, 54, 1.2, 0.4, 18, (0.82, 0.82, 0.78))
    box(0, 12, 63.5, 6, 5, 3, (0.55, 0.36, 0.22))           # ghar
    for sx in (-1, 1):
        box(sx * 9.5, 13, 60, 4, 6, 5, (0.95, 0.95, 0.92))   # genji-r kandh
        box(sx * 10.5, 18, 56, 3.4, 9, 3.4, (0.55, 0.36, 0.22))   # upor-hat
        box(sx * 10.5, 24, 52, 3.2, 8, 3.2, (0.55, 0.36, 0.22))   # nich-hat (handle-er dike)
    box(0, 14, 45.5, 16.5, 12.5, 3, (0.25, 0.45, 0.30))     # chekh lungi-r komor
    box_shesh()


def rickshaw_aanko():
    raat_alo_aanko()
    mat_dhoro()
    # kancha rastay jhakuni: goti onujayi upor-niche + ektu dol khay
    jhakuni = 0.0
    dol = 0.0
    if level == 1 and gari_goti > 5:
        jor = min(1.0, gari_goti / 250.0)
        jhakuni = (math.sin(gari_y * 0.11) + 0.5 * math.sin(gari_y * 0.37)) * 1.8 * jor
        dol = math.sin(gari_y * 0.07) * 2.5 * jor
    sorao(gari_x, gari_y, (CHAKA_BASHARDHO + ulta_uchu()) * GARI_MAP + jhakuni + gari_uthano + gari_z
          + gari_jomi_z() + bump_uchu())
    ghorao(gari_dik, 0, 0, 1)
    # bak nile jore cholle rickshaw baire-r dike ektu kat hoy (asol tin-chakar moto)
    kat = 0.0
    if gari_z < 1 and ulta_baki <= 0:
        kat = gari_ghurni / 27.0 * min(1.0, abs(gari_goti) / 320.0) * 7.0
    ghorao(dol + kat, 0, 1, 0)
    ghorao(ulta_kon(), 0, 1, 0)                         # feature 8: ulte jaoa
    ghorao(police_dol(), 0, 1, 0)                       # feature 5: police dhore ultate chay
    if ura_obostha == "uthche":
        ghorao(10 * pakha, 1, 0, 0)                     # feature 3: nak upore
    elif ura_obostha == "namche":
        ghorao(-5 * pakha, 1, 0, 0)
    boro_koro(GARI_MAP, GARI_MAP, GARI_MAP)             # puro model 80% (rasta-r tulonay)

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
    if camera_dhoron == 2 and pichone_baki <= 0:
        # jatri-r chokhe samner kach sacchha: shudhu kacher frame dekha jay
        box(0, 24, 70.5, 44, 1.5, 2, (0.2, 0.2, 0.22))
        box(0, 24, 45.5, 44, 1.5, 2, (0.2, 0.2, 0.22))
    else:
        box(0, 24, 58, 40, 1, 26, (0.70, 0.88, 0.95))     # windshield

    # ---- lal chad + jhalor
    box(0, -11, 81, 56, 74, 4, (0.85, 0.10, 0.12))
    box(0, -11, 84, 44, 60, 3, (0.95, 0.30, 0.20))
    box_shesh()
    # jhalor: chader charpashe jhule thaka rongin patti (ek glBegin-e)
    jhalor_rong = [(1.0, 0.85, 0.1), (0.1, 0.8, 0.3), (1.0, 1.0, 1.0), (0.2, 0.5, 1.0)]
    aanka_shuru(GL_QUADS)
    i = 0
    x = -26
    while x <= 26:
        rong_dao(*jhalor_rong[i % 4])                        # pichoner jhalor
        bindu(x - 1.5, pichon - 2, 72.5); bindu(x + 1.5, pichon - 2, 72.5)
        bindu(x + 1.5, pichon - 2, 79.5); bindu(x - 1.5, pichon - 2, 79.5)
        rong_dao(*jhalor_rong[(i + 1) % 4])                  # samner jhalor
        bindu(x - 1.5, 25, 72.5); bindu(x + 1.5, 25, 72.5)
        bindu(x + 1.5, 25, 79.5); bindu(x - 1.5, 25, 79.5)
        x += 6.5
        i += 1
    y = pichon
    while y <= 25:
        for (sx, j) in ((-28, 0), (28, 2)):                  # dui pasher jhalor
            rong_dao(*jhalor_rong[(i + j) % 4])
            bindu(sx, y - 1.5, 72.5); bindu(sx, y + 1.5, 72.5)
            bindu(sx, y + 1.5, 79.5); bindu(sx, y - 1.5, 79.5)
        y += 8.5
        i += 1
    aanka_shesh()

    # ---- chalok (rider), samne bose ache (chalok-er chokh camera-te dekhai na)
    if not (camera_dhoron == 1 and pichone_baki <= 0):
        box(0, 14, 40, 16, 12, 8, (0.15, 0.15, 0.6))           # lungi/pa
        box(0, 12, 54, 16, 10, 20, (0.95, 0.95, 0.92))          # sada genji
        golok(0, 12, 70, 7, (0.55, 0.36, 0.22))                 # matha
        box(0, 12, 76, 13, 13, 3, (0.1, 0.1, 0.1))              # chul
        chalok_gamchha()
        if battery <= 0 and ura_obostha is None:
            # charge shesh: chalok pedal mare (rickshaw-er moto pa upor-niche ghore)
            ph = math.radians(chaka_ghurni * 1.6)
            box(0, 26, 22, 3, 3, 3, (0.25, 0.25, 0.25))         # pedal-er chaka (crank)
            for (sx, o) in ((-6, 0.0), (6, math.pi)):
                k = math.sin(ph + o)
                box(sx, 21 + 3 * math.cos(ph + o), 36 + 5 * k, 5, 12, 5, (0.15, 0.15, 0.6))   # haantu
                box(sx, 27 + 4 * math.cos(ph + o), 24 + 4 * k, 5, 9, 3, (0.35, 0.22, 0.12))   # pa (pedal-e)

    # ---- samner nak (front nose) + headlight
    box(0, 40, 20, 20, 22, 20, (0.85, 0.12, 0.12))
    box(0, 51, 26, 14, 1, 6, (0.95, 0.8, 0.1))
    golok(0, 52, 34, 4.5, (1.0, 1.0, 0.75))

    # ---- pichoner dui chaka
    for sx in (-27, 27):
        mat_dhoro()
        sorao(sx, -32, 0)
        ghorao((-85 if sx > 0 else 85) * pakha, 0, 1, 0)   # feature 3: urle chaka bhitore bhanj hoy
        chaka_aanko(0)
        mat_chharo()

    # ---- samner chaka + handlebar (ek sathe ghure)
    mat_dhoro()
    sorao(0, 50, 0)
    ghorao(gari_ghurni, 0, 0, 1)
    mat_dhoro()
    ghorao(85 * pakha, 0, 1, 0)                         # samner chaka-o bhanj hoy
    chaka_aanko(0)
    mat_chharo()
    box(0, -4, 24, 3, 3, 30, (0.75, 0.75, 0.8))
    box(0, -10, 44, 34, 3, 3, (0.15, 0.15, 0.15))
    mat_chharo()

    pakha_aanko()            # feature 3
    agun_dhakka_aanko()      # feature 3: urle nicher rocket-er agun (thrust)
    bidyut_gari_aanko()      # feature 9
    jatri_bosha_aanko()      # feature 6: jatri pichoner seat-e

    mat_chharo()


GARI_ADH_CHORA, GARI_ADH_LOMBA = 15, 31     # amar auto-rickshaw-er ordhek map (GARI_MAP 0.55 dhore)
horn_baki = 0.0


def horn_bajao():
    # pip pip: samner pothchari taratari hate, ulta rickshaw onno pash diye jay
    global horn_baki
    if horn_baki > 0:
        return
    horn_baki = 0.8
    khobor_dao("Pip pip! Pip pip!", 0.8)
    for p in pothchari:
        if pothchari_rastay(p) and 0 < p["y"] - gari_y < 350:
            p["goti"] = min(110.0, p["goti"] * 1.8)
    for t in traffic:
        if t["goti"] < 0 and 0 < t["y"] - gari_y < 500 and pasher_durotto(t) < 60:
            t["lokkho"] = traffic_onno_lane(t["lokkho"])


auto_atka = 0.0              # cheat gari koto second dhore theme ache
auto_ager_y = 0.0            # ager frame-e gari kothay chhilo (egocche kina)


auto_jot_bar = 0


def auto_jot_chharao():
    global auto_jot_bar, gari_x
    auto_jot_bar += 1
    # bondho jaygar (rastar kaj) samne atke gele khola pashe soriye dei (khub kom-i hoy)
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        m = rastar_majh(gari_y)
        if -60 < y1 - gari_y < 160 and m + oa - 20 < gari_x < m + ob + 20:
            bam, dan = rasta_seema()
            gari_x = max(bam, min(dan, m + khola_majh(oa, ob)))
            return
    kache = [t for t in traffic if -120 < t["y"] - gari_y < 380 and not t.get("bhanga")]
    # samne bhanga gari pore thakle (gayeb kori na) rickshaw-ke tar pash diye ber kori
    for t in traffic:
        if t.get("bhanga") and -40 < t["y"] - gari_y < 220 and pasher_durotto(t) < GARI_ADH_CHORA + TRAFFIC_MAP[t["dhoron"]][0] / 2 + 6:
            bam, dan = rasta_seema()
            fak = GARI_ADH_CHORA + TRAFFIC_MAP[t["dhoron"]][0] / 2 + 12
            x0 = traffic_x(t)
            for nx in sorted((x0 - fak, x0 + fak), key=lambda v: abs(v - gari_x)):
                if bam <= nx <= dan:
                    gari_x = nx
                    return
    if auto_jot_bar >= 3:
        # tin bar chesta korar porew atke: kacher gari pichone/dure soriye dei (camera-r baire)
        for t in kache:
            t["y"] = gari_y + (2200 if t["goti"] >= 0 else -900)
        auto_jot_bar = 0
        return
    for t in kache:
        t["thama"] = 0.0
        t["atke"] = 0.0
        if t["goti"] >= 0:
            t["goti"] = max(t["goti"], 150.0)
            t["lokkho"] = traffic_onno_lane(t["lokkho"])
        else:
            t["dhare"] = True
            t["lokkho"] = (-HALF + 12) if (gari_x - (rasta_kendro(gari_y) if level == 1 else 0)) > t["lane"] else \
                (-DIVIDER - 12 if level >= 2 else GRAM_HALF - 12)


def auto_chalao(dt):
    # cheat (X): rasta-r majh dhore nije chalay
    global gari_goti, gari_ghurni, gari_x, gari_dik, auto_atka
    # cheat-er subidha: 3 second-er beshi atke thakle samner jam soriye dey, gari soja kore
    global auto_ager_y
    # 2.5 second-e 40 unit-o na egole (theme ache ba barbar dhakka khacche) atke ache dhori
    auto_atka += dt
    if gari_y - auto_ager_y > 40 or gari_y < auto_ager_y - 500:    # egiyeche / notun elaka
        auto_atka = 0.0
        auto_ager_y = gari_y
    if auto_atka > 2.5:
        auto_ager_y = gari_y
        # samner atke thaka gari-gulo-ke soriye dei (hothat gayeb kori na): ek dike-r gari egoy,
        # ulta gari rastar ek dhare chole jay; tobu-o barbar atkale tokhon-i shudhu bad
        auto_jot_chharao()
        gari_dik *= 0.3
        auto_atka = 0.0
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
    # cheat: Fota Jahangir taka niye palale tar bike-er pichone dhaoa kore dhakka (taka ferot)
    if chhintai is not None and chhintai["dosha"] == "palache" and chhintai.get("loot", 0) > 0:
        lokkho_x = chhintai["x"]
    # cheat: Uttara-y thelagari-te jore uthe oborodh-er upor diye laf (feature 7)
    th = thela()
    thela_dhoro = th is not None and (th[1] - 450 < gari_y < th[2] or lafa_vz is not None)
    if thela_dhoro:
        lokkho_x = th[0]
        samne = max(45.0, min(samne, th[1] - gari_y)) if gari_y < th[1] else samne
    # cheat: jatri-r sobuj pad-er dike jao, pad-e theme jatri tolo / namao (feature 6)
    pad_y = jatri_pad["y"] if (jatri is None and jatri_pad is not None) else (jatri["drop_y"] if jatri is not None else None)
    pad_x = jatri_pad_x(pad_y) if pad_y is not None else 0.0
    # cheat: battery kom (40%-er niche) hole samner charging point-er pad-e theme full charge kore
    ss = samner_station()
    if ss is not None and ura_obostha is None and (battery < 40 or charge_obostha is not None) \
            and -30 < ss - gari_y < 500:
        pad_y, pad_x = ss, station_x(ss) + 75
    if pad_y is not None and not thela_dhoro and -30 < pad_y - gari_y < 500:
        lokkho_x = pad_x
        samne = max(70.0, min(samne, pad_y - gari_y + 40))
    # rastar kaj / chhera tar (feature 7, 9): aage thekei khola pashe chole jao
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        if thela_dhoro:
            break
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
        if thela_dhoro:
            break
        dur = y1 - (gari_y + GARI_ADH_LOMBA)
        if -GARI_ADH_LOMBA < dur < gari_goti * gari_goti / (2 * GARI_BRAKE) + 140                 and amar + 26 > oa and amar - 26 < ob:
            if chai + 26 > oa and chai - 26 < ob:
                chai_goti = min(chai_goti, 0.0 if dur < 110 else 60.0)
            else:
                chai_goti = min(chai_goti, 0.0 if dur < 12 else max(25.0, min(70.0, dur)))
                if dur > 30:
                    chai_goti = max(chai_goti, 35.0)      # dhire cholte cholte ghure pashe jay
                elif abs(chai - amar) > 12:
                    chai_goti = -40.0                     # beshi kache: ektu pichiye jayga kore ghuro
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
            if gari_goti < 60:
                horn_bajao()          # dhire/theme thakle horn: pothchari taratari paar hoy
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
    if pash_kato and abs(chai - amar) > 8:
        chai_goti = max(chai_goti, 30.0)          # dhire cholte cholte ghure pash kete jay
    if pash_bondho:
        # dui pashei gari: thamo / samner gari-r gotite cholo
        chai_goti = min(chai_goti, 0.0 if (ulta_bam or ulta_dan) else max(0.0, (samner_goti or 0.0) - 10))
    if pad_y is not None and not thela_dhoro and -30 < pad_y - gari_y < 500:
        # pad-er kache dhire dhire theme jao (jatri uthbe / namabe, ba charge nibe)
        dur = pad_y - gari_y
        px = pad_x
        if abs(gari_x - px) > 30:
            # pad-er dike ghure ghure jao (dhire, kintu thamo na - ghurte hole cholte hoy)
            chai_goti = min(chai_goti, max(40.0, dur * 1.1))
        else:
            chai_goti = min(chai_goti, 0.0 if dur < 25 else max(30.0, dur * 1.1))
    if chhintai is not None and chhintai["dosha"] == "palache" and chhintai.get("loot", 0) > 0:
        chai_goti = 420.0                         # Fota-r bike dhorte jore
    # cheat: 300 Feet-e (level 9) nije takeoff kore, uchu tar-er upor diye ure, tarpor landing (feature 3)
    if level == 9:
        if ura_obostha is None and 330 < gari_y < 700 and gari_goti > 185:
            ura_shuru()
        elif ura_obostha == "urche":
            global gari_z
            chai_z = 265.0                        # uchu tar (120-235) er upor diye
            gari_z += max(-URA_OTHA * dt, min(URA_OTHA * dt, chai_z - gari_z))
            if gari_y > 2620:
                ura_shuru()                       # shesh tar periye landing
        if ura_obostha is None and gari_y < 700:
            chai_goti = max(chai_goti, 230.0)
    if thela_dhoro and lafa_vz is None and gari_y < th[2]:
        chai_goti = max(chai_goti, 340.0) if abs(gari_x - th[0]) < 30 else min(chai_goti, 150.0)
    if charge_obostha in ("lagano", "charge"):
        chai_goti = 0.0                           # charge full na hoa porjonto dariye thako
    if gari_goti > chai_goti:
        gari_goti = max(chai_goti, gari_goti - GARI_BRAKE * dt)
    elif gari_goti < chai_goti:
        gari_goti = min(chai_goti, gari_goti + GARI_TWARON * 1.5 * dt)


def gari_update(dt):
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, chaka_ghurni, gari_z
    global gas_baki, brake_baki, ghuri_baki, jor_brake_baki, ghuri_dhora

    if gari_atka():
        # charge / ulte jaoa / shock: chalok kichu korte pare na, gari theme jay
        gas_baki = ghuri_baki = brake_baki = 0.0
        jor_brake_baki = 0.05                      # theme jay (pichone jay na)
        gari_ghurni = 0.0
    sorbochcho = GARI_MAX_GOTI * (0.7 if level == 1 else 1.0)   # kancha rastay kom goti
    if ure_ache():
        sorbochcho = GARI_MAX_GOTI                 # akashe rasta kharap na
    elif battery <= 0:
        sorbochcho = 90.0                          # battery shesh: pedal mere dhire dhire (~8 km/h)
    if ura_obostha == "urche" or (ura_obostha == "uthche" and pakha > 0.5):
        # feature 3: akashe W = upore utho, S = niche namo (goti ek-i thake).
        # Takeoff-er somoy-o W dhorle aro upore othe (samner uchu tar-er upor diye jete)
        gari_goti = max(gari_goti, 220.0)
        if gas_baki > 0:
            gari_z = min(URA_SORBOCHCHO, gari_z + URA_OTHA * dt)
            gas_baki -= dt
        elif brake_baki > 0:
            gari_z = max(URA_SORBONIMNO, gari_z - URA_OTHA * dt)
            brake_baki -= dt
    elif jor_brake_baki > 0:
        # Space: shokto brake (samne ba pichone, je dikei choluk, theme jay)
        if gari_goti > 0:
            gari_goti = max(0.0, gari_goti - JOR_BRAKE * dt)
        else:
            gari_goti = min(0.0, gari_goti + JOR_BRAKE * dt)
        jor_brake_baki -= dt
    elif gas_baki > 0:
        if gari_goti < 0:
            gari_goti = min(0.0, gari_goti + GARI_BRAKE * dt)     # pichone jacchilo: age thamo
        else:
            # mosrin twaron: shuru-te druto, sorbochcho gotir kache aste aste (jhatka nei)
            twaron = GARI_TWARON * (1.0 - 0.5 * min(1.0, gari_goti / sorbochcho))
            gari_goti = min(sorbochcho, gari_goti + twaron * dt)
        gas_baki -= dt
    elif brake_baki > 0:
        # S / nicher arrow: age brake; theme gele dhore rakhle aste aste pichone jay
        if gari_goti > 0:
            gari_goti = max(0.0, gari_goti - GARI_BRAKE * dt)
        else:
            gari_goti = max(-PICHONE_SORBOCHCHO, gari_goti - PICHONE_TWARON * dt)
        brake_baki -= dt
    elif gari_goti < 0:
        # pichone jaoa chhere dile druto theme jay (pichone cruise hoy na)
        gari_goti = min(0.0, gari_goti + GARI_BRAKE * 0.6 * dt)
    else:
        # W chhere dileo goti thake (cruise), shudhu khub dhire kome
        gari_goti = max(0.0, gari_goti - GARI_GHARSHON * dt)
    if gari_goti > sorbochcho:
        gari_goti = max(sorbochcho, gari_goti - GARI_BRAKE * dt)

    if auto_chalano and not gari_atka():
        auto_chalao(dt)
    # samner chaka: A/D dhore thakle mosrin bhabe ghore, chhere dile mosrin bhabe majhe ashe
    elif ghuri_baki > 0:
        lokkho = ghuri_dik * GARI_GHURNI_MAX * (1.0 if ghuri_dhora else GARI_TOKA_GHURNI)
        if gari_ghurni < lokkho:
            gari_ghurni = min(lokkho, gari_ghurni + GARI_GHURNI_GOTI * dt)
        else:
            gari_ghurni = max(lokkho, gari_ghurni - GARI_GHURNI_GOTI * dt)
        ghuri_baki -= dt
    elif gari_ghurni > 0:
        gari_ghurni = max(0.0, gari_ghurni - GARI_GHURNI_FERA * dt)
    elif gari_ghurni < 0:
        gari_ghurni = min(0.0, gari_ghurni + GARI_GHURNI_FERA * dt)

    # ghurni onujayi gari-r dik bodlay: goti kom hole kom ghore; beshi gotite-o kom
    # (jore cholar somoy halka chap-e lane bodlay, hothat ghure jay na)
    ghurar_shokti = max(-1.0, min(1.0, gari_goti / 70.0))   # pichone gele ulto dike ghore (asol gari-r moto)
    ghurar_shokti *= 1.0 - 0.4 * min(1.0, abs(gari_goti) / GARI_MAX_GOTI)
    gari_dik += gari_ghurni * 1.4 * ghurar_shokti * dt
    # A/D chhere dile gari jototuku ghurechilo totuku-i thake (nije soja hoy na);
    # shudhu samner chaka mosrin bhabe majhe fire ashe. Soja korte ulta dike ektu chaplei hoy.

    dx, dy = samner_dik(gari_dik)
    ager_y = gari_y
    ager_x = gari_x
    gari_x += dx * gari_goti * dt
    gari_y += dy * gari_goti * dt
    speed_breaker_update(ager_y, dt)

    # rasta-r bhitore rakha
    bam_seema, dan_seema = rasta_seema()
    if level == 7:
        bam_seema = brac_bam(bam_seema, ager_x)        # BRAC gate diye campus-e dhoka
    pash_gati = dx * gari_goti                     # x dike kon dike jacchi
    if ((gari_x < bam_seema and pash_gati < 0) or (gari_x > dan_seema and pash_gati > 0)) and (level != 7 or gari_x > -HALF):
        # deyal/kinare ghsa: gari kinar dhore pichle jay, mukh aste aste rastar dike ghure
        # (shudhu kinare thekle; chhere dile nije soja hoy na)
        tofat = ((gari_dik - rastar_dik(gari_y) + 180.0) % 360.0) - 180.0
        if abs(tofat) < 90:
            gari_dik -= tofat * min(1.0, 3.0 * dt)
    gari_x = max(bam_seema, min(dan_seema, gari_x))
    gari_y = max(20.0, min(RASTA_LOMBA - 20.0, gari_y))

    # chaka ghure
    chaka_ghurni += (gari_goti * dt / CHAKA_BASHARDHO) * 57.2958


def chap_somoy(nam):
    # ei key ki repeat hocche (chepe dhora) naki prothom chap? sei onujayi koto shomoy
    ekhon = time.time()
    ager = shesh_chap.get(nam, 0.0)
    shesh_chap[nam] = ekhon
    if ekhon - ager < 0.15:
        return CHAP_REPEAT
    return CHAP_PROTHOM


def chalano_key(key):
    # feature 1: W/Up = gas, S/Down = brake (theme gele pichone), Space = shokto brake,
    # A/D = ghora; X = cheat (nije chole)
    global gas_baki, brake_baki, ghuri_baki, ghuri_dik, jor_brake_baki, auto_chalano, ghuri_dhora
    if key in (b'x', b'X'):
        auto_chalano = not auto_chalano
        khobor_dao("Cheat: auto chalano " + ("CHALU" if auto_chalano else "BONDHO"), 2.0)
    elif key in (b'w', b'W'):
        gas_baki = chap_somoy("w")
        brake_baki = 0.0
    elif key in (b's', b'S'):
        brake_baki = chap_somoy("s")
        gas_baki = 0.0
    elif key == b' ':
        jor_brake_baki = chap_somoy("space")         # Space: shokto brake
        gas_baki = brake_baki = 0.0
    elif key in (b'a', b'A'):
        ghuri_baki = chap_somoy("a")
        ghuri_dhora = ghuri_dik == 1 and ghuri_baki == CHAP_REPEAT
        ghuri_dik = 1
        police_jhakuni(1)                            # feature 5: police dhorle jhakuni
    elif key in (b'd', b'D'):
        ghuri_baki = chap_somoy("d")
        ghuri_dhora = ghuri_dik == -1 and ghuri_baki == CHAP_REPEAT
        ghuri_dik = -1
        police_jhakuni(-1)


def horn_key(key):
    if key in (b'h', b'H'):
        horn_bajao()
        return True
    return False


def camera_key(key):
    # C: camera bodlao, V: chepe dhorle pichone dekha
    global camera_dhoron, pichone_baki
    if key in (b'c', b'C'):
        camera_dhoron = (camera_dhoron + 1) % len(CAMERA_DHORON)
        khobor_dao("Camera: " + CAMERA_DHORON[camera_dhoron][4], 1.5)
        return True
    if key in (b'v', b'V'):
        pichone_baki = chap_somoy("v")
        return True
    return False


# (pichone koto dur, koto uchu, koto samne takabe, takanor uchchota, nam)
CAMERA_DHORON = [(400, 190, 520, 0, "Pichon theke"),       # Baper Rasta-r moto upor-pichon theke, onek dur dekha
                 (-17, 44, 400, 28, "Chalok-er chokh"),
                 (13.5, 48, 400, 22, "Jatri-r seat theke (Passenger seat)"),
                 (120, 520, 120, 0, "Upor theke")]
PICHONE_DEKHA = (-230, 110, -200, 30)      # V chepe dhorle
POLICE_DEKHA = (640, 330, 300, 0)          # police tara korle
URA_DEKHA = (560, 210, 420, -120)          # urle (gari-r niche takiye traffic dekha)
camera_dhoron = 0
pichone_baki = 0.0
cam_maan = [340.0, 150.0, 320.0, 30.0]     # ekhonkar camera-r maan (mosrin bodlay)
cam_gari_x = 0.0           # camera je x-ke dhore (gari-r x-er mosrin rup)
cam_agam = 0.0             # bak nile camera ektu age-i shei dike takay (degree, mosrin)
cam_fov = float(fovY)      # jore chalale drishti ektu choora hoy (gotir anubhuti)


def camera_update(dt):
    global camera_dik, cam_gari_x, cam_agam, cam_fov
    # camera-r kon gari-r kon-er dike mosrin bhabe jay
    camera_dik += (gari_dik - camera_dik) * min(1.0, 6.0 * dt)
    # look-ahead: chaka jedike ghurano, camera-r chokh age-i ektu shei dike (bak dekha jay)
    agam_lokkho = gari_ghurni * 0.45 * min(1.0, abs(gari_goti) / 150.0) if gari_goti > 0 else 0.0
    cam_agam += (agam_lokkho - cam_agam) * min(1.0, 3.0 * dt)
    fov_lokkho = fovY + 7.0 * min(1.0, max(0.0, gari_goti) / GARI_MAX_GOTI) ** 1.5
    cam_fov += (fov_lokkho - cam_fov) * min(1.0, 2.0 * dt)
    # pash-e sorle camera ektu dhire dhore (jhakuni lage na)
    if abs(gari_x - cam_gari_x) > 300:
        cam_gari_x = gari_x
    cam_gari_x += (gari_x - cam_gari_x) * min(1.0, 9.0 * dt)
    lokkho = PICHONE_DEKHA if pichone_baki > 0 else CAMERA_DHORON[camera_dhoron]
    if police is not None and pichone_baki <= 0 and camera_dhoron == 0 and obostha == "khela":
        lokkho = POLICE_DEKHA          # tara korle camera pichone-upore jay: police dekha jay
    elif ura_obostha is not None and pichone_baki <= 0 and camera_dhoron == 0:
        lokkho = URA_DEKHA             # feature 3: urle camera pichone sore niche-r traffic dekhay
    for i in range(4):
        cam_maan[i] += (lokkho[i] - cam_maan[i]) * min(1.0, 7.0 * dt)


def camera_thik_koro():
    global cam_x, cam_y, cam_dekha, loc_cam, cam_pichone, cam_pash
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(cam_fov, JANALA_W / JANALA_H, 3, 7000)      # near 3: depth-e dur-er dag (lane) jhilik kore na
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # bhetorer camera (chalok/jatri) hole gari-r ashol dik, nahole mosrin dik
    kon = gari_dik if camera_dhoron in (1, 2) and pichone_baki <= 0 else camera_dik
    dx, dy = samner_dik(kon)
    pichon, uchu, samne, takano_z = cam_maan
    # pichon theke dekha camera gari-r x-ke mosrin bhabe dhore; bhetorer camera gari-r sathe
    gx = gari_x if camera_dhoron in (1, 2) and pichone_baki <= 0 else cam_gari_x
    ex = gx - dx * pichon
    ey = gari_y - dy * pichon
    if camera_dhoron == 0:
        # camera rastar upor-e thake: deyal / bari / gach-er bhitore dhoke na
        m = rastar_majh(ey)
        a = rastar_adh() - 15
        if level == 7 and gari_x < -HALF + 20:
            ex = max(-FUTPATH_X - 230, min(m + a, ex))      # BRAC campus-er uthon-e camera-o dhoke
        else:
            ex = max(m - a, min(m + a, ex))
    ez = uchu + gari_z * 0.9
    takano_z += gari_z * 0.9
    if level == 9:
        # 300 Feet-er underpass: camera-o rastar sathe neme jay / uthe
        mati_bhag = 1.0 - urar_bhag()            # urle camera ar dhal-e name na
        ez -= (j_dhal(ey) * 0.5 + j_dhal(gari_y) * 0.5) * mati_bhag
        takano_z -= j_dhal(gari_y + dy * samne) * mati_bhag
        # roundabout ring-er niche camera ring-er chhad fure upore jabe na
        if math.hypot(ex, ey - J_Y) < J_RING[1] + 30 and j_dhal(ey) * mati_bhag > 100:
            ez = min(ez, -45.0)
    if kapuni_baki > 0:
        # dhakka lagle porda kape
        jor = 6.0 * kapuni_baki
        ex += random.uniform(-jor, jor)
        ez += random.uniform(-jor, jor)
    if camera_dhoron == 2 and pichone_baki <= 0:
        # jatri seat-er bam dike bose: chalok-er matha (gamchha) dan dike, pash diye rasta dekha jay
        ex -= dy * 6.5
        ey += dx * 6.5
        gx -= dy * 6.5
    cam_x, cam_y = ex, ey
    if camera_dhoron == 0 and pichone_baki <= 0 and abs(cam_agam) > 0.05:
        dx, dy = samner_dik(kon + cam_agam)          # bak-er dike age takano
    tx = gx + dx * samne
    ty = gari_y + dy * samne
    if camera_dhoron == 2 and pichone_baki <= 0:
        ty += dx * 6.5
    cam_dekha = (ex, ey, ez, tx, ty, takano_z)
    cam_pichone = ty < ey                  # V chepe pichone dekhchi
    cam_pash = abs(ty - ey) < 0.85 * math.hypot(tx - ex, ty - ey)
    loc_cam = (ex, ey, ez)                 # jogot-e camera (push/translate-er sathe local hoy)
    LOC_STACK.clear()
    gluLookAt(ex, ey, ez, tx, ty, takano_z, 0, 0, 1)


# ##############################################################################################
# FEATURE 2: Roadside Charging Sequence                            [Md Asraful Islam Emon]
#   Baper Rasta-r moto: rastar baam dhare "OBOIDHO CHARGING POINT" - main line theke hook
#   kora khuti, niche holud-kalo dag kata pad. Pad-e thamlei (key lage na) khuti theke bidyut-er
#   jhilik (arc) ar phuliki ese battery bhore; taka lage na ("bil dibe jonogon"). Chaliye dile
#   ba full hole thame. Chalale battery kome; shesh hole pedal mere khub dhire chole.
#   HUD-e samner charge point koto m dure dekhay.  E = haate charge shuru / bondho.
# ##############################################################################################

battery = 100.0
BATTERY_KHOROCH = 0.012      # proti unit pothe koto % (230 goti-te ~2.8%/s)
BATTERY_URA = 7.0            # urle proti second-e koto %
CHARGE_GOTI = 22.0           # charge hole proti second-e koto %
CHARGE_STATION_Y = [1000.0, 2150.0, 3450.0]     # protita elakay tinta (elakar board-er khuti theke dure)


def station_gulo():
    # charge point-er y: Uttara-y oborodh/thela-r pashe na, Badda-y U-loop-er pashe na,
    # roadwork-er bondho jaygar pashe na
    if level == 3:
        return [1350.0, 2150.0, 3450.0]
    if level == 7:
        return [500.0, 3180.0, 3850.0]       # BRAC gate (1250) ar U-loop (1750-3070)-er baire
    if level == 8:
        return [1400.0, 2250.0, 3450.0]
    if level == 9:
        return [650.0, 3400.0, 3750.0]       # underpass-er dhal/gorto-r baire
    return CHARGE_STATION_Y


def samner_station():
    # samner (ba ekhon je pad-e achi) charge point-er y, nahole None
    for sy in station_gulo():
        if sy - gari_y > -60:
            return sy
    return None


charge_obostha = None        # None, "lagano" (jhilik shuru), "charge", "khola" (jhilik thamche)
charge_baki = 0.0
charge_station = None        # kon station-e


def station_x(y):
    # station rastar baam dhare (futpath / ghash-e)
    if level == 1:
        return rasta_kendro(y) - GRAM_HALF - 38
    return -HALF - 34


def charge_kache():
    # kon station-er kache theme ache (nahole None)
    for sy in station_gulo():
        if abs(gari_y - sy) < 70 and gari_x - station_x(gari_y) < 120 and gari_z < 1:
            return sy
    return None


def charge_shuru():
    global charge_obostha, charge_baki, charge_station
    sy = charge_kache()
    if sy is None or abs(gari_goti) > 15 or charge_obostha is not None:
        return
    if battery >= 99 and lifespan >= 99:
        khobor_dao("Battery puro bhora ache", 1.5)
        return
    charge_obostha = "lagano"
    charge_baki = CABLE_SOMOY
    charge_station = sy
    khobor_dao("Oboidho line theke charge nicche, ashpashe load-shedding!", 1.8)


charge_abar_na = False      # cable khulle zone theke na beriye abar nije lagbe na
CABLE_SOMOY = 0.9           # cable box theke beriye rickshaw-e giye lagte koto somoy
charge_lekha_ghori = 0.0    # "AMAR CHARGE..." lekha abar kokhon bhasbe


def load_shedding(y):
    # amar oboidho charge-er jonno ashpasher elakay current nai (raate janala/batti nebha)
    return charge_obostha == "charge" and charge_station is not None and abs(y - charge_station) < 1300


def charge_shajano_aanko(x, sy):
    # feature 2-er shundor animation: (1) cable box theke beriye dhire dhire rickshaw-e giye lage,
    # (2) cable-er gaye bidyut-er jhilik, (3) rickshaw-er upore 3D battery bar sobuj ghore bhore,
    # (4) charger box-er charpashe nil alo kape.
    t = time.time()
    ax, ay, az = x + 24, sy, 72
    bx, by, bz = gari_x - 7, gari_y - 6, 60 * GARI_MAP + gari_z
    f = 1.0
    if charge_obostha == "lagano":
        f = max(0.0, min(1.0, 1.0 - charge_baki / CABLE_SOMOY))
        f = f * f * (3 - 2 * f)
    px, py, pz = ax + (bx - ax) * f, ay + (by - ay) * f, az + (bz - az) * f
    aanka_shuru(GL_QUADS)
    # jhule thaka mota kalo cable (8 tukra, majhkhane jhule)
    n = 8
    ag = (ax, ay, az)
    rong_dao(0.06, 0.06, 0.07)
    for i in range(1, n + 1):
        u = i / float(n)
        cx = ax + (px - ax) * u
        cy = ay + (py - ay) * u
        cz = az + (pz - az) * u - math.sin(math.pi * u) * 22 * f
        fita(ag[0], ag[1], ag[2], cx, cy, cz, 1.4)
        ag = (cx, cy, cz)
    aanka_shesh()
    box_shuru()
    box(px, py, pz, 4, 7, 4, (0.85, 0.12, 0.10))                # plug (lal)
    if charge_obostha == "charge":
        # cable-er gaye choto jhilik dana cable bey chole (box theke gari-r dike)
        for k in range(3):
            u = ((t * 1.6 + k / 3.0) % 1.0)
            cx = ax + (px - ax) * u
            cy = ay + (py - ay) * u
            cz = az + (pz - az) * u - math.sin(math.pi * u) * 22 + 1.5
            box(cx, cy, cz, 3.2, 3.2, 3.2, (1.0, 1.0, 0.6), True)
        # charger box-er charpashe kapa nil alo
        k = 30 + 6 * math.sin(t * 8)
        box(ax - 7, ay, az, 1, k, k * 1.15, (0.55, 0.85, 1.0), True)
        # 3D battery bar: kalo frame + 10 ghor; bhora ghor sobuj, ekhon jeta bhorche seta kape
        zb = 64 + gari_z + gari_jomi_z() + 50 * GARI_MAP
        gx = gari_x
        box(gx, gari_y, zb, 58, 3, 16, (0.10, 0.10, 0.12))
        box(gx + 31, gari_y, zb, 4, 3, 7, (0.10, 0.10, 0.12))         # battery-r matha
        bhora = int(battery / 10.0)
        for i in range(10):
            cx = gx - 24.3 + i * 5.4
            if i < bhora:
                g = (0.15, 0.95, 0.30) if battery < 100 or i < 9 else (0.2, 1.0, 0.4)
            elif i == bhora:
                g = (0.15, 0.95, 0.30) if int(t * 4) % 2 == 0 else (0.05, 0.30, 0.10)
            else:
                g = (0.05, 0.22, 0.08)
            box(cx, gari_y - 1.8, zb, 4.4, 1, 11, g, True)
    box_shesh()


def charge_lekha_update(dt):
    # charge cholar somoy majhe majhe upore bhese uthe: "AMAR CHARGE, APNAR ELAKAR LOADSHEDDING"
    global charge_lekha_ghori
    if charge_obostha != "charge":
        charge_lekha_ghori = 0.0
        return
    charge_lekha_ghori -= dt
    if charge_lekha_ghori <= 0:
        charge_lekha_ghori = 2.6
        bhasao("AMAR CHARGE,", gari_x + 95, gari_y - 10, 128, 2.5, (0.35, 1.0, 0.45), 1.6)
        bhasao("APNAR ELAKAR LOADSHEDDING!", gari_x + 95, gari_y - 10, 112, 2.5, (1.0, 0.85, 0.15), 1.6)


def charge_thamao():
    global charge_obostha, charge_baki, charge_abar_na
    if charge_obostha in ("lagano", "charge"):
        charge_obostha = "khola"
        charge_baki = 0.3
        charge_abar_na = True


def charge_update(dt):
    global charge_obostha, charge_baki, battery, taka, charge_station, charge_abar_na, lifespan, tar_chhera
    if charge_obostha is None:
        # feature 2 (Baper Rasta-r moto): zone-e thamlei nije cable lage, kono key lage na
        kache = charge_kache() is not None
        if not kache:
            charge_abar_na = False
        elif obostha == "khela" and abs(gari_goti) < 5 and (battery < 97 or lifespan < 97) and not charge_abar_na:
            charge_shuru()
        return
    if charge_obostha in ("lagano", "charge") and abs(gari_goti) > 5:
        charge_thamao()                  # chaliye dile cable nije khule jay
        charge_abar_na = False           # abar thamle abar lagbe
    charge_baki -= dt
    if charge_obostha == "lagano" and charge_baki <= 0:
        charge_obostha = "charge"
    elif charge_obostha == "charge":
        battery = min(100.0, battery + CHARGE_GOTI * dt)     # free: "bil dibe jonogon"
        tar_chhera = False                                     # notun tar jora holo
        lifespan = min(100.0, lifespan + CHARGE_GOTI * 0.6 * dt)   # charge-er sathe mestori: Lifespan-o bare
        if battery >= 100 and lifespan >= 100:
            khobor_dao("Charge full, elakay bidyut firlo!", 1.8)
            charge_thamao()
    elif charge_obostha == "khola" and charge_baki <= 0:
        charge_obostha = None
        charge_station = None


def battery_update(dt):
    global battery, horn_baki
    horn_baki = max(0.0, horn_baki - dt)
    if ura_obostha is not None:
        battery = max(0.0, battery - BATTERY_URA * dt)
    else:
        age = battery
        battery = max(0.0, battery - gari_goti * dt * BATTERY_KHOROCH * din_kothin(0.10, 1.3))
        if age > 20 >= battery:
            khobor_dao("Battery 20%! Samner oboidho charging point-e thamun", 2.5)
        elif age > 0 >= battery:
            khobor_dao("Charge shesh, pedal mere cholche auto...", 2.5)


def charge_station_aanko():
    # oboidho charging point: main line theke hook kora khuti, tar-er jot, chhoto box, holud
    # board, rastar dhare holud-kalo dag kata pad. Charge hole box theke gari-te bidyut-er jhilik.
    global bostu_y
    for sy in station_gulo():
        if not dekha_jay(sy, 1700, 300):
            continue
        x = station_x(sy)
        bostu_y = sy
        # rastar dhare pad: holud-kalo dag (sotorko), majhe kalo, holud bajro
        px = x + 75
        quad_aanko(px - 38, sy - 60, px + 38, sy + 60, 1.6, (1.0, 0.80, 0.08))
        k = -60
        while k < 60:
            quad_aanko(px - 38, sy + k, px + 38, sy + k + 7, 1.65, (0.08, 0.08, 0.08))
            k += 15
        quad_aanko(px - 30, sy - 50, px + 30, sy + 50, 1.7, (0.14, 0.14, 0.15))
        quad_aanko(px - 6, sy - 22, px + 9, sy + 4, 1.8, (1.0, 0.85, 0.10))
        quad_aanko(px - 9, sy - 4, px + 6, sy + 22, 1.8, (1.0, 0.85, 0.10))
        box_shuru()
        # khuti (bash-er moto badami) + upore arapari kath
        box(x + 4, sy, 80, 7, 7, 160, (0.42, 0.33, 0.22))
        box(x + 4, sy, 156, 6, 70, 5, (0.38, 0.30, 0.20))
        # mortcha dhora box (charger) + lal-holud sticker
        box(x + 16, sy, 70, 16, 26, 30, (0.45, 0.42, 0.38))
        box(x + 24.2, sy, 78, 1, 18, 8, (0.85, 0.12, 0.12))
        jole = int(time.time() * 3) % 2 == 0
        dekhao = (charge_obostha == "charge" and charge_station == sy and jole)
        box(x + 24.2, sy, 66, 1, 10, 5, (0.30, 1.0, 0.45) if dekhao else (0.12, 0.35, 0.18), True)
        # holud board (rastar dike mukh, camera theke pora jay)
        # (board puro-tai futpath-er upor: tar khuti rastay pore na, rickshaw dhakka khay na)
        box(x - 26, sy - 34, 118, 92, 1.5, 30, (1.0, 0.85, 0.10))
        box(x - 26, sy - 34, 100, 92, 1.5, 9, (0.80, 0.08, 0.10))
        box(x - 68, sy - 34, 70, 3, 3, 120, (0.30, 0.30, 0.32))
        box(x + 16, sy - 34, 70, 3, 3, 120, (0.30, 0.30, 0.32))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("OBOIDHO CHARGING", x - 26, sy - 35, 113, 0.78, (0.08, 0.08, 0.08))
        lekha_3d("BIL DIBE JONOGON", x - 26, sy - 35, 97.5, 0.5, (1.0, 1.0, 1.0))
        rong_dao(0.08, 0.08, 0.08)
        # main line theke hook kora tar (jot paka), khuti theke box porjonto jhule ache
        for (dy, dz) in ((-30, 0), (30, -3)):
            fita(x + 4, sy + dy, 158 + dz, x + 4, sy + dy * 6, 150 + dz, 0.8)
        fita(x + 4, sy + 2, 156, x + 14, sy + 4, 86, 0.7)
        fita(x + 5, sy - 3, 156, x + 18, sy - 6, 86, 0.7)
        aanka_shesh()
        # charge hocche: box theke gari-r chhad porjonto aka-baka bidyut-er jhilik + phuliki
        if charge_station == sy and charge_obostha in ("lagano", "charge"):
            charge_shajano_aanko(x, sy)
        if charge_station == sy and charge_obostha == "charge":
            ax, ay, az = x + 24, sy, 78
            bx, by, bz = gari_x - 6, gari_y - 8, 84 * GARI_MAP + gari_z
            aanka_shuru(GL_QUADS)
            rong_dao(0.55, 0.85, 1.0)
            jhilik_rekha(ax, ay, az, bx, by, bz, 7, 2.4)
            rong_dao(0.95, 0.98, 1.0)
            jhilik_rekha(ax, ay, az, bx, by, bz, 6, 1.1)
            aanka_shesh()
            phuliki(ax, ay, az - 4, 10, 8)
            phuliki(bx, by, bz - 4, 4, 5)
        bostu_y = None


def charge_shuru_level():
    # notun elakay: charge chhilo na
    global charge_obostha, charge_station, charge_abar_na
    charge_abar_na = False
    charge_obostha = None
    charge_station = None


def charge_key(key):
    # feature 2: E = haate charge shuru / bondho (charging zone-e thamle emnitei shuru hoy)
    if key in (b'e', b'E'):
        if charge_obostha is None:
            charge_shuru()
        else:
            charge_thamao()
        return True
    return False


# ##############################################################################################
# FEATURE 3: Rickshaw Takeoff, Flight, and Landing                 [Md Asraful Islam Emon]
#   Shudhu 300 Feet (level 9)-e F chaple Fly Mode: tin chaka bhanj hoye bhitore jay, thruster
#   jole, rickshaw upore uthe; camera pichone sore niche-r traffic dekhay. Urar somoy
#   W = upore, S = niche, A/D = ghora. Abar F chaple niche neme landing, chaka khule jay.
# ##############################################################################################

URA_UCHU = 175.0             # takeoff-er por ei uchchotay thame (tar-er uchchotay! W diye upore uthte hobe)
URA_SORBOCHCHO = 320.0       # W chepe sorbochcho koto upore
URA_SORBONIMNO = 70.0        # S chepe akashe sorbonimno
URA_OTHA = 95.0              # W/S-e proti second-e koto othe/name
ura_obostha = None           # None, "uthche", "urche", "namche"
gari_z = 0.0                 # mati theke koto uchute
pakha = 0.0                  # pakha koto khula (0 - 1)


def ura_shuru():
    global ura_obostha
    if ura_obostha == "urche" or ura_obostha == "uthche":
        ura_obostha = "namche"
        khobor_dao("Landing...", 1.2)
        return
    if ura_obostha is not None or charge_obostha is not None:
        return
    if level != 9:
        khobor_dao("Fly Mode shudhu 300 Feet (Level 9)-e", 1.5)
        return
    if battery < 35:
        khobor_dao("Urte holo battery 35% lagbe", 1.5)
        return
    if gari_goti < 180:
        khobor_dao("Urte holo aro jore chalan (15 km/h+)", 1.5)
        return
    if ring_er_niche(gari_x, gari_y):
        khobor_dao("Ring-er niche theke ura jay na! Age underpass theke ber hon", 1.8)
        return
    ura_obostha = "uthche"
    khobor_dao("TAKEOFF! Tesla urche!", 1.8)


def ura_update(dt):
    global ura_obostha, gari_z, pakha
    if ura_obostha is None:
        pakha = max(0.0, pakha - dt * 1.5)
        return
    if ura_obostha == "uthche":
        pakha = min(1.0, pakha + dt * 1.6)
        if pakha > 0.5 and gari_z < URA_UCHU:
            gari_z = min(URA_UCHU, gari_z + 130 * dt)
        if gari_z >= URA_UCHU:
            ura_obostha = "urche"
    elif ura_obostha == "urche":
        if battery <= 8:
            ura_obostha = "namche"
            khobor_dao("Battery kom! Joruri landing", 1.8)
    elif ura_obostha == "namche":
        nimno = 0.0
        if level == 9 and j_dhal(gari_y) > 30 and math.hypot(gari_x, gari_y - J_Y) < J_RING[1] + 120:
            nimno = 70.0                       # ring-er upore: ring periye tarpor namo (ring fure na)
        gari_z = max(nimno, gari_z - 150 * dt)
        if gari_z < 60:
            pakha = max(0.0, pakha - dt * 1.2)
        if gari_z <= 0:
            ura_obostha = None
            if gari_goti > 330:
                dhakka_khelo(10, "Joreshore landing")
            else:
                khobor_dao("Shundor landing!", 1.2)


def ure_ache():
    return gari_z > 25


def pakha_aanko():
    # gari-r local-e (gari +y dike mukh kora): pakha + pichone jet + agun
    if pakha <= 0.01:
        return
    w = 70 * pakha
    box_shuru()
    for s in (-1, 1):
        box(s * (28 + w / 2), -4, 46, w, 34, 3, (0.82, 0.84, 0.88))
        box(s * (28 + w - 4), -4, 48, 8, 36, 4, (0.85, 0.12, 0.15))       # pakhar matha lal
        box(s * (28 + w * 0.5), -20, 46.5, w * 0.8, 3, 3.5, (0.10, 0.45, 0.85))
    box_shesh()
    for s in (-1, 1):
        mat_dhoro()
        sorao(s * 20, -50, 32)
        ghorao(90, 1, 0, 0)
        rong_dao(0.35, 0.35, 0.38)
        nol_aanko(6 * pakha, 7 * pakha, 14, 16, 1)
        mat_chharo()
        if ura_obostha in ("uthche", "urche"):
            lomba = 14 + random.uniform(0, 12)
            box(s * 20, -64 - lomba / 2, 32, 7, lomba, 7, (1.0, 0.55, 0.05), True)
            box(s * 20, -64 - lomba / 4, 32, 4, lomba / 2, 4, (1.0, 0.95, 0.4), True)


def agun_jibh(x, y, kon_x, kon_y, r, lomba, rong):
    # ekta agun-er jibh: nozzle theke niche-r dike chokha cone (gluCylinder, template-er)
    mat_dhoro()
    sorao(x, y, 0)
    ghorao(180 + kon_x, 1, 0, 0)
    ghorao(kon_y, 0, 1, 0)
    glColor3f(*rong)                       # agun: bikel/raate-o ujjol (tint chara)
    nol_aanko(r, 0.0, lomba, 8, 1)
    mat_chharo()


def agun_dhakka_aanko():
    # Rickshaw urle (feature 3) nicher dui nozzle theke rocket-er moto agun:
    # majhe sada-holud lomba jibh, chardike komola, baire lal chhoto jibh; protita frame-e kape.
    if ura_obostha not in ("uthche", "urche", "namche") or gari_z < 1:
        return
    jor = 1.0
    if ura_obostha == "uthche":
        jor = 1.7                         # takeoff-e shobcheye jore
    elif ura_obostha == "namche":
        jor = 0.75
    t = time.time()
    for nx in (-15, 15):
        mat_dhoro()
        sorao(nx, 2, -4)
        # nozzle (kalo-dhusor chhoto nol)
        glColor3f(0.22, 0.22, 0.25)
        mat_dhoro()
        sorao(0, 0, -3)
        nol_aanko(9.0, 7.0, 6, 12, 1)
        mat_chharo()
        sorao(0, 0, -3)
        kap = 0.85 + 0.3 * random.random()
        L = 75 * jor * kap
        agun_jibh(0, 0, 0, 0, 6.5, L * 1.15, (1.0, 0.97, 0.80))                   # majh: sada-holud
        for i in range(4):
            a = i * 90 + t * 260
            dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
            agun_jibh(dx * 3.5, dy * 3.5, -dy * 9, dx * 9, 5.0,
                      L * (0.70 + 0.2 * math.sin(t * 23 + i)), (1.0, 0.55, 0.08))    # komola
        for i in range(5):
            a = i * 72 + 36 - t * 190
            dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
            agun_jibh(dx * 6.5, dy * 6.5, -dy * 20, dx * 20, 4.2,
                      L * (0.38 + 0.15 * math.sin(t * 31 + i * 2)), (0.92, 0.18, 0.05))   # baire lal
        # phuliki (ujjol chhoto kona) niche pore
        box_shuru()
        for i in range(3):
            fz = -(L * 0.6 + ((t * 300 + i * 37 + nx * 3) % (L * 0.9)))
            box(random.uniform(-10, 10), random.uniform(-10, 10), fz, 3.0, 3.0, 3.0, (1.0, 0.92, 0.45), True)
        box_shesh()
        mat_chharo()
    # takeoff / landing-er shomoy matir kache ele dhoa (dhusor box chhoriye pore)
    if gari_z < 70 and ura_obostha in ("uthche", "namche"):
        nich = -(CHAKA_BASHARDHO + gari_z / GARI_MAP)       # local-e mati koto niche
        box_shuru()
        for i in range(7):
            a = math.radians(i * 51 + t * 40)
            dur = 26 + (t * 60 + i * 13) % 30
            sz = 10 + (dur - 26) * 0.6
            g = 0.55 + 0.05 * (i % 3)
            box(math.cos(a) * dur, math.sin(a) * dur, nich + sz / 2, sz, sz, sz * 0.7, (g, g, g * 1.02), True)
        box_shesh()


def ura_chhaya_aanko():
    # urle matite gol chhaya (uchute gele choto)
    if gari_z <= 2:
        return
    r = 40 * max(0.4, 1 - gari_z / 400.0)
    aanka_shuru(GL_QUADS)
    cx = gari_x + gari_z * 0.15
    z = 1.9
    if level == 9:
        d = math.hypot(cx, gari_y - J_Y)
        if J_RING[0] - 10 < d < J_RING[1] + 10 and j_dhal(gari_y) > 60:
            z = 13.5                                   # ring-er chhader upor chhaya
        else:
            z = 1.9 + j_niche(cx, gari_y)               # underpass-er tol-e chhaya
    gol_chhaya(cx, gari_y, r, z, rong_gun(GRAM_MATI if level == 1 else PITCH_RONG, 0.5))
    aanka_shesh()


def ura_shuru_level():
    # notun elakay: mati-te, chaka khola
    global ura_obostha, gari_z, pakha
    ura_obostha = None
    gari_z = 0.0
    pakha = 0.0


def ura_key(key):
    # feature 3: F = ura / abar F = landing
    if key in (b'f', b'F'):
        ura_shuru()
        return True
    return False


# ##############################################################################################
# FEATURE 4: Moving Traffic and Wrong-Way Rickshaws                [Shuvo Datta]
#   Car, bus, truck, pickup, motorcycle, CNG nijer lane-e thik dike chole; chaka ghore; samner gari
#   thamle brake kore. Mirpur-e bam dik theke ulta dike battery rickshaw ase.
#   Bus/truck/pickup-e dhakka = Game Over; choto gari-te dhakka = oi gari bhange. Gramer rastay (divider nei) dui dikei gari chole.
#   Protita gari: dict(dhoron, lane, lokkho, y, goti, rong, thama, dhakka_baki, sotorko);
#   goti > 0 = amar dike (+Y), goti < 0 = ulta dike (amar dike ashche).
# ##############################################################################################

# Protita gari: dict(dhoron, lane, lokkho (jei lane-e jete chay), y, goti, rong, thama, dhakka_baki, sotorko)
#   goti > 0 hole +Y dike (amar sathe ek dike), goti < 0 hole ulta dike (amar dike ashche)
#   lane = rastar majh theke x-er offset (level 1-e aka-baka rasta, tai offset)
# (chora x, lomba y) - dhakka mapar jonno
TRAFFIC_MAP = {"rickshaw": (30, 70), "auto": (48, 86), "van": (34, 80), "cng": (36, 64),
               "car": (46, 90), "bus": (60, 210), "truck": (62, 170), "bike": (16, 40),
               "pickup": (44, 100)}
# Bus, truck, pickup-er sathe dhakka dile amar rickshaw-i shesh (Game Over).
# Baki choto gari (car, rickshaw, CNG, bike, van) dhakka khele oi gari-i bhenge pore thake.
BORO_GARI = ("bus", "truck", "pickup")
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
        return 30 if lane < 0 else -32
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
        # gramer chora rasta (divider nei), dui dikei gari: bam dike (-85) amar dike-r lane,
        # dan dike (+85) odik theke asha lane. Amar lane diye keu ulta ase na (spec: shudhu
        # Mirpur ar Badda-r U-loop ramp-e ulta auto).
        if r < 0.45:
            d = (random.choice(["rickshaw", "rickshaw", "van", "cng", "bike", "car", "pickup"]), 85 + random.uniform(-12, 12),
                 -random.uniform(90, 160))
        else:
            d = (random.choice(["rickshaw", "rickshaw", "van", "cng", "bike"]), -85 + random.uniform(-10, 10),
                 random.uniform(60, 110))
    else:
        n_lane = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
        majh = [DIVIDER + (HALF - DIVIDER) * (i + 0.5) / n_lane for i in range(n_lane)]
        bam_lane = tuple(-m for m in majh)               # amar dike-r lane gula
        dan_lane = tuple(majh)                           # odik theke asha lane (divider-er opare)
        # Amar dike-r lane diye ulta asha battery auto shudhu Mirpur-e (level 4) ar Badda-r
        # U-loop ramp-er kache (level 7), spec doc-er moto. Baki kothao keu ulta ase na.
        ulta_p = 0.0
        ny = gari_y + 1600
        if level == 4:
            ulta_p = ulta_bhag * 0.55
        elif level == 7 and U_SHURU - 300 < ny < U_SHESH + 300:
            ulta_p = ulta_bhag * 0.55
        if r < ulta_p:
            # Badda-y ramp-er pash diye (divider-er gaye-r lane) name ase
            lx = bam_lane[0] if level == 7 else random.choice(bam_lane)
            d = ("auto", lx + random.uniform(-10, 10), -random.uniform(80, 130))
        elif r < ulta_p + 0.20:
            d = (random.choice(["car", "bus", "cng", "truck", "bike", "pickup"]), random.choice(dan_lane), -random.uniform(180, 260))
        else:
            d = (random.choice(["car", "car", "cng", "bus", "rickshaw", "truck", "bike", "pickup"]), random.choice(bam_lane),
                 random.uniform(90, 200))
    dhoron, lane, goti = d
    if dhoron in ("rickshaw", "auto") and goti > 0:
        goti = min(goti, 110.0)
    if samne:
        # aanka-r shimana (DEKHA)-r opare jonmay, tai chokher samne hothat udoy hoy na
        y = gari_y + random.uniform(min(DEKHA + 40, 1950), 2050)
    else:
        y = gari_y - random.uniform(380, 450)
    return {"dhoron": dhoron, "lane": lane, "lokkho": lane, "y": y, "goti": goti,
            "rong": random.choice(rongin), "thama": 0.0, "dhakka_baki": 0.0, "sotorko": False}


def traffic_jayga_ache(t, notun_lane):
    # t gari notun_lane-e sorle onno kono garir gaye lagbe na to?
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    for o in traffic:
        if o is t:
            continue
        oc, ol = TRAFFIC_MAP[o["dhoron"]]
        if abs(o["y"] - t["y"]) < (lomba + ol) / 2 + 8:
            fak = (chora + oc) / 2 + 3
            if abs(o["lane"] - notun_lane) < fak and abs(o["lane"] - notun_lane) < abs(o["lane"] - t["lane"]) + 0.01:
                return False
    return True


def TRAFFIC_SHONKHA():
    # rastay ek sathe koyta gari (khelar moto halka: gram-e 4, Purbachal-e 12)
    return 3 + level + min(4, 2 * (din - 1))      # protita notun din-e ektu beshi (sorbochcho +4)


def traffic_shuru():
    # level shuru-te rastay kichu gari bichiye dao
    global traffic, traffic_level
    traffic = []
    traffic_level = level
    n = TRAFFIC_SHONKHA()
    for i in range(n):
        t = traffic_notun()
        t["y"] = gari_y + 450 + i * (1450.0 / n) + random.uniform(-40, 40)
        traffic.append(t)


def traffic_update(dt):
    global gari_goti, gari_y
    if traffic_level != level or not traffic:
        traffic_shuru()
    n = TRAFFIC_SHONKHA()
    if level == 7:
        uloop_jan_update(dt)
    for t in traffic:
        if "ramp_s" in t:
            uloop_jan_chalao(t, dt)          # U-loop-er ramp diye namche (amar nagal-er baire)
            continue
        if t["thama"] > 0:
            t["thama"] -= dt
        else:
            goti = t["goti"]
            # same lane-e samne dhir gari thakle tar pichone thamo (gadagadi na kore)
            if goti > 0:
                for o in traffic:
                    # (ulta dike asha gari samne porle o thame: goti 0)
                    if o is not t and abs(o["lane"] - t["lane"]) < (TRAFFIC_MAP[t["dhoron"]][0] + TRAFFIC_MAP[o["dhoron"]][0]) / 2 + 4 \
                            and 0 < o["y"] - t["y"] < (TRAFFIC_MAP[t["dhoron"]][1] + TRAFFIC_MAP[o["dhoron"]][1]) / 2 + 70:
                        goti = min(goti, max(0.0, o.get("ekhon", o["goti"])))
                        if o.get("bhanga") and abs(t["lokkho"] - t["lane"]) < 1 and level >= 2:
                            # samne bhanga gari pore ache: pasher lane diye ghure jay
                            t["lokkho"] = traffic_onno_lane(t["lokkho"])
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
                        t["lokkho"] = 125 if t["lane"] >= 0 else -125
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
            if goti != 0:
                # samne speed breaker thakle aste (asol chalok-er moto)
                for by in speed_breaker_gulo():
                    if 0 < (by - t["y"]) * (1 if goti > 0 else -1) < 110:
                        goti = (1 if goti > 0 else -1) * min(abs(goti), max(55.0, abs(goti) * 0.45))
                        break
            t["y"] += goti * dt
            t["ekhon"] = goti
            # jot (jam) chhutano: onekkhon atke thaka gari amar theke dure thakle
            # pash-er goli diye beriye jay (rasta theke shoriye dei)
            t["atke"] = t.get("atke", 0.0) + dt if goti == 0 else 0.0
            dy_ami = t["y"] - gari_y
            if t["atke"] > (3.0 if t["goti"] < 0 else 10.0) and (dy_ami > 1800 or dy_ami < -600):
                t["bad"] = True
            # lane bodlale ghure ghure dhire sore (cholte cholte; theme thakle prai sore na),
            # ar pasher lane-e onno gari thakle sore na (ekta arekta-r bhitore dhuke jay na)
            pash_v = 0.0
            if abs(t["lane"] - t["lokkho"]) > 0.5:
                gati = min(80.0, 12.0 + abs(goti) * 0.35)
                dik_l = 1.0 if t["lokkho"] > t["lane"] else -1.0
                notun = t["lane"] + dik_l * min(gati * dt, abs(t["lokkho"] - t["lane"]))
                if traffic_jayga_ache(t, notun):
                    pash_v = (notun - t["lane"]) / dt if dt > 0 else 0.0
                    t["lane"] = notun
            t["pash_v"] = t.get("pash_v", 0.0) + (pash_v - t.get("pash_v", 0.0)) * min(1.0, 8 * dt)
        t["dhakka_baki"] = max(0.0, t["dhakka_baki"] - dt)

        # ulta dike rickshaw amar lane-e ashle sotorko kore dao (ekbar)
        if t["dhoron"] in BORO_GARI and not t["sotorko"] and 0 < t["y"] - gari_y < 500 \
                and pasher_durotto(t) < 70:
            t["sotorko"] = True
            khobor_dao("Samne %s! Dhakka dile khela shesh" % t["dhoron"], 1.8)
        if t["goti"] < 0 and not t["sotorko"] and 0 < t["y"] - gari_y < 600 \
                and pasher_durotto(t) < 60:
            t["sotorko"] = True
            khobor_dao("Shabdhan! Ulta dike " + ("battery rickshaw" if t["dhoron"] == "auto" else t["dhoron"]) + " ashche", 1.8)

        # dhakka mapa (dui chaarkona mile gele)
        chora, lomba = TRAFFIC_MAP[t["dhoron"]]
        if bondho_traffic(t, dt) == "bad":
            t["bad"] = True
        if t["dhakka_baki"] <= 0 and not ure_ache() and ulta_baki <= 0 and pasher_durotto(t) < GARI_ADH_CHORA + chora / 2 - 4 \
                and abs(t["y"] - (gari_y + 4)) < GARI_ADH_LOMBA + lomba / 2 - 6:
            t["dhakka_baki"] = 2.0
            nam = {"rickshaw": "Rickshaw", "auto": "Battery rickshaw", "van": "Van", "cng": "CNG", "car": "Private car",
                   "bus": "Bus", "truck": "Truck", "pickup": "Pickup", "bike": "Motorcycle"}[t["dhoron"]]
            if t["dhoron"] in BORO_GARI and auto_chalano:
                # cheat chalu: boro garir dhakkao kichu kore na, shudhu pichone thele dey
                khobor_dao("Cheat: %s-er dhakka, kichu holo na!" % nam, 1.2)
            elif t["dhoron"] in BORO_GARI:
                # bus / truck / pickup-er sathe dhakka: amar rickshaw dhongsho (ulte jay), Game Over
                t["thama"] = 1.2
                truck_dhakka(nam)
                return
            elif not t.get("bhanga"):
                # choto gari: oi gari bhenge jay, amar rickshaw-er kichu hoy na (khotipuron dite hoy)
                ami_ulta = abs(gari_dik) > 90 or (level == 1 and gari_x > rasta_kendro(gari_y)) \
                    or (khola_rasta() and gari_x > 0)
                gari_bhengo(t, nam, ami_ulta)
                if t["dhoron"] == "bike":
                    bhasao("EKTU LAGSE, TATE KI HOISE?", traffic_x(t), t["y"] - 20, 60, 2.2,
                           (1.0, 0.92, 0.25), 1.5)
            # dhakka lagle amar goti kome, ektu pichone thele dey
            gari_goti *= 0.25
            if t["y"] > gari_y:
                gari_y = min(gari_y - 14, t["y"] - lomba / 2 - GARI_ADH_LOMBA - 2)
            else:
                gari_y = max(gari_y + 14, t["y"] + lomba / 2 + GARI_ADH_LOMBA + 2)
        elif not ure_ache() and pasher_durotto(t) < GARI_ADH_CHORA + chora / 2 - 4 \
                and abs(t["y"] - (gari_y + 4)) < GARI_ADH_LOMBA + lomba / 2 - 6:
            # dhakka-r porer 2 second-eo gari-r bhitore dhuka jay na: shudhu thele baire rakhi
            if t["y"] > gari_y:
                gari_y = t["y"] - lomba / 2 - GARI_ADH_LOMBA - 2
                gari_goti = min(gari_goti, max(0.0, t.get("ekhon", t["goti"])))
            else:
                gari_y = t["y"] + lomba / 2 + GARI_ADH_LOMBA + 2

    # dure chole gele bad, notun banao (samne ba pichone)
    # (gate periye jaoa gari-o kichudur dekha jay, tai gate-er onek pore giye shorai: hothat gayeb na)
    traffic[:] = [t for t in traffic if min(gari_y - 480, cam_y - 300) < t["y"] < gari_y + 2100
                  and (t["y"] < GATE_Y + 100 or t["y"] - gari_y < DEKHA)
                  and not t.get("bad")]
    while len(traffic) < n:
        t = traffic_notun()
        if t["y"] > GATE_Y - 60:
            break
        traffic.append(t)


# ---- Bhasha lekha: 3D-te upore bhese otha lekha (bike-e dhakka, charge ...) ----
bhasa_lekha = []          # dict(text, x, y, z, baki, mot, rong, pixel)
chalok_kotha = None       # (line1, line2, baki): rickshawala-r mather upore kothar bubble
CHALOK_BULI = [("TORE MAIRA AMI GHUMAMU,", "AMAR GHUM HOY NA!"),
               ("AMI TANTESI,", "DEKHTESEN NA?")]
chalok_ager_buli = -1
chalok_deri = 0.0         # >0 hole etokkhon pore rickshawala jobab dey (age pothchari bole)
masud_gona = 0            # ei khelay koto bar pothchari-ke dhakka (bijor: "BHALO HOYE JAO", jor: "AR BHALO HOILA NA")
ai_bola_y = set()         # Gulshan-e kon kon "AI CAMERA" signal par hoye rickshawala kotha bolse
ai_bola_baki = False      # bola baki (onno bubble cholle opekkha kore)
ai_ager_y = 0.0
MASUD_BULI = [("BHALO HOYE JAO", "MASUD!"), ("MASUD, TUMI AR", "BHALO HOILA NA!")]


def chalok_bolo():
    # manush-ke dhakka dile rickshawala ulta jhari dey (por por eki kotha na)
    global chalok_kotha, chalok_ager_buli
    i = random.choice([k for k in range(len(CHALOK_BULI)) if k != chalok_ager_buli])
    chalok_ager_buli = i
    chalok_kotha = (CHALOK_BULI[i][0], CHALOK_BULI[i][1], 2.8)


def bhasao(text, x, y, z, somoy=2.0, rong=(1.0, 0.95, 0.2), pixel=1.6):
    bhasa_lekha.append({"text": text, "x": x, "y": y, "z": z, "baki": somoy, "mot": somoy,
                        "rong": rong, "pixel": pixel})


def bhasa_update(dt):
    global chalok_kotha, chalok_deri, ai_bola_baki, ai_ager_y
    if level == 6 and obostha == "khela":
        # "AI CAMERA CHOLCHE" board-er niche diye gele ekbar-i: rickshawala-r tachchhillo
        for sg in signals:
            if ai_ager_y < sg[0] <= gari_y and sg[0] not in ai_bola_y:
                ai_bola_y.add(sg[0])
                ai_bola_baki = True
        if ai_bola_baki and chalok_kotha is None and chalok_deri <= 0:
            ai_bola_baki = False
            chalok_kotha = ("AI CAMERA CHOLCHE TATE KI,", "AMAR TO LICENSE-I NAI!", 2.8)
    ai_ager_y = gari_y
    if chalok_deri > 0:
        chalok_deri -= dt
        if chalok_deri <= 0:
            chalok_bolo()                    # pothchari-r kothar por rickshawala-r jobab
    if chalok_kotha is not None:
        chalok_kotha = (chalok_kotha[0], chalok_kotha[1], chalok_kotha[2] - dt)
        if chalok_kotha[2] <= 0:
            chalok_kotha = None
    for b in bhasa_lekha:
        b["baki"] -= dt
    bhasa_lekha[:] = [b for b in bhasa_lekha if b["baki"] > 0]


def bhasa_aanko():
    # lekha upore uthe, ektu dole, shesher dike chhoto hoye mile jay (blending chara "fade")
    if chalok_kotha is not None and obostha != "shuru":
        kotha_bubble(gari_x - 10, gari_y - 6, 92 + gari_z, chalok_kotha[0], chalok_kotha[1])
    if not bhasa_lekha:
        return
    t = time.time()
    aanka_shuru(GL_QUADS)
    for b in bhasa_lekha:
        f = 1.0 - b["baki"] / b["mot"]                       # 0 -> 1
        z = b["z"] + 70 * f
        px = b["pixel"] * (1.0 if f < 0.75 else max(0.2, 1.0 - (f - 0.75) * 3.2))
        x = b["x"] + math.sin(t * 3 + b["y"]) * 4
        w = len(b["text"]) * 6 * px
        # pichone kalo patti (pora sohoj)
        glColor3f(0.08, 0.08, 0.10)
        bindu(x - w / 2 - 4, b["y"] + 0.5, z - 3); bindu(x + w / 2 + 4, b["y"] + 0.5, z - 3)
        bindu(x + w / 2 + 4, b["y"] + 0.5, z + 7 * px + 3); bindu(x - w / 2 - 4, b["y"] + 0.5, z + 7 * px + 3)
        r, g, bb = b["rong"]
        jhilik = 0.82 + 0.18 * math.sin(t * 9)
        lekha_3d(b["text"], x, b["y"], z, px, (min(1.0, r * jhilik + 0.1), g * jhilik, bb * jhilik))
    aanka_shesh()


def gari_bhengo(t, nam, ami_ulta):
    # dhakka khaoa choto gari bhenge rastay pore thake (ar chole na), dhoa ber hoy.
    # Amar rickshaw-o ektu chot khay (Lifespan 5% kome); oi garir khoti Jatiyo khoti-te jog hoy.
    global khoti, kapuni_baki, lifespan
    t["bhanga"] = True
    t["thama"] = 1e9
    t["ekhon"] = 0.0
    t["bh_kon"] = random.uniform(18, 35) * random.choice([-1, 1])     # ghure bekiye thake
    t["bh_hel"] = random.uniform(8, 14) * random.choice([-1, 1])      # ek pashe hele pore
    t["rong"] = rong_gun(t["rong"], 0.65)                             # dhulomakha, kalche
    khotir_taka = 300 if t["dhoron"] == "car" else 150
    if ami_ulta:
        khotir_taka *= 2                     # ulta dike chalate giye bhanle khoti dui gun
    khoti += khotir_taka
    kapuni_baki = 0.35
    if not auto_chalano:
        lifespan = max(0.0, lifespan - 5.0)
        if lifespan <= 0:
            khela_shesh("Lifespan shesh (onek gari-te dhakka)")
    khobor_dao("%s bhenge gelo!%s  Jatiyo khoti +%d, Lifespan -5%%" % (nam, " (ulta dike!)" if ami_ulta else "", khotir_taka), 2.2)
    jatri_kosto()


def bhanga_aanko(t, x, y):
    # bhanga garir pashe tukra (kach/plastic) ar upore dhoa
    global bostu_y
    bostu_y = y
    mat_dhoro()
    sorao(x, y, 0)
    box_shuru()
    random.seed(int(abs(y)) % 9973)
    for i in range(5):
        dx = random.uniform(-45, 45)
        dy = random.uniform(-50, 50)
        box(dx, dy, 1.5, random.uniform(4, 9), random.uniform(4, 9), 2,
            (0.55, 0.75, 0.85) if i % 2 else rong_gun(t["rong"], 0.8))
    random.seed()
    for i in range(3):
        f = (time.time() * 0.5 + i / 3.0) % 1.0
        k = 0.12 + 0.30 * f
        box(f * 18 - 6, 10 + f * 10, 40 + f * 110, 12 + f * 22, 12 + f * 22, 12 + f * 22, (k, k, k), True)
    box_shesh()
    mat_chharo()
    bostu_y = None


traffic_cholo = 0.0      # ekhon je gari aanka hocche se koto dur cholche (chaka ghorate)


def traffic_chaka(x, y, z=6, w=4, r=12):
    # sohoj chaka: kalo choto box (onek gari, tai quadric na). Baire-r dike rupali hub ar
    # dui ta bolt chaka-r sathe ghure, tai gari chollei chaka ghurte dekha jay (feature 4).
    global lagano
    box(x, y, z, w, r, r, (0.08, 0.08, 0.08))
    if bostu_y is not None and abs(bostu_y - gari_y) > 450:
        return                                       # dure: hub/bolt dekha jay na
    lagano = True                                    # hub/bolt chaka-r gaye: chaka-r thik pore aanka
    kon = -traffic_cholo / (r * 0.5)                 # gorie chola: dur / radius = kon (radian)
    dy, dz = math.cos(kon) * r * 0.30, math.sin(kon) * r * 0.30
    for pash in (1, -1):
        # shudhu camera-r dike-r pash (ulto pasher hub chaka-r bhitor diye dekha jabe na)
        if (pash > 0 and loc_cam[0] <= x + w / 2) or (pash < 0 and loc_cam[0] >= x - w / 2):
            continue
        bx = x + pash * (w / 2 + 0.3)
        box(bx, y, z, 0.6, r * 0.34, r * 0.34, (0.62, 0.63, 0.66))              # hub
        box(bx + pash * 0.3, y + dy, z + dz, 0.6, r * 0.16, r * 0.16, (0.90, 0.90, 0.92))  # bolt
        box(bx + pash * 0.3, y - dy, z - dz, 0.6, r * 0.16, r * 0.16, (0.90, 0.90, 0.92))
    lagano = False


def bus_lekha(text, cy, z, px, rong=(0.97, 0.97, 0.95)):
    # bus-er dui pashe lekha: dan pash shoja; bam pash-e 180 ghuriye (ulto akkhor na hoy)
    lekha_pashe(text, 30.8, cy, z, px, rong)
    box_shesh()
    mat_dhoro()
    ghorao(180, 0, 0, 1)
    box_shuru()
    lekha_pashe(text, 30.8, -cy, z, px, rong)
    box_shesh()
    mat_chharo()
    box_shuru()


def traffic_ek_aanko(t):
    global bostu_y, traffic_cholo
    x = traffic_x(t)
    y = t["y"]
    traffic_cholo = y if t["goti"] >= 0 else -y     # nijer samner dike koto dur elo
    if level == 1:
        k1 = rasta_kendro(y - 10)
        k2 = rasta_kendro(y + 10)
        kon = -math.degrees(math.atan2(k2 - k1, 20))
    else:
        kon = 0.0
    if t["goti"] < 0:
        kon += 180
    # lane bodlanor somoy gari nak ghuriye sore (sojasuji pashe "slide" kore na)
    pv = t.get("pash_v", 0.0)
    if abs(pv) > 1:
        bak = math.degrees(math.atan2(pv, max(abs(t.get("ekhon", t["goti"])), 40.0)))
        kon -= max(-30.0, min(30.0, bak)) * (1 if t["goti"] >= 0 else -1)
    rong = t["rong"]
    bostu_y = y            # dhuli()-te asol y lagbe (local y na)
    if t.get("ramp_kon") is not None:
        kon = t["ramp_kon"]                  # U-loop-er ramp-er bak dhore mukh
    mat_dhoro()
    sorao(x, y, t.get("z", 0.0))
    ghorao(kon, 0, 0, 1)
    if t.get("ramp_hel"):
        ghorao(t["ramp_hel"], 1, 0, 0)       # dhal-e nak niche
    if t.get("bhanga"):
        ghorao(t["bh_kon"], 0, 0, 1)
        ghorao(t["bh_hel"], 0, 1, 0)
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    if t["dhoron"] == "bus" and "rup" not in t:
        # shohore BRTC-r lal dotola bus ar mohilader pink bus-o chole
        t["rup"] = random.choice(["sadharon", "sadharon", "dotola", "pink"]) if level >= 3 else "sadharon"
        # BRAC University-r chhatro bus: Badda/Progoti Soroni-te (7, 8) beshi, onno shohore majhe majhe
        if random.random() < (0.5 if level in (7, 8) else (0.12 if level >= 3 else 0.0)):
            t["rup"] = "brac"
            t["rong"] = rong = (0.90, 0.91, 0.92)
        if t["rup"] == "dotola":
            t["rong"] = rong = (0.78, 0.08, 0.08)
        elif t["rup"] == "pink":
            t["rong"] = rong = (0.93, 0.42, 0.66)
    if y - gari_y > 750:
        # dure: shudhu ekta rongin box (kom GL command, dhir PC-teo taratari)
        uchu = {"bus": 80, "truck": 80, "car": 34, "cng": 46, "bike": 40, "auto": 80, "pickup": 50}.get(t["dhoron"], 60)
        if t.get("rup") == "dotola":
            uchu = 150
        box(0, 0, uchu / 2, chora, lomba, uchu, rong)
        mat_chharo()
        bostu_y = None
        return
    # matite chhaya
    quad_aanko(-chora / 2 + 3, -lomba / 2, chora / 2 + 8, lomba / 2, 1.7,
               rong_gun(GRAM_MATI if level == 1 else PITCH_RONG, 0.6))
    if raat() and y - gari_y < 700 and not t.get("bhanga"):
        # raate samner headlight rastay holdete alo fele (tint chara)
        glColor3f(0.40, 0.38, 0.26)
        aanka_shuru(GL_QUADS)
        f = lomba / 2
        bindu(-chora / 2 + 4, f + 4, 1.9); bindu(chora / 2 - 4, f + 4, 1.9)
        bindu(chora / 2 + 40, f + 230, 1.9); bindu(-chora / 2 - 40, f + 230, 1.9)
        aanka_shesh()
    box_shuru()
    d = t["dhoron"]
    if d == "auto":
        # battery rickshaw (easy-bike): amar gari-r moto holud-lal, samne chalok + jolanto headlight
        traffic_chaka(-22, -24, 11, 2.5, 22)
        traffic_chaka(22, -24, 11, 2.5, 22)
        traffic_chaka(0, 34, 11, 2.5, 22)
        box(0, -8, 5, 40, 70, 5, (0.15, 0.15, 0.17))               # chassis
        box(0, -18, 24, 44, 44, 30, rong)                          # jatri-r box (rongin)
        box(-22.5, -18, 24, 1, 36, 18, (0.85, 0.15, 0.15))
        box(22.5, -18, 24, 1, 36, 18, (0.85, 0.15, 0.15))
        box(0, -10, 42, 40, 22, 5, (0.25, 0.45, 0.85))             # nil seat
        box(0, 22, 36, 14, 10, 20, (0.95, 0.95, 0.90))             # chalok-er genji
        box(0, 22, 24, 14, 10, 8, (0.20, 0.55, 0.30))              # lungi
        box(0, 22, 52, 10, 10, 10, (0.55, 0.36, 0.22))             # matha
        box(0, 32, 44, 26, 3, 3, (0.15, 0.15, 0.15))               # handle
        for sx in (-21, 21):
            box(sx, -38, 52, 2.5, 2.5, 40, (0.2, 0.2, 0.22))       # chader khuti
            box(sx, 28, 50, 2.5, 2.5, 46, (0.2, 0.2, 0.22))
        box(0, 30, 54, 36, 1, 22, (0.70, 0.88, 0.95))              # samner kach
        box(0, -6, 74, 50, 70, 4, (0.85, 0.10, 0.12))              # lal chad
        jole = int(time.time() * 5 + t["y"]) % 2
        box(0, 40, 30, 10, 2, 8, (1.0, 1.0, 0.75) if jole else (0.75, 0.75, 0.55), True)   # headlight
        box(-14, 34, 70, 6, 2, 4, (1.0, 0.2, 0.2) if jole else (0.2, 1.0, 0.3), True)     # LED
        box(14, 34, 70, 6, 2, 4, (0.2, 0.5, 1.0) if jole else (1.0, 0.9, 0.1), True)
    elif d == "rickshaw":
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
    elif d == "bus" and t.get("rup") == "dotola":
        # BRTC dotola: lal, dui tolar janalar sari, majhe sada dag, samne dui tolar kach
        for (cx, cy) in ((-28, -70), (28, -70), (-28, 70), (28, 70)):
            traffic_chaka(cx, cy, 9, 5, 18)
        box(0, 0, 80, 60, 210, 140, rong)                        # shorir (uchu)
        box(0, 4, 58, 61, 180, 20, (0.18, 0.24, 0.30))            # nicher tola-r janala
        box(0, 0, 120, 61, 196, 22, (0.18, 0.24, 0.30))           # uporer tola-r janala
        box(0, 0, 92, 61.5, 208, 5, (0.96, 0.96, 0.94))           # sada dag
        box(0, 0, 151, 54, 200, 3, (0.70, 0.06, 0.06))            # chhad
        box(0, 105, 50, 52, 1.5, 32, (0.30, 0.42, 0.52))          # samner kach (niche)
        box(0, 105, 120, 52, 1.5, 22, (0.30, 0.42, 0.52))         # samner kach (upore)
        box(0, 105.5, 100, 40, 1.5, 8, (0.10, 0.10, 0.10))        # route board
        box(-18, 105.5, 22, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(18, 105.5, 22, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(-20, -105.5, 22, 10, 1.5, 6, (0.95, 0.1, 0.1))
        box(20, -105.5, 22, 10, 1.5, 6, (0.95, 0.1, 0.1))
        if y - gari_y < 500:
            bus_lekha("BRTC", -20, 72, 1.6)
    elif d == "bus" and t.get("rup") == "brac":
        # BRAC University chhatro bus (asol chhobi dekhe): sada-rupali coaster bus, garo kach-er
        # lomba janala-r sari, niche patla garo nil dag, pashe garo nil akkhore "BRAC UNIVERSITY"
        nil = (0.12, 0.16, 0.42)
        for (cx, cy) in ((-28, -62), (28, -62), (-28, 66), (28, 66)):
            traffic_chaka(cx, cy, 9, 5, 18)
        box(0, 0, 42, 58, 196, 66, rong)                           # shorir
        box(0, 0, 61, 59, 176, 20, (0.16, 0.19, 0.24))             # garo kach-er janala
        box(0, 0, 14, 59.5, 192, 4, nil)                           # nicher nil dag
        box(0, 0, 76, 54, 186, 4, (0.97, 0.97, 0.98))              # chhad
        box(0, 98, 54, 50, 1.5, 28, (0.25, 0.32, 0.40))            # samner kach
        box(-18, 98.5, 22, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(18, 98.5, 22, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(-20, -98.5, 24, 10, 1.5, 6, (0.95, 0.1, 0.1))
        box(20, -98.5, 24, 10, 1.5, 6, (0.95, 0.1, 0.1))
        box(0, -98.5, 50, 40, 1.5, 10, nil)                        # pichone nil plate
        if y - gari_y < 500:
            bus_lekha("BRAC UNIVERSITY", -4, 27, 1.15, nil)
    elif d == "bus" and t.get("rup") == "pink":
        # BRTC mohila bus: golapi, sada dag, pashe "MOHILA BUS"
        for (cx, cy) in ((-28, -70), (28, -70), (-28, 70), (28, 70)):
            traffic_chaka(cx, cy, 9, 5, 18)
        box(0, 0, 44, 60, 210, 70, rong)
        box(0, 0, 58, 61, 190, 18, (0.25, 0.30, 0.40))            # janala
        box(0, 0, 44, 61.5, 206, 4, (0.97, 0.97, 0.97))           # sada dag
        box(0, 0, 80, 56, 200, 4, (0.85, 0.32, 0.55))             # chhad
        box(0, 105, 50, 52, 1.5, 30, (0.30, 0.42, 0.52))
        box(0, 105.5, 74, 40, 1.5, 7, (0.10, 0.10, 0.10))
        box(-18, 105.5, 22, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(18, 105.5, 22, 10, 1.5, 5, (1.0, 1.0, 0.8))
        box(-20, -105.5, 22, 10, 1.5, 6, (0.95, 0.1, 0.1))
        box(20, -105.5, 22, 10, 1.5, 6, (0.95, 0.1, 0.1))
        if y - gari_y < 500:
            bus_lekha("MOHILA BUS", -10, 28, 1.4)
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
    elif d == "pickup":
        # pickup: samne cabin, pichone khola dala-y bosta
        for (cx, cy) in ((-24, -32), (24, -32), (-24, 32), (24, 32)):
            traffic_chaka(cx, cy, 9, 5, 18)
        box(0, 0, 16, 44, 98, 12, rong_gun(rong, 0.8))              # nicher kathamo
        box(0, 28, 38, 42, 38, 32, rong)                            # cabin
        box(0, 47.5, 42, 36, 1.5, 16, (0.30, 0.42, 0.52))           # samner kach
        box(0, 9, 44, 36, 1.5, 14, (0.30, 0.42, 0.52))              # pichoner kach
        box(-20.5, -22, 30, 3, 52, 16, rong)                        # dala-r pash
        box(20.5, -22, 30, 3, 52, 16, rong)
        box(0, -47, 30, 44, 3, 16, rong)                            # dala-r pichon
        box(-8, -22, 30, 18, 28, 14, (0.62, 0.50, 0.30))            # bosta
        box(9, -30, 28, 16, 22, 12, (0.55, 0.45, 0.28))
        box(-14, -48, 30, 8, 1.5, 5, (0.95, 0.15, 0.10), True)     # pichoner batti
        box(14, -48, 30, 8, 1.5, 5, (0.95, 0.15, 0.10), True)
    elif d == "bike":
        traffic_chaka(0, -14, 7, 3, 14)
        traffic_chaka(0, 14, 7, 3, 14)
        box(0, 0, 16, 8, 30, 8, rong)                            # shorir
        box(0, 12, 26, 16, 2, 2, (0.15, 0.15, 0.15))             # handle
        box(0, -2, 34, 12, 8, 18, (0.25, 0.30, 0.55))             # chalok
        box(0, -2, 48, 10, 10, 10, (0.85, 0.15, 0.15))            # helmet
    box_shesh()
    mat_chharo()
    bostu_y = None


def traffic_aanko():
    if obostha == "shuru":
        return
    for t in traffic:
        if dekha_jay(t["y"], 1900, 350):           # (age camera-r samne porle gayeb hoto: ar na)
            nich = j_niche(traffic_x(t), t["y"])
            if nich < 0:
                mat_dhoro()
                sorao(0, 0, nich)                   # 300 Feet-er underpass-e neme jay
                traffic_ek_aanko(t)
                mat_chharo()
                continue
            traffic_ek_aanko(t)
            if t.get("bhanga") and t["y"] - gari_y < 900:
                bhanga_aanko(t, traffic_x(t), t["y"])


# ##############################################################################################
# FEATURE 5: Traffic Signal, Police Chase, and Battery Wire Cut   [Shuvo Datta]
#   Gulshan Traffic Zone board, tarpor signal. Lal batti-te stop line-er aage thamte hobe,
#   sabuj hole jete hobe. Lal-e line paar korle (ar Gulshan-e kichukkhon por por emnitei) lathi-hate
#   traffic police bashi bajiye pichone douray. Dane-bame kete 10 second tike thakle chere dey.
#   Dhore felle (Baper Rasta-r moto) rickshaw-er gaye jhule thake: A-D chepe dane-bame jhakale
#   hat fosko pore jay; 5 second-e na parle battery-r tar kete dey + cha-pani (charge shesh,
#   pedal mere dhire dhire charge point porjonto jete hoy).
# ##############################################################################################

# Shohorer level-e (2+) rastay signal. Lal batti-te stop line paar korle police tara kore.
# Police dhorte parle battery-r tar kete dey: cha-pani dite hoy, tarpor pedal mere cholte hoy.
# Gramer rastay (level 1) signal nei.
SIGNAL_SABUJ, SIGNAL_HOLUD, SIGNAL_LAL = 6.0, 1.5, 5.0
SIGNAL_CHOKRO = SIGNAL_SABUJ + SIGNAL_HOLUD + SIGNAL_LAL
POLICE_BESHI = 70.0          # police amar cheye eto beshi gotite douray: shoja chalale dhorbei
POLICE_PASH_GOTI = 35.0      # police pashe (x) eto taratari sorte pare: dane-bame katle dhorte pare na
POLICE_SOMOY = 10.0          # eto second dhorte na parle police chere dey (palano)
POLICE_BIRATI = (50.0, 70.0) # Gulshan traffic zone-e eto second por por police nije thekei tara kore
signals = []                 # [y, somoy (chokro-te kothay)]
signal_level = 0
signal_ager_y = 0.0
police = None                # dict(x, y, somoy) ba None
police_ghori = 20.0          # porer bar police tara korte aro koto second
gari_uthano = 0.0            # gari-ke koto uchute tule ache (ekhon sob somoy 0)


def signal_rong(s):
    # 0 = sabuj, 1 = holud, 2 = lal
    t = s[1] % SIGNAL_CHOKRO
    if t < SIGNAL_SABUJ:
        return 0
    if t < SIGNAL_SABUJ + SIGNAL_HOLUD:
        return 1
    return 2


def signal_shuru():
    global signals, signal_level, signal_ager_y, police, police_ghori
    signal_level = level
    signal_ager_y = gari_y
    police = None
    police_ghori = random.uniform(30.0, 40.0)
    signals = []
    if level >= 2:
        sy = [800, 1600, 2400, 3300][:min(4, level)]
        if level == 7:
            sy = [800]                       # U-loop-er kache signal nei
        if level == 3:
            sy = [1600, 2400]                # Uttara-y 800-te oborodh-er thelagari
        if level == 9:
            sy = [500, 3550]                 # 300 Feet: majhe underpass/roundabout, signal nei
        for y in sy:
            signals.append([float(y), random.uniform(0, SIGNAL_CHOKRO)])


def samner_signal(y, dur=150):
    # y-er samne dur-er moddhe lal/holud signal thakle tar stop line-er y, nahole None
    for s in signals:
        if 0 < s[0] - y < dur and signal_rong(s) != 0:
            return s[0]
    return None


POLICE_ULTANO_SOMOY = 5.0    # dhorar por eto second-e ultiye fele (jodi na jhakan)
POLICE_TAR_JORIMANA = 200    # tar kete dile cha-pani (taka)
police_pora = None           # hat fosko pore jaoa police: (x, y, koto second) ba None
POLICE_KATA_SOMOY = 2.2      # tar katar animation koto second
police_ferot = None          # tar kete police hete fire jacche: [x, y, koto second baki] ba None
tar_chhera = False           # battery-r tar kata (charge na dewa porjonto jhule thake)


def police_dhora_update(dt):
    # police rickshaw-er gaye dhore ultate chaiche. Dane-bame ghurale (A-D) jhakuni-te
    # "chhuta" bare; age 100 hole police pore jay, na hole "ultano" 100 hole tar kete dey.
    global police, police_pora, police_ghori, gari_goti, kapuni_baki, battery, taka, police_ferot, tar_chhera
    p = police
    if p.get("katche") is not None:
        # police rickshaw-er pichone bose battery-r tar katche: rickshaw thema, sparks
        p["katche"] += dt
        gari_goti = 0.0
        p["x"] = gari_x - 30
        p["y"] = gari_y - 30
        if int(p["katche"] * 5) % 2 == 0:
            kapuni_baki = max(kapuni_baki, 0.05)
        if p["katche"] >= POLICE_KATA_SOMOY:
            battery = 0.0
            tar_chhera = True
            taka -= POLICE_TAR_JORIMANA
            police_ferot = [p["x"], p["y"], 3.0]
            police = None
            police_ghori = max(police_ghori, 45.0)
            kapuni_baki = 0.4
            khobor_dao("Mama tar kete dilo! Charge shesh, %d taka cha-pani. Pedal mere charge point-e jan" % POLICE_TAR_JORIMANA, 3.5)
        return
    ghura = abs((gari_dik - p["dik_ager"] + 180) % 360 - 180)
    p["dik_ager"] = gari_dik
    p["chhuta"] += ghura * 0.3 + max(0.0, abs(gari_goti) - 60) * 0.04 * dt
    p["ultano"] += 100.0 / POLICE_ULTANO_SOMOY * dt
    gari_goti = max(-60.0, min(gari_goti, 120.0))          # police jhule ache: gari dhire chole
    p["x"] = gari_x - 26
    p["y"] = gari_y - 6
    if ghura > 1.5:
        kapuni_baki = max(kapuni_baki, 0.08)
    if p["chhuta"] >= 100:
        police_pora = (p["x"] - 20, p["y"], 4.0)
        police = None
        police_ghori = max(police_ghori, 40.0)
        kapuni_baki = 0.3
        khobor_dao("Jhakunite police-er hat fosko gelo! Rastay pore geche - palan!", 2.5)
    elif p["ultano"] >= 100 and not auto_chalano:
        # Baper Rasta-r moto: police neme battery-r tar kete dey + cha-pani (jorimana);
        # charge shesh, pedal mere dhire dhire charge point porjonto jete hobe
        p["katche"] = 0.0
        police_pora = None
        khobor_dao("Police: \"Lal batti bhangso? Tar kati!\"", 2.2)


def police_jhakuni(dik):
    # police/jonota dhore thakle dane <-> bame dik bodlale (A-D-A-D) protibar jhakuni: chhuta bare
    for d in (police if (police is not None and police.get("dhoreche")) else None, jonota_dhora):
        if d is not None and d.get("shesh_dik") != dik:
            d["shesh_dik"] = dik
            d["chhuta"] += 14.0


def police_dol():
    # police/jonota dhorle rickshaw ek pashe hele pore, dulte thake (rickshaw_aanko theke)
    d = police if (police is not None and police.get("dhoreche")) else jonota_dhora
    if d is None:
        return 0.0
    return -d["ultano"] * 0.22 + math.sin(time.time() * 9) * 3.0


def signal_update(dt):
    global signal_ager_y, police, police_ghori, police_pora, kapuni_baki, police_ferot, ai_flash_baki
    ai_flash_baki = max(0.0, ai_flash_baki - dt)
    if signal_level != level:
        signal_shuru()
    for s in signals:
        s[1] += dt
    # lal batti-te stop line paar korle police
    for s in signals:
        if signal_ager_y < s[0] <= gari_y:
            if signal_rong(s) == 2 and not ure_ache() and not auto_chalano:
                if level == 6:
                    ai_flash_baki = 0.45               # AI camera-r flash, tarpor police
                if police is None:
                    police = {"x": -DIVIDER - 40, "y": gari_y - 260, "somoy": 0.0}   # signal-er police-i douray
                    khobor_dao("Phuuurrrr! (bashi) Lal batti bhenggechen! Dane-bame kete palan!", 2.5)
                else:
                    police["somoy"] = 0.0
        elif 0 < s[0] - gari_y < 260 and signal_rong(s) == 2 and gari_goti > 60 and not ure_ache():
            khobor_dao("Lal batti! Thamun", 0.6)
    signal_ager_y = gari_y
    cross_update(dt)
    if police_pora is not None:
        police_pora = None if police_pora[2] <= dt else (police_pora[0], police_pora[1], police_pora[2] - dt)
    if police_ferot is not None:
        police_ferot[1] -= 70 * dt                     # hete pichone signal-er dike fire jay
        police_ferot[2] -= dt
        if police_ferot[2] <= 0:
            police_ferot = None

    # Gulshan traffic zone-e (level 6) kichukkhon por por traffic police nijei pichone lage
    if police is None and level == 6 and not auto_chalano and not ure_ache() and charge_obostha is None \
            and not jonota and ulta_baki <= 0 and gari_goti > 60 and gari_y < GATE_Y - 700:
        police_ghori -= dt
        if police_ghori <= 0:
            police_ghori = random.uniform(*POLICE_BIRATI) / din_kothin(0.25, 1.6)
            police = {"x": gari_x, "y": gari_y - 320, "somoy": 0.0}
            khobor_dao("Phuuurrrr! Traffic police tara korche! Dane-bame kete palan!", 2.5)

    if police is not None and police.get("dhoreche"):
        police_dhora_update(dt)
    elif police is not None:
        # police shoja pichone dourie amar cheye beshi gotite ase, kintu pashe (x) dhire sore.
        # Shoja chalale dhore fele; dane-bame kete gele dhorte pare na, somoy shesh hole chere dey.
        police["somoy"] += dt
        dy = gari_y - police["y"]
        dx = gari_x - police["x"]
        goti = max(abs(gari_goti) + POLICE_BESHI + min(40.0, 15.0 * (din - 1)), 260.0) if dy > 60 else abs(gari_goti)
        police["y"] = min(police["y"] + goti * dt, gari_y - 40)
        dhap = POLICE_PASH_GOTI * dt
        police["x"] += max(-dhap, min(dhap, dx))
        # thik pichone kichukkhon (1 s) lege thakte parle dhore fele; dane-bame katle hat fosko jay
        if abs(gari_y - police["y"]) < 95 and abs(gari_x - police["x"]) < 32 and not ure_ache():
            police["dhora"] = police.get("dhora", 0.0) + dt
        else:
            police["dhora"] = max(0.0, police.get("dhora", 0.0) - 1.5 * dt)
        if police["dhora"] > 1.5:
            # Baper Rasta-r moto: police rickshaw dhore ultate chay; dane-bame jhakale chere dey
            police["dhoreche"] = True
            police["ultano"] = 0.0
            police["chhuta"] = 0.0
            police["dik_ager"] = gari_dik
            kapuni_baki = 0.3
            khobor_dao("Police rickshaw dhoreche, ultate chaiche!", 1.0)
        elif police["somoy"] > POLICE_SOMOY:
            police = None
            khobor_dao("Dane-bame kete police-ke fanki dilen!", 2.0)


ai_flash_baki = 0.0       # Gulshan AI camera-r sada flash koto baki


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
    if level == 6:
        # Gulshan: batti-r upore nil board "AI CAMERA CHOLCHE", hat-e chhoto CCTV camera (lal batti jole-nebhe)
        bx = hat_x - dik * 6
        box(bx, y, 206, 178, 3, 24, (0.05, 0.22, 0.55))
        box(bx, y + 0.2, 206, 183, 2.6, 29, (0.92, 0.92, 0.92))            # sada kinara
        lekha_3d("AI CAMERA CHOLCHE", bx, y - 1.8, 200.0, 1.65, (1.0, 1.0, 1.0))
        # asol Dhaka-r AI traffic camera-r moto (DNCC Gulshan-1/2-er chhobi dekhe):
        #  * hat-er upore 2-ta sada "box" (ANPR) camera: sada gaa, upore chhauni (sunshield), kalo mukh,
        #    tar charpashe garo IR ring, lal REC batti; niche chhoto bracket - samner gari-r dike niche takano
        #  * futpath-e alada khuti: upore sada gol "dome" (PTZ) camera, tar upore arekta box camera,
        #    khuti-te nil-sada "AI" plate
        flash = ai_flash_baki > 0
        kache = y - gari_y < (400 if HALKA else 750)
        for cx in ((x + dik * 22, x + dik * 50) if kache else (x + dik * 45,)):
            ai_box_camera(cx, y, 168, flash)
        if kache:
            px = x - dik * 2
            py = y - 70
            box(px, py, 105, 5, 5, 210, (0.62, 0.63, 0.64))                     # camera-r khuti
            box(px + dik * 12, py, 208, 24, 4, 4, (0.62, 0.63, 0.64))           # hat
            box(px, py - 3, 120, 10, 1.2, 12, (0.05, 0.30, 0.70))               # nil "AI" plate
            box(px, py - 3.4, 120, 7, 1, 7, (0.95, 0.95, 0.95))
            dx = px + dik * 22
            box(dx, py, 202, 8, 8, 8, (0.93, 0.93, 0.92))                       # dome-er mathar gaa
            box(dx, py, 195, 13, 13, 6, (0.93, 0.93, 0.92))
            box(dx, py, 190, 11, 11, 4, (0.12, 0.13, 0.16))                     # kalo kacher dome
            box(dx, py, 187.5, 7, 7, 2, (0.12, 0.13, 0.16))
            ai_box_camera(px + dik * 4, py, 218, flash)                         # khuti-r mathay box camera


def ai_box_camera(cx, y, z, flash):
    # sada box camera (ANPR): gaa + chhauni + kalo mukh + IR ring + lal REC batti, niche bracket
    box(cx, y + 4, z + 5.5, 3, 3, 5, (0.55, 0.56, 0.58))                       # bracket
    box(cx, y, z, 8, 18, 7.5, (0.94, 0.94, 0.93))                              # gaa
    box(cx, y - 1, z + 4.6, 10, 21, 1.6, (0.86, 0.86, 0.85))                   # chhauni (samne beriye)
    box(cx, y - 9.2, z, 7, 0.8, 6.5, (0.20, 0.22, 0.25))                       # IR ring
    box(cx, y - 9.7, z, 4, 0.8, 4, (0.03, 0.03, 0.06))                         # lens
    if int(time.time() * 2 + cx) % 2 == 0:
        box(cx + 2.8, y - 9.9, z + 2.4, 1.2, 0.6, 1.2, (1.0, 0.1, 0.1), True)  # lal REC batti
    if flash:
        # lal batti bhangle camera "chobi tole": sada jhilik
        k = 10 + 50 * min(0.45, ai_flash_baki)
        box(cx, y - 11, z, k, 1, k, (1.0, 1.0, 1.0), True)
        box(cx, y - 11.5, z, k * 0.5, 1, k * 0.5, (1.0, 1.0, 0.85), True)


# chourastar ara-ari rastar gari: dict(x, y, dik, goti, rong, si, thama, dhakka_baki)
cross_gari = []
cross_level = 0


def cross_shuru():
    global cross_gari, cross_level
    cross_level = level
    cross_gari = []
    for (si, c) in enumerate(chourasta_gulo()):
        for (ly, dik) in ((c - 50, 1), (c + 50, -1)):
            for k in range(3):
                cross_gari.append({"x": random.uniform(-2400, 2400), "y": ly, "dik": dik,
                                   "goti": random.uniform(170, 230), "si": si, "thama": 0.0, "dhakka_baki": 0.0,
                                   "rong": random.choice([(0.85, 0.12, 0.15), (0.10, 0.45, 0.80), (0.95, 0.95, 0.95),
                                                          (0.15, 0.15, 0.17), (0.95, 0.70, 0.10)])})


def cross_update(dt):
    # amar lal batti hole ara-ari rastar gari chole; amar sabuj hole tara stop line-e dariye thake
    global gari_y, gari_goti
    if level != 6:
        return
    if cross_level != level or (not cross_gari and signals):
        cross_shuru()
    for g in cross_gari:
        g["dhakka_baki"] = max(0.0, g["dhakka_baki"] - dt)
        if g["thama"] > 0:
            g["thama"] -= dt
            continue
        lal = g["si"] < len(signals) and signal_rong(signals[g["si"]]) == 2
        notun = g["x"] + g["dik"] * g["goti"] * dt
        thamar_x = -g["dik"] * (FUTPATH_X + 60)          # amar rastar aager stop line
        samne = g["x"] + g["dik"] * 45
        if not lal and g["dik"] * (thamar_x - samne) >= 0 and g["dik"] * (thamar_x - (notun + g["dik"] * 45)) < 0:
            notun = thamar_x - g["dik"] * 45             # sabuj na: stop line-e dariye opekkha
        if abs(gari_y - g["y"]) < 23 + GARI_ADH_LOMBA + 25 and 0 < g["dik"] * (gari_x - g["x"]) < 45 + GARI_ADH_CHORA + 70:
            notun = g["x"]                               # chourastay amar gari ache: brake kore dariye thake
        for o in cross_gari:                             # samner garir pichone fak rakho
            if o is not g and o["y"] == g["y"] and 0 < g["dik"] * (o["x"] - g["x"]) < 120:
                notun = g["x"] if g["dik"] * (o["x"] - notun) < 110 else notun
        g["x"] = notun
        if g["x"] > 2600:
            g["x"] = -2600.0
        elif g["x"] < -2600:
            g["x"] = 2600.0
        # amar sathe dhakka (lal batti bhenge chourastay dhukle)
        if g["dhakka_baki"] <= 0 and not ure_ache() and abs(gari_y - g["y"]) < 23 + GARI_ADH_LOMBA \
                and abs(gari_x - g["x"]) < 45 + GARI_ADH_CHORA:
            g["dhakka_baki"] = 2.0
            g["thama"] = 1.5
            dhakka_khelo(20, "Chourastay ara-ari gari-r sathe dhakka", 300)
            gari_goti *= 0.2
            if gari_y < g["y"]:
                gari_y = g["y"] - 23 - GARI_ADH_LOMBA - 2


def cross_gari_aanko():
    global bostu_y
    for g in cross_gari:
        if not dekha_jay(g["y"], 1900, 300) or abs(g["x"] - gari_x) > 1800:
            continue
        bostu_y = g["y"]
        mat_dhoro()
        sorao(g["x"], g["y"], 0)
        ghorao(-90 * g["dik"], 0, 0, 1)                  # nak x-er dike
        box_shuru()
        if g["y"] - gari_y > LOD_DUR:
            box(0, 0, 18, 44, 90, 22, g["rong"])            # dure: shudhu shorir + chhad
            box(0, -4, 32, 38, 48, 14, rong_gun(g["rong"], 0.9))
            box_shesh()
            mat_chharo()
            continue
        for (cx, cy) in ((-20, -30), (20, -30), (-20, 30), (20, 30)):
            box(cx, cy, 8, 6, 16, 16, (0.08, 0.08, 0.08))
        box(0, 0, 16, 44, 90, 14, g["rong"])
        box(0, -4, 31, 38, 48, 16, rong_gun(g["rong"], 0.9))
        box(0, 21, 31, 34, 1.5, 12, (0.30, 0.42, 0.52))
        box(0, -28.5, 31, 34, 1.5, 12, (0.30, 0.42, 0.52))
        box(-14, 45.5, 16, 8, 1, 5, (1.0, 0.95, 0.7), True)
        box(14, 45.5, 16, 8, 1, 5, (1.0, 0.95, 0.7), True)
        box_shesh()
        mat_chharo()
    bostu_y = None


def signal_aanko():
    global bostu_y
    if level < 2:
        return
    cross_gari_aanko()
    for s in signals:
        y = s[0]
        if not dekha_jay(y, 1900, 300):
            continue
        # stop line + zebra crossing (rastar upor)
        aanka_shuru(GL_QUADS)
        quad_v(-HALF, y - 4, -DIVIDER, y, 1.6, (0.95, 0.95, 0.95))
        x = -HALF + 6
        while x < HALF - 10:
            if abs(x) > DIVIDER + 2:
                quad_v(x, y + 40, x + 12, y + 72, 1.6, (0.93, 0.93, 0.90))
            x += 22
        aanka_shesh()
        box_shuru()
        signal_khuti(-HALF - 30, y, s, 1)
        box(-DIVIDER - 40, y + 25, 3, 34, 34, 6, (0.95, 0.95, 0.95))     # police-er chhoto bedi
        box_shesh()
        # signal-e dariye thaka traffic police (lal hole hat tule "thamun")
        if police is None or abs(police["y"] - y) > 600:
            traffic_police_aanko(-DIVIDER - 40, y + 25, 180, False, signal_rong(s) == 2)
    if police is not None:
        police_aanko()
    if police_ferot is not None:
        traffic_police_aanko(police_ferot[0], police_ferot[1], 180, True)
    if tar_chhera and battery < 20:
        chhera_tar_rickshaw_aanko()
    if police_pora is not None and dekha_jay(police_pora[1], 1500, 500):
        # hat fosko pore jaoa police rastay shuye ache
        px, py = police_pora[0], police_pora[1]
        mat_dhoro()
        sorao(px, py, 4)
        ghorao(90, 0, 1, 0)
        sorao(-px, -py, 0)
        traffic_police_aanko(px, py, 0, False)
        mat_chharo()


def traffic_police_aanko(x, y, kon, dourache, thamao_hat=False):
    # Dhaka-r traffic police (DMP notun dress): halka jolpai (olive) shirt, khaki pant,
    # kalo juta, upore jhilmile sobuj-holud reflective jacket (rupali patti), sada gloves,
    # garo nil cap (samne sonali badge), mukhe bashi. dourache=True hole hat-pa dole.
    t = time.time()
    dol = math.sin(t * 12) * 32 if dourache else 0.0
    if not dourache and y - gari_y > LOD_DUR:
        # dure: pa, jacket, matha-cap - tin box (dekhte eki rong)
        box_shuru()
        box(x, y, 17, 16, 9, 34, (0.76, 0.66, 0.47))
        box(x, y, 52, 22, 13, 30, (0.78, 1.0, 0.12))
        box(x, y, 76, 12, 12, 14, (0.12, 0.15, 0.32))
        box_shesh()
        return
    mat_dhoro()
    sorao(x, y, 0)
    ghorao(kon, 0, 0, 1)
    # pa (dui pa ulto dike dole)
    for (px, d) in ((-5, dol), (5, -dol)):
        mat_dhoro()
        sorao(px, 0, 34)
        ghorao(d, 1, 0, 0)
        box_shuru()
        box(0, 0, -17, 8, 9, 34, (0.76, 0.66, 0.47))            # khaki pant
        box(0, 3, -33, 9, 14, 4, (0.07, 0.07, 0.07))            # kalo juta
        box_shesh()
        mat_chharo()
    box_shuru()
    box(0, 0, 38, 19, 11, 8, (0.45, 0.36, 0.20))                # kalo-badami belt
    box(0, 0, 52, 20, 12, 22, (0.62, 0.64, 0.42))               # olive shirt
    box(0, 0, 53, 22, 13, 18, (0.78, 1.0, 0.12))                # reflective jacket
    box(0, 0, 50, 22.6, 13.6, 2.4, (0.88, 0.88, 0.90))          # rupali patti
    box(0, 0, 57, 22.6, 13.6, 2.4, (0.88, 0.88, 0.90))
    box(0, 0, 66, 6, 6, 5, (0.70, 0.50, 0.36))                  # gola
    box(0, 0, 74, 11, 11, 12, (0.72, 0.52, 0.38))               # matha
    box(0, 6, 75, 7, 1, 2, (0.10, 0.10, 0.10))                  # chokh
    box(0, 0, 82, 13, 13, 5, (0.12, 0.15, 0.32))                # garo nil cap
    box(0, 7, 80.5, 12, 5, 1.5, (0.08, 0.08, 0.10))             # cap-er samner chhauni
    box(0, 6.6, 83, 4, 1, 3, (0.95, 0.78, 0.20))                # sonali badge
    box(2, 6, 70, 3, 5, 2, (0.85, 0.85, 0.85))                  # bashi
    box_shesh()
    lathi = dourache
    # hat
    for (hx, d) in ((-13, -dol), (13, dol)):
        mat_dhoro()
        sorao(hx, 0, 62)
        if thamao_hat and hx > 0:
            ghorao(170, 1, 0, 0)                               # dan hat upore: "thamun!"
        else:
            ghorao(d, 1, 0, 0)
        box_shuru()
        box(0, 0, -8, 6, 6, 16, (0.62, 0.64, 0.42))            # hata
        box(0, 0, -19, 6.5, 6.5, 6, (0.97, 0.97, 0.97))        # sada gloves
        if lathi and hx > 0:
            box(0, 8, -22, 3, 30, 3, (0.35, 0.22, 0.10))       # hate lathi (baton)
        box_shesh()
        mat_chharo()
    mat_chharo()


def chhera_tar_rickshaw_aanko():
    # tar kata hole rickshaw-er pichone lal-kalo tar jhule thake (charge na dewa porjonto)
    global bostu_y
    bostu_y = gari_y
    mat_dhoro()
    sorao(gari_x, gari_y, 0)
    ghorao(gari_dik, 0, 0, 1)
    dol = math.sin(time.time() * 7) * 3
    box_shuru()
    box(-5 + dol, -22, 14, 2, 2, 14, (0.85, 0.10, 0.10))
    box(4 - dol, -22, 15, 2, 2, 12, (0.08, 0.08, 0.08))
    box(-5 + dol, -22, 7, 3, 3, 2, (0.75, 0.70, 0.60))                # chhera mathar tama
    box(4 - dol, -22, 9, 3, 3, 2, (0.75, 0.70, 0.60))
    box_shesh()
    mat_chharo()
    bostu_y = None


def police_aanko():
    # lal batti bhangle: ekjon traffic police douriye tara kore, pichone police pickup (batti jole)
    global bostu_y
    x, y = police["x"], police["y"]
    if not dekha_jay(y, 1900, 700):
        return
    bostu_y = y
    gol_chhaya_ekta(x, y)
    if police.get("katche") is not None:
        # rickshaw-er pichone dariye plas diye tar katche: hat-er kache sparks, mathar upore lekha
        traffic_police_aanko(x, y, -60, False, True)
        t = time.time()
        box_shuru()
        bx, by = gari_x - 8, gari_y - 24
        for i in range(7):
            a = t * 23 + i * 0.9
            r = 5 + (i * 7 + int(t * 30)) % 9
            box(bx + math.cos(a) * r, by + math.sin(a * 1.3) * 3, 26 + abs(math.sin(a)) * r,
                2.2, 2.2, 2.2, (1.0, 0.95, 0.35) if i % 2 else (1.0, 0.55, 0.10), True)
        box(x + 10, y + 10, 34, 9, 3, 3, (0.85, 0.10, 0.10))              # lal hatol-er plas
        box(gari_x, gari_y - 2, 112, 96, 1.5, 20, (0.97, 0.97, 0.95))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("TAR KATCHE!", gari_x, gari_y - 3, 106, 1.4, (0.75, 0.05, 0.05))
        aanka_shesh()
    elif police.get("dhoreche"):
        traffic_police_aanko(x, y, -90, False, True)       # rickshaw-er gaye hat diye dhore ache
    else:
        traffic_police_aanko(x, y, 0, True)
    # pickup ektu pichone
    mat_dhoro()
    sorao(x + 50, y - 160, 0)
    quad_aanko(-24, -50, 30, 50, 1.7, rong_gun(PITCH_RONG, 0.6))
    box_shuru()
    for (cx, cy) in ((-24, -30), (24, -30), (-24, 30), (24, 30)):
        box(cx, cy, 9, 4, 18, 18, (0.08, 0.08, 0.08))
    box(0, 0, 20, 50, 100, 20, (0.18, 0.28, 0.62))              # garo nil shorir
    box(0, 0, 22, 51, 70, 5, (0.95, 0.95, 0.95))                # sada patti
    box(0, 22, 40, 44, 40, 18, (0.20, 0.30, 0.64))              # samner cabin
    box(0, 42, 40, 38, 1.5, 13, (0.30, 0.42, 0.52))             # kach
    box(0, 0, 32, 30, 2, 5, (0.95, 0.95, 0.95))                 # "POLICE" patti
    jole = int(time.time() * 6) % 2
    box(-10, 22, 51, 18, 9, 6, (1.0, 0.1, 0.1) if jole else (0.35, 0.05, 0.05), True)
    box(10, 22, 51, 18, 9, 6, (0.1, 0.3, 1.0) if not jole else (0.05, 0.1, 0.35), True)
    box_shesh()
    mat_chharo()
    bostu_y = None


# ##############################################################################################
# FEATURE 6: Pedestrian Collision and Crowd Chase                  [Shuvo Datta]
#   Pothchari futpath diye hate, zebra crossing diye rasta paar hoy. Dhakka dile ahoto hoye
#   rastar dhare pore thake (khoti 1000 taka) ar charpasher lok tara kore; jonota dhore fellle ghire dhore, porda kape -> Game Over.
#   Mohammadpur-e "Fota Jahangir" ar tar shongi bike-e pichon theke ese samne kete thamay,
#   ghushi diye pocket-er ordhek taka niye palay; palanor somoy bike-e dhakka dile taka ferot.
#   Taka aay (Baper Rasta-r moto): rastar dhare sobuj pad-e jatri dariye thake; thamle uthe,
#   samner sobuj pad-e somoy-moto namale bhara + bokhshish; dhakka/deri hole bhara kome.
# ##############################################################################################

# Pothchari rasta paar hoy (shohore zebra crossing-e lal batti hole, ba jekhane sekhane).
# Dhakka dile se pore jay, ar ragi jonota lathi niye tara kore. Dhore felle gonopituni.
JONOTA_GOTI = 150.0          # ~12 km/h; tar beshi gotite chalale palano jay
jonota_dhora = None          # jonota rickshaw dhore ultate chaiche: dict(ultano, chhuta, shesh_dik, dik_ager)
JONOTA_SOMOY = 10.0
pothchari = []
pothchari_level = 0
jonota = []                  # tara kora manush: dict(x, y, goti, rong, dol)
jonota_somoy = 0.0
JAMA_RONG = [(0.85, 0.20, 0.25), (0.20, 0.45, 0.80), (0.95, 0.95, 0.92), (0.95, 0.75, 0.15),
             (0.30, 0.60, 0.35), (0.55, 0.30, 0.60), (0.90, 0.50, 0.20)]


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
        if level == 9 and J_SHURU - 80 < y < J_SHESH + 80:
            y = J_SHESH + random.uniform(100, 400)   # underpass-er upor diye rasta paar hoy na
    return {"off": -dik * adh, "y": y, "dik": dik, "goti": random.uniform(35, 55),
            "opekkha": random.uniform(0.0, 3.0), "jama": random.choice(JAMA_RONG),
            "lungi": random.choice([(0.20, 0.30, 0.60), (0.30, 0.30, 0.32), (0.45, 0.25, 0.20)]),
            "zebra": zebra, "pora": 0.0, "dhakka": False, "pa": random.uniform(0, 6)}


def pothchari_x(p):
    return rastar_majh(p["y"]) + p["off"]


def pothchari_rastay(p):
    return abs(p["off"]) < rastar_adh() + 4


def pothchari_shuru():
    global pothchari, pothchari_level, jonota, jonota_dhora
    pothchari_level = level
    jonota = []
    jonota_dhora = None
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
    # lokjon rastar dui pash (futpath/dokan) theke dourie ashe - gari-r gaye na, ektu dure
    majh = rastar_majh(y)
    for i in range(7 + level):
        dik = -1 if i % 2 else 1
        jx = majh + dik * (rastar_adh() + random.uniform(30, 110))
        jy = y - random.uniform(60, 260)         # pichon-pash theke dourie ashe
        jonota.append({"x": jx, "y": jy,
                       "goti": JONOTA_GOTI * random.uniform(0.85, 1.1),
                       "jama": random.choice(JAMA_RONG), "pa": random.uniform(0, 6),
                       "lathi": random.random() < 0.6})


def pedestrian_update(dt):
    global jonota, jonota_somoy, lifespan, taka, kapuni_baki, khoti, jonota_dhora, gari_goti, lal_baki, chalok_deri, masud_gona
    if pothchari_level != level or not pothchari:
        pothchari_shuru()
    paar_shima = rastar_adh() + 30
    for p in pothchari:
        if p.get("paar"):
            # rasta paar hoye geche: footpath dhore hete chole jay (hothat gayeb hoy na)
            p["y"] += p["hat_dik"] * 38 * dt
            p["pa"] += dt * 6
            continue
        if p["pora"] <= 0 and abs(p["off"]) > paar_shima:
            p["paar"] = True
            p["off"] = (1 if p["off"] > 0 else -1) * (paar_shima - 6)
            p["hat_dik"] = random.choice((-1, 1))
            continue
        if p["pora"] > 0:
            p["pora_t"] = p.get("pora_t", 9.0) + dt
            # dhakka kheye ahoto: chhitke rastar dhare giye pore thake, ar uthe na
            if "chhitke" in p:
                d = p["chhitke"] - p["off"]
                p["off"] += max(-260 * dt, min(260 * dt, d))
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
        druto = 1.0
        if pothchari_rastay(p) and -GARI_ADH_LOMBA < p["y"] - gari_y < 260 and gari_goti > 40:
            druto = 2.6                              # gari ashche dekhe dourie paar hoy
        p["off"] += p["dik"] * p["goti"] * druto * dt
        p["pa"] += dt * 7 * druto
        # dhakka?
        # (rastar baire ghash-e dariye thaka manush gari dekhe sore jay, dhakka khay na)
        if abs(gari_goti) > 70 and not ure_ache() \
                and abs(gari_x - px) < GARI_ADH_CHORA + 3 \
                and abs(p["off"]) < rastar_adh() + 8 \
                and abs(p["y"] - (gari_y + 4)) < GARI_ADH_LOMBA + 6:
            if auto_chalano:
                p["off"] += p["dik"] * 60            # cheat: pothchari lafiye sore jay, dhakka nei
                continue
            p["pora"] = 1.0
            p["pora_t"] = 0.0
            p["dhakka"] = True
            # pora-r sathe sathe pothchari chilla dey: 1m, 3y, 5m bar "BHALO HOYE JAO MASUD!",
            # 2y, 4rth bar "MASUD, TUMI AR BHALO HOILA NA!"; tar kotha shesh hole (2 s) rickshawala jobab dey
            masud_gona += 1
            p["masud"] = MASUD_BULI[(masud_gona - 1) % 2]
            chalok_deri = 2.0
            p["chhitke"] = (1 if px >= gari_x else -1) * (rastar_adh() + 14)
            khoti += 1000
            kapuni_baki = 0.5
            lal_baki = 0.35
            khobor_dao("Pothchari ahoto hoye rastar dhare pore ache!", 2.0)
            jatri_kosto()
            if obostha == "khela":
                jonota_shuru(px, p["y"])
                khobor_dao("Jonota khepe geche! Palan!", 2.5)
    # rasta paar hoye gele ba pichone pore gele notun
    adh = rastar_adh() + 30
    # paar hoye footpath-e hata manush shudhu dure / pichone gele bad (chokher samne gayeb na)
    for p in pothchari:
        if not p.get("paar") and abs(p["off"]) > adh:
            p["paar"] = True
            p["off"] = (1 if p["off"] > 0 else -1) * (adh - 6)
            p["hat_dik"] = random.choice((-1, 1))
    pothchari[:] = [p for p in pothchari if (abs(p["off"]) <= adh or p.get("paar"))
                    and min(gari_y - 450, cam_y - 300) < p["y"] < gari_y + 2100
                    and not (p.get("paar") and p["y"] > gari_y + DEKHA + 50)]
    while sum(1 for p in pothchari if not p.get("paar")) < 2 + level // 2:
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
            if d < 40 and jonota_somoy > 2.0:      # prothom 2 second palanor shujog
                dhorlo = True
        dure = min(gari_y - j["y"] for j in jonota)
        if dhorlo and jonota_dhora is None:
            # Baper Rasta-r moto: jonota gari-r gaye jhule ultate chay; A-D chepe jhakale chhitke pore
            jonota_dhora = {"ultano": 0.0, "chhuta": 0.0, "dik_ager": gari_dik}
            kapuni_baki = 0.4
            khobor_dao("Jonota dhore felche, ultate chaiche!", 1.0)
        if jonota_dhora is not None:
            jd = jonota_dhora
            ghura = abs((gari_dik - jd["dik_ager"] + 180) % 360 - 180)
            jd["dik_ager"] = gari_dik
            jd["chhuta"] += ghura * 0.3 + max(0.0, abs(gari_goti) - 60) * 0.04 * dt
            jd["ultano"] += 100.0 / 5.0 * dt
            gari_goti = max(-60.0, min(gari_goti, 110.0))
            for j in jonota[:3]:                      # samner 3 jon gari-te jhule ache
                j["x"] += (gari_x + (j["x"] - gari_x) * 0.3 - j["x"]) * min(1.0, 6 * dt)
            if jd["chhuta"] >= 100:
                for j in jonota:
                    j["x"] += (j["x"] - gari_x) * 1.5     # jhakunite chhitke pore
                    j["y"] -= 120
                jonota = []
                jonota_dhora = None
                kapuni_baki = 0.3
                khobor_dao("Jhakunite jonota chhitke porlo! Palan!", 2.0)
            elif jd["ultano"] >= 100:
                # spec: jonota ghire dhore ultiye dile Game Over (porda kape)
                jonota_dhora = None
                lifespan = 0.0
                kapuni_baki = 1.0
                khela_shesh("Jonota-r hate gonopituni")
        elif jonota_dhora is None and (jonota_somoy > JONOTA_SOMOY or dure > 500):
            jonota = []
            khobor_dao("Jonota-ke pichone fele palalen!", 2.0)


def pothchari_pora_aanko(p, x):
    # dhakka: pa-r upor bhor diye kat hoye rastay pore (0.4 s), dhulo + matha-r charpashe tara
    # ghore, 1.8 s shuye thake, tarpor uthe rickshaw-er dike ghushi nachay (rokto-toto nei)
    global bostu_y
    t = p.get("pora_t", 9.0)
    if p.get("masud") and t < 2.0 and obostha != "shuru":
        # ahoto pothchari-r mathar upore kothar bubble (nil lekha); rickshawala-r jobab-er age-i shesh
        kotha_bubble(x, p["y"], 62, p["masud"][0], p["masud"][1], (0.10, 0.20, 0.65))
    sgn = 1 if p.get("chhitke", 1) >= 0 else -1
    if t < 0.4:
        f = math.sin(t / 0.4 * math.pi / 2)
    elif t < 2.2:
        f = 1.0
    elif t < 2.7:
        f = 1.0 - (t - 2.2) / 0.5
    else:
        f = 0.0
    if f > 0.0:
        mat_dhoro()
        sorao(x, p["y"], 3 * f)
        ghorao(88 * f * sgn, 0, 1, 0)                 # pa-r kach theke kat hoye pore
        if t < 0.4:
            ghorao(25 * math.sin(t * 20), 0, 0, 1)    # porar shomoy ektu ghure
        sorao(-x, -p["y"], 0)
        manush_aanko(x, p["y"], 0, 0, p["jama"], p["lungi"])
        mat_chharo()
    else:
        kon = -math.degrees(math.atan2(gari_x - x, gari_y - p["y"]))
        manush_aanko(x, p["y"], kon, 0, p["jama"], p["lungi"], t < 6.0 and int(t * 6) % 2 == 0, False)
    bostu_y = p["y"]
    box_shuru()
    if t < 1.2:
        # dhulo-r megh (choto dhusor box, chariye bare)
        g = t / 1.2
        for i in range(6):
            a = i * 1.047 + 0.4
            d = 8 + 26 * g
            sz = 7 * (1.0 - g) + 2
            box(x + sgn * 24 + math.cos(a) * d, p["y"] + math.sin(a) * d, 3 + 10 * g, sz, sz, sz,
                (0.62, 0.58, 0.50))
    if 0.3 < t < 2.4:
        # matha-r charpashe cartoon tara (holud) ghore
        hx = x + sgn * 44 * f
        hz = 46 * (1 - f) + 8 * f
        for i in range(4):
            a = time.time() * 5 + i * 1.571
            box(hx + math.cos(a) * 11, p["y"] + math.sin(a) * 11, hz + 10 + math.sin(a * 2) * 2,
                4.6, 4.6, 4.6, (1.0, 0.9, 0.15))
    box_shesh()
    bostu_y = None


def pedestrian_aanko():
    if obostha == "shuru":
        return
    for p in pothchari:
        if not dekha_jay(p["y"], 1500, 300):
            continue
        x = pothchari_x(p)
        if p["pora"] > 0:
            pothchari_pora_aanko(p, x)
            continue
        kon = -90 if p["dik"] > 0 else 90
        if p.get("paar"):
            kon = 0 if p["hat_dik"] > 0 else 180
        manush_aanko(x, p["y"], kon, p["pa"], p["jama"], p["lungi"])
    for j in jonota:
        if dekha_jay(j["y"], 1500, 400):
            kon = -math.degrees(math.atan2(gari_x - j["x"], gari_y - j["y"]))
            manush_aanko(j["x"], j["y"], kon, j["pa"], j["jama"], (0.30, 0.30, 0.32), True, j["lathi"])


# Mohammadpur (level 5): Fota Jahangir ar tar shongi motorcycle-e pichon theke ashe, pash diye
# egiye amar samne kete thamiye dey (palano jay na). Shongi neme 2 ta ghushi dey, pocket-er
# ordhek taka niye bike-e uthe palay. Palanor somoy bike-ke dhakka dile taka ferot (uddhar).
FOTA_PALANO_SOMOY = 12.0
chhintai = None              # Fota Jahangir: dict(x, y, goti, dosha, somoy, loot) ba None
chhintai_shesh = False       # ei level-e ekbar hoye geche kina


def chhintai_update(dt):
    global chhintai, chhintai_shesh, taka, kapuni_baki, gari_goti
    if level != 5 and not (din >= 2 and level == 4):      # Din 2 theke Mirpur-eo Fota ase
        return
    if chhintai is None:
        if not chhintai_shesh and gari_y > 1250 and obostha == "khela" and not ure_ache():
            chhintai = {"x": gari_x + 60, "y": gari_y - 380, "goti": 0.0, "dosha": "ashche",
                        "somoy": 0.0, "loot": 0, "ghushi": 0}
            khobor_dao("Pichone bike-e duijon... Fota Jahangir ashche!", 2.5)
        return
    c = chhintai
    c["somoy"] += dt
    if c["dosha"] == "ashche":
        # pichon theke druto ese pashe
        c["goti"] = max(abs(gari_goti) + 150, 280.0)
        c["y"] += c["goti"] * dt
        c["x"] += (gari_x + 55 - c["x"]) * min(1.0, 3 * dt)
        if c["y"] > gari_y + 30:
            c["dosha"] = "kata"
            c["somoy"] = 0.0
            khobor_dao("Fota Jahangir auto thamaise!", 2.5)
    elif c["dosha"] == "kata":
        # samne kete dhuke thamay: amar gari-o jor kore theme jay
        c["x"] += (gari_x - c["x"]) * min(1.0, 5 * dt)
        c["y"] += (gari_y + 95 - c["y"]) * min(1.0, 5 * dt)
        gari_goti = max(0.0, gari_goti - 520 * dt) if gari_goti > 0 else min(0.0, gari_goti + 520 * dt)
        if abs(gari_goti) < 5 and c["somoy"] > 0.6:
            gari_goti = 0.0
            c["dosha"] = "ghushi"
            c["somoy"] = 0.0
            khobor_dao("Apnar cheharay ekta chor chor bhab ache!", 2.0)
    elif c["dosha"] == "ghushi":
        # 1) samne dariye taka chay  2) shongi neme duita ghushi  3) pocket theke taka niye nay
        gari_goti = 0.0
        if c["ghushi"] == 0 and c["somoy"] >= 0.1 and not c.get("chaise"):
            c["chaise"] = True
            khobor_dao("Fota Jahangir: \"Ja ache bair kor! Chupchap bair kor!\"", 2.0)
        for (k, t) in enumerate((1.5, 2.3)):
            if c["ghushi"] == k and c["somoy"] >= t:
                c["ghushi"] += 1
                kapuni_baki = 0.3
                khobor_dao("DHISHUM!", 0.6)
        if c["somoy"] > 3.0 and "loot_somoy" not in c:
            hari = max(0, taka // 2)
            c["loot_somoy"] = c["somoy"]
            if hari > 0:
                taka -= hari
                c["loot"] = hari
                kapuni_baki = 0.4
                khobor_dao("Ordhek raikha gelam, mama. Amrao manush. (-%d taka)  Bike-e dhakka dile ferot!" % hari, 3.0)
            else:
                khobor_dao("Dhur mia! Khali pocket-e auto chalan ken?", 2.5)
        if c["somoy"] > 5.2:
            c["dosha"] = "palache"
            c["somoy"] = 0.0
            c["goti"] = 0.0
    elif c["dosha"] == "palache":
        # bike niye samne palay (dhire dhire goti bare - jore chalale dhora jay)
        c["goti"] = min(310.0, c["goti"] + 160 * dt)
        c["y"] += c["goti"] * dt
        c["x"] += (-HALF / 2 - DIVIDER / 2 - c["x"]) * min(1.0, 0.8 * dt)
        if c["loot"] > 0 and not ure_ache() and abs(c["x"] - gari_x) < 38 \
                and abs(c["y"] - gari_y) < GARI_ADH_LOMBA + 24:
            taka += c["loot"]
            khobor_dao("Taka uddhar! %d taka ferot, Fota Jahangir bike niye pore gelo!" % c["loot"], 3.0)
            c["loot"] = 0
            c["dosha"] = "pora"
            c["somoy"] = 0.0
            kapuni_baki = 0.4
            gari_goti *= 0.4
        elif c["somoy"] > FOTA_PALANO_SOMOY or c["y"] - gari_y > 1300:
            if c["loot"] > 0:
                khobor_dao("Fota Jahangir taka niye palalo!", 2.0)
            chhintai = None
            chhintai_shesh = True
    else:  # "pora": bike-shoho pore ache
        if gari_y - c["y"] > 500 or c["somoy"] > 15:
            chhintai = None
            chhintai_shesh = True


def fota_bike_aanko(c):
    # Fota Jahangir-er motorcycle: samne Fota (kalo shirt, kalo chosma), pichone shongi (chek lungi)
    pora = c["dosha"] == "pora"
    mat_dhoro()
    sorao(c["x"], c["y"], 0)
    if pora:
        sorao(0, 0, 5)
        ghorao(80, 0, 1, 0)                     # kat hoye pore ache
    box_shuru()
    for cy in (-24, 24):
        box(0, cy, 11, 6, 22, 22, (0.07, 0.07, 0.07))            # chaka
        box(0, cy, 11, 6.5, 8, 8, (0.70, 0.70, 0.72))
    box(0, 0, 24, 12, 48, 12, (0.75, 0.08, 0.10))                # lal body
    box(0, 22, 36, 26, 3, 3, (0.15, 0.15, 0.15))                 # handle
    box(0, 27, 30, 8, 2, 6, (1.0, 0.95, 0.6), True)              # headlight
    shongi_bike = c["dosha"] in ("ashche", "kata", "palache")
    # Fota Jahangir
    box(0, 4, 42, 16, 12, 20, (0.10, 0.10, 0.12))                # kalo shirt
    box(0, 4, 58, 9, 9, 9, (0.55, 0.38, 0.25))                   # matha
    box(0, 8.8, 59, 8, 1, 2.5, (0.02, 0.02, 0.02))               # kalo chosma
    box(0, 4, 63.5, 9.5, 9.5, 2.5, (0.05, 0.05, 0.05))           # chul
    box(-9, 12, 40, 3.5, 14, 3.5, (0.10, 0.10, 0.12))            # hat handle-e
    box(9, 12, 40, 3.5, 14, 3.5, (0.10, 0.10, 0.12))
    if shongi_bike:
        box(0, -14, 40, 15, 11, 18, (0.85, 0.85, 0.80))          # shongi: sada genji
        box(0, -14, 29, 15, 12, 8, (0.20, 0.45, 0.30))           # chek lungi (sobuj)
        box(0, -14, 54, 8.5, 8.5, 8.5, (0.50, 0.34, 0.22))
        box(0, -13, 59, 9, 9, 2.5, (0.05, 0.05, 0.05))
    box_shesh()
    mat_chharo()


def fota_kotha_aanko(x, y):
    # Fota Jahangir-er mather upore cartoon-er moto kothar bubble (sada, gol kona, niche lej)
    kotha_bubble(x, y, 112, "TAKA POISA GOHONA JA ASE,", "BHALOY BHALOY DIYA DEN!")


def kotha_bubble(x, y, zc, l1, l2, rong2=(0.75, 0.05, 0.05)):
    # cartoon kothar bubble (sada, gol kona, niche lej), dui line
    global bostu_y
    bostu_y = y
    px = 1.45
    w = max(len(l1), len(l2)) * 6 * px + 14
    h = 2 * 7 * px + 16
    sada = (0.98, 0.98, 0.96)
    by = y - 4
    box_shuru()
    box(x, by, zc, w, 1.5, h - 8, sada)                  # majh
    box(x, by, zc, w - 8, 1.5, h, sada)                  # upor-nich (kona gol dekhay)
    box(x, by, zc, w - 3, 1.5, h - 3, sada)
    for i in range(4):                                   # lej: Fota-r mukher dike nama
        box(x - w * 0.22 + i * 2.5, by, zc - h / 2 - 2 - i * 3, 9 - i * 2, 1.5, 3.2, sada)
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d(l1, x, by - 1.2, zc + 2, px, (0.05, 0.05, 0.05))
    lekha_3d(l2, x, by - 1.2, zc - 7 * px - 4, px, rong2)
    aanka_shesh()
    bostu_y = None


def chhintai_aanko():
    global bostu_y
    if chhintai is None or not dekha_jay(chhintai["y"], 1900, 400):
        return
    c = chhintai
    fota_bike_aanko(c)
    if c["dosha"] == "kata" or (c["dosha"] == "ghushi" and c["somoy"] < 2.6):
        fota_kotha_aanko(c["x"], c["y"])
    if c["dosha"] == "ghushi":
        # shongi neme rickshaw-er bam pashe dariye ghushi dey
        manush_aanko(gari_x - 40, gari_y + 6, -90, time.time() * 6, (0.85, 0.85, 0.80),
                     (0.20, 0.45, 0.30), True, False)
        bostu_y = c["y"]
        # pocket theke noter tara rickshaw theke Fota-r hate ure jay (sobuj 500 taka-r note)
        if "loot_somoy" in c and c.get("loot", 0) > 0:
            f = min(1.0, (c["somoy"] - c["loot_somoy"]) / 1.4)
            hx, hy = gari_x - 40, gari_y + 6                      # shongi-r hat
            if f < 1.0:
                # rider-er pocket theke ek ek kore 500 taka-r note ure shongi-r hate jay
                box_shuru()
                for i in range(10):
                    g = max(0.0, min(1.0, f * 1.8 - i * 0.08))
                    if g <= 0.0:
                        continue
                    nx = gari_x - 6 + (hx - gari_x + 6) * g + math.sin(i * 2.1 + f * 9) * 6
                    ny = gari_y - 8 + (hy - gari_y + 8) * g
                    nz = 48 + math.sin(math.pi * g) * 40 + i * 1.5
                    box(nx, ny, nz, 18, 9, 1.5, (0.30, 0.68, 0.32))
                    box(nx, ny - 0.8, nz + 0.8, 6, 1, 1, (0.85, 0.95, 0.80))
                box_shesh()
            else:
                # shongi taka-r bundle mathar upor tule dekhay
                box_shuru()
                box(hx + 10, hy, 70, 3.5, 3.5, 18, (0.50, 0.34, 0.22))
                box(hx + 10, hy, 82, 18, 10, 8, (0.30, 0.68, 0.32))
                box_shesh()
            # mathar upore lal board: koto taka gelo
            box_shuru()
            box(c["x"], c["y"] - 2, 104, 100, 1.5, 22, (0.97, 0.90, 0.30))
            box_shesh()
            aanka_shuru(GL_QUADS)
            lekha_3d("-%d TAKA" % c["loot"], c["x"], c["y"] - 3, 97, 1.6, (0.75, 0.05, 0.05))
            aanka_shesh()
        bostu_y = None
    elif c["dosha"] == "palache" and c.get("loot", 0) > 0 and c["y"] - gari_y < 900:
        bostu_y = c["y"]
        box_shuru()
        box(c["x"] + 9, c["y"] - 14, 66, 3, 3, 14, (0.50, 0.34, 0.22))      # shongi-r tola hat
        box(c["x"] + 9, c["y"] - 14, 76, 16, 9, 7, (0.30, 0.68, 0.32))      # taka-r bundle
        box(c["x"], c["y"] - 2, 104, 100, 1.5, 22, (0.97, 0.90, 0.30))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("-%d TAKA" % c["loot"], c["x"], c["y"] - 3, 97, 1.6, (0.75, 0.05, 0.05))
        aanka_shesh()
        bostu_y = None
    elif c["dosha"] == "pora":
        for (dx, j) in ((-30, (0.10, 0.10, 0.12)), (28, (0.85, 0.85, 0.80))):
            mat_dhoro()
            sorao(c["x"] + dx, c["y"] + 10, 3)
            ghorao(90, 1, 0, 0)
            sorao(-(c["x"] + dx), -(c["y"] + 10), 0)
            manush_aanko(c["x"] + dx, c["y"] + 10, 0, 0, j, (0.25, 0.25, 0.28))
            mat_chharo()


# ---------------------------------------------------------------------------------------------
# Taka aay: jatri (Baper Rasta-r moto). Rastar baam dhare sobuj pad-e jatri hat tule dariye.
# Pad-e thamle jatri uthe (pichoner seat-e boshe), samne arekta sobuj pad-e namate hoy.
# Somoy-moto namale puro bhara + bokhshish; protita dhakka-y bhara 20% kome, deri hole ordhek.
JATRI_DHORON = [
    # (nam, bhara (kom, beshi), somoy-gun, jama, uthle, bhara dile, kom dile)
    ("Bajar-ferot Khalamma", (60, 90), 1.3, (0.75, 0.20, 0.45),
     "Mama, begun niya jaitesi, aste chalaio!", "Nao %d taka. Sabdhane chalaio.", "Begun pore gese! %d taka-i dilam."),
    ("Office-e late Chakurijibi", (80, 120), 0.85, (0.85, 0.88, 0.95),
     "Taratari! Boss khaiya felbo!", "Time-moto! Ei nen %d taka!", "Aajkeo late... nen %d taka."),
    ("Varsity-r Chhatro", (40, 60), 1.1, (0.20, 0.45, 0.80),
     "Mama, half bhara, student!", "Ei nen %d taka, half bhara.", "Eto jhakuni! %d taka-i den."),
    ("Sarkari Officer", (100, 160), 1.2, (0.30, 0.32, 0.30),
     "Cholen. Tension nai, file-o dhire chole.", "Ei nen %d taka. Ghush na, khushi hoye dilam.",
     "Tadonto committee hobe. Apatoto %d taka."),
]
jatri_pad = None             # opekkha kora jatri: dict(y, dhoron) ba None
jatri = None                 # gari-te jatri: dict(dhoron, bhara, somoy, drop_y, dhakka) ba None
jatri_thama = 0.0            # pad-e koto second theme achi
jatri_birati = 2.0           # porer jatri asar aage
aj_aay = 0                   # ei khelay jatri theke koto taka aay holo


def jatri_pad_x(y):
    # amar lane-er baam dhare (futpath-er pashe)
    if level == 1:
        return rasta_kendro(y) - GRAM_HALF + 42
    return -HALF + 45


def jatri_jayga_khali(y):
    # ei y-te pad rakha jay? (charge point, signal, bondho jayga, thela, U-loop theke dure)
    if y > GATE_Y - 420:
        return False
    for sy in station_gulo():
        if abs(y - sy) < 170:
            return False
    for sg in signals:
        if -200 < y - sg[0] < 160:
            return False
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        if y1 - 320 < y < y2 + 80:
            return False
    if level == 7 and U_SHURU - 150 < y < U_SHESH + 100:
        return False
    if level == 9 and J_SHURU - 150 < y < J_SHESH + 100:
        return False                          # underpass-e futpath nei
    return True


def jatri_y_khojo(y0, y1):
    # y0..y1-er moddhe khali jayga; na pele aro samne khoje
    for (a, b) in ((y0, y1), (y0, y1 + 500)):
        for i in range(14):
            y = random.uniform(a, b)
            if jatri_jayga_khali(y):
                return y
    return None


def jatri_pad_e(y):
    # gari ki ei pad-er upore theme ache?
    return abs(gari_y - y) < 65 and abs(gari_x - jatri_pad_x(y)) < 60 and abs(gari_goti) < 25 \
        and not ure_ache()


def jatri_kosto():
    # gari dhakka khele / dile jatri kosto pay: bhara kome (onno feature theke dake)
    if jatri is not None:
        jatri["dhakka"] += 1
        khobor_dao("Jatri: \"Gari pore bhangen, age amare naman!\"", 1.5)


def jatri_update(dt):
    global jatri_pad, jatri, jatri_thama, jatri_birati, taka, aj_aay
    if obostha != "khela":
        return
    jatri_birati = max(0.0, jatri_birati - dt)
    if jatri is None:
        if jatri_pad is None:
            if jatri_birati <= 0 and gari_y + 1300 < GATE_Y:
                y = jatri_y_khojo(gari_y + 450, gari_y + 650)
                if y is not None:
                    jatri_pad = {"y": y, "dhoron": random.randrange(len(JATRI_DHORON))}
            return
        if gari_y - jatri_pad["y"] > 150:
            jatri_pad = None                          # pash kete gelen: jatri onno gari nilo
            jatri_birati = 3.0
            return
        if jatri_pad_e(jatri_pad["y"]):
            jatri_thama += dt
            if jatri_thama > 0.5:
                d = JATRI_DHORON[jatri_pad["dhoron"]]
                drop = jatri_y_khojo(jatri_pad["y"] + 650, min(GATE_Y - 420, jatri_pad["y"] + 950))
                if drop is None:
                    drop = min(GATE_Y - 420, jatri_pad["y"] + 700)
                somoy = (drop - gari_y) / 200.0 * d[2] + 5
                jatri = {"dhoron": jatri_pad["dhoron"], "bhara": random.randint(d[1][0], d[1][1]),
                         "somoy": somoy, "drop_y": drop, "dhakka": 0}
                jatri_pad = None
                jatri_thama = 0.0
                khobor_dao("%s: \"%s\"" % (d[0], d[4]), 2.5)
        else:
            jatri_thama = 0.0
        return
    # jatri gari-te
    jatri["somoy"] -= dt
    if jatri_pad_e(jatri["drop_y"]):
        jatri_thama += dt
        if jatri_thama > 0.4:
            d = JATRI_DHORON[jatri["dhoron"]]
            bhara = jatri["bhara"] * (0.8 ** jatri["dhakka"])
            late = jatri["somoy"] < 0
            if late:
                bhara *= 0.5
            bhara = int(bhara)
            bokhshish = 20 if (jatri["dhakka"] == 0 and not late) else 0
            taka += bhara + bokhshish
            aj_aay += bhara + bokhshish
            globals()["mot_jatri"] += 1
            if jatri["dhakka"] == 0 and not late:
                khobor_dao((d[5] % bhara) + "  +%d bokhshish" % bokhshish, 2.8)
            else:
                khobor_dao(d[6] % bhara, 2.8)
            jatri = None
            jatri_thama = 0.0
            jatri_birati = 2.5
    else:
        jatri_thama = 0.0
        if gari_y - jatri["drop_y"] > 250:
            khobor_dao("Jatri: \"Namar jayga periye gelen! Bhara nai!\"", 2.5)
            jatri = None
            jatri_birati = 3.0


def jatri_shuru_level():
    global jatri_pad, jatri, jatri_thama, jatri_birati
    jatri_pad = None
    jatri = None
    jatri_thama = 0.0
    jatri_birati = 1.5


def jatri_pad_aanko(y, ase_jatri, dhoron):
    global bostu_y
    if not dekha_jay(y, 1600, 200):
        return
    x = jatri_pad_x(y)
    bostu_y = y
    quad_aanko(x - 34, y - 58, x + 34, y + 58, 1.6, (0.95, 0.95, 0.92))
    quad_aanko(x - 30, y - 54, x + 30, y + 54, 1.7, (0.15, 0.62, 0.30))
    # majhe sada "Tk" chinho (dui dag)
    quad_aanko(x - 12, y - 4, x + 12, y + 2, 1.8, (0.95, 0.95, 0.92))
    quad_aanko(x - 3, y - 24, x + 3, y + 2, 1.8, (0.95, 0.95, 0.92))
    # upore bhase thaka sobuj tir (dur theke dekha jay)
    uthanama = 6 * math.sin(time.time() * 3)
    box_shuru()
    box(x, y, 60, 2, 2, 120, (0.30, 1.0, 0.45), True)
    box(x, y, 128 + uthanama, 16, 16, 16, (0.30, 1.0, 0.45) if ase_jatri else (1.0, 0.85, 0.15), True)
    box_shesh()
    if ase_jatri:
        d = JATRI_DHORON[dhoron]
        manush_aanko(x - 48, y, -90, 0, d[3], (0.25, 0.25, 0.30), True, False)   # hat tule dake


def jatri_aanko():
    if jatri_pad is not None:
        jatri_pad_aanko(jatri_pad["y"], True, jatri_pad["dhoron"])
    if jatri is not None:
        jatri_pad_aanko(jatri["drop_y"], False, 0)


def jatri_bosha_aanko():
    # gari-r local-e: pichoner seat-e jatri boshe ache (rickshaw_aanko theke dake)
    if jatri is None:
        return
    d = JATRI_DHORON[jatri["dhoron"]]
    box_shuru()
    box(0, -14, 54, 16, 12, 9, (0.25, 0.25, 0.30))                # kol / pa
    box(0, -22, 67, 16, 9, 18, d[3])                              # shorir
    box(0, -22, 81, 9, 9, 9, (0.58, 0.40, 0.26))                  # matha
    box(0, -22.5, 86, 9.5, 9.5, 2.5, (0.08, 0.08, 0.08))          # chul
    if jatri["dhoron"] == 0:
        box(13, -12, 56, 10, 10, 8, (0.55, 0.25, 0.10))           # khalamma-r bajar-er bag
        box(13, -12, 62, 6, 6, 5, (0.40, 0.15, 0.45))             # begun
    box_shesh()


# ##############################################################################################
# FEATURE 7: Level Transitions and Roadwork Diversion              [Nowrin Tanhiad]
#   Protita elakar shesh-e gate (checkpoint), tar banner-e porer elakar nam. Gate-er opare
#   porer elaka aage thekei dekha jay; gate periye gelei khela na theme (Baper Rasta-r moto)
#   porer elakay dhuki, Lifespan abar 100%. Uttara-y michil-er oborodh: samne dhalu kore rakha
#   thelagari - jore chaliye thelay uthle auto oborodh-er upor diye ure jay (Baper Rasta-r moto).
#   Shohore rastar kaj: ek pash bondho (barricade, cone, gorto, level 8-e excavator), aage
#   DIVERSION board; bondho-te dhukle dhakka.
# ##############################################################################################

_bondho_cache = {}


def rastar_kaj():
    # shohorer level 3+ e rastar kaj: (y1, y2, kon pash bondho: -1 = bam lane, +1 = dan lane)
    if level < 3 or level == 9:
        return []                    # 300 feet-e rastar kaj nei (oikhane urar tar)
    if level == 8:
        return [(950.0, 1100.0, -1), (1750.0, 1900.0, 1), (2550.0, 2700.0, -1)]
    if level == 7:
        return [(3520.0, 3670.0, -1)]   # BRAC campus (1250) ar U-loop (1750-3070)-er pore
    return [(950.0, 1100.0, -1 if level % 2 else 1)]


def kaj_seema(s, tar=False):
    # shohore bondho jaygar x-seema (oa, ob), rastar chora onujayi: ek pash bondho, onno pash khola
    # (aage -109/-125 hard-code chhilo, rasta chora korar por lane-er sathe mile na)
    bhag = (HALF - DIVIDER) * (0.45 if (s < 0) != tar else 0.40)
    if s < 0:
        return (-HALF, -DIVIDER - bhag)
    return (-DIVIDER - bhag, -DIVIDER)


def bondho_jayga():
    if level in _bondho_cache:
        return _bondho_cache[level]
    l = []
    for (y1, y2, s) in rastar_kaj():
        oa, ob = kaj_seema(s)
        l.append((y1, y2, oa, ob, "kaj"))
    for (y, s) in chhera_tar():
        oa, ob = tar_seema(s)
        l.append((y - 14, y + 14, oa, ob, "tar"))
    _bondho_cache[level] = l
    return l


def khola_majh(oa, ob):
    # bondho jaygar pasher khola jaygar majh (auto chalano-r jonno)
    if level == 1:
        return 40.0 if oa < 0 else -40.0
    if oa <= -HALF + 1:
        return (ob - DIVIDER) / 2            # bam pash bondho: dan dike-r khola jaygar majh
    return (-HALF + oa) / 2                  # dan pash bondho: bam dike-r khola jaygar majh


kaj_dhakka_baki = 0.0        # rastar kaj-er barricade-e barbar dhakka na lage


def bondho_e_dhuklo(dhoron_chai):
    # gari ki ei dhoroner bondho jaygay ("kaj" = rastar kaj, "tar" = chhera tar) dhuke geche?
    # dhuke gele (y1, y2, oa, ob) ferot dey, na hole None
    if ure_ache():
        return None
    off = gari_x - rastar_majh(gari_y)
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        if dhoron == dhoron_chai and gari_y + GARI_ADH_LOMBA > y1 and gari_y - GARI_ADH_LOMBA < y2 \
                and off + 24 > oa and off - 24 < ob:
            return (y1, y2, oa, ob)
    return None


def bondho_theke_berao(y1, oa, ob):
    # bondho jayga theke gari-ke baire thele dey (bhitore dhukte dey na)
    global gari_y, gari_x, gari_goti
    gari_goti *= 0.15
    if gari_y < y1 + 10:
        gari_y = y1 - GARI_ADH_LOMBA - 4          # samne theke: pichone thele dey
    else:
        # pash theke dhukle khola pashe sore
        majh = rastar_majh(gari_y)
        gari_x = majh + (ob + 25 if oa <= -HALF + 1 or (level == 1 and oa < 0) else oa - 25)


def kaj_update(dt):
    # feature 7: rastar kaj-er barricade-e dhukle dhakka (1.5 s-e ekbar), bhitore dhukte dey na
    global kaj_dhakka_baki
    kaj_dhakka_baki = max(0.0, kaj_dhakka_baki - dt)
    thela_update(dt)
    jayga = bondho_e_dhuklo("kaj")
    if jayga is not None:
        if kaj_dhakka_baki <= 0:
            kaj_dhakka_baki = 1.5
            dhakka_khelo(12, "Rastar kaj-er barricade-e dhakka", 300)
        bondho_theke_berao(jayga[0], jayga[2], jayga[3])


def bondho_traffic(t, dt):
    # traffic-o bondho jayga (rastar kaj / chhera tar) dekhe:
    #   shohore ek dike chola gari onno lane-e chole jay;
    #   je gari-r jayga nei (gramer sorumatro rasta, ba shohore ulta gari) se bondho jaygar
    #   aage theme thake ("thamo"); amar theke onek dure thakle shoriye dei ("bad").
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        if t["goti"] >= 0:
            samne = y1 - (t["y"] + lomba / 2)
        else:
            samne = (t["y"] - lomba / 2) - y2
        if not -lomba < samne < 280:
            continue
        if not (t["lokkho"] + chora / 2 > oa and t["lokkho"] - chora / 2 < ob):
            continue
        if level >= 2 and t["goti"] >= 0:
            t["lokkho"] = traffic_onno_lane(t["lokkho"])
            continue
        if t["y"] - gari_y > 1800 or t["y"] - gari_y < -600:
            return "bad"                     # shudhu chokher baire thakle shoriye dei
        if 0 < samne < 120:
            return "thamo"
    return None


def michil_aanko(oa, ob, y1, y2):
    # Uttara-r michil: dui sari manush slogan dicche (hat tole), samne lal banner "DABI MANTE HOBE"
    t = time.time()
    jama = [(0.95, 0.95, 0.92), (0.15, 0.45, 0.25), (0.85, 0.15, 0.15), (0.20, 0.30, 0.60)]
    n = 0
    y = y1 + 40
    while y < y2 - 20 and n < 22:
        x = oa + 24
        while x < ob - 20 and n < 22:
            j = (int(x) * 7 + int(y)) % 4
            manush_aanko(x + 6 * math.sin(t * 2 + n), y + 4 * math.sin(t * 3 + n), 180, t * 5 + n,
                         jama[j], (0.25, 0.25, 0.28), n % 3 == 0, False)
            x += 34
            n += 1
        y += 36
    # banner duita lathi-r upore (samne, camera-r dike)
    cx = (oa + ob) / 2
    w = min(ob - oa - 30, 200)
    box_shuru()
    box(cx - w / 2, y1 + 28, 40, 2, 2, 80, (0.45, 0.30, 0.15))
    box(cx + w / 2, y1 + 28, 40, 2, 2, 80, (0.45, 0.30, 0.15))
    box(cx, y1 + 28, 66, w, 1.5, 26, (0.85, 0.10, 0.12))
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d("DABI MANTE HOBE", cx, y1 + 26.5, 58, min(2.0, (w - 10) / 90), (1.0, 1.0, 1.0))
    aanka_shesh()


def excavator_aanko(x, y, dik):
    # holud excavator: chain-er chaka, cabin, boom-stick-bucket nore (sin diye)
    t = time.time()
    mat_dhoro()
    sorao(x, y, 0)
    box_shuru()
    box(-18, 0, 7, 10, 70, 14, (0.15, 0.15, 0.15))               # chain
    box(18, 0, 7, 10, 70, 14, (0.15, 0.15, 0.15))
    box(0, 0, 22, 52, 56, 18, (0.95, 0.75, 0.10))                # body
    box(-10, -8, 44, 22, 26, 26, (0.95, 0.75, 0.10))             # cabin
    box(-10, -21.5, 46, 18, 1, 18, (0.35, 0.50, 0.60))           # cabin-er kach
    box(14, 14, 34, 18, 18, 8, (0.20, 0.20, 0.20))               # engine
    box_shesh()
    # boom (kandh theke upore-samne), stick, bucket
    sorao(10, -20, 34)
    ghorao(dik * 0, 0, 0, 1)
    ghorao(-(40 + 12 * math.sin(t * 1.2)), 1, 0, 0)
    box(0, 0, 32, 8, 8, 64, (0.95, 0.72, 0.08))
    sorao(0, 0, 64)
    ghorao(-(70 + 25 * math.sin(t * 1.2 + 1.0)), 1, 0, 0)
    box(0, 0, 25, 6, 6, 50, (0.95, 0.72, 0.08))
    sorao(0, 0, 50)
    ghorao(-(30 + 35 * math.sin(t * 1.2 + 2.0)), 1, 0, 0)
    box(0, 4, 4, 16, 14, 12, (0.30, 0.30, 0.30))                 # bucket
    mat_chharo()


def rastar_kaj_aanko():
    global bostu_y
    for (y1, y2, s) in rastar_kaj():
        if not dekha_jay(y1, 1900, 300) and not dekha_jay(y2, 1900, 300):
            continue
        oa, ob = kaj_seema(s)
        seema = ob if s < 0 else oa                    # khola lane-er dike barricade
        bostu_y = y1
        if level == 3:
            michil_aanko(oa, ob, y1, y2)                 # Uttara: michil rasta atkeche
            thela_aanko()                                # samne dhalu thelagari
        else:
            # khora gorto + mati-r stup
            quad_aanko(oa + 14, y1 + 30, ob - 14, y2 - 30, 1.7, (0.30, 0.22, 0.16))
            quad_aanko(oa + 22, y1 + 40, ob - 22, y2 - 40, 1.8, (0.16, 0.12, 0.09))
            for k in range(3):
                golok(oa + 30 + (k * 23) % (ob - oa - 50), y1 + 45 + k * (y2 - y1 - 80) / 2.0, 6, 16, (0.48, 0.36, 0.22))
            if level == 8:
                excavator_aanko((oa + ob) / 2, (y1 + y2) / 2, 1 if s < 0 else -1)
        box_shuru()
        # dorakata barricade (lal-sada) khola lane-er dike
        y = y1
        i = 0
        while y < y2:
            box(seema, y + 15, 14, 4, 28, 12, (0.95, 0.30, 0.05) if i % 2 == 0 else (0.97, 0.97, 0.95))
            box(seema, y + 3, 6, 3, 3, 12, (0.20, 0.20, 0.20))
            y += 30
            i += 1
        # shuru-r ar sesh-er barricade (rastar aaRaaRi)
        for yy in (y1, y2):
            box((oa + ob) / 2, yy, 14, ob - oa - 6, 4, 12, (0.95, 0.30, 0.05))
            box((oa + ob) / 2, yy - 0.5, 14, (ob - oa) * 0.5, 4, 4, (0.97, 0.97, 0.95))
        # diversion board (aage, futpath-e)
        by = y1 - 260
        bx = -HALF - 30
        box(bx, by, 40, 4, 4, 80, (0.30, 0.30, 0.32))
        box(bx + 3, by, 92, 2, 90, 44, (1.0, 0.55, 0.05))

        # tir (khola dike)
        tir = 1 if s < 0 else -1                        # +x dike na -x dike
        box(bx + 4.4, by, 84, 1, 40, 6, (0.10, 0.10, 0.10))
        # (board-e tir: y dik-e ghurano nei, tai uporer-niche dui tukra diye tir-er matha)
        box(bx + 4.4, by + tir * 18, 88, 1, 10, 4, (0.10, 0.10, 0.10))
        box(bx + 4.4, by + tir * 18, 80, 1, 10, 4, (0.10, 0.10, 0.10))
        lekha_pashe("DIVERSION", bx + 4.6, by, 98, 1.45, (0.10, 0.10, 0.10))   # board-er sathe-i
        if level == 8:
            # barricade-er upore holud kaj-er board: "KAJ CHOLCHE / PROGOTI SORONI"
            mx, bw = (oa + ob) / 2, (ob - oa) * 0.72
            for o in (-bw / 2 + 4, bw / 2 - 4):
                box(mx + o, y1 + 1, 30, 3, 3, 40, (0.30, 0.30, 0.32))
            box(mx, y1 - 2.5, 40, bw + 4, 2, 34, (0.10, 0.10, 0.10))
            box(mx, y1 - 3.5, 40, bw, 2, 30, (1.0, 0.82, 0.08))
            px = min(1.6, (bw - 8) / (14 * 6))
            lekha_3d("KAJ CHOLCHE", mx, y1 - 5, 45, px, (0.10, 0.10, 0.10))
            lekha_3d("PROGOTI SORONI", mx, y1 - 5, 31, px, (0.75, 0.10, 0.08))
        box_shesh()
        # cone-er sari (rasta shoru hocche)
        for k in range(6):
            f = k / 5.0
            cx = oa + 10 + (seema - oa - 10) * f if s < 0 else ob - 10 - (ob - 10 - seema) * f
            cone(cx, y1 - 140 + f * 130)
        # kormi + excavator
        mx = (oa + ob) / 2
        manush_aanko(mx - 20, y1 + 70, 30, time.time() * 4, (1.0, 0.50, 0.05), (0.25, 0.25, 0.30))
        manush_aanko(mx + 15, y2 - 60, -150, 0, (1.0, 0.50, 0.05), (0.25, 0.25, 0.30))
        if level == 8 or (y2 - y1) > 180:
            ex, ey = mx, (y1 + y2) / 2
            bostu_y = ey
            box_shuru()
            box(ex, ey, 10, 30, 50, 12, (0.15, 0.15, 0.15))         # chain
            box(ex, ey, 30, 34, 40, 22, (0.95, 0.75, 0.10))         # shorir
            box(ex - 6, ey - 8, 52, 18, 18, 22, (0.95, 0.75, 0.10))  # cabin
            box(ex - 6, ey - 8, 53, 19, 14, 12, (0.30, 0.42, 0.52))
            box(ex + 8, ey + 30, 60, 6, 50, 6, (0.95, 0.75, 0.10))   # hat
            box(ex + 8, ey + 56, 38, 6, 6, 46, (0.95, 0.75, 0.10))
            box(ex + 8, ey + 60, 14, 16, 12, 10, (0.30, 0.30, 0.30))  # balti
            box_shesh()
        bostu_y = None


def kaj_shuru_level():
    global kaj_dhakka_baki, lafa_vz, thela_upor
    kaj_dhakka_baki = 0.0
    lafa_vz = None
    thela_upor = False


# Uttara-r oborodh-er samne thelagari (ramp): (x, y-shuru, y-shesh). Shesh mathay 38 uchu.
THELA_UCHU = 38.0
THELA_LAF_GOTI = 230.0       # er cheye jore uthle laf diye oborodh paar
MAATIR_TAN = 520.0           # laf-er por niche nama (gravity)
lafa_vz = None               # laf dile upor-niche goti (None = laf nei)
thela_upor = False


def thela():
    if level != 3:
        return None
    for (y1, y2, s) in rastar_kaj():
        oa, ob = kaj_seema(s)
        return ((oa + ob) / 2, y1 - 150, y1 - 40)
    return None


def thela_update(dt):
    # thelagari-te uthle gari dhal beye upore uthe; shesh mathay jore thakle laf
    global gari_z, lafa_vz, thela_upor, kapuni_baki
    if lafa_vz is not None:
        gari_z += lafa_vz * dt
        lafa_vz -= MAATIR_TAN * dt
        if gari_z <= 0:
            gari_z = 0.0
            if lafa_vz < -150:
                kapuni_baki = 0.3
                khobor_dao("Dhap! Oborodh paar!", 1.5)
            lafa_vz = None
        return
    th = thela()
    if th is None or ura_obostha is not None:
        return
    tx, ty1, ty2 = th
    upore = abs(gari_x - tx) < 34 and ty1 <= gari_y <= ty2 and gari_goti > 0
    if upore:
        thela_upor = True
        gari_z = THELA_UCHU * (gari_y - ty1) / (ty2 - ty1)
    elif thela_upor:
        thela_upor = False
        if gari_y > ty2 and gari_goti > THELA_LAF_GOTI:
            lafa_vz = min(430.0, gari_goti * 1.05)
            khobor_dao("Thelay chore URAAAN!", 1.5)
        else:
            lafa_vz = 0.0                      # aste uthle shudhu niche pore
    elif 0 < ty1 - gari_y < 450 and gari_goti > 60:
        khobor_dao("Samne oborodh! Thelagari-te jore uthe uran, na hole pash diye jan", 0.6)


def thela_aanko():
    # kather thelagari dhalu kore rakha: hatol mati-te, pichoner boro chaka upore
    th = thela()
    if th is None or not dekha_jay(th[1], 1900, 300):
        return
    global bostu_y
    tx, ty1, ty2 = th
    bostu_y = ty1
    kon = math.degrees(math.atan2(THELA_UCHU, ty2 - ty1))
    lomba = math.hypot(THELA_UCHU, ty2 - ty1)
    mat_dhoro()
    sorao(tx, ty1, 0)
    ghorao(kon, 1, 0, 0)
    box_shuru()
    for i in range(7):                                         # kather pata
        box(-27 + i * 9, lomba / 2, 2, 7.5, lomba, 3, (0.60, 0.42, 0.24) if i % 2 else (0.52, 0.36, 0.20))
    box(-29, lomba / 2, 4, 3, lomba + 30, 4, (0.40, 0.28, 0.16))   # pasher kath + hatol
    box(29, lomba / 2, 4, 3, lomba + 30, 4, (0.40, 0.28, 0.16))
    box_shesh()
    mat_chharo()
    box_shuru()
    for sx in (-33, 33):                                       # boro kather chaka (shesh mathay)
        box(tx + sx, ty2 - 8, THELA_UCHU / 2 + 2, 4, 40, 40, (0.30, 0.20, 0.12))
        box(tx + sx, ty2 - 8, THELA_UCHU / 2 + 2, 4.5, 8, 8, (0.55, 0.55, 0.58))
    box(tx, ty2 - 8, THELA_UCHU / 2 + 2, 66, 3, 3, (0.30, 0.30, 0.32))   # chaka-r rod
    box_shesh()
    bostu_y = None


# obostha: "shuru" (title), "khela", "thama" (pause), "khela_shesh", "jitse"
GATE_Y = 4000            # elakar shesh-er gate (checkpoint); erpor rasta theme na, porer elaka shuru
DHOKA_DUR = 380          # gate periye eto dur gele (camera-o gate paar) porer elakay dhuki


def notun_elakay_dhuko():
    # feature 7: gate (checkpoint) periye shoja porer elakay chole jai - khela thame na,
    # gari-r goti/dik/jayga thik thake. Shudhu notun elakar drishyo, traffic, niyom shuru hoy.
    # Lifespan ar dhakka ager motoi thake (nije nije bare na; charge point-e mestori-te bare).
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, camera_dik, cam_gari_x, traffic
    global lifespan, dhakka
    purono_level = level
    purono_y = gari_y
    goti, dik, ghurni, cdik = gari_goti, gari_dik, gari_ghurni, camera_dik
    dhore_rakho = []
    if purono_level >= 2:
        # shohor theke shohor: kacher gari-gulo-o sathe thake (hothat bhanish hoy na)
        dhore_rakho = [t for t in traffic if -300 < t["y"] - gari_y < 700]
    sor_x = rastar_majh(GATE_Y)
    x_purono = gari_x
    jibon, dh = lifespan, dhakka
    level_shuru(purono_level + 1)
    lifespan, dhakka = jibon, dh            # Lifespan nije bare na: shudhu charge point-e bare
    gari_y = (purono_y - GATE_Y)                       # gate = notun elakar 0; board samne
    # porer elaka gate-er opare (sor_x, GATE_Y) sorie aanka chhilo: sei hisebe ekoi jaygay thaki
    bam, dan = rasta_seema()
    gari_x = max(bam, min(dan, x_purono - sor_x))
    gari_goti, gari_dik, gari_ghurni, camera_dik = goti, dik, ghurni, cdik
    cam_gari_x = gari_x
    sor = gari_y - purono_y
    for t in dhore_rakho:
        t["y"] += sor
    if dhore_rakho:
        traffic_shuru()
        traffic[:] = dhore_rakho + [t for t in traffic if t["y"] > gari_y + 700]


def level_shuru(n):
    # notun level: rickshaw shuru-te, lifespan 100%
    global level, gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, camera_dik
    global lifespan, dhakka, level_somoy, obostha, gas_baki, brake_baki, ghuri_baki, jor_brake_baki
    global ai_bola_baki, ai_ager_y
    ai_bola_y.clear()
    ai_bola_baki = False
    ai_ager_y = -1e9
    global traffic_level, signal_level, pothchari_level, police, jonota, gari_uthano, police_ferot, tar_chhera
    global chhintai, chhintai_shesh, jonota_dhora
    level = n
    rastar_map_thik_koro()
    gari_y = 300.0
    if level == 1:
        gari_x = rasta_kendro(gari_y)
    else:
        gari_x = -HALF / 2 - DIVIDER / 2
    gari_dik = 0.0
    camera_dik = 0.0
    gari_goti = 0.0
    gari_ghurni = 0.0
    gas_baki = brake_baki = ghuri_baki = jor_brake_baki = 0.0
    lifespan = 100.0
    dhakka = 0
    level_somoy = 0.0
    obostha = "khela"
    traffic_level = 0        # notun level / abar shuru: traffic notun kore bichano hobe
    signal_level = 0         # signal, pothchari-o notun kore
    pothchari_level = 0
    police = None
    police_ferot = None
    tar_chhera = False
    jonota = []
    jonota_dhora = None
    gari_uthano = 0.0
    chhintai = None
    chhintai_shesh = False
    jatri_shuru_level()           # feature 6: jatri
    charge_shuru_level()          # feature 2
    ura_shuru_level()             # feature 3
    kaj_shuru_level()             # feature 7
    ulta_shuru_level()            # feature 8
    bidyut_shuru_level()          # feature 9
    khobor_dao("Level %d: %s" % (level, LEVEL_NAM[level]), 3.0)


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
    # banner-e porer elakar nam (Baper Rasta-r moto: gate periyei notun elaka)
    if level < 9:
        nam_lekha = LEVEL_NAM[level + 1].upper().replace(" AND ", " ").split(" / ")[0]
    else:
        nam_lekha = "SHESH! PURBACHAL"
    pixel = min(3.0, (adh * 2 - 10) / (len(nam_lekha) * 6 + 2))
    aanka_shuru(GL_QUADS)
    lekha_3d(nam_lekha, k, y - 4.6, 150 - 3.5 * pixel, pixel, (1.0, 0.95, 0.80))
    aanka_shesh()
    # gada ful-er mala (jhule ache)
    n = 14
    for i in range(n + 1):
        f = i / float(n)
        x = k - adh + 2 * adh * f
        jhul = 18 * math.sin(math.pi * f)
        golok(x, y - 5, 130 - jhul, 3.5, (1.0, 0.55, 0.05) if i % 2 else (1.0, 0.80, 0.10))
    # rastay sada-kalo shesh dag
    adh_r = adh - 22
    aanka_shuru(GL_QUADS)
    for j in range(int(adh_r * 2 / 12)):
        x1 = k - adh_r + j * 12
        for r in range(2):
            rong = (0.95, 0.95, 0.95) if (j + r) % 2 == 0 else (0.08, 0.08, 0.08)
            quad_v(x1, y - 12 + r * 12, x1 + 12, y + r * 12, 1.6, rong)
    aanka_shesh()


def porer_elaka_aanko():
    # feature 7 (Baper Rasta-r moto): gate-er opare porer elakar rasta, bari, board aage thekei
    # dekha jay - gate periye gelei khela na theme shei elakay dhuke jai. Porer elakar
    # drishyo-ta tar nijer map-e (y = 0 theke) aanki, tarpor gate-er jaygay sorie boshai.
    global level, gari_y, gari_x, CLIP_NICHE
    asol = (level, gari_y, gari_x)
    sor_x = rastar_majh(GATE_Y)                       # gramer aka-baka rasta-r majh (shohore 0)
    level = level + 1
    rastar_map_thik_koro()
    gari_y = asol[1] - GATE_Y
    gari_x = asol[2] - sor_x
    CLIP_NICHE = 0.0
    mat_dhoro()
    sorao(sor_x, GATE_Y, 0)
    rasta_aanko()
    pash_aanko()
    nam_board_aanko()
    brac_aanko()
    charge_station_aanko()
    rastar_kaj_aanko()
    tar_aanko()
    mat_chharo()
    CLIP_NICHE = -1e9
    level, gari_y, gari_x = asol
    rastar_map_thik_koro()


# ##############################################################################################
# FEATURE 8: Vehicle Collision Response and Rollover               [Nowrin Tanhiad]
#   Choto gari (private car, rickshaw, CNG, bike, van)-ke dhakka dile oi gari bhenge pore thake,
#   amar rickshaw-er kichu hoy na, shudhu khotipuron (ulta dike thakle dui gun). Bus / truck /
#   pickup-e jore dhakka: amar rickshaw ulte jay (animation) -> Game Over; aste ghsa lagle
#   Lifespan 25% kome. Jore ghurale ba
#   joreshore landing-e Lifespan 10% kome; 10 number-e khela shesh. R = abar shuru.
# ##############################################################################################

ULTA_SOMOY = 2.8
ulta_baki = 0.0
ulta_dik = 1
ghora_somoy = 0.0            # koto second dhore beshi jore ghurche
dhakka_ghurni = 0.0          # dhakka-r por gari koto jore ghurche (degree/s)


def ulte_jao(karon, dhakka_dao=True):
    global ulta_baki, ulta_dik, kapuni_baki, gari_ghurni
    if ulta_baki > 0 or ure_ache():
        return
    ulta_baki = ULTA_SOMOY
    ulta_dik = 1 if gari_ghurni >= 0 else -1
    if dhakka_dao:
        dhakka_khelo(15, karon, 200)
    else:
        khobor_dao(karon, 2.5)
    kapuni_baki = 0.9


truck_shesh_baki = 0.0       # truck dhakka-r por ulte jaoar animation sesh hole Game Over


truck_nam = "Truck"


def truck_dhakka(nam="Truck"):
    # bus / truck / pickup-er sathe dhakka: rickshaw ulte jay, animation shesh hole Game Over
    global truck_shesh_baki, khoti, gari_goti, kapuni_baki, ulta_baki, ulta_dik, truck_nam
    if truck_shesh_baki > 0:
        return
    truck_nam = nam
    khoti += 2000
    gari_goti = 0.0
    ulta_baki = ULTA_SOMOY
    ulta_dik = 1 if gari_x < 0 else -1
    kapuni_baki = 1.2
    truck_shesh_baki = 1.4
    khobor_dao("%s-er sathe dhakka! Rickshaw ulte gelo!" % nam.upper(), 2.0)


def ulta_kon():
    # ulte jaoar somoy gari koto degree gorieche
    if ulta_baki <= 0:
        return 0.0
    f = 1 - ulta_baki / ULTA_SOMOY
    if f < 0.4:
        g = f / 0.4
        a = 180 * g * g * (3 - 2 * g)
    elif f < 0.68:
        a = 180.0
    else:
        g = (f - 0.68) / 0.32
        a = 180 + 180 * g * g * (3 - 2 * g)
    return a * ulta_dik


def ulta_uchu():
    # gorie jaoar somoy gari-r shobcheye nicher kona mati chhuye thake emon uchchota
    a = math.radians(ulta_kon())
    if a == 0:
        return 0.0
    kom = 0.0
    for x in (-28, 28):
        for z in (-CHAKA_BASHARDHO, 84):
            kom = min(kom, -x * math.sin(a) + z * math.cos(a))
    lafano = 0.0
    f = 1 - ulta_baki / ULTA_SOMOY
    if f < 0.4:
        lafano = 25 * math.sin(math.pi * f / 0.4)
    return max(0.0, -kom - CHAKA_BASHARDHO) + lafano


def ulta_update(dt):
    # feature 8: truck dhakka-r por Game Over, ulte jaoa, dhakka-r jhakuni, jore ghurale ulte jaoa
    global ulta_baki, ghora_somoy, dhakka_ghurni, gari_dik, truck_shesh_baki
    if truck_shesh_baki > 0:
        truck_shesh_baki -= dt
        if truck_shesh_baki <= 0:
            truck_shesh_baki = 0.0
            khela_shesh("%s-er sathe dhakka!" % truck_nam)
            return
    if ulta_baki > 0:
        ulta_baki = max(0.0, ulta_baki - dt)
        if ulta_baki == 0:
            khobor_dao("Lokjon gari soja kore dilo. Cholun!", 1.8)
    # dhakka-r por jhakuni diye ghora
    if abs(dhakka_ghurni) > 0.5:
        gari_dik += dhakka_ghurni * dt
        dhakka_ghurni *= math.exp(-7 * dt)
    # beshi gotite puro ghurale ulte jay
    if ulta_baki <= 0 and not ure_ache() and abs(gari_ghurni) > 27 and gari_goti > 250:
        ghora_somoy += dt
        if 0.15 < ghora_somoy < 0.15 + dt * 1.5:
            khobor_dao("Sabdhan! Ulte jacchen!", 1.0)
        if ghora_somoy > 0.5:
            ghora_somoy = 0.0
            ulte_jao("Jore ghurte giye auto ulte gelo!")
    else:
        ghora_somoy = max(0.0, ghora_somoy - dt)


def ulta_shahajjo_aanko():
    # gari ulte gele 2 jon lok ese thele soja kore (shesh-er dike)
    if ulta_baki <= 0:
        return
    f = 1 - ulta_baki / ULTA_SOMOY
    if f < 0.55:
        return
    dx, dy = samner_dik(gari_dik)
    px, py = -dy, dx
    for (s, j) in ((1, (0.20, 0.45, 0.80)), (-1, (0.95, 0.95, 0.92))):
        kon = gari_dik + (90 if s > 0 else -90)
        manush_aanko(gari_x + px * s * 48 * ulta_dik + dx * s * 15, gari_y + py * s * 48 * ulta_dik + dy * s * 15,
                     kon + 180, time.time() * 8, j, (0.30, 0.30, 0.32), True)


def ulta_shuru_level():
    global ulta_baki, ghora_somoy, dhakka_ghurni, truck_shesh_baki
    ulta_baki = ghora_somoy = dhakka_ghurni = truck_shesh_baki = 0.0


def din_kothin(proti, sorbochcho):
    # notun din-e kothin-er gun: Din 1 = 1.0, protidin +proti, kintu sorbochcho porjonto
    return min(sorbochcho, 1.0 + proti * (din - 1))


def arek_khep():
    # K: level 9-er por abar gramer rasta theke, porer din (taka/khoti thake, battery full)
    global din, din_banner, battery, aj_aay
    din += 1
    battery = 100.0
    aj_aay = 0
    level_shuru(1)
    din_banner = 5.0


def abar_shuru():
    # R chaple puro khela notun kore
    global taka, khoti, auto_chalano, battery, aj_aay, din, mot_somoy, mot_jatri, din_banner, masud_gona
    din, mot_somoy, mot_jatri, din_banner = 1, 0.0, 0, 0.0
    masud_gona = 0
    taka = SHURU_TAKA
    aj_aay = 0
    battery = 100.0
    khoti = 0
    auto_chalano = False
    level_shuru(1)


def dhakka_khelo(koto, karon, khotir_taka=0):
    # onno feature-gulo (traffic, pothchari...) dhakka lagle eta dakbe
    global lifespan, dhakka, khoti, kapuni_baki
    global dhakka_ghurni
    # spec: protiti sadharon dhakka-y Lifespan 10% kome, 10 number dhakka-y shesh
    lifespan = max(0.0, lifespan - 10)
    dhakka += 1
    # feature 8: dhakka-r dhakkay gari jhakuni diye ektu ghure jay
    if ulta_baki <= 0:
        dhakka_ghurni = random.choice([-1, 1]) * random.uniform(60, 120)
    khoti += khotir_taka
    kapuni_baki = 0.4
    global lal_baki
    lal_baki = 0.35
    khobor_dao("Dhakka! %s  (%d/10)" % (karon, dhakka))
    jatri_kosto()
    if dhakka >= 10 or lifespan <= 0:
        khela_shesh("10 ta dhakka / Lifespan shesh")


# ##############################################################################################
# FEATURE 9: Power-Line Hazards and Electrical Crash Animation     [Nowrin Tanhiad]
#   300 Feet-e khuti-r majhe uchu bidyut-er tar: urar somoy tar-er upor diye ba fak diye jete
#   hobe; tar-e lagle phuliki, jhakuni -> Game Over. Rastay pore thaka chhoto chhera tar-e
#   lagle shock (phuliki + jhakuni), Lifespan 20% kome, khela chole.
# ##############################################################################################

# Bondho jayga: (y1, y2, oa, ob, dhoron) - oa..ob holo rastar majh theke x-er offset
# (shohore rastar majh 0, tai offset = x). Ekhane dhukle dhakka / shock.
URA_TAR_Y = {1: [2350.0]}


def chhera_tar():
    # (y, pash): ekta chhera tar rastar ek pashe pore ache
    if level == 7:
        return [(650.0, 1)]                  # U-loop-er aage (dan lane-e)
    if level == 9:
        return [(3450.0, -1)]                # underpass-er pore
    return [(1950.0, -1 if level % 2 else 1)]


def uchu_tar():
    if level == 1:
        return [2350.0]
    if level == 9:
        return [1100.0, 1600.0, 2100.0, 2550.0]     # 300 feet: urar pothe onek tar
    if level == 7:
        return [3350.0]                             # U-loop-er pore
    return [1350.0] + ([2600.0] if level >= 4 else [])


TAR_CHORA = 55.0             # chhera tar rastay koto chora jayga jure pore ache (ek lane-er ongsho)


def tar_seema(s):
    # chhera tar-er mati-te pora ongsho (rastar majh theke oa..ob): khuti-r pash theke
    # rastar bhitore shudhu TAR_CHORA porjonto - baki rasta khola, pash kete jaoa jay
    if level == 1:
        return (-GRAM_HALF, -GRAM_HALF + TAR_CHORA) if s < 0 else (GRAM_HALF - TAR_CHORA, GRAM_HALF)
    if s < 0:
        return (-HALF, -HALF + TAR_CHORA)
    return (-DIVIDER - TAR_CHORA, -DIVIDER)


BIDYUT_SOMOY = 2.4
bidyut_baki = 0.0


def shock_khao(karon):
    global bidyut_baki, gari_goti, ura_obostha, kapuni_baki
    if bidyut_baki > 0:
        return
    global lifespan, khoti
    bidyut_baki = BIDYUT_SOMOY
    gari_goti = 0.0
    kapuni_baki = 1.4
    if ura_obostha is not None:
        # spec: urar somoy uchu tar-e lagle Game Over
        ura_obostha = "pore"                   # urontu obosthay shock: niche pore jabe
        dhakka_khelo(30, karon, 500)
        khela_shesh("Bidyut-er tar-e shock: " + karon)
        return
    # rastay pora chhera tar: shock (phuliki, jhakuni), Lifespan 20% kome, khela chole
    lifespan = max(0.0, lifespan - 20)
    khoti += 500
    khobor_dao(karon + "  (Lifespan -20%)", 2.0)
    if lifespan <= 0:
        khela_shesh("Bidyut-er tar-e shock: " + karon)


def bidyut_update(dt):
    # feature 9: shock-er shomoy gona, urontu gari shock kheye pore jaoa, rastay pora chhera tar,
    # urar pothe uchu tar
    global bidyut_baki, gari_z, ura_obostha, pakha
    if bidyut_baki > 0:
        bidyut_baki = max(0.0, bidyut_baki - dt)
    if ura_obostha == "pore":
        # shock kheye uronto gari pore jacche
        gari_z = max(0.0, gari_z - 260 * dt)
        pakha = max(0.0, pakha - dt * 2)
        if gari_z <= 0:
            ura_obostha = None
    jayga = bondho_e_dhuklo("tar")
    if jayga is not None:
        if auto_chalano:
            khobor_dao("Cheat: tar-er pash theke sorano holo", 1.0)   # cheat-e shock nei
        else:
            shock_khao("Chhera tar-e shock! 11000 volt")
        bondho_theke_berao(jayga[0], jayga[2], jayga[3])
    # uronto gari uchu tar-e
    if ure_ache() and ura_obostha != "pore":
        for y in uchu_tar():
            if 0 < y - gari_y < 450 and 110 < gari_z < 235:
                khobor_dao("Samne bidyut-er tar! W chepe upore uthun!", 0.6)
        for y in uchu_tar():
            if abs(gari_y - y) < 14 and 120 < gari_z < 220:
                shock_khao("Uchu tar-e lege shock!")
                break


def tar_aanko():
    global bostu_y
    # (1) chhera tar
    for (y, s) in chhera_tar():
        if not dekha_jay(y, 1700, 300):
            continue
        bostu_y = y
        majh = rastar_majh(y)
        ta, tb = tar_seema(s)
        if level == 1:
            kx = majh + s * (GRAM_HALF + 18)
            # khuti-r dik theke rastar bhitore: mati[0] = rastar kinara, mati[1] = tar-er matha
            mati = (majh + tb, majh + ta) if s > 0 else (majh + ta, majh + tb)
        else:
            kx = -HALF - 12 if s < 0 else -DIVIDER - 4
            mati = (ta, tb) if s < 0 else (tb, ta)
        khuti_rong = (0.42, 0.33, 0.24) if level == 1 else (0.55, 0.55, 0.53)
        box_shuru()
        box(kx, y, 62, 6, 6, 124, khuti_rong)
        box(kx, y, 118, 26, 3, 3, khuti_rong)
        # sotorkota board: "BIPOD! 11000 VOLT"
        bdx = kx - s * 10 if level == 1 else kx
        box(bdx, y - 40, 30, 3, 3, 60, (0.30, 0.30, 0.32))
        box(bdx, y - 41.5, 58, 30, 1, 22, (0.90, 0.10, 0.10))
        box(bdx, y - 42.2, 58, 24, 1, 5, (0.97, 0.97, 0.95))
        box(bdx, y - 42.2, 66, 6, 1, 4, (1.0, 0.85, 0.10))
        box_shesh()
        # tar: khuti-r matha theke jhule mati porjonto, tarpor rastay aka-baka pore ache
        aanka_shuru(GL_QUADS)
        rong_dao(0.06, 0.06, 0.06)
        ax, az = kx, 118
        bx = mati[0]
        steps = 6
        for i in range(steps):
            f1, f2 = i / float(steps), (i + 1) / float(steps)
            fita(ax + (bx - ax) * f1, y, az * (1 - f1) ** 1.6, ax + (bx - ax) * f2, y, az * (1 - f2) ** 1.6, 0.9)
        n = 8
        for i in range(n):
            x1 = mati[0] + (mati[1] - mati[0]) * i / n
            x2 = mati[0] + (mati[1] - mati[0]) * (i + 1) / n
            y1 = y + 8 * math.sin(i * 1.7)
            y2 = y + 8 * math.sin((i + 1) * 1.7)
            bindu(x1, y1 - 1, 1.9); bindu(x2, y2 - 1, 1.9)
            bindu(x2, y2 + 1, 1.9); bindu(x1, y1 + 1, 1.9)
        aanka_shesh()
        # tar-er matha theke phuliki + choto jhilik
        if dekha_jay(y, 900, 300):
            phuliki(mati[1], y + 8 * math.sin(n * 1.7), 2, 10, 7)
            if random.random() < 0.5:
                aanka_shuru(GL_QUADS)
                rong_dao(0.7, 0.9, 1.0)
                jhilik_rekha(mati[1], y, 2, mati[1] + random.uniform(-15, 15), y + random.uniform(-15, 15), 14, 3, 0.6)
                aanka_shesh()
    # (2) uchu tar: dui pashe lohar tower, upor diye 3 ta tar
    for y in uchu_tar():
        if not dekha_jay(y, 2200, 400):
            continue
        bostu_y = y
        majh = rastar_majh(y)
        dur = GRAM_HALF + 160 if level == 1 else FUTPATH_X + 6
        box_shuru()
        txs = (majh - dur, majh + dur)
        for tx in txs:
            for (lx, ly) in ((-8, -8), (8, -8), (-8, 8), (8, 8)):
                box(tx + lx * 0.6, y + ly * 0.6, 115, 2.5, 2.5, 230, (0.55, 0.57, 0.60))
            z = 20
            while z < 225:
                box(tx, y, z, 12, 12, 2, (0.55, 0.57, 0.60))
                z += 26
            for z in (176, 190, 204):
                box(tx, y, z, 46, 3, 3, (0.55, 0.57, 0.60))
            box(tx, y, 236, 4, 4, 12, (0.55, 0.57, 0.60))
            box(tx, y, 160, 16, 1.5, 14, (0.90, 0.10, 0.10))          # lal board
        box_shesh()
        aanka_shuru(GL_QUADS)
        rong_dao(0.08, 0.08, 0.08)
        for (z, ox) in ((176, -20), (190, 0), (204, 20)):
            n = 10
            for i in range(n):
                f1, f2 = i / float(n), (i + 1) / float(n)
                xa = txs[0] + ox + (txs[1] - txs[0]) * f1
                xb = txs[0] + ox + (txs[1] - txs[0]) * f2
                za = z - 22 * math.sin(math.pi * f1)
                zb = z - 22 * math.sin(math.pi * f2)
                bindu(xa, y, za - 0.8); bindu(xb, y, zb - 0.8)
                bindu(xb, y, zb + 0.8); bindu(xa, y, za + 0.8)
        aanka_shesh()
    bostu_y = None


def bidyut_gari_aanko():
    # gari-r local-e: shock khele charpashe jhilik + phuliki; ulte gele / shock-er por dhoa
    if bidyut_baki > 0:
        jor = bidyut_baki / BIDYUT_SOMOY
        aanka_shuru(GL_QUADS)
        for i in range(int(4 + 6 * jor)):
            rong_dao(*random.choice([(1, 1, 1), (0.6, 0.85, 1.0), (0.3, 0.6, 1.0)]))
            a = random.uniform(0, 2 * math.pi)
            jhilik_rekha(math.cos(a) * 20, math.sin(a) * 40, random.uniform(0, 30),
                         math.cos(a) * 44, math.sin(a) * 70, random.uniform(40, 100), 5, 0.9)
        aanka_shesh()
        phuliki(0, 0, 10, int(14 * jor) + 4, 40)
    if bidyut_baki > 0 or ulta_baki > 0:
        # kalo dhoa upore uthche
        t = time.time()
        for i in range(4):
            f = ((t * 0.8 + i * 0.25) % 1.0)
            golok(-10 + i * 6, -10 + 6 * math.sin(i + t), 70 + f * 80, 6 + f * 10,
                  (0.25 + f * 0.4, 0.25 + f * 0.4, 0.27 + f * 0.4))


def bidyut_shuru_level():
    global bidyut_baki
    bidyut_baki = 0.0


# ##############################################################################################
# SADHARON 5: khelar kathamo - protita frame-e update (idle), key bhag kore feature-e pathano,
#   HUD, show_screen (aanka), main. Ekhan theke protita feature-er update/aanko function dake.
# ##############################################################################################


def idle():
    global ager_somoy, camera_dik, fps, fps_gona, fps_shuru, DEKHA, DEKHA_LOKKHO
    global obostha, level_somoy, khobor_baki, kapuni_baki, pichone_baki, goti_dekhano, lal_baki
    ekhon = time.time()
    if ager_somoy is None:
        ager_somoy = ekhon
        fps_shuru = ekhon
    dt = min(0.07, ekhon - ager_somoy)      # dhir PC-te-o khela dhir hoye jay na
    ager_somoy = ekhon

    # FPS mapa; dhir PC hole kom dur porjonto aanka (DEKHA komao), druto hole barao
    fps_gona += 1
    if ekhon - fps_shuru >= 1.0:
        fps = fps_gona / (ekhon - fps_shuru)
        fps_gona = 0
        fps_shuru = ekhon
        # lokkho ~60 FPS: kom hole dur-er jinish kom (kuasha/dhulo-te dure-r pop chokhe pore na)
        nich, upor = (750, 1000) if HALKA else (1150, 1600)
        if fps < 50 and DEKHA_LOKKHO > nich:
            DEKHA_LOKKHO -= 100
        elif fps > 60 and DEKHA_LOKKHO < upor:
            DEKHA_LOKKHO += 100
        DEKHA_LOKKHO = max(nich, min(upor, DEKHA_LOKKHO))
    # dur-er shima dhire dhire sore (protibar 100 lafiye na: dur-er jinish hothat gayeb hoy na)
    DEKHA += max(-40.0 * dt, min(40.0 * dt, DEKHA_LOKKHO - DEKHA))

    khobor_baki = max(0.0, khobor_baki - dt)
    kapuni_baki = max(0.0, kapuni_baki - dt)
    lal_baki = max(0.0, lal_baki - dt)
    pichone_baki = max(0.0, pichone_baki - dt)
    goti_dekhano += (kmh() - goti_dekhano) * min(1.0, dt * 8)   # meter-er kata mosrin
    camera_update(dt)

    if obostha == "khela":
        level_somoy += dt
        global mot_somoy
        mot_somoy += dt
        battery_update(dt)
        charge_update(dt)
        ura_update(dt)
        gari_update(dt)
        ulta_update(dt)
        kaj_update(dt)
        bidyut_update(dt)
        traffic_update(dt)
        bhasa_update(dt)
        charge_lekha_update(dt)
        signal_update(dt)
        pedestrian_update(dt)
        chhintai_update(dt)
        jatri_update(dt)
        # gate (checkpoint) paar holo -> porer elaka (thama/porda chara, Baper Rasta-r moto)
        if level >= 9 and gari_y >= GATE_Y:
            obostha = "jitse"
        elif level < 9 and gari_y >= GATE_Y + DHOKA_DUR:
            notun_elakay_dhuko()
    global din_banner
    if din_banner > 0:
        din_banner = max(0.0, din_banner - dt)
    glutPostRedisplay()


def keyboard_listener(key, x, y):
    # shob key ekhane ase; je key je feature-er, sei feature-er nijer function-e pathano hoy
    if sadharon_key(key):
        return
    if camera_key(key):                # feature 1: C, V
        return
    if obostha != "khela":
        return
    if charge_key(key):                # feature 2: E
        return
    if horn_key(key):                  # feature 1: H
        return
    if gari_atka():                    # ulte geche / shock: chalano jay na
        return
    if ura_key(key):                   # feature 3: F
        return
    chalano_key(key)                   # feature 1: W/S/Space/A/D, X (cheat)


def grafix_bodlao():
    # G: graphics HIGH <-> LOW. LOW: kom dur porjonto aanka (kuasha-y dhaka), dure-r gari/police
    # shudhu mota box, dure-r chhoto jinish bad, building-er tola-dag kom -> beshi FPS
    global HALKA, LOD_DUR, CHHOTO_DUR, CHHOTO_ANUPAT, DEKHA_LOKKHO
    HALKA = not HALKA
    if HALKA:
        LOD_DUR, CHHOTO_DUR, CHHOTO_ANUPAT = 450.0, 250.0, 0.02
        DEKHA_LOKKHO = 900
    else:
        LOD_DUR, CHHOTO_DUR, CHHOTO_ANUPAT = 900.0, 450.0, 0.012
        DEKHA_LOKKHO = 1400
    khobor_dao("GRAPHICS: " + ("LOW (beshi FPS)" if HALKA else "HIGH") + "  [G]", 2.0)


def sadharon_key(key):
    # R: notun kore shuru, Enter: shuru / Game Over-er por abar, P: thamano
    global obostha
    if key in (b'r', b'R'):
        abar_shuru()
        return True
    if key in (b'g', b'G'):
        grafix_bodlao()
        return True
    if obostha == "jitse" and key in (b'b', b'B'):
        obostha = "hishab"                 # bari firi: din-er hishab dekhe khela shesh
        return True
    if obostha == "jitse" and key in (b'k', b'K'):
        arek_khep()                        # arek khep: abar gram theke, porer din
        return True
    if key == b'\r':
        if obostha == "shuru":
            level_shuru(1)
        elif obostha in ("khela_shesh", "jitse", "hishab"):
            abar_shuru()
        return True
    if key in (b'p', b'P'):
        if obostha == "khela":
            obostha = "thama"
        elif obostha == "thama":
            obostha = "khela"
        return True
    return False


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


def hud_shuru():
    glMatrixMode(GL_PROJECTION)
    mat_dhoro()
    glLoadIdentity()
    gluOrtho2D(0, JANALA_W, 0, JANALA_H)
    glMatrixMode(GL_MODELVIEW)
    mat_dhoro()
    glLoadIdentity()


def hud_shesh():
    mat_chharo()
    glMatrixMode(GL_PROJECTION)
    mat_chharo()
    glMatrixMode(GL_MODELVIEW)


def chhobi2d(x1, y1, x2, y2, rong, z=-0.5):
    # 2D chaarkona (z=-0.5 -> 3D drishyer samne, kintu lekhar pichone)
    rong_dao(*rong)
    aanka_shuru(GL_QUADS)
    bindu(x1, y1, z)
    bindu(x2, y1, z)
    bindu(x2, y2, z)
    bindu(x1, y2, z)
    aanka_shesh()


def lekha(x, y, text, rong=(1, 1, 1), font=GLUT_BITMAP_HELVETICA_18):
    rong_dao(*rong)
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))


def bar(x, y, w, h, bhag, rong, nam):
    chhobi2d(x - 2, y - 2, x + w + 2, y + h + 2, (0.05, 0.05, 0.05))
    chhobi2d(x, y, x + w, y + h, (0.25, 0.25, 0.25), -0.45)
    chhobi2d(x, y, x + w * max(0.0, min(1.0, bhag)), y + h, rong, -0.4)
    lekha(x, y + h + 6, nam, (1, 1, 1), GLUT_BITMAP_HELVETICA_18)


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


KMH_BHAG = 12.0          # khelar goti / 12 = km/h (sorbochcho 420 -> 35 km/h, asol easy-bike-er moto)
goti_dekhano = 0.0       # speedometer-e dhire dhire sora km/h


def kmh():
    return abs(gari_goti) / KMH_BHAG


SAT_SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd",
           "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def gol_chouko(x1, y1, x2, y2, r, z):
    # gol-kona chaarkona (GL_QUADS-er bhitore dakte hoy): majher 3 ta chaarkona + 4 konay fan
    # (konar protita tukra ekta quad jar shesh bindu dubar = tribhuj)
    for (a1, b1, a2, b2) in ((x1 + r, y1, x2 - r, y2), (x1, y1 + r, x1 + r, y2 - r), (x2 - r, y1 + r, x2, y2 - r)):
        bindu(a1, b1, z); bindu(a2, b1, z); bindu(a2, b2, z); bindu(a1, b2, z)
    for (kx, ky, shuru) in ((x2 - r, y2 - r, 0), (x1 + r, y2 - r, 90), (x1 + r, y1 + r, 180), (x2 - r, y1 + r, 270)):
        for i in range(4):
            t1, t2 = math.radians(shuru + i * 22.5), math.radians(shuru + (i + 1) * 22.5)
            bindu(kx, ky, z)
            bindu(kx + math.cos(t1) * r, ky + math.sin(t1) * r, z)
            bindu(kx + math.cos(t2) * r, ky + math.sin(t2) * r, z)
            bindu(kx + math.cos(t2) * r, ky + math.sin(t2) * r, z)


def sat_ank(text, x, y, w, h, t, z):
    # 7-segment-er moto mota digital shonkha (quad diye, GL_QUADS-er bhitore)
    for ch in text:
        seg = SAT_SEG.get(ch, "")
        m = y + h / 2.0
        for c in seg:
            if c == "a": q = (x, y + h - t, x + w, y + h)
            elif c == "b": q = (x + w - t, m, x + w, y + h)
            elif c == "c": q = (x + w - t, y, x + w, m)
            elif c == "d": q = (x, y, x + w, y + t)
            elif c == "e": q = (x, y, x + t, m)
            elif c == "f": q = (x, m, x + t, y + h)
            else: q = (x, m - t / 2.0, x + w, m + t / 2.0)
            bindu(q[0], q[1], z); bindu(q[2], q[1], z); bindu(q[2], q[3], z); bindu(q[0], q[3], z)
        x += w + t * 1.3


def speedometer_aanko(x2, y1):
    # electric gari-r driving display-er moto chhoto, porishkar panel (niche dane):
    # upore gear "P R N D" (cholti-ta garo, baki fikka), boro digital goti + niche "km/h",
    # dane rastar lane-e amar rickshaw (upor theke), niche battery-r chhoto chinho + %.
    W, H = 196.0, 96.0
    x1, y2 = x2 - W, y1 + H
    v = int(goti_dekhano + 0.5)
    pichone = gari_goti < -1
    aanka_shuru(GL_QUADS)
    rong_dao(0.55, 0.57, 0.60)
    gol_chouko(x1 - 2, y1 - 2, x2 + 2, y2 + 2, 14, -0.56)               # patla kinara
    rong_dao(0.94, 0.95, 0.96)
    gol_chouko(x1, y1, x2, y2, 12, -0.55)                              # fikka-sada panel
    # boro goti (7-segment), majh-bam-e
    txt = str(v)
    dw, dh, dt = 17.0, 34.0, 4.0
    tw = len(txt) * dw + (len(txt) - 1) * dt * 1.3
    rong_dao(*((0.80, 0.12, 0.10) if v >= 32 else (0.10, 0.11, 0.13)))
    sat_ank(txt, x1 + 58 - tw / 2, y1 + 26, dw, dh, dt, -0.5)
    # dane: lane-e rickshaw (upor theke)
    rx1, rx2, ry1, ry2 = x1 + 118, x2 - 10, y1 + 30, y2 - 8
    rong_dao(0.84, 0.86, 0.88)
    bindu(rx1, ry1, -0.54); bindu(rx2, ry1, -0.54); bindu(rx2, ry2, -0.54); bindu(rx1, ry2, -0.54)
    rong_dao(0.98, 0.98, 0.98)
    dag = (level_somoy * goti_dekhano * 0.6) % 14 if not pichone else 0.0
    for lx in (rx1 + 9, rx2 - 9):
        yy = ry1 - dag
        while yy < ry2:
            a, b = max(ry1, yy), min(ry2, yy + 7)
            if b > a:
                bindu(lx - 1, a, -0.52); bindu(lx + 1, a, -0.52); bindu(lx + 1, b, -0.52); bindu(lx - 1, b, -0.52)
            yy += 14
    mx, my = (rx1 + rx2) / 2, (ry1 + ry2) / 2 - 2
    rong_dao(0.10, 0.10, 0.10)                                           # chaka
    for (wx, wy) in ((-9, -10), (9, -10), (0, 13)):
        bindu(mx + wx - 2, my + wy - 3, -0.51); bindu(mx + wx + 2, my + wy - 3, -0.51)
        bindu(mx + wx + 2, my + wy + 3, -0.51); bindu(mx + wx - 2, my + wy + 3, -0.51)
    rong_dao(0.98, 0.78, 0.12)                                           # holud shorir
    bindu(mx - 8, my - 13, -0.5); bindu(mx + 8, my - 13, -0.5); bindu(mx + 8, my + 10, -0.5); bindu(mx - 8, my + 10, -0.5)
    rong_dao(0.85, 0.15, 0.12)                                           # lal chhad
    bindu(mx - 7, my - 11, -0.49); bindu(mx + 7, my - 11, -0.49); bindu(mx + 7, my + 2, -0.49); bindu(mx - 7, my + 2, -0.49)
    # battery-r chinho
    bx, by = x1 + 118, y1 + 10
    rong_dao(0.35, 0.37, 0.40)
    bindu(bx, by, -0.53); bindu(bx + 26, by, -0.53); bindu(bx + 26, by + 12, -0.53); bindu(bx, by + 12, -0.53)
    bindu(bx + 26, by + 3, -0.53); bindu(bx + 29, by + 3, -0.53); bindu(bx + 29, by + 9, -0.53); bindu(bx + 26, by + 9, -0.53)
    rong_dao(0.94, 0.95, 0.96)
    bindu(bx + 1.5, by + 1.5, -0.52); bindu(bx + 24.5, by + 1.5, -0.52); bindu(bx + 24.5, by + 10.5, -0.52); bindu(bx + 1.5, by + 10.5, -0.52)
    bh = max(0.0, min(1.0, battery / 100.0))
    rong_dao(*((0.20, 0.72, 0.30) if battery > 40 else ((0.92, 0.70, 0.10) if battery > 20 else (0.90, 0.18, 0.12))))
    bindu(bx + 3, by + 3, -0.51); bindu(bx + 3 + 20 * bh, by + 3, -0.51); bindu(bx + 3 + 20 * bh, by + 9, -0.51); bindu(bx + 3, by + 9, -0.51)
    aanka_shesh()
    # gear sari: P R N D
    gear = "R" if pichone else ("P" if v == 0 and abs(gari_goti) < 1 else "D")
    for i, g in enumerate("PRND"):
        if g == gear:
            r = (0.85, 0.15, 0.12) if g == "R" else (0.08, 0.09, 0.11)
        else:
            r = (0.70, 0.72, 0.75)
        lekha(x1 + 14 + i * 22, y2 - 22, g, r)
    lekha(x1 + 38, y1 + 8, "km/h", (0.45, 0.47, 0.50))
    lekha(bx + 34, by - 1, "%d%%" % int(battery), (0.25, 0.27, 0.30))


def hud_aanko():
    tint_chalu(False)              # HUD-er lekha asol rong-e
    if GOBHIRATA_CHALU:
        glClear(GL_DEPTH_BUFFER_BIT)   # HUD shob 3D jinisher upore dekhabe
    hud_shuru()
    H, W = JANALA_H, JANALA_W
    boro = GLUT_BITMAP_HELVETICA_18
    choto = GLUT_BITMAP_HELVETICA_18
    holud = (1.0, 0.85, 0.2)
    if obostha == "shuru":
        porda([("TESLA CHAALAI", holud, GLUT_BITMAP_HELVETICA_18),
               ("Apnar shontan-ke Tesla din: no license, no brake!", (1, 1, 1), choto),
               ("W / Up : jore      S / Down : brake      A D / < > : ghoro", (0.9, 0.9, 0.9), choto),
               ("C : camera bodlao    V : pichone dekho    P : thamao", (0.9, 0.9, 0.9), choto),
               ("E : charge    F : ura / landing    H : horn", (0.9, 0.9, 0.9), choto),
               ("X : cheat (auto)     R : abar shuru", (0.9, 0.9, 0.9), choto),
               ("Enter chepe rastay namun", holud, boro)])
    else:
        # upore baame: level, goti, somoy
        chhobi2d(0, H - 112, 400, H, (0.06, 0.07, 0.09))
        lekha(12, H - 26, "Level %d: %s   Din %d (%s)" % (level, LEVEL_NAM[level], din, DIN_KAL[kal()].capitalize()),
              holud, boro)
        lekha(12, H - 52, "Goti: %d km/h%s   Somoy: %d s" % (int(kmh() + 0.5), "  (R) pichone" if gari_goti < -1 else "",
                                                       int(level_somoy)), (1, 1, 1), choto)
        lekha(12, H - 77, "Taka: %d (aay %d)   Jatiyo khoti: %d" % (taka, aj_aay, khoti), (1, 1, 1), choto)
        lekha(12, H - 102, "Dhakka: %d / 10" % dhakka, (1, 0.6, 0.6) if dhakka >= 7 else (1, 1, 1), choto)
        # upore dane: lifespan + doorotto
        lr = (0.2, 0.85, 0.3) if lifespan > 50 else ((0.95, 0.75, 0.1) if lifespan > 25 else (0.95, 0.2, 0.15))
        bar(W - 250, H - 44, 230, 14, lifespan / 100.0, lr, "Lifespan %d%%" % int(lifespan))
        bar(W - 250, H - 92, 230, 14, (gari_y - 300) / (GATE_Y - 300), (0.25, 0.6, 0.95),
            "Gontobbo: %d m baki" % max(0, int((GATE_Y - gari_y) / 4)))
        br = (0.2, 0.85, 0.3) if battery > 40 else ((0.95, 0.75, 0.1) if battery > 20 else (0.95, 0.2, 0.15))
        bar(W - 250, H - 140, 230, 14, battery / 100.0, br, "Battery %d%%%s" % (int(battery),
            "  (urche!)" if ura_obostha is not None else ""))
        ss = samner_station()
        if ss is not None and ura_obostha is None:
            lekha(W - 250, H - 166, "Charge point: %d m samne" % max(0, int((ss - gari_y) / 4)),
                  (1.0, 0.85, 0.2) if battery < 30 else (0.85, 0.85, 0.85), choto)
        # jatri (taka aay)
        if obostha == "khela" and jatri is not None:
            d = JATRI_DHORON[jatri["dhoron"]]
            rng = (0.5, 1.0, 0.6) if jatri["somoy"] > 0 else (1.0, 0.5, 0.4)
            lekha(W / 2 - 230, 66, "JATRI: %s  ->  namao %d m samne  (%s)" % (
                d[0], max(0, int((jatri["drop_y"] - gari_y) / 4)),
                "%d s" % int(jatri["somoy"]) if jatri["somoy"] > 0 else "LATE!"), rng, choto)
        elif obostha == "khela" and jatri_pad is not None:
            lekha(W / 2 - 200, 66, "Jatri dariye ache %d m samne: sobuj pad-e thamun" % max(0, int((jatri_pad["y"] - gari_y) / 4)),
                  (0.5, 1.0, 0.6), choto)
        # chhoto nirdesh: charge / ura / bipod
        if obostha == "khela":
            if charge_obostha is not None:
                lekha(W / 2 - 150, 40, "CHARGE HOCCHE...  (chaliye dilei thambe)", (0.5, 1.0, 0.6), boro)
            elif charge_kache() is not None and abs(gari_goti) < 15 and battery < 99:
                lekha(W / 2 - 150, 40, "Charge point: pad-e thamun, nije charge hobe (free!)", (0.5, 1.0, 0.6), boro)
            elif ura_obostha is not None:
                samne_tar = [y for y in uchu_tar() if 0 < y - gari_y < 700]
                if samne_tar and int(time.time() * 4) % 2 == 0:
                    lekha(W / 2 - 170, 40, "SAMNE UCHU TAR! W chepe upore uthun", (1.0, 0.4, 0.3), boro)
                else:
                    lekha(W / 2 - 110, 40, "F chaple landing", (0.8, 0.9, 1.0), choto)
            elif ulta_baki > 0:
                lekha(W / 2 - 110, 40, "AUTO ULTE GECHE!", (1.0, 0.4, 0.3), boro)
            elif bidyut_baki > 0:
                lekha(W / 2 - 60, 40, "SHOCK!", (0.6, 0.85, 1.0) if int(time.time() * 8) % 2 else (1, 1, 1),
                      GLUT_BITMAP_HELVETICA_18)
        if lal_baki > 0 and obostha == "khela":
            # dhakka: porda-r charpashe lal frame (blending chara-o sposhto bojha jay)
            m = 6 + 60 * min(0.35, lal_baki)
            lal = (0.85, 0.08, 0.06)
            chhobi2d(0, 0, W, m, lal, -0.3)
            chhobi2d(0, H - m, W, H, lal, -0.3)
            chhobi2d(0, 0, m, H, lal, -0.3)
            chhobi2d(W - m, 0, W, H, lal, -0.3)
        lekha(W - 85, 122, "FPS %d" % int(fps), (0.8, 0.8, 0.8), choto)
        if obostha in ("khela", "thama"):
            speedometer_aanko(W - 16, 16)
        lekha(12, 12, "Camera: %s  (C)" % CAMERA_DHORON[camera_dhoron][4], (0.85, 0.85, 0.85), choto)
        if auto_chalano:
            lekha(W / 2 - 60, 12, "CHEAT: AUTO", (1, 0.4, 0.4), choto)
        # police / jonota tara korle upore majhe jhilmil sotorkota + koto pichone
        jhilik = int(time.time() * 4) % 2 == 0
        if police is not None and obostha == "khela":
            d = max(0, int((gari_y - police["y"]) / 4))
            chhobi2d(W / 2 - 185, H - 100, W / 2 + 185, H - 66, (0.10, 0.15, 0.55) if jhilik else (0.55, 0.08, 0.08))
            if police.get("katche") is not None:
                lekha(W / 2 - 160, H - 89, "POLICE BATTERY-R TAR KATCHE!", (1, 1, 1), boro)
            elif police.get("dhoreche"):
                lekha(W / 2 - 175, H - 89, "POLICE DHORECHE! A-D chepe jhakan!", (1, 1, 1), boro)
                # boro kore A <-> D (kon key chapte hobe)
                ak = (police.get("shesh_dik") or 0) > 0
                for (i, (k, jol)) in enumerate((("A", not ak), ("D", ak))):
                    kx = W / 2 - 70 + i * 100
                    chhobi2d(kx, H / 2 + 40, kx + 40, H / 2 + 80, (1.0, 0.85, 0.15) if (jol and jhilik) else (0.15, 0.15, 0.18))
                    lekha(kx + 13, H / 2 + 52, k, (0, 0, 0) if (jol and jhilik) else (1, 1, 1), GLUT_BITMAP_HELVETICA_18)
                lekha(W / 2 - 22, H / 2 + 52, "<->", (1, 1, 1), GLUT_BITMAP_HELVETICA_18)
                bar(W / 2 - 185, H - 54, 175, 12, min(1.0, police["chhuta"] / 100.0), (0.3, 0.95, 0.4), "Chhutano")
                bar(W / 2 + 10, H - 54, 175, 12, min(1.0, police["ultano"] / 100.0), (1.0, 0.3, 0.25), "Ultano")
            else:
                lekha(W / 2 - 175, H - 89, "POLICE %d m pichone! Dane-bame katun  (%d s)" % (d, max(0, int(POLICE_SOMOY - police["somoy"]) + 1)),
                      (1, 1, 1), boro)
        elif jonota and obostha == "khela":
            d = max(0, int(min(gari_y - j["y"] for j in jonota) / 4))
            chhobi2d(W / 2 - 185, H - 100, W / 2 + 185, H - 66, (0.55, 0.30, 0.05) if jhilik else (0.35, 0.15, 0.05))
            lekha(W / 2 - 170, H - 89, "JONOTA TARA KORCHE!  %d m pichone" % d, (1, 1, 1), boro)
        if khobor_baki > 0:
            w = 9 * len(khobor) + 40
            chhobi2d(W / 2 - w / 2, H - 140, W / 2 + w / 2, H - 108, (0.06, 0.07, 0.09))
            lekha(W / 2 - w / 2 + 20, H - 130, khobor, holud, boro)
        if obostha == "thama":
            porda([("THAMANO ACHE", holud, GLUT_BITMAP_HELVETICA_18),
                   ("P chepe abar cholun", (1, 1, 1), boro)])
        elif obostha == "khela_shesh":
            porda([("GAME OVER", (1.0, 0.35, 0.3), GLUT_BITMAP_HELVETICA_18),
                   (shesh_karon, (1, 1, 1), boro),
                   ("Level %d    Jatiyo khoti: %d taka" % (level, khoti), (1, 1, 1), choto),
                   ("R chepe abar shuru korun", holud, boro)], (0.16, 0.05, 0.05))
        elif obostha == "jitse":
            porda([("DIN %d SHESH! Purbachal pouchhe gechen" % din, (0.4, 1.0, 0.5), GLUT_BITMAP_HELVETICA_18),
                   ("Aajker aay: %d taka    Hate: %d taka" % (aj_aay, taka), (1, 1, 1), boro),
                   ("Jatiyo khoti: %d taka" % khoti, (1, 1, 1), choto),
                   ("B : Bari firi (hishab dekhe khela shesh)", holud, boro),
                   ("K : Arek khep (Din %d, %s - aro kothin)" % (din + 1, DIN_KAL[din % 3].lower()), holud, boro)])
        elif obostha == "hishab":
            m = int(mot_somoy)
            porda([("BARI FIRLAM - AJKER HISHAB", (0.4, 1.0, 0.5), GLUT_BITMAP_HELVETICA_18),
                   ("Koto din chalalam: %d" % din, (1, 1, 1), boro),
                   ("Hate taka: %d    Jatri: %d jon" % (taka, mot_jatri), (1, 1, 1), boro),
                   ("Mot somoy: %d min %d s    Jatiyo khoti: %d taka" % (m // 60, m % 60, khoti), (1, 1, 1), choto),
                   ("Enter / R chepe notun kore khelun", holud, boro)])
        if din_banner > 0 and obostha == "khela":
            w = 360
            chhobi2d(W / 2 - w / 2 - 4, H / 2 + 96, W / 2 + w / 2 + 4, H / 2 + 184, (0.98, 0.78, 0.12))
            chhobi2d(W / 2 - w / 2, H / 2 + 100, W / 2 + w / 2, H / 2 + 180, (0.08, 0.10, 0.14), -0.45)
            t = "DIN %d  -  %s" % (din, DIN_KAL[kal()])
            lekha(W / 2 - 6 * len(t), H / 2 + 150, t, holud, boro)
            t2 = "Traffic beshi, police aro druto!"
            lekha(W / 2 - 5 * len(t2), H / 2 + 116, t2, (1, 1, 1), boro)
    hud_shesh()


def show_screen():
    tint_chalu(True)               # bikel/raat-er rong (din anujayi)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, JANALA_W, JANALA_H)

    camera_thik_koro()

    global bhitore_sajao, dol_bondho
    akash_aanko()                  # akash shobar pichone, tai shoja aanka
    if GOBHIRATA_CHALU:
        glClear(GL_DEPTH_BUFFER_BIT)   # akash shob somoy pichone thakuk (depth muche feli)
    painter_shuru(*cam_dekha)      # ekhon theke shob jinish list-e jome
    global rekord
    if GOBHIRATA_CHALU:
        # depth test chalu: OpenGL nijei kache-dur thik kore, tai list-e jomano/sajano lage na,
        # shob shoja aanka hoy (Python-e sajano-r kaj bad -> FPS onek bare)
        rekord = False
    porer_elaka = level < 9 and gari_y + DEKHA > GATE_Y - 100
    global CLIP_UPOR
    if porer_elaka:
        CLIP_UPOR = GATE_Y          # ei elakar jinish gate porjonto; opare porer elaka (niche)
    rasta_aanko()
    pash_aanko()
    nam_board_aanko()
    brac_aanko()
    gate_aanko()
    bhitore_sajao = True           # gari/manush: bhitorer ongsho-o dur theke kache sajano
    traffic_aanko()
    bhitore_sajao = False
    signal_aanko()
    bhitore_sajao = True
    pedestrian_aanko()
    chhintai_aanko()
    jatri_aanko()
    bhitore_sajao = False
    charge_station_aanko()
    rastar_kaj_aanko()
    tar_aanko()
    ura_chhaya_aanko()
    ulta_shahajjo_aanko()
    CLIP_UPOR = 1e9
    if porer_elaka:
        porer_elaka_aanko()
    bhitore_sajao = True
    # chalok/jatri camera hole camera rickshaw-er bhitore: tar ongsho-gulo onno jinisher
    # sathe alada alada sajano lage
    dol_bondho = camera_dhoron in (1, 2) and pichone_baki <= 0
    rickshaw_aanko()
    dol_bondho = False
    bhasa_aanko()
    bhitore_sajao = False
    if not GOBHIRATA_CHALU:
        painter_shesh()            # dur theke kache aanka (shudhu depth test bondho thakle)

    hud_aanko()
    glutSwapBuffers()


def soja_gl_koro():
    # Depth test chalu thakle painter-er list kokhono lage na (rekord shob somoy False), tai
    # amader choto wrapper (bindu, rong_dao ...) protibar "rekord?" check kore shudhu OpenGL-ke
    # dake. Protita frame-e ~13 hajar bindu - wrapper bad dile Python-er kaj onek kome.
    global bindu, rong_dao, aanka_shuru, aanka_shesh, mat_dhoro, mat_chharo, sorao, ghorao, boro_koro
    bindu, rong_dao = glVertex3f, glColor3f
    aanka_shuru, aanka_shesh = glBegin, glEnd
    mat_dhoro, mat_chharo = mat_dhoro_gune, mat_chharo_gune
    sorao, ghorao, boro_koro = sorao_gune, ghorao_gune, boro_koro_gune


DIN_KAL = ["SOKAL", "BIKEL", "RAAT"]
DIN_RONG = [None, (1.06, 0.86, 0.66), (0.30, 0.33, 0.52)]    # rong-er gun (sokal-e kichu na)
AKASH_RONG = [((0.90, 0.88, 0.80), (0.78, 0.85, 0.92), (0.50, 0.70, 0.92)),     # nich, majh, upor
              ((0.98, 0.76, 0.50), (0.95, 0.64, 0.42), (0.55, 0.52, 0.70)),
              ((0.10, 0.12, 0.22), (0.05, 0.07, 0.16), (0.02, 0.03, 0.09))]


def kal():
    # 0 sokal, 1 bikel, 2 raat
    return (din - 1) % 3


def raat():
    return kal() == 2


def rong_tint(r, g, b):
    # bikel/raat-e shob rong-ke ei gun diye gun kori (alo/lighting lage na, shudhu rong)
    t = DIN_RONG[kal()]
    glColor3f(min(1.0, r * t[0]), min(1.0, g * t[1]), min(1.0, b * t[2]))


def alo_rong(r0, r1):
    # batti / headlight (khub ujjol holud-sada): raate-o jole, tint hoy na
    return r0 >= 0.99 and r1 >= 0.9


TINT_ON = False          # ei frame-e rong-e tint lagche kina (box() druto jante pare)
RONG_EKHON = rong_dao    # ekhonkar rong_dao (box()-er jonno)


def tint_chalu(chalu):
    # 3D aankar somoy tint, HUD aankar somoy na
    global rong_dao, TINT_ON, RONG_EKHON
    if not GOBHIRATA_CHALU:
        return
    TINT_ON = chalu and kal() != 0
    rong_dao = rong_tint if TINT_ON else glColor3f
    RONG_EKHON = rong_dao


LOC_STACK = []


def mat_dhoro_gune():
    # koto gobhire glPushMatrix achi gune rakhi: 0 hole box() jane se "jogot"-er (world) x,y,z-e,
    # tokhon camera-r ulto diker mukh (je mukh dekha-i jay na) aanke na -> onek kom glVertex.
    # Sathe camera-ke "local" x,y,z-e ana thake (loc_cam), tai ghurano jinish-eo shudhu dekha mukh.
    global mat_gobhir
    mat_gobhir += 1
    LOC_STACK.append(loc_cam)
    glPushMatrix()


def mat_chharo_gune():
    global mat_gobhir, loc_cam
    mat_gobhir -= 1
    loc_cam = LOC_STACK.pop()
    glPopMatrix()


def sorao_gune(x, y, z):
    global loc_cam
    glTranslatef(x, y, z)
    lx, ly, lz = loc_cam
    loc_cam = (lx - x, ly - y, lz - z)


def ghorao_gune(kon, ax, ay, az):
    global loc_cam
    glRotatef(kon, ax, ay, az)
    if kon == 0:
        return
    px, py, pz = loc_cam
    if ax == 0 and ay == 0:
        # z-ok-er chardike ghora (shobcheye beshi): 2D ghurano
        r = math.radians(kon) if az > 0 else -math.radians(kon)
        co, si = math.cos(r), math.sin(r)
        loc_cam = (co * px + si * py, -si * px + co * py, pz)
        return
    l = math.sqrt(ax * ax + ay * ay + az * az)
    ax, ay, az = ax / l, ay / l, az / l
    r = math.radians(kon)
    co, si = math.cos(r), math.sin(r)
    t = 1 - co
    r00 = t * ax * ax + co;      r01 = t * ax * ay - si * az; r02 = t * ax * az + si * ay
    r10 = t * ax * ay + si * az; r11 = t * ay * ay + co;      r12 = t * ay * az - si * ax
    r20 = t * ax * az - si * ay; r21 = t * ay * az + si * ax; r22 = t * az * az + co
    loc_cam = (r00 * px + r10 * py + r20 * pz, r01 * px + r11 * py + r21 * pz, r02 * px + r12 * py + r22 * pz)


def boro_koro_gune(sx, sy, sz):
    global loc_cam
    glScalef(sx, sy, sz)
    lx, ly, lz = loc_cam
    loc_cam = (lx / sx if sx else lx, ly / sy if sy else ly, lz / sz if sz else lz)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(JANALA_W, JANALA_H)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"Tesla Chaalai")
    if GOBHIRATA_CHALU:
        glEnable(GL_DEPTH_TEST)        # buX Lab Plan niyom 5: GL_Depth() use kora jabe
        soja_gl_koro()

    glutDisplayFunc(show_screen)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)
    glutIdleFunc(idle)

    glutMainLoop()


if __name__ == "__main__":
    main()
