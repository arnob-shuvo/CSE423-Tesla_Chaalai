# CSE423 Lab Project TESLA CHAALAI, Section 08, Group 9
# Md Asraful Islam Emon 21301012 Feature 1, 2, 3
# Shuvo Datta 21101241 Feature 4, 5, 6
# Nowrin Tanhiad 23301677 Feature 7, 8, 9
# SADHARON 1 theke 5 common ongsho, tinjoner i
# Shudhu Lab 3 template er OpenGL function ar depth test, project niyom 5
# Enter shuru, W gas, S brake, A D ghora, Space shokto brake, F ura
# C camera, V pichone dekho, H horn, P thamao, R abar shuru, X cheat, G graphics, N din raat
# Ctrl F diye FEATURE 4 ba SADHARON 2 likhe khujun

import OpenGL
OpenGL.ERROR_CHECKING = False
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import time
import random

# SADHARON 1 common

JANALA_W, JANALA_H = 1280, 720  # boro janala 16 9
GOBHIRATA_CHALU = True  # Depth test GL DEPTH TEST
fovY = 62
ANSH = 4000.0  # ager thik thak 0 4000 elaka ke dui bar
RASTA_LOMBA = 8600  # rasta kotodur lomba Y dik


def dui_bar(lst):  # ager 0 4000 er jinish
    return [float(y) for y in lst] + [float(y) + ANSH for y in lst]


RASTA_CHORA = 760  # rasta r chora X dik, majhe divider
FUTPATH_CHORA = 60
ager_somoy = None
quadric = None
level = 1  # 1 gramer rasta
cam_x, cam_y = 0.0, 0.0  # camera kothay
cam_dekha = (0.0, -100.0, 100.0, 0.0, 0.0, 0.0)  # camera chokh x,y,z, takano x,y,z
DEKHA = 1600  # koto dur porjonto aanka hobe
DEKHA_LOKKHO = 1600  # DEKHA dhire dhire ei dike jay
HALKA = False  # G graphics LOW
LOD_DUR = 900.0  # er beshi dure gari police shudhu mota box
CHHOTO_DUR, CHHOTO_ANUPAT = 450.0, 0.012  # dure r chhoto jinish bad LOW e 250, 0.02
fps = 0.0
fps_gona = 0
fps_shuru = 0.0


def get_quadric():
    global quadric
    if quadric is None:
        quadric = gluNewQuadric()
    return quadric


def gari_atka():  # ei somoy chalok gari chalate pare na
    return ulta_baki > 0 or bidyut_baki > 0 or truck_shesh_baki > 0


SHURU_TAKA = 500
obostha = "shuru"
lifespan = 100.0  # protita level e 100 percent theke shuru
dhakka = 0  # sadharon dhakka r shonkha
taka = SHURU_TAKA  # khelar bhitorer taka
khoti = 0  # jatiyo khoti
level_somoy = 0.0  # ei level e koto second laglo
khobor = ""  # porda r majhe choto khobor
khobor_baki = 0.0
shesh_karon = ""  # keno khela shesh holo
kapuni_baki = 0.0  # porda kapbe screen shake aro koto second
lal_baki = 0.0  # dhakka r por porda r dhare lal frame aro
auto_chalano = False  # cheat X chaple rickshaw nije chole
din = 1  # kotodin khep cholche
mot_somoy = 0.0  # shob mile koto second chalalam
mot_jatri = 0  # shob mile koyjon jatri pouchhe dilam
din_banner = 0.0  # DIN 2 BIKEL boro lekha koto second


def khobor_dao(lekha, somoy=2.5):
    global khobor, khobor_baki
    khobor = lekha
    khobor_baki = somoy


def khela_shesh(karon):
    global obostha, shesh_karon, kapuni_baki
    obostha = "khela_shesh"
    shesh_karon = karon
    kapuni_baki = 0.6

# SADHARON 2 common

rekord = False  # Lab er 3D template e
kaj_list = []  # gobhirota, kaj., sajao
dol = None  # ekhon je jinish aanka hocche tar kaj gulo
dol_gobhir = 0
dol_sajao = False
guchchho_na = False  # True hole puro jinish ek guchchho
dol_ek = False
dol_bondho = False
lagano = False  # True hole notun kaj ager kaj er gaye
bhitore_sajao = False  # True hole jinish er bhitorer kaj o dur
pichon_list = []  # diganter deyal shobar age
mati_list = []  # rasta matir stor
upor_mati_list = []  # flyover er rasta matir porer stor
mati_jor = False  # True hole jinish ta jor kore matir stor e
cur_ops = ()  # ekhon porjonto kon kon
cur_M = (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0)  # local tarpor world
loc_cam = (0.0, 0.0, 0.0)  # camera local hisebe kothay
mat_stack = []
cur_rong = (1.0, 1.0, 1.0)
cur_block = None
chokh = (0.0, 0.0, 0.0)  # camera world
drishti = (0.0, 1.0, 0.0)  # camera kon dike takiye ache
drishti3 = (0.0, 1.0, 0.0)
dol_ref = None  # gari r nijer frame


def painter_shuru(ex, ey, ez, tx, ty, tz):  # frame er shuru te
    global rekord, kaj_list, mati_list, pichon_list, upor_mati_list, cur_ops, cur_M, loc_cam, mat_stack, chokh, drishti
    global dol, dol_gobhir, drishti3
    dx, dy, dz = tx - ex, ty - ey, tz - ez
    chokh = (ex, ey, ez)
    l3 = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0
    drishti3 = (dx / l3, dy / l3, dz / l3)
    lh = math.sqrt(dx * dx + dy * dy)
    if lh > 1.6 * abs(dz):
        drishti = (dx / lh, dy / lh, 0.0)  # shudhu matir somantorale durotto
    else:
        l = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0  # upor theke dekha camera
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


def dol_shuru():  # ekta jinish gach bari gari shuru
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
            guchchho = [dol[0]]  # likhar kram e pashapashi ar kache kache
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
    r00 = t * ax * ax + co;      r01 = t * ax * ay - si * az; r02 = t * ax * az + si * ay  # rotation matrix
    r10 = t * ax * ay + si * az; r11 = t * ay * ay + co;      r12 = t * ay * az - si * ax
    r20 = t * ax * az - si * ay; r21 = t * ay * az + si * ax; r22 = t * az * az + co
    a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
    cur_M = (a * r00 + b * r10 + c * r20, a * r01 + b * r11 + c * r21, a * r02 + b * r12 + c * r22,
             d * r00 + e * r10 + f * r20, d * r01 + e * r11 + f * r21, d * r02 + e * r12 + f * r22,
             g * r00 + h * r10 + i * r20, g * r01 + h * r11 + i * r21, g * r02 + h * r12 + i * r22,
             tx, ty, tz)
    cur_ops = cur_ops + ((1, kon, ax, ay, az),)
    px, py, pz = loc_cam
    loc_cam = (r00 * px + r10 * py + r20 * pz, r01 * px + r11 * py + r21 * pz, r02 * px + r12 * py + r22 * pz)  # ulta ghuriye camera ke local e ana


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


def gobhirota(wx, wy, wz):  # camera theke samner dike koto dur
    return (wx - chokh[0]) * drishti[0] + (wy - chokh[1]) * drishti[1] + (wz - chokh[2]) * drishti[2]


def kaj_rakho(cx, cy, cz, dhoron, data, mati=False):
    wx, wy, wz = world_bindu(cx, cy, cz)
    if mati_jor:
        upor_mati_list.append((0.0, cur_ops, dhoron, data, 0.0))
        return
    if mati:
        mati_list.append((0.0, cur_ops, dhoron, data, 0.0))  # matir stor
        return
    g = gobhirota(wx, wy, wz)
    if dol is not None:
        if dol_sajao and lagano and dol:
            g2 = dol[-1][4] - 0.001  # ager jinish er gaye lagano
        elif dol_sajao:
            g2 = gari_frame_gobhir(wx, wy, wz)
        else:
            g2 = g
        dol.append((g, cur_ops, dhoron, data, g2))
    else:
        kaj_list.append((g, [(g, cur_ops, dhoron, data, g)]))


def gari_frame_gobhir(wx, wy, wz):  # gari r nijer frame e
    global dol_ref
    if dol_ref is None:
        a, b, c, d, e, f, g, h, i, tx, ty, tz = cur_M
        ax = (a, d, g); ay = (b, e, h); az = (c, f, i)  # frame er tin aksh scale bad diye
        def norm(v):
            l = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) or 1.0
            return (v[0] / l, v[1] / l, v[2] / l)
        ax, ay, az = norm(ax), norm(ay), norm(az)
        vx = drishti3[0] * ax[0] + drishti3[1] * ax[1] + drishti3[2] * ax[2]
        vy = drishti3[0] * ay[0] + drishti3[1] * ay[1] + drishti3[2] * ay[2]
        vz = drishti3[0] * az[0] + drishti3[1] * az[1] + drishti3[2] * az[2]
        l = math.sqrt(vx * vx + vy * vy)
        if l < 1.6 * abs(vz):
            dol_ref = drishti3  # upor theke dekha 3D durotto
        else:
            vx, vy = vx / l, vy / l
            dol_ref = (ax[0] * vx + ay[0] * vy, ax[1] * vx + ay[1] * vy, ax[2] * vx + ay[2] * vy)  # gari r frame er matir somantorale dik
    return (wx - chokh[0]) * dol_ref[0] + (wy - chokh[1]) * dol_ref[1] + (wz - chokh[2]) * dol_ref[2]


def block_kato():  # khola glBegin block er majhe box golok ele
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
        pichon_list.append((0.0, cur_ops, 0, data, 0.0))  # camera r charpashe diganter deyal
        return
    cx, cy, cz = sx / n, sy / n, sz / n
    mati = zmax - zmin < 1.0 and world_bindu(cx, cy, cz)[2] < 16.0  # chapta ar matir kache
    if dol is None and not mati and not mati_jor and (xmax - xmin > 300 or ymax - ymin > 300):
        rong = data[0]  # lomba jinish divider, tar, deyal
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


def quad_tukra(tukra):  # ekta quad rong shoho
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
        kaj_rakho(cx, cy, cz, 0, tukra, True)  # chapta nichu matir stor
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


def painter_shesh():  # shob jinish dur theke kache aanka
    global rekord
    rekord = False
    kaj_list.sort(key=lambda k: k[0], reverse=True)
    shob = pichon_list + mati_list + upor_mati_list
    for (_, kaj) in kaj_list:
        shob.extend(kaj)
    age_ops = None
    quad_cholche = False
    bindu_gl, rong_gl, lomba = glVertex3f, glColor3f, len  # local nam Python e druto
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

# SADHARON 3 common


def samner_dik(kon_degree):  # gari r mukh kon degree hole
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
bostu_y = None  # ghurano local jinish aankar shomoy tar
cam_pichone = False  # camera pichone takiye ache V
cam_pash = False  # camera onekta pashe takiye ache


def dhuli(rong, y):
    yy = bostu_y if bostu_y is not None else y
    f = (yy - gari_y - 150.0) / (DEKHA + 250.0)
    if f <= 0:
        return rong
    f = f * 1.05
    if f > 0.86:
        f = 0.86  # aanka r shesh shimanay prai kuasha r rong
    return (rong[0] + (JHAPSA[0] - rong[0]) * f,
            rong[1] + (JHAPSA[1] - rong[1]) * f,
            rong[2] + (JHAPSA[2] - rong[2]) * f)


ek_sathe = False  # True hole box nije glBegin glEnd kore na
mat_gobhir = 0  # koyta glPushMatrix er bhitore achi
ek_pash = False  # True hole shudhu camera r dike r pash


def box_shuru():
    global ek_sathe
    if rekord:
        dol_shuru()  # painter ek box shuru.box shesh ekta
        aanka_shuru(GL_QUADS)  # box nije alada kaj hoy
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


def box(x, y, z, sx, sy, sz, rong, shob=False):  # x,y,z kendro, sx,sy,sz size
    if not rekord:
        by = bostu_y if bostu_y is not None else (y if mat_gobhir == 0 else None)  # dure r chhoto jinish
        if by is not None:
            dur = by - gari_y
            if dur > CHHOTO_DUR and max(sx, sy, sz) < dur * CHHOTO_ANUPAT:
                return
            if mat_gobhir == 0:
                if cam_pichone:
                    if y - sy / 2.0 > cam_y + 60:
                        return  # pichone takale camera r pichon ulta dike
                elif y + sy / 2.0 < cam_y - 60 and not cam_pash:
                    return  # camera r pichone
                elif sx > 60 and abs(z - cam_z) < sz / 2.0 + 25 and abs(y - cam_y - 30) < sy / 2.0 + 55 \
                        and abs(x - cam_x) < sx / 2.0 + 10:
                    return  # rastar upor er chora jinish
    rong = dhuli(rong, y)
    r0, r1, r2 = rong
    hx, hy, hz = sx / 2.0, sy / 2.0, sz / 2.0
    x1, x2, y1, y2, z1, z2 = x - hx, x + hx, y - hy, y + hy, z - hz, z + hz
    if rekord:
        if bostu_y is not None:  # dure r khub chhoto jinish
            dur = bostu_y - gari_y
            if dur > 650 and max(sx, sy, sz) < dur * 0.011:
                return
        lx, ly, lz = loc_cam  # painter shudhu camera r dike r mukh gulo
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
            mati = not cur_ops and z2 <= 18 and (sx > 80 or sy > 80 or (z1 < 1 and z2 <= 16))  # rastar dhare lomba nichu slab
            if dol is None and not mati and not mati_jor and (sx > 300 or sy > 300):
                box_tukra(x1, x2, y1, y2, z1, z2, d)
            else:
                kaj_rakho(x, y, z, 0, d, mati)
        return
    bindu = glVertex3f  # ekhane rekord nei
    if TINT_ON and ((r0 >= 0.99 and r1 >= 0.9) or (r0 >= 0.94 and r1 <= 0.16 and r2 <= 0.16)):
        rong_dao = glColor3f  # batti bikel raate o ujjol tint chara
    else:
        rong_dao = RONG_EKHON
    if mat_gobhir == 0 and GOBHIRATA_CHALU:
        cz = cam_dekha[2]  # jogot er x,y,z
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
        lx, ly, lz = loc_cam  # ghurano sorano jinish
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
    rong_dao(r0, r1, r2)  # upor
    bindu(x1, y1, z2); bindu(x2, y1, z2); bindu(x2, y2, z2); bindu(x1, y2, z2)
    if shob or not ek_pash or cam_x > x:
        rong_dao(r0 * 0.62, r1 * 0.62, r2 * 0.62)  # ar x dan pash
        bindu(x2, y1, z1); bindu(x2, y2, z1); bindu(x2, y2, z2); bindu(x2, y1, z2)
    if shob or not ek_pash or cam_x < x:
        rong_dao(r0 * 0.80, r1 * 0.80, r2 * 0.80)  # x bam pash, rodh porche
        bindu(x1, y1, z1); bindu(x1, y1, z2); bindu(x1, y2, z2); bindu(x1, y2, z1)
    rong_dao(r0 * 0.92, r1 * 0.92, r2 * 0.92)  # y pichon, camera r dike
    bindu(x1, y1, z1); bindu(x2, y1, z1); bindu(x2, y1, z2); bindu(x1, y1, z2)
    if shob:
        rong_dao(r0 * 0.70, r1 * 0.70, r2 * 0.70)  # ar y samne
        bindu(x1, y2, z1); bindu(x1, y2, z2); bindu(x2, y2, z2); bindu(x2, y2, z1)
        rong_dao(r0 * 0.45, r1 * 0.45, r2 * 0.45)  # nich
        bindu(x1, y1, z1); bindu(x1, y2, z1); bindu(x2, y2, z1); bindu(x2, y1, z1)
    if not ek_sathe:
        aanka_shesh()


def box_tukra(x1, x2, y1, y2, z1, z2, d):  # lomba box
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
        if lz > z2:  # d te je kram e mukh chilo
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


def golok_bhag(y):  # kache r golok beshi tukra
    dur = abs(y - gari_y)
    if dur < 700:
        return 18, 12
    if dur < 1300:
        return 12, 9
    return 9, 7


def golok(x, y, z, r, rong):  # golok niche garo
    rong = dhuli(rong, y)
    if alo_rong(rong[0], rong[1]) and kal() != 0:
        glColor3f(*rong)  # batti raate o ujjol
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


def dondo(x, y, z, r, uchchota, rong):  # ulombo cylinder z dike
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


def quad_v(x1, y1, x2, y2, z, rong):  # glBegin GL QUADS er bhitore dakte hoy
    rong_dao(*dhuli(rong, y1))
    bindu(x1, y1, z)
    bindu(x2, y1, z)
    bindu(x2, y2, z)
    bindu(x1, y2, z)


def chhaya(x, y, sx, sy, z=1.8, k=0.62):  # rastar upor chhaya
    quad_aanko(x - sx / 2, y - sy / 2, x + sx / 2, y + sy / 2, z, rong_gun(PITCH_RONG, k))


CLIP_NICHE, CLIP_UPOR = -1e9, 1e9  # ei y seemar baire aanka hoy na


def dekha_jay(y, age=1900, pichone=350):  # camera r samne pichone ei range er
    nich = gari_y - pichone
    if not cam_pichone and cam_y - 80 < nich:
        nich = cam_y - 80  # camera aro pichone thakle
    return nich < y < gari_y + min(age, DEKHA) and CLIP_NICHE <= y <= CLIP_UPOR


ALO_PUL_Z = 1.25  # rasta z 1 ar lane dag z 1.5 er thik


def alo_pul_aanko(gulo, r, sada=False):  # raate street light er niche rastay gol
    t = DIN_RONG[2]
    majh = (0.80, 0.80, 0.70) if sada else (0.82, 0.62, 0.28)  # LED Gulshan 300 Feet sodium
    madhya = (0.50, 0.49, 0.44) if sada else (0.50, 0.38, 0.19)
    n = 8 if HALKA else 14
    aanka_shuru(GL_QUADS)
    for (bx, by, *bz) in gulo:
        z = ALO_PUL_Z + (bz[0] if bz else 0.0)
        d = dhuli(PITCH_RONG, by)
        kinar = (d[0] * t[0], d[1] * t[1], d[2] * t[2])
        f = 1.0 - min(1.0, max(0.0, (by - gari_y - 700.0) / (DEKHA + 250.0)) * 0.9)  # dure o jole
        mj = tuple(k + (m - k) * f for (m, k) in zip(majh, kinar))
        md = tuple(k + (m - k) * f for (m, k) in zip(madhya, kinar))
        for i in range(n):
            a1, a2 = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n
            c1, s1, c2, s2 = math.cos(a1), math.sin(a1) * 0.8, math.cos(a2), math.sin(a2) * 0.8
            glColor3f(*mj); bindu(bx, by, z); bindu(bx, by, z)
            glColor3f(*md); bindu(bx + c2 * r * 0.45, by + s2 * r * 0.45, z); bindu(bx + c1 * r * 0.45, by + s1 * r * 0.45, z)
            bindu(bx + c1 * r * 0.45, by + s1 * r * 0.45, z); bindu(bx + c2 * r * 0.45, by + s2 * r * 0.45, z)
            glColor3f(*kinar); bindu(bx + c2 * r, by + s2 * r, z); bindu(bx + c1 * r, by + s1 * r, z)
    aanka_shesh()


def gol_chhaya(x, y, r, z, rong):  # matite gol moto chhaya
    rong_dao(*dhuli(rong, y))
    a, b = r * 0.92, r * 0.38
    bindu(x - a, y - b * 0.8, z); bindu(x + a, y - b * 0.8, z)
    bindu(x + a, y + b * 0.8, z); bindu(x - a, y + b * 0.8, z)
    bindu(x - b, y - a * 0.8, z); bindu(x + b, y - a * 0.8, z)
    bindu(x + b, y + a * 0.8, z); bindu(x - b, y + a * 0.8, z)


def fita(ax, ay, az, bx, by, bz, chora):  # a theke b porjonto patla fita
    bindu(ax - chora, ay, az); bindu(ax + chora, ay, az)
    bindu(bx + chora, by, bz); bindu(bx - chora, by, bz)


def pata(px, py, pz, kon, lomba, chora, jhul):  # px,py,pz theke kon dike ekta pata
    c, s_ = math.cos(kon), math.sin(kon)
    tx, ty, tz = px + c * lomba, py + s_ * lomba, pz - jhul
    ox, oy = -s_ * chora, c * chora
    bindu(px + ox, py + oy, pz); bindu(px - ox, py - oy, pz)
    bindu(tx - ox * 0.3, ty - oy * 0.3, tz); bindu(tx + ox * 0.3, ty + oy * 0.3, tz)


AKKHOR = {  # Rastar pashe shohore rastar upore sobuj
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
    tukra = []  # lekhar pixel gulo ekbar i hishab kori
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


def lekha_chouko(text):  # lekha tukra r upor niche eki
    ch = LEKHA_CHOUKO.get(text)
    if ch is not None:
        return ch
    khola = {}  # a, b tarpor r niche, r upor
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


def lekha_3d(text, cx, y, z_niche, pixel, rong, jole=False):  # y tole camera r dike mukh kore lekha
    by = bostu_y if bostu_y is not None else (y if mat_gobhir == 0 else None)
    if by is not None and (by - gari_y > 950 or (by - gari_y > 600 and pixel < 2.5)):
        return  # dure r chhoto lekha pora jay na aanki na
    if jole and not rekord:
        glColor3f(*rong)  # alo jola lekha raater tint lage na
    else:
        rong_dao(*rong)
    x0 = cx - len(text) * 6 * pixel / 2
    for (a, b, r1, r2) in lekha_chouko(text):
        z1, z2 = z_niche + r1 * pixel, z_niche + r2 * pixel
        xa, xb = x0 + a * pixel, x0 + b * pixel
        bindu(xa, y, z1)
        bindu(xb, y, z1)
        bindu(xb, y, z2)
        bindu(xa, y, z2)


def lekha_pashe(text, x, cy, z_niche, pixel, rong, jole=False):  # lekha 3d er moto
    if jole and not rekord:
        glColor3f(*rong)
    else:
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


def manush_aanko(x, y, kon, pa, jama, lungi, ragi=False, lathi=False):  # ekjon manush pa dol khay
    global bostu_y
    if y - gari_y > 450 or (y < gari_y - 250 and not cam_pichone):
        box_shuru()  # dure ba pichone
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
    box(0, 0, 20, 12, 7, 12, lungi)  # lungi
    box(0, 0, 33, 13, 7, 16, jama)  # jama
    box(0, 0, 44, 7, 7, 7, (0.58, 0.40, 0.26))  # matha
    box(0, 0, 48.5, 7.5, 7.5, 2.5, (0.08, 0.08, 0.08))  # chul
    box_shesh()
    for s in (-1, 1):
        mat_dhoro()
        sorao(s * 8.5, 0, 39)
        if ragi and s == 1:
            ghorao(160 + math.sin(pa * 1.5) * 20, 1, 0, 0)  # hat upore tola ghushi slogan
        else:
            ghorao(-dol * s, 1, 0, 0)
        box(0, 0, -7, 3, 3, 14, jama)
        if ragi and s == 1 and lathi:
            box(0, 0, -22, 1.6, 1.6, 34, (0.45, 0.30, 0.15))  # lathi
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


def jhilik_rekha(ax, ay, az, bx, by, bz, n=6, chora=0.9):  # a theke b porjonto aka baka bidyut er
    px, py, pz = ax, ay, az
    for i in range(1, n + 1):
        f = i / float(n)
        qx = ax + (bx - ax) * f + (random.uniform(-6, 6) if i < n else 0)
        qy = ay + (by - ay) * f + (random.uniform(-6, 6) if i < n else 0)
        qz = az + (bz - az) * f + (random.uniform(-5, 5) if i < n else 0)
        bindu(px - chora, py, pz); bindu(px + chora, py, pz)
        bindu(qx + chora, qy, qz); bindu(qx - chora, qy, qz)
        px, py, pz = qx, qy, qz


def phuliki(x, y, z, n, r):  # chhoto holud sada agun er kona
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

# SADHARON 4 common

HALF = RASTA_CHORA / 2  # Bangladesh e gari baam dik diye chole
DIVIDER = 14  # divider er ordhek chora
PITCH_RONG = (0.40, 0.41, 0.42)
FUTPATH_X = HALF + FUTPATH_CHORA
LANE_CHORA = 163  # ekta lane er chora 3.5 m


def rastar_map_thik_koro():  # level 9 300 feet expressway
    global HALF, DIVIDER, FUTPATH_X, LANE_X_9
    if level == 9:
        HALF, DIVIDER = 70 + 4 * LANE_CHORA, 70
    else:
        HALF, DIVIDER = RASTA_CHORA / 2, 14
    FUTPATH_X = HALF + FUTPATH_CHORA
    LANE_X_9 = HALF


J_SHURU, J_NICH, J_UTHA, J_SHESH = 800.0, 1350.0, 2650.0, 3200.0  # dhal shuru, niche, uthte shuru, shesh
J_Y = 2000.0  # roundabout er kendro
J_GOBHIR = 250.0  # underpass koto niche
J_RING = (300.0, 640.0)  # roundabout ring er bhitor baire bahu
LANE_X_9 = 70 + 4 * LANE_CHORA  # underpass er baire r deyal x main
SERVICE_CHORA = 3 * LANE_CHORA  # service road 3 lane


def j_dhal(y):  # underpass er tol koto niche
    if y <= J_SHURU or y >= J_SHESH:
        return 0.0
    if J_NICH <= y <= J_UTHA:
        return J_GOBHIR
    f = (y - J_SHURU) / (J_NICH - J_SHURU) if y < J_NICH else (J_SHESH - y) / (J_SHESH - J_UTHA)
    return J_GOBHIR * f * f * (3 - 2 * f)


def j_niche(x, y):  # x, y te rasta r uchchota
    if level == 9 and DIVIDER - 4 < abs(x) < LANE_X_9 + 4:
        return -j_dhal(y)
    return 0.0


def urar_bhag():  # 0 mati te underpass er dhal mene chole
    return min(1.0, gari_z / 50.0)


def gari_jomi_z():  # rickshaw er niche jomi koto niche
    return j_niche(gari_x, gari_y) * (1.0 - urar_bhag())


def ring_er_niche(x, y):  # 300 Feet er roundabout ring er thik nich
    return level == 9 and j_dhal(y) > 60 and math.hypot(x, y - J_Y) < J_RING[1] + 60


def j_baad(ta, tb):  # level 9 e ta, tb theke underpass er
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


def akash_aanko():  # diganter kache jhapsa sada
    ak = AKASH_RONG[kal()]
    if brishti:
        ak = tuple(tuple(c * 0.55 + g * 0.45 for c, g in zip(row, (0.55, 0.58, 0.62) if kal() != 2 else (0.14, 0.16, 0.22)))  # megla akash dhusor er dike
                   for row in ak)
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
        glColor3f(*ak[0])  # nicher patti dhulo jhapsa
        bindu(c1, s1, -200); bindu(c2, s2, -200)
        glColor3f(*ak[1])
        bindu(c2, s2, 500); bindu(c1, s1, 500)
        glColor3f(*ak[1])  # uporer patti nil
        bindu(c1, s1, 500); bindu(c2, s2, 500)
        glColor3f(*ak[2])
        bindu(c2, s2, 2600); bindu(c1, s1, 2600)
    aanka_shesh()
    glColor3f(*ak[2])  # chad
    aanka_shuru(GL_QUADS)
    bindu(-R, -R, 2600); bindu(R, -R, 2600); bindu(R, R, 2600); bindu(-R, R, 2600)
    aanka_shesh()
    if raat():
        aanka_shuru(GL_QUADS)  # tara chhoto sada bindu r moto quad
        glColor3f(0.95, 0.95, 0.85)
        for (tx, ty) in TARA:
            bindu(tx, ty, 2590); bindu(tx + 14, ty, 2590); bindu(tx + 14, ty + 14, 2590); bindu(tx, ty + 14, 2590)
        aanka_shesh()
    mat_chharo()
    if raat():
        return  # raate megh na
    for (mx, my, mz, mr) in MEGH:
        rong_dao(0.97, 0.97, 0.97)
        for (ox, oz, k) in ((0, 0, 1.0), (mr * 1.1, -10, 0.7), (-mr * 1.1, -12, 0.65), (mr * 0.4, 18, 0.7)):
            mat_dhoro()
            sorao(mx + ox, my, mz + oz)
            boro_koro(1.6, 1.0, 0.55)
            gol_aanko(mr * k, 14, 10)
            mat_chharo()


CR_ADH = 105.0  # chourastar ara ari rastar ordhek chora


def chourasta_gulo():
    if level != 6:
        return []
    return [sg[0] + 85 + CR_ADH for sg in signals]


def chourastay(y, pad=0.0):
    for c in chourasta_gulo():
        if abs(y - c) < CR_ADH + pad:
            return True
    return False


def tukra_kato(a, b, pad=0.0):  # a.b ke chourastar jayga bad diye tukra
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


def chourasta_aanko():  # ara ari rasta pitch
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
        x = -HALF + 6  # opar er zebra amar rasta r upor ar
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
    g1, g2 = max(-400, CLIP_NICHE), min(RASTA_LOMBA + 3000, CLIP_UPOR)  # mati ghash dure
    if level == 9 and g1 < J_SHESH and g2 > J_SHURU:
        for (ya, yb) in ((g1, J_SHURU), (J_SHESH, g2)):  # underpass er gorto r upor mati nei
            if ya < yb:
                quad_aanko(-3000, ya, 3000, yb, 0, (0.55, 0.62, 0.42))
        a, b = max(g1, J_SHURU), min(g2, J_SHESH)
        quad_aanko(-3000, a, -LANE_X_9, b, 0, (0.55, 0.62, 0.42))
        quad_aanko(LANE_X_9, a, 3000, b, 0, (0.55, 0.62, 0.42))
    else:
        quad_aanko(-3000, g1, 3000, g2, 0, (0.55, 0.62, 0.42))
    if level == 9 and shuru < J_SHESH and shesh > J_SHURU:  # pitch
        a, b = max(shuru, J_SHURU), min(shesh, J_SHESH)
        if shuru < a:
            quad_aanko(-HALF, shuru, HALF, a, 1, PITCH_RONG)
        if b < shesh:
            quad_aanko(-HALF, b, HALF, shesh, 1, PITCH_RONG)
        for (xa, xb) in ((-HALF, -LANE_X_9), (-DIVIDER, DIVIDER), (LANE_X_9, HALF)):
            quad_aanko(xa, a, xb, b, 1, PITCH_RONG)
    else:
        quad_aanko(-HALF, shuru, HALF, shesh, 1, PITCH_RONG)
    aanka_shuru(GL_QUADS)  # ektu purono rastar daag patch
    y = (int(shuru / 150)) * 150.0
    while y < min(shesh, gari_y + 900):
        px = ((y * 37) % (2 * HALF - 60)) - HALF + 30
        if j_niche(px, y) < 0 or j_niche(px + 22, y) < 0:
            y += 150
            continue
        quad_v(px - 18, y, px + 22, y + 26, 1.2, (0.35, 0.36, 0.37))
        y += 150

    y = (int(shuru / 90)) * 90.0  # lane dag sada, kata kata dui dikei
    lane_sonkha = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
    while y < shesh:
        if chourastay(y + 20, 5):
            y += 90
            continue
        for i in range(1, lane_sonkha):
            lx = DIVIDER + (HALF - DIVIDER) * i / lane_sonkha
            if j_niche(lx, y) < 0 or j_niche(lx, y + 40) < 0:
                continue  # underpass er lane dag underpass e aanka
            quad_v(-lx - 2, y, -lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
            quad_v(lx - 2, y, lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
        y += 90
    for (ta0, tb0) in tukra_kato(shuru, shesh):  # kinarar holud rekha
        for (ta, tb) in j_baad(ta0, tb0):
            quad_v(-HALF + 6, ta, -HALF + 10, tb, 1.5, (0.95, 0.80, 0.15))
            quad_v(HALF - 10, ta, HALF - 6, tb, 1.5, (0.95, 0.80, 0.15))

    tile_shesh = min(shesh, gari_y + 450)  # futpath iter tile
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
                r1, r2 = (0.36, 0.56, 0.26), (0.40, 0.60, 0.29)  # 300 Feet sobuj ghash er fali
            quad_v(xa, y, mid, y + 40, 6, r1)
            quad_v(mid, y, xb, y + 40, 6, r2)
        y += 40
        k += 1
    for (ta, tb) in tukra_kato(y, shesh, 2):
        for (xa, xb) in ((-FUTPATH_X, -HALF), (HALF, FUTPATH_X)):
            quad_v(xa, ta, xb, tb, 6, (0.38, 0.58, 0.27) if level == 9 else (0.62, 0.33, 0.25))
    if khola_rasta():
        y = (int(shuru / 70)) * 70.0  # divider nei majhkhane sada kata kata dag
        while y < shesh:
            quad_v(-2.5, y, 2.5, y + 36, 1.5, (0.95, 0.95, 0.92))
            y += 70
    else:
        for (ta, tb) in tukra_kato(shuru, shesh):  # divider er majhe mati
            quad_v(-DIVIDER + 2, ta, DIVIDER - 2, tb, 7, (0.45, 0.35, 0.25))
    chourasta_aanko()
    aanka_shesh()

    box_shuru()  # holud kalo curb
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
    jhop = []  # divider er jhop choto sobuj box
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


def bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):  # dure shudhu deyal ar signboard
    box(x, y, uchcho / 2, gabhir, chora, uchcho, rong)
    mukh = x - dik * (gabhir / 2)  # rastar dike deyal
    box(mukh - dik * 2, y, 50, 2, chora - 6, 14, sign)
    dur = y - gari_y
    if dur > 520:
        return
    box(mukh - dik * 0.6, y, 22, 1, chora - 16, 40, (0.48, 0.50, 0.52))  # niche dokan shutter ar signboard er lekha
    box(mukh - dik * 2.6, y, 50, 0.6, chora - 30, 4, (0.97, 0.97, 0.95))
    box(mukh - dik * 9, y, 61, 16, chora - 4, 2, rong_gun(sign, 0.8))
    z = 85  # uporer tola protita tolay ekta janala r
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


KACH_RONG = [(0.30, 0.50, 0.62), (0.22, 0.38, 0.52), (0.56, 0.66, 0.72), (0.20, 0.30, 0.36),  # Gulshan level 6 ovijato elaka
             (0.42, 0.58, 0.55), (0.62, 0.70, 0.76)]


def gulshan_bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):
    H = 260 + uchcho * 1.6
    kach = KACH_RONG[int(y / 7 + (dik > 0) * 3) % len(KACH_RONG)]
    box(x, y, H / 2, gabhir, chora - 4, H, kach)
    mukh = x - dik * (gabhir / 2)
    box(x, y, 31, gabhir + 6, chora + 2, 62, (0.86, 0.86, 0.84))  # podium
    box(mukh - dik * 3.6, y, 30, 1, chora - 12, 44, (0.72, 0.82, 0.86))  # showroom kach
    box(mukh - dik * 3.8, y, 56, 1.2, chora - 24, 6, sign)  # podium er nam er patti
    box(x, y, H + 8, gabhir - 24, chora - 28, 16, (0.30, 0.32, 0.34))  # chhader machine ghor
    dur = y - gari_y
    if dur > (300 if HALKA else 560) or dur < -260:
        return  # dure pichone
    raate = raat()
    z = 84.0
    tola = 0
    while z < H - 10:
        if raate:
            r = (1.0, 0.93, 0.70) if (tola * 7 + int(y)) % 4 and not load_shedding(y) else (0.20, 0.26, 0.32)
            box(mukh - dik * 0.7, y, z + 10, 1, chora - 14, 14, r)
        box(mukh - dik * 0.9, y, z, 1.2, chora - 2, 3, (0.88, 0.90, 0.90))  # tolar sada slab dag
        z += 42 if dur < 260 else 84  # dure ek tola por por
        tola += 1
    if 0 < dur < 380:
        for o in (-0.5, 0.5):  # konar ulombo fin
            box(mukh - dik * 1.2, y + o * (chora - 8), H / 2, 2.5, 4, H, (0.82, 0.84, 0.86))


def mohammadpur_bari_aanko(x, y, chora, gabhir, uchcho, rong, sign, dik):  # Mohammadpur purono ghinji bari
    moyla = (rong[0] * 0.80, rong[1] * 0.78, rong[2] * 0.74)
    bari_aanko(x, y, chora, gabhir, min(uchcho, 220), moyla, sign, dik)
    H = min(uchcho, 220)
    mukh = x - dik * (gabhir / 2)
    dur = y - gari_y
    if dur > (250 if HALKA else 450) or dur < -150:
        return
    box(x + dik * 15, y + chora / 4, H + 12, 18, 18, 24, (0.10, 0.10, 0.11))  # panir tank
    k = int(y) % 5
    s2 = [(0.95, 0.75, 0.10), (0.10, 0.55, 0.30), (0.85, 0.15, 0.15), (0.10, 0.40, 0.80),
          (0.95, 0.95, 0.92)][k]
    box(mukh - dik * 2.5, y - chora / 5, 76, 2, chora * 0.5, 16, s2)  # 2nd signboard
    box(mukh - dik * 2.5, y + chora / 4, 98, 2, chora * 0.4, 12, sign)  # 3rd uporer
    box(mukh - dik * 12, y, 47, 22, chora - 8, 2, s2)  # dokan er tirpal
    if 0 < dur < 300:
        for i in range(4):  # shukano kapor
            kr = [(0.85, 0.20, 0.30), (0.20, 0.45, 0.85), (0.95, 0.85, 0.20), (0.30, 0.65, 0.35)][(i + k) % 4]
            box(mukh - dik * 9, y - chora / 4 + i * 9, 120, 1, 7, 12, kr)


def cha_dokan_aanko():  # Mohammadpur er futpath e chayer dokan
    global bostu_y
    for y in (1240.0, 2600.0, 3050.0):  # station, signal, breaker er pash bad diye
        if not dekha_jay(y, 1200, 200):
            continue
        x = -(HALF + 42)
        bostu_y = y
        box_shuru()
        box(x, y, 20, 30, 50, 40, (0.55, 0.40, 0.22))  # tong kather
        box(x, y, 42, 36, 58, 3, (0.20, 0.45, 0.70))  # chal
        box(x + 12, y - 14, 44, 8, 8, 6, (0.75, 0.75, 0.76))  # kettle
        box(x + 12, y - 14, 39, 10, 10, 4, (0.25, 0.20, 0.18))  # chula
        for i in range(4):  # bayam biscuit er boyam
            box(x + 12, y + 2 + i * 7, 45, 5, 5, 8, (0.85, 0.88, 0.80))
        box(x + 22, y + 45, 8, 10, 60, 3, (0.45, 0.30, 0.18))  # bench
        t = level_somoy
        for i in range(4):  # dhoa dhusor, uthe chhoriye jay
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
    sg = c - 85 - CR_ADH  # signal er y
    global bostu_y
    if dekha_jay(c, 1300, 300):
        bostu_y = c
        box_shuru()
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = sx * (FUTPATH_X + 85), c + sy * (CR_ADH + 95)
                for i in range(6):  # gol nichu deyal
                    a = i * math.pi / 3
                    box(cx + math.cos(a) * 44, cy + math.sin(a) * 44, 5, 34, 34, 10, (0.85, 0.84, 0.80))
                box(cx, cy, 6, 80, 80, 8, (0.28, 0.55, 0.24))  # bhitore ghash
                box(cx, cy, 52, 7, 7, 92, (0.50, 0.38, 0.24))  # pam gach er kando
                for i in range(3):  # pata chhoriye
                    a = i * 2.094
                    box(cx + math.cos(a) * 16, cy + math.sin(a) * 16, 96, 30, 30, 4, (0.20, 0.52, 0.22))
                box(cx - sx * 30, cy - sy * 30, 14, 18, 18, 14, (0.85, 0.30, 0.45))  # ful er tob
        box_shesh()
        bostu_y = None
    gy = sg - 420  # area board ar AI camera board ke dheke na
    if dekha_jay(gy, 1900, 200):  # board 252 er upore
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
        lekha_3d("GULSHAN-2 CIRCLE", -HALF / 2, gy - 9, 265, 2.4, (1.0, 1.0, 0.96))  # raate o jole
        aanka_shesh()
        bostu_y = None


STN_Y1, STN_Y2 = 1700.0, 2300.0  # Mirpur er MRT line 6 Shewrapara station
METRO_DECK_Z = 213.0
BOGI_LOMBA, BOGI_SHONKHA = 260.0, 6
METRO_GOTI = 330.0


def metro_obostha(dik):  # dik ar 1 uttore jay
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
            box(tx, cy, z0 + 38, 56, L, 64, sada)  # shorir
            if abs(cy - gari_y) > 900:
                box(tx, cy, z0 + 46, 57, L - 30, 24, janala)  # dure shudhu janala
                continue
            box(tx, cy, z0 + 48, 57, L - 30, 20, janala)  # janalar sari
            box(tx, cy, z0 + 33, 57.5, L - 4, 4, lal)  # lal dag
            box(tx, cy, z0 + 27, 57.5, L - 4, 3, sobuj)  # sobuj dag
            box(tx, cy, z0 + 72, 44, L - 20, 4, (0.72, 0.74, 0.76))  # chhad
            box(tx, cy, z0 + 3, 40, L - 50, 6, (0.20, 0.20, 0.22))  # niche chaka bogie
            for dorja in (-0.25, 0.25):  # dorja dui pashe
                box(tx, cy + dorja * L, z0 + 36, 57.2, 16, 46, (0.70, 0.72, 0.75))
            if i == 0:
                ny = cy + dik * (L / 2 + 6)  # samner nak kalo kach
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
    box(95, my, 200, 260, L, 14, (0.80, 0.79, 0.76), True)  # platform er slab choora
    box(95, my, 168, 220, L - 40, 30, dhusor)  # concourse tola nicher
    box(95, my, 168, 224, L - 44, 12, (0.38, 0.48, 0.55))  # concourse er kach er sari
    for d in (-1, 1):
        x = 95 + d * 128
        box(x, my, 248, 3, L, 56, kach)  # platform er kach er deyal
        k = STN_Y1 + 20
        while k < STN_Y2:
            box(x + d * 1.5, k, 248, 3, 3, 56, sada)  # ulombo frame
            k += 40
        box(x + d * 2, my, 222, 4, L, 6, sada)  # nicher patti
    box(95, my, 282, 300, L + 40, 8, sada)  # boro chhad dui pashe beriye
    box(95, my, 289, 200, L + 20, 6, (0.84, 0.85, 0.86))  # chhader kuj bak bhab
    box(95, my, 277, 304, L + 44, 3, (0.55, 0.58, 0.62))  # chhader dhar
    for sy in (STN_Y1 + 60, STN_Y2 - 60):  # futpath theke siri r tower
        box(HALF + 40, sy, 88, 46, 70, 176, (0.80, 0.80, 0.78))
        box(HALF + 40, sy, 140, 47, 50, 60, kach)
        box((HALF + 40 + 205) / 2, sy, 176, HALF + 40 - 205, 40, 16, dhusor)
    box_shesh()
    fy = STN_Y1 + 20 - 1.6  # nam er board station er concourse er
    bostu_y = fy
    box_shuru()
    box(95, fy, 169, 222, 3, 34, (0.97, 0.97, 0.95))
    box(95, fy - 0.6, 169, 216, 3, 29, (0.04, 0.36, 0.22))
    box(5, fy - 2.4, 169, 24, 1, 24, (0.97, 0.97, 0.95))  # M chinho r sada gol chaarkona
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d("M", 5, fy - 3.0, 162, 1.3, (0.04, 0.36, 0.22))
    lekha_3d("SHEWRAPARA", 108, fy - 3.0, 170, 2.6, (1.0, 1.0, 0.96))
    lekha_3d("METRO STATION", 108, fy - 3.0, 157, 1.1, (1.0, 0.92, 0.40))
    aanka_shesh()
    bostu_y = None


def shohor_flyover_aanko():  # Mirpur rasta r dan pasher upor diye
    deck_x = 95
    shuru = max(0.0, gari_y - 400, CLIP_NICHE)
    shesh = min(RASTA_LOMBA, gari_y + 2400, CLIP_UPOR)
    if shesh <= shuru:
        return
    box(deck_x, (shuru + shesh) / 2, 205, 190, shesh - shuru, 16, (0.78, 0.77, 0.74), True)
    box(deck_x - 92, (shuru + shesh) / 2, 220, 6, shesh - shuru, 14, (0.85, 0.84, 0.80))
    box(deck_x + 92, (shuru + shesh) / 2, 220, 6, shesh - shuru, 14, (0.85, 0.84, 0.80))
    quad_aanko(30, shuru, 200, shesh, 1.3, rong_gun(PITCH_RONG, 0.70))  # nicher chhaya rod bam dik theke ase
    y = 150.0
    k = 0
    while y < RASTA_LOMBA:
        if dekha_jay(y) and not chourastay(y, 20):
            box(0, y, 95, 20, 20, 190, (0.80, 0.79, 0.76))
            box(deck_x - 5, y, 186, 200, 26, 20, (0.76, 0.75, 0.72), True)
            ban = [(0.85, 0.12, 0.15), (0.10, 0.55, 0.30), (0.95, 0.75, 0.10)][k % 3]  # pillar e banner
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
        if dekha_jay(b[1], 1900, 250) and not (b[0] < 0 and brac_kache(b[1])) and not chourastay(b[1], b[2] / 2 + 32) \
                and not (b[0] < 0 and moham_khali(b[1], b[2] / 2)):
            (gulshan_bari_aanko if level == 6 else mohammadpur_bari_aanko if level == 5 else bari_aanko)(*b)
    kacher_gach = []
    for (gx, gy) in GACH:
        if dekha_jay(gy, 2000, 250) and not (gx < 0 and brac_kache(gy)) and not chourastay(gy, 40):
            box(gx, gy, 20, 6, 6, 40, (0.45, 0.30, 0.18))
            if gy - gari_y < 700:
                kacher_gach.append((gx, gy))  # kache gol pata niche aanka
            else:
                box(gx, gy, 58, 40, 40, 36, (0.24, 0.50, 0.20))
    raat_ekhon = raat()  # bidyut khuti ar tar
    bati_pul = []
    khuti_dur = DEKHA + 100 if raat_ekhon else 1400  # raate batti dur theke i jole dekha jay
    for y in KHUTI:
        if not dekha_jay(y, khuti_dur, 300) or brac_kache(y) or chourastay(y, 40):
            continue
        for dik in (-1, 1):
            x0 = dik * (HALF + 12)
            if raat_ekhon and y - gari_y > 1300:
                box(x0 - dik * 52, y, 153, 20, 10, 7, (1.0, 0.92, 0.60))  # dur er LOD shudhu jolonto batti
                continue
            box(x0, y, 75, 5, 5, 150, (0.78, 0.78, 0.76) if raat_ekhon else (0.55, 0.55, 0.53))
            box(x0, y, 146, 34, 3, 3, (0.35, 0.35, 0.35))
            if y - gari_y < 1300:
                box(x0 - dik * 26, y, 156, 52, 3, 3, (0.70, 0.70, 0.70) if raat_ekhon else (0.50, 0.50, 0.50))  # rastar dike beriye thaka street light er
                if raat_ekhon:
                    box(x0 - dik * 52, y, 153, 20, 10, 7, (1.0, 0.92, 0.60))  # boro jolonto matha
                    box(x0 - dik * 52, y, 149, 14, 7, 1.5, (1.0, 1.0, 0.92))  # nicher shada alo
                else:
                    box(x0 - dik * 52, y, 153, 16, 9, 5, (0.70, 0.70, 0.66))
                if raat_ekhon and y - gari_y < DEKHA:
                    bati_pul.append((x0 - dik * 60, y))
            if y - gari_y < 800:
                box(x0 - dik * 10, y, 128, 10, 10, 14, (0.25, 0.27, 0.25))  # transformer
                for t in range(9 if level == 5 and y - gari_y < 450 else 4):  # Mohammadpur e tar er jot
                    box(x0 + (t - 1.5) * (8 if t < 4 else 5), y + 100, 138 - t * 2 - (t % 3) * 4,
                        0.7, 200, 0.7, (0.07, 0.07, 0.07))
                if level == 5:
                    box(x0 - dik * 4, y + 40, 122, 9, 9, 9, (0.07, 0.07, 0.07))  # tar er dola
    box_shesh()
    ek_pash = False
    if bati_pul:
        alo_pul_aanko(bati_pul, 100.0, level == 6)
    for (gx, gy) in kacher_gach:
        golok(gx, gy, 52, 20, (0.24, 0.50, 0.20))
        if gy - gari_y < 350:
            golok(gx + 8, gy - 6, 70, 14, (0.30, 0.58, 0.24))


GRAM_HALF = 170  # gramer rasta r ordhek chora
ITA_SHESH = 1500  # ei porjonto ita bichano, tarpor kancha
GRAM_MATI = (0.62, 0.48, 0.32)
GRAM_ITA = (0.66, 0.33, 0.24)
GHASH = (0.34, 0.50, 0.20)


def rastar_dik(y):  # ei jaygay rasta kon dike gese
    if level != 1:
        return 0.0
    dhal = (rasta_kendro(y + 20) - rasta_kendro(y - 20)) / 40.0
    return -math.degrees(math.atan(dhal))


def rasta_kendro(y):  # rasta aka baka y onujayi majher x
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
                jinish.append(("khet_faka", x, y, dik))  # faka jayga ekhane dhan khet dekha jabe
        y += random.randint(70, 110)
    y = 120.0  # bari ghor rastar kachei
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
        r = random.random()  # bari r uthone rastar dhare chhoto poshu
        if r < 0.30:
            jinish.append(("chhagol", k + dik * (GRAM_HALF + 34), y + 60, (dik, False)))
        elif r < 0.45:
            jinish.append(("chhagol", k + dik * (GRAM_HALF + 34), y + 60, (dik, True)))  # bhera
        if random.random() < 0.55:
            jinish.append(("murgi", k + dik * (GRAM_HALF + 30), y + 120, (dik, random.random() < 0.4)))
        if random.random() < 0.5 and jinish[-1][0] != "pukur":
            jinish.append(("hash", bx + dik * 60, y + 120, dik))
        y += random.randint(330, 450)
    digonto = []  # diganter gach
    for i in range(70):
        dik = random.choice([-1, 1])
        digonto.append((dik * random.randint(700, 1600), random.randint(-400, RASTA_LOMBA + 2500),
                        random.randint(70, 130)))
    khet = {}  # khet er rong hemonto shonali ar sobuj
    for sari in range(-10, 60):
        for kolam in range(-6, 6):
            khet[(sari, kolam)] = random.choice([(0.82, 0.70, 0.28), (0.76, 0.66, 0.26), (0.50, 0.66, 0.24),
                                                 (0.86, 0.75, 0.32), (0.42, 0.60, 0.22)])
    return jinish, digonto, khet


GRAM_JINISH, GRAM_DIGONTO, GRAM_KHET = gram_tairi()


def gram_rasta_aanko():
    shuru = gari_y - 450
    shesh = min(gari_y + DEKHA + 600, CLIP_UPOR)
    quad_aanko(-4000, shuru - 600, 4000, min(shesh + 3000, CLIP_UPOR), -0.5, GHASH)  # niche r ghash mati
    gram_matir_rong_aanko()
    tile_y, tile_x = 260, 300  # dure dhan khet tile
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

    tukra = 30  # rasta 30 unit er tukra
    y = math.floor(shuru / tukra) * tukra
    aanka_shuru(GL_QUADS)
    while y < shesh:
        k1 = rasta_kendro(y)
        k2 = rasta_kendro(y + tukra)
        kache = y < gari_y + 350
        ita_kache = gari_y - 150 < y < gari_y + 200
        ita = y < ITA_SHESH
        mul = GRAM_ITA if ita else GRAM_MATI
        rong_dao(*dhuli((0.48, 0.44, 0.28), y))  # kinarar ghash matir pash
        bindu(k1 - GRAM_HALF - 14, y, 0.6); bindu(k1 + GRAM_HALF + 14, y, 0.6)
        bindu(k2 + GRAM_HALF + 14, y + tukra, 0.6); bindu(k2 - GRAM_HALF - 14, y + tukra, 0.6)
        rong_dao(*dhuli(mul, y))  # mul rasta
        bindu(k1 - GRAM_HALF, y, 1); bindu(k1 + GRAM_HALF, y, 1)
        bindu(k2 + GRAM_HALF, y + tukra, 1); bindu(k2 - GRAM_HALF, y + tukra, 1)
        n = int(y / 30)
        h = (n * 2654435761) % 1000
        if kache:
            if ita and ita_kache:
                for sari in range(3):  # ita protita sarir majhe mortar er dag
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
                            rr = (0.45, 0.33, 0.22)  # ita uthe geche
                        else:
                            rr = rong_gun(GRAM_ITA, 0.84 if hh % 2 else 1.12)
                        quad_v(kk + x + 1, yy + 2, kk + x + 21, yy + 9.5, 1.2, rr)
            elif not ita:
                for cx in (-GRAM_HALF * 0.55, GRAM_HALF * 0.55):  # kancha chakar dag ar majhe ghash ar kada
                    rong_dao(*dhuli((0.48, 0.36, 0.23), y))
                    bindu(k1 + cx - 6, y, 1.2); bindu(k1 + cx + 6, y, 1.2)
                    bindu(k2 + cx + 6, y + tukra, 1.2); bindu(k2 + cx - 6, y + tukra, 1.2)
                if h % 3:
                    quad_v(k1 - 6, y + 3, k1 + 6, y + tukra - 3, 1.3, (0.40, 0.56, 0.22))
                if h % 9 == 0:
                    px = k1 + (h % 60) - 30
                    quad_v(px - 22, y + 4, px + 22, y + 26, 1.35, (0.40, 0.30, 0.20))
                    quad_v(px - 18, y + 7, px + 18, y + 23, 1.4, (0.45, 0.45, 0.40))
            for dik in (-1, 1):  # kinare ghash dhuke porche
                w = 6 + (h * 7) % 14
                ex = (k1 if dik < 0 else k1) + dik * GRAM_HALF
                quad_v(min(ex, ex - dik * w), y, max(ex, ex - dik * w), y + 12 + h % 16, 1.3, (0.38, 0.52, 0.22))
        y += tukra
        tukra = 30 if y < gari_y + 350 else 90  # kache 30, dure 90 unit er tukra
    aanka_shesh()


def gram_chhaya_aanko():  # rod bam upor theke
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
        k = rasta_kendro(y)  # rastar upor porle
        if abs(cx - k) < GRAM_HALF + r:
            mul = GRAM_ITA if y < ITA_SHESH else GRAM_MATI
            for (ox, oy, rr) in ((0, 0, 0.55),):  # rastar bhitorei rakhi
                px = max(k - GRAM_HALF + rr * r * 0.5, min(k + GRAM_HALF - rr * r * 0.5, cx + ox))
                if abs(px - (cx + ox)) < r:
                    gol_chhaya(px, y + oy, r * rr, 1.45, rong_gun(mul, 0.62))
    aanka_shesh()


def gram_matir_rong_aanko():  # rastar dui pasher ghash mati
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
                    g = (0.50, 0.44, 0.28)  # khali mati r chhop
                rong_dao(*dhuli(g, yy))
                bindu(kk + xo, yy, 0.05)
        y += tile
    aanka_shesh()
    y = math.floor((gari_y - 150) / 37) * 37  # rastar dhare ghash er gocha kache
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


def camerar_kache(x, y, r=110):  # camera r ekdom kache camera ar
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
    dur = y - gari_y > 400  # bashjhar onek gula hela patla bash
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
    aanka_shuru(GL_QUADS)  # supari gach lomba patla gura fita ar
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
    rong_dao(*dhuli((0.34, 0.25, 0.17), y))  # aam kathal gach
    mat_dhoro()
    sorao(x, y, 0)
    nol_aanko(7 * k, 4 * k, 60 * k, 10, 1)
    mat_chharo()
    box_shuru()
    box(x + 12 * k, y, 52 * k, 26 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box(x - 10 * k, y + 4 * k, 56 * k, 22 * k, 4 * k, 4 * k, (0.34, 0.25, 0.17))
    box_shesh()
    if y - gari_y > 450:
        golok(x, y, 80 * k, 40 * k, (0.16, 0.38, 0.13))  # dure kom golok
        return
    pata = ((0, 0, 78, 36, (0.15, 0.36, 0.12)), (30, 8, 66, 26, (0.17, 0.40, 0.13)),
            (-28, -6, 68, 27, (0.13, 0.33, 0.11)), (4, -14, 100, 24, (0.22, 0.46, 0.16)),
            (-14, 16, 96, 20, (0.19, 0.42, 0.15)), (20, -20, 86, 18, (0.24, 0.48, 0.17)))
    for (ox, oy, oz, r, rong) in pata:
        golok(x + ox * k, y + oy * k, oz * k, r * k, rong)


def kola_gach(x, y, z0, k):
    if camerar_kache(x, y):
        return
    box_shuru()  # kola gach sobuj kando ar 6 ta boro jhule
    box(x, y, z0 + 20 * k, 7 * k, 7 * k, 40 * k, (0.46, 0.52, 0.30))
    p1 = dhuli((0.30, 0.60, 0.20), y)
    p2 = dhuli((0.40, 0.66, 0.24), y)
    for i in range(6 if y - gari_y < 400 else 3):
        rong_dao(*(p1 if i % 2 else p2))
        pata(x, y, z0 + 40 * k, math.radians(i * 60 + 15), 34 * k, 6 * k, (12 + (i % 2) * 10) * k)
    box_shesh()


def gram_bari(x, y, dik, morcha):  # uchu matir bhit
    chal = (0.62, 0.32, 0.20) if morcha else (0.70, 0.72, 0.74)
    kache = y - gari_y < 800
    box_shuru()
    box(x, y, 5, 104, 84, 10, (0.60, 0.46, 0.30))  # bhit
    box(x, y, 32, 86, 64, 44, (0.78, 0.68, 0.48))  # deyal bansher chatai
    if kache:
        rong_dao(*dhuli((0.62, 0.52, 0.34), y))
        mukh = x - dik * 43.6
        for k in range(-30, 31, 6):
            fita(mukh, y + k, 11, mukh, y + k, 53, 0.6)
        box(x - dik * 43.8, y - 12, 26, 1, 16, 32, (0.28, 0.18, 0.10))  # dorja
        box(x - dik * 43.8, y + 18, 36, 1, 12, 10, (0.15, 0.12, 0.08))  # janala
    for s_ in (-1, 1):  # tiner chal duita hela pat
        r = dhuli(chal if s_ < 0 else rong_gun(chal, 0.82), y)
        rong_dao(*r)
        xa, za = x + s_ * 50, 50  # chaler nicher kinara
        xb, zb = x, 78  # chaler upor majh
        bindu(xa, y - 39, za); bindu(xa, y + 39, za)
        bindu(xb, y + 39, zb); bindu(xb, y - 39, zb)
    if kache:
        rong_dao(*dhuli((0.40, 0.30, 0.20), y))  # uthone dori te kapor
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


def charano(x, y):  # ghash khawa protita poshu nijer tale
    t = time.time() * 0.9 + (x * 0.37 + y * 0.11) % 6.3
    c = (math.sin(t) + 0.35) / 1.35  # beshi somoy niche ghash khay
    d = max(0.0, min(1.0, c * 1.6))
    chibano = math.sin(time.time() * 9 + x) * 0.8 * d  # mukh nara
    return d, chibano


def ghash_guchhi(x, y):  # mukh er niche sobuj ghash er gochha
    for (dx, dy, h) in ((0, 0, 5), (3, 3, 4), (-3, 2, 3.5), (2, -3, 4.5)):
        box(x + dx, y + dy, h / 2, 1.6, 1.6, h, (0.30, 0.62, 0.22))


def chhagol(x, y, e):  # chhagol
    dik, bhera = e
    t = time.time()
    d, chib = charano(x, y)
    m = -11 * d + chib
    shorir = (0.93, 0.92, 0.86) if bhera else ((0.18, 0.15, 0.13) if int(x + y) % 2 else (0.55, 0.38, 0.22))
    mukh = (0.12, 0.10, 0.10) if bhera else shorir
    box_shuru()
    for (px, py) in ((-8, -4), (8, -4), (-8, 4), (8, 4)):
        box(x + px, y + py, 5, 2.5, 2.5, 10, (0.20, 0.17, 0.15))  # pa
    box(x, y, 15, 24, 12 if bhera else 9, 11 if bhera else 9, shorir)  # shorir
    hx = x + 15 + 3 * d
    box(x + 12, y, 15 + m * 0.5, 6, 5, 6, shorir)  # gola matha r sathe name
    box(hx, y, 17 + m, 8, 6, 7, mukh)  # matha
    ghash_guchhi(x + 20, y)
    if not bhera:
        box(hx - 2, y - 2, 23 + m, 1.5, 1.5, 5, (0.80, 0.75, 0.62))  # shing
        box(hx - 2, y + 2, 23 + m, 1.5, 1.5, 5, (0.80, 0.75, 0.62))
    box(x - 13, y + math.sin(t * 6 + y) * 1.5, 18, 3, 2, 4, shorir)  # lej nare
    box_shesh()


def murgi(x, y, e):  # murgi
    dik, sada = e
    t = time.time()
    for i, (dx, dy) in enumerate(((0, 0), (12, 8), (-9, 11))):
        thok = max(0.0, math.sin(t * 5 + i * 2 + x)) * 4
        rong = (0.95, 0.94, 0.90) if (sada and i == 0) else (0.62, 0.34, 0.16)
        box_shuru()
        box(x + dx, y + dy, 3, 1, 1, 6, (0.85, 0.65, 0.15))  # pa
        box(x + dx, y + dy, 8, 9, 6, 7, rong)  # shorir
        box(x + dx - 4, y + dy, 9, 3, 4, 6, (0.20, 0.15, 0.10))  # lej er palok
        box(x + dx + 5, y + dy, 13 - thok, 4, 4, 4, rong)  # matha
        box(x + dx + 5, y + dy, 16 - thok, 2, 1, 2.5, (0.85, 0.08, 0.08))  # lal jhuti
        box(x + dx + 8, y + dy, 13 - thok, 2, 1.2, 1.2, (0.95, 0.70, 0.10))  # thot
        box_shesh()


def hash_dol(x, y, dik):  # pukur er dhare jole sada hasher dol
    t = time.time()
    box_shuru()
    for i in range(4):
        hx = x + math.sin(t * 0.4 + i * 1.7) * 18 + i * 9
        hy = y + math.cos(t * 0.3 + i) * 14 + i * 6
        box(hx, hy, 6, 11, 7, 6, (0.97, 0.97, 0.95))  # shorir
        box(hx + 6, hy, 12, 4, 4, 6, (0.97, 0.97, 0.95))  # gola matha
        box(hx + 9, hy, 13, 4, 2.5, 1.5, (0.95, 0.60, 0.10))  # komla thot
    box_shesh()


def goru(x, y, dik):
    rong = (0.55, 0.36, 0.22)
    d, chib = charano(x, y)
    nm = -20 * d + chib  # matha koto niche ghash khay
    hx = x + 24 + 6 * d
    box_shuru()
    box(x, y, 22, 40, 18, 20, rong)  # shorir pash firano
    box(x + 21 + 3 * d, y, 27 + nm * 0.5, 8, 10, 10, rong)  # gola matha r sathe name
    box(hx, y, 30 + nm, 12, 12, 12, rong)  # matha
    box(hx + 6, y, 26 + nm, 6, 9, 6, (0.30, 0.22, 0.16))  # mukh
    box(hx, y - 6, 38 + nm, 2, 2, 6, (0.90, 0.88, 0.80))  # shing
    box(hx, y + 6, 38 + nm, 2, 2, 6, (0.90, 0.88, 0.80))
    ghash_guchhi(x + 34, y)
    for (lx, ly) in ((-14, -6), (-14, 6), (14, -6), (14, 6)):
        box(x + lx, y + ly, 6, 4, 4, 12, rong_gun(rong, 0.8))
    box(x - 21, y + math.sin(time.time() * 3 + x) * 3, 20, 2, 2, 14, rong_gun(rong, 0.7))  # lej machhi tarae
    box(x + 46, y, 10, 2, 2, 20, (0.42, 0.30, 0.20))  # khuti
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
    for (ox, oy) in ((0.4, 0.2), (0.55, -0.3), (-0.5, 0.4)):  # kochuripana
        golok(x + ox * r, y + oy * r, z0 + 1, 7, (0.30, 0.55, 0.22))
    box(x - r + 12, y, z0 + 3, 28, 12, 3, (0.55, 0.42, 0.28))  # bansher ghat


def majhe_pore(x, y, chora=80):  # jinish ta camera ar gari r majhkhane
    if cam_y < y < gari_y + 10:
        t = (y - cam_y) / max(1.0, gari_y - cam_y)
        lx = cam_x + (gari_x - cam_x) * t
        return abs(x - lx) < chora
    return False


def gram_pash_aanko():
    global bostu_y, ek_pash
    ek_pash = True
    for (R, mix, uchu) in ((2300, 0.62, 1.0), (1500, 0.40, 0.8)):  # diganter gach er sari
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
        elif dhoron == "chhagol":
            chhagol(x, y, e)
        elif dhoron == "murgi":
            murgi(x, y, e)
        elif dhoron == "hash":
            hash_dol(x, y, e)
        elif dhoron == "khor":
            khorer_gada(x, y, 0)
        elif dhoron == "pukur":
            pukur(x, y, 0, e)
    bostu_y = None
    box_shuru()  # kather bidyut khuti ar jhola tar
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
BOARD_Y = (350.0, 1700.0)  # protita level e duita board


def nam_board_aanko():
    text = LEVEL_NAM[level].upper().replace(" AND ", " ")
    for by in ((350.0, 3400.0, 5700.0) if level == 7 else (350.0, 3800.0, 7800.0) if level == 9 else BOARD_Y + (5700.0,)):  # Badda y 2nd board U loop er pore
        if not dekha_jay(by, 1500, 150):
            continue
        text = "BADDA" if level == 7 and by > U_SHESH else LEVEL_NAM[level].upper().replace(" AND ", " ")  # U loop ekbar i
        if level == 1:
            cx = rasta_kendro(by) - GRAM_HALF - 70  # gramer rastar bam pashe kather khuti te
            chora, uchu, z_niche = 190.0, 46.0, 70.0
            box_shuru()
            box(cx - 80, by + 3, 55, 5, 5, 110, (0.42, 0.33, 0.24))
            box(cx + 80, by + 3, 55, 5, 5, 110, (0.42, 0.33, 0.24))
            box_shesh()
        else:
            x1, x2 = -HALF - 8, -DIVIDER - 6  # rastar upore
            cx = (x1 + x2) / 2
            chora, uchu, z_niche = (x2 - x1) - 40, 62.0, 250.0  # board er nich 250 e
            box_shuru()
            box(x1, by + 3, 160, 7, 7, 320, (0.60, 0.60, 0.58))
            box(x2, by + 3, 160, 7, 7, 320, (0.60, 0.60, 0.58))
            box(cx, by + 3, 316, x2 - x1, 6, 6, (0.55, 0.55, 0.53))
            box_shesh()
        box_shuru()  # sobuj board ar sada kinara
        box(cx, by + 1.5, z_niche + uchu / 2, chora + 6, 2, uchu + 6, (0.95, 0.95, 0.95))
        box(cx, by, z_niche + uchu / 2, chora, 2.4, uchu, (0.05, 0.42, 0.20))
        box_shesh()
        pixel = min(uchu * 0.6 / 7, (chora - 16) / (len(text) * 6))
        aanka_shuru(GL_QUADS)
        lekha_3d(text, cx, by - 1.5, z_niche + (uchu - 7 * pixel) / 2, pixel, (1.0, 1.0, 1.0))
        aanka_shesh()


BRAC_Y = 1250.0  # campus er majh rastar dhare
BRAC_X = -HALF - FUTPATH_CHORA - 355  # rastar bam pashe
BRAC_KHOLA = 72.0  # gate er gari dhokar khola jaygar ordhek
brac_boom = 0.0  # gate er boom barrier koto degree uthse
BRAC_UTHON_ADH = 165.0  # bhitorer uthon er ordhek chora y


def brac_kache(y):
    return level == 7 and abs(y - BRAC_Y) < 480


def brac_aanko():  # asol campus WOHA design
    if level != 7 or not dekha_jay(BRAC_Y, 2200, 400):
        return
    x, y = BRAC_X, BRAC_Y
    G, L, TOLA, UCHU = 250.0, 500.0, 12, 26.0  # gabhir, lomba, tola
    mukh = x + G / 2  # rastar dike r deyal
    upor = 40 + TOLA * UCHU
    global guchchho_na
    guchchho_na = True  # puro building ekta jinish
    box_shuru()
    box(x, y, 3, G + 80, L + 120, 6, (0.38, 0.55, 0.30))  # nicher campus park ghash
    box(mukh + 25, y + 120, 4, 30, 160, 2, (0.30, 0.55, 0.75))  # choto pukur
    for j in range(-2, 3):  # khola nicher tolar khuti
        box(mukh - 15, y + j * 110, 20, 10, 10, 40, (0.80, 0.80, 0.78))
    box(x - 20, y, upor / 2 + 20, G - 60, L - 40, upor - 40, (0.42, 0.55, 0.62))  # bhitorer kach
    for tola in range(TOLA + 1):
        z = 40 + tola * UCHU
        box(x, y, z, G, L, 3, (0.90, 0.90, 0.87))  # tolar slab grid er aanuvumik
        if tola < TOLA and (tola + 1) % 3:
            box(mukh - 2, y, z + 8, 6, L - 8, 6, (0.22, 0.52, 0.24))  # sobuj gach er sari
    k = -L / 2
    while k <= L / 2:
        box(mukh, y + k, 40 + TOLA * UCHU / 2, 5, 6, TOLA * UCHU, (0.86, 0.86, 0.83))  # ulombo grid
        k += 50
    box(x, y, upor + 4, G, L, 6, (0.30, 0.60, 0.28))  # chhader upor sky park ar solar panel er
    for (cx, cy) in ((-80, -200), (-80, 200), (80, -200), (80, 200)):
        box(x + cx, y + cy, upor + 25, 6, 6, 42, (0.75, 0.75, 0.72))
    box(x, y, upor + 48, G + 90, L + 110, 5, (0.13, 0.19, 0.36))  # solar chhad garo nil
    box_shesh()
    guchchho_na = False
    brac_gate_aanko()


def brac_gate_aanko():  # Merul Badda campus er rastar dike r
    global guchchho_na, brac_boom, bostu_y
    gx, y = -FUTPATH_X - 18, BRAC_Y
    K = BRAC_KHOLA
    it = (0.64, 0.33, 0.22)  # terracotta it
    it_garo = (0.52, 0.25, 0.17)
    sobuj = (0.24, 0.52, 0.22)
    pata = (0.18, 0.44, 0.18)
    lohar = (0.22, 0.24, 0.26)
    mukh = gx + 14  # rastar dike r deyal
    bhitor = gx - 26
    kache = abs(gari_y - BRAC_Y) < 170 and gari_x < -HALF + 140  # boom amar rickshaw ba kono gari gate er
    brac_boom += ((82.0 if kache else 0.0) - brac_boom) * 0.12
    guchchho_na = True
    bostu_y = y
    box_shuru()
    box((-HALF + mukh) / 2, y, 3.4, mukh + HALF, 2 * K, 6.8, (0.42, 0.42, 0.43))  # rastar futpath kete gari dhokar pakka
    box(gx - 6, y, 3.4, 40, 2 * K, 6.8, (0.48, 0.48, 0.48))
    ux1, ux2 = bhitor, -FUTPATH_X - 205
    box((ux1 + ux2) / 2, y, 3.3, ux1 - ux2, 2 * (BRAC_UTHON_ADH + 85), 6.6, (0.62, 0.62, 0.60))
    for k in (-1, 1):  # uthon er majhe sada dag ghurar jayga
        box((ux1 + ux2) / 2, y + k * 40, 6.8, ux1 - ux2 - 30, 2, 0.4, (0.92, 0.92, 0.88))
    for d in (-1, 1):
        box(gx - 6, y + d * (K + 40), 60, 40, 80, 120, it)  # iter pylon
        for z in (20, 40, 60, 80):  # iter sari r halka dag
            box(mukh + 0.6, y + d * (K + 40), z, 1, 78, 2, it_garo)
        for o in (12, 34, 58):  # pylon er gaye jhule thaka lota
            box(mukh + 3, y + d * (K + o), 80, 1.5, 9, 22, sobuj)
        py = y + d * (K + 100)  # hatar choto gate lohar grill ar upore
        for b in range(-3, 4):
            box(gx + 4, py + b * 5.5, 26, 1.5, 1.5, 52, lohar)
        box(gx + 4, py, 52, 4, 42, 3, lohar)
        box(gx - 2, py, 64, 26, 48, 3, it_garo)
        wl = 470.0 - (K + 120)  # nichu iter deyal ar sobuj rail
        wy = y + d * (K + 120 + wl / 2)
        box(gx - 6, wy, 17, 12, wl, 34, it)
        box(gx - 6, wy, 36, 14, wl, 3, (0.80, 0.78, 0.74))
        box(gx - 6, wy, 54, 3, wl, 2, (0.20, 0.45, 0.28))
        k = -wl / 2 + 10
        while k < wl / 2:
            box(gx - 6, wy + k, 46, 2, 2, 18, (0.20, 0.45, 0.28))
            k += 22
        box(gx - 18, wy, 44, 10, wl, 18, pata)  # deyaler pichone jhop
    box(gx - 6, y, 112, 40, 2 * K + 160, 28, it)  # khola probesh er upore iter lintel ar
    box(mukh + 0.6, y, 99, 1, 2 * K + 156, 2, it_garo)
    box(gx - 6, y, 129, 46, 2 * K + 172, 6, sobuj)
    for o in (-118, -60, 0, 60, 118):
        box(gx - 10, y + o, 140, 4, 4, 22, (0.40, 0.28, 0.18))
        box(gx - 10, y + o, 158, 30, 34, 20, pata)
    box(gx - 22, y, 1.0, 2.5, 2 * K + 110, 1.6, lohar)  # slide gate er rail
    if raat():
        lekha_pashe("BRAC UNIVERSITY", mukh + 1, y, 103, 2.6, (1.0, 0.97, 0.88), True)  # raate lekha jole pichone alo
        for o in (-60, 60):
            box(mukh + 4, y + o, 96, 4, 10, 2, (1.0, 0.92, 0.55))
            box(mukh + 6, y + o, 94, 2, 6, 2, (1.0, 1.0, 0.85))
    else:
        lekha_pashe("BRAC UNIVERSITY", mukh + 1, y, 103, 2.6, (0.97, 0.96, 0.92))
    bx, by0 = mukh + 8, y - K + 6  # boom barrier futpath er dike
    box(bx, by0, 17, 7, 7, 34, (0.92, 0.80, 0.15))
    a = math.radians(brac_boom)
    L, n = 2 * K - 14, 8
    for i in range(n):
        f1, f2 = i / n, (i + 1) / n
        y1, z1 = by0 + L * f1 * math.cos(a), 32 + L * f1 * math.sin(a)
        y2, z2 = by0 + L * f2 * math.cos(a), 32 + L * f2 * math.sin(a)
        box(bx, (y1 + y2) / 2, (z1 + z2) / 2, 2.6, abs(y2 - y1) + 2.6, abs(z2 - z1) + 2.6,
            (0.90, 0.12, 0.10) if i % 2 else (0.96, 0.96, 0.96))
    sx, sy = gx - 48, y - K - 30  # security booth
    box(sx, sy, 22, 26, 30, 44, (0.92, 0.92, 0.90))
    box(sx + 13.2, sy, 30, 0.6, 20, 14, (0.25, 0.38, 0.50))  # janala
    box(sx, sy, 46, 32, 36, 4, (0.10, 0.20, 0.45))  # nil chhad
    bcx, bcy = -FUTPATH_X - 135, y + BRAC_UTHON_ADH + 50  # parked BRAC bus uthon er ek pashe
    nil = (0.12, 0.16, 0.42)
    for (wx, wy) in ((-29, -50), (29, -50), (-29, 50), (29, 50)):
        box(bcx + wx, bcy + wy, 9, 4, 18, 18, (0.08, 0.08, 0.08))
    box(bcx, bcy, 44, 58, 150, 64, (0.90, 0.91, 0.92))
    box(bcx, bcy, 60, 59, 140, 18, (0.16, 0.19, 0.24))
    box(bcx, bcy, 16, 59.5, 150, 4, nil)
    box(bcx, bcy - 75.5, 54, 48, 1.5, 26, (0.25, 0.32, 0.40))  # samner kach rickshaw er dike
    box_shesh()
    if gari_y > BRAC_Y - 700:
        aanka_shuru(GL_QUADS)
        lekha_pashe("BRAC UNIVERSITY", bcx + 29.8, bcy, 24, 1.1, nil)
        aanka_shesh()
    bostu_y = None
    guchchho_na = False
    if abs(gari_y - BRAC_Y) < 900:
        manush_aanko(sx + 18, sy + 18, -90, 0, (0.20, 0.30, 0.55), (0.15, 0.18, 0.25))  # guard
        for gy2 in (y - K - 14, y + K + 14):  # gate er dui pashe duijon security guard
            manush_aanko(gx + 22, gy2, 180, 0, (0.12, 0.18, 0.40), (0.10, 0.12, 0.20))
            box_shuru()
            box(gx + 22, gy2, 56, 8, 8, 3, (0.05, 0.05, 0.08))
            box_shesh()
        t = time.time()  # futpath e chhatro chhatri
        jama = [(0.95, 0.95, 0.95), (0.20, 0.35, 0.65), (0.75, 0.15, 0.20), (0.15, 0.45, 0.30),
                (0.95, 0.80, 0.25), (0.30, 0.30, 0.32), (0.85, 0.45, 0.60), (0.55, 0.40, 0.25)]
        for i in range(8):
            px = -HALF - 22 - (i % 2) * 18
            py = y + K + 40 + i * 26 if i < 4 else y - K - 40 - (i - 4) * 26
            kon = 180 if i % 3 else 0
            manush_aanko(px, py + math.sin(t * 1.5 + i) * 2, kon, 0, jama[i], (0.15, 0.17, 0.25))
            box_shuru()
            box(px, py, 45.5, 8.5, 8.5, 1.3, (0.10, 0.30, 0.85))  # nil fita gola r charpashe
            box(px, py - 4.6, 37, 1.4, 0.8, 9, (0.10, 0.30, 0.85))  # samne jhula fita
            box(px, py + 4.6, 37, 1.4, 0.8, 9, (0.10, 0.30, 0.85))
            box(px, py - 4.9, 31, 4.5, 0.8, 5.5, (0.98, 0.98, 0.98))  # ID card dui dikei
            box(px, py + 4.9, 31, 4.5, 0.8, 5.5, (0.98, 0.98, 0.98))
            box_shesh()


def brac_bam(bam, ager_x):  # Badda y BRAC gate er khola probesh diye
    global gari_x, gari_y
    dhar = -HALF + 28
    if ager_x >= dhar - 0.5 and abs(gari_y - BRAC_Y) > BRAC_KHOLA + 60:
        return bam
    pichon = -FUTPATH_X - 44  # gate er bhitorer dhar
    shesh = -FUTPATH_X - 190  # uthon er shesh building er age
    band = BRAC_KHOLA - GARI_ADH_CHORA - 4
    if ager_x >= dhar - 0.5:
        return shesh if abs(gari_y - BRAC_Y) <= band else bam  # rastay chhilam
    if ager_x > pichon:
        gari_y = max(BRAC_Y - band, min(BRAC_Y + band, gari_y))  # gate er majh diye jacchi
    else:
        if gari_x > pichon and abs(gari_y - BRAC_Y) > band:  # uthon e gate er deyal bhed kore beriye
            gari_x = pichon
        gari_y = max(BRAC_Y - BRAC_UTHON_ADH, min(BRAC_Y + BRAC_UTHON_ADH, gari_y))
    return shesh


U_SHURU = 1750.0  # ramp shuru matite
U_UTHA = 450.0  # koto doirgho te purapuri uchu hoy
U_UCHU = 175.0  # deck er uchota
U_BHITOR = DIVIDER + 2  # ramp er bhitor dhar divider er gaye
U_BAIRE = DIVIDER + 56  # ramp er baire r dhar
U_BAHU = (U_BHITOR + U_BAIRE) / 2  # ramp er majh rekha r x
U_ADH = (U_BAIRE - U_BHITOR) / 2  # deck er ordhek chora
U_GOLA = 400.0  # boro loop er bahu majh rekha
U_BAK = 120.0  # ramp theke loop e jawar bak er bahu
U_GOLA_Y = U_SHURU + 400.0 + math.sqrt((U_GOLA + U_BAK) ** 2 - (U_BAHU + U_BAK) ** 2)
U_LOOP = U_SHURU + 400.0  # ramp er shoja ongsho ekhane shesh
U_SHESH = U_GOLA_Y + U_GOLA + U_ADH  # loop er shobcheye dur dhar


def uloop_uchu(s):  # ramp er shuru theke s doirgho pore deck
    if s <= 0:
        return 0.0
    if s >= U_UTHA:
        return U_UCHU
    f = s / U_UTHA
    return U_UCHU * f * f * (3 - 2 * f)


def uloop_poth():  # dan pasher ramp er majh rekha
    pt = []
    a, yb = U_BAHU, U_LOOP
    y = U_SHURU
    while y < yb:
        pt.append((a, y))
        y += 40.0
    fx, fy = a + U_BAK, yb  # bak er kendro
    cx, cy = 0.0, U_GOLA_Y  # boro britto r kendro
    fe = math.atan2(cy - fy, cx - fx)  # bak shesh kendro r dike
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
        x0, y0 = pt[max(0, i - 1)]  # dhar er dik normal
        x1, y1 = pt[min(len(pt) - 1, i + 1)]
        l = math.hypot(x1 - x0, y1 - y0) or 1.0
        out.append((x, y, uloop_uchu(s), -(y1 - y0) / l, (x1 - x0) / l))
    return out


U_POTH = uloop_poth()
U_POTH_S = [0.0]
for _i in range(1, len(U_POTH)):
    U_POTH_S.append(U_POTH_S[-1] + math.hypot(U_POTH[_i][0] - U_POTH[_i - 1][0], U_POTH[_i][1] - U_POTH[_i - 1][1]))


def uloop_bindu(s):  # amar dike r bam ramp e s doirgho r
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
    dx, dy = -(a[0] - b[0]), a[1] - b[1]  # s kome jawar dik bam pash x ulto
    kon = math.degrees(math.atan2(-dx, dy))
    hel = -math.degrees(math.atan2(b[2] - a[2], l))  # nambar somoy nak niche
    return x, y, z, kon, hel

def uloop_aanko():
    if not dekha_jay(U_SHURU, 3000, 300) and not (U_SHURU - 300 < gari_y < U_SHESH + 300):
        return
    deck = (0.50, 0.50, 0.50)  # pich dhala deck
    pet = (0.55, 0.55, 0.53)  # nicher pet
    dhar = (0.80, 0.79, 0.76)  # concrete parapet fascia
    rail = (0.22, 0.55, 0.35)  # sobuj rail patti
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
            e1 = ((x1 + nx1 * w, y1 + ny1 * w), (x1 - nx1 * w, y1 - ny1 * w))  # bam dan dhar
            e2 = ((x2 + nx2 * w, y2 + ny2 * w), (x2 - nx2 * w, y2 - ny2 * w))
            b1, b2 = max(0.3, z1 - 12), max(0.3, z2 - 12)
            box_shuru()
            rong_dao(*dhuli(pet, ym))  # nicher pet
            bindu(*e1[0], b1); bindu(*e1[1], b1); bindu(*e2[1], b2); bindu(*e2[0], b2)
            rong_dao(*dhuli(deck, ym))  # deck
            bindu(*e1[0], z1 + 1); bindu(*e1[1], z1 + 1); bindu(*e2[1], z2 + 1); bindu(*e2[0], z2 + 1)
            if i % 2 == 0 and z1 > 3:  # majhe sada dag
                mx1, my1, mx2, my2 = x1, y1, (x1 + x2) / 2, (y1 + y2) / 2
                rong_dao(*dhuli((0.92, 0.92, 0.88), ym))
                bindu(mx1 + nx1 * 1.5, my1 + ny1 * 1.5, z1 + 1.4); bindu(mx1 - nx1 * 1.5, my1 - ny1 * 1.5, z1 + 1.4)
                bindu(mx2 - nx2 * 1.5, my2 - ny2 * 1.5, (z1 + z2) / 2 + 1.4); bindu(mx2 + nx2 * 1.5, my2 + ny2 * 1.5, (z1 + z2) / 2 + 1.4)
            for k in (0, 1):  # dui pasher fascia ar parapet ar rail
                (ax, ay), (bx, by) = e1[k], e2[k]
                rong_dao(*dhuli(dhar, ym))
                bindu(ax, ay, b1); bindu(bx, by, b2); bindu(bx, by, z2 + 7); bindu(ax, ay, z1 + 7)
                rong_dao(*dhuli(rail, ym))
                bindu(ax, ay, z1 + 7); bindu(bx, by, z2 + 7); bindu(bx, by, z2 + 10); bindu(ax, ay, z1 + 10)
            box_shesh()
            if i % 3 == 1 and z1 > 40 and (y1 < U_LOOP or abs(x1) > HALF + 15):  # pillar ramp er niche divider er pashe
                box_shuru()
                box(x1, y1, (z1 - 12) / 2, 15, 15, z1 - 12, khuti)
                box(x1, y1, z1 - 16, 34, 26, 8, khuti)  # pillar er cap
                box_shesh()
            if i % 4 == 2 and z1 > 60:  # street light deck er baire r dhare
                if y1 < U_LOOP:
                    baire = abs(e1[0][0]) > abs(e1[1][0])
                else:
                    baire = math.hypot(e1[0][0], e1[0][1] - U_GOLA_Y) > math.hypot(e1[1][0], e1[1][1] - U_GOLA_Y)
                lx, ly = e1[0] if baire else e1[1]
                box_shuru()
                box(lx, ly, z1 + 30, 2.5, 2.5, 46, (0.45, 0.46, 0.48))
                box(lx, ly, z1 + 54, 12, 5, 3, (0.95, 0.93, 0.75))
                box_shesh()
    if dekha_jay(U_GOLA_Y + U_GOLA, 2600, 300):  # loop er matha y
        box_shuru()
        box(0, U_GOLA_Y + U_GOLA, (U_UCHU - 12) / 2, 17, 17, U_UCHU - 12, khuti)
        box(0, U_GOLA_Y + U_GOLA, U_UCHU - 16, 30, 36, 8, khuti)
        box_shesh()


def jonction_aanko():  # 300 Feet er underpass ar roundabout ring ar
    if not (gari_y - 500 < J_SHESH and gari_y + DEKHA > J_SHURU):
        return
    tol = (0.36, 0.37, 0.38)
    deyal = (0.80, 0.78, 0.72)
    sada = (0.92, 0.92, 0.90)
    aanka_shuru(GL_QUADS)
    y = J_SHURU
    while y < J_SHESH:
        y2 = y + 50.0
        if gari_y - 450 < y < gari_y + 3000:  # dure o aanki, nahole gorto te futo dekha
            z1, z2 = -j_dhal(y), -j_dhal(y2)
            for dik in (-1, 1):
                xa, xb = sorted((dik * DIVIDER, dik * LANE_X_9))
                rong_dao(*dhuli(tol, y))  # underpass er tol
                bindu(xa, y, z1 + 1); bindu(xb, y, z1 + 1); bindu(xb, y2, z2 + 1); bindu(xa, y2, z2 + 1)
                if int(y / 50) % 2 == 0:  # lane er majher dag
                    rong_dao(*dhuli(sada, y))
                    for k in (1, 2, 3):
                        lx = dik * (DIVIDER + LANE_CHORA * k)
                        bindu(lx - 2, y, z1 + 1.5); bindu(lx + 2, y, z1 + 1.5); bindu(lx + 2, y2, z2 + 1.5); bindu(lx - 2, y2, z2 + 1.5)
                bx = dik * LANE_X_9  # baire r deyal ar parapet
                rong_dao(*dhuli(deyal, y))
                bindu(bx, y, z1); bindu(bx, y2, z2); bindu(bx, y2, 12); bindu(bx, y, 12)
                rong_dao(*dhuli((0.70, 0.68, 0.62), y))
                bindu(bx, y, 12); bindu(bx, y2, 12); bindu(bx + dik * 6, y2, 12); bindu(bx + dik * 6, y, 12)
                mx = dik * DIVIDER  # majher median deyal
                rong_dao(*dhuli((0.72, 0.70, 0.65), y))
                bindu(mx, y, z1); bindu(mx, y2, z2); bindu(mx, y2, 7); bindu(mx, y, 7)
        y = y2
    r1, r2 = J_RING  # roundabout ring
    n = 32
    if dekha_jay(J_Y, 2400, 400):
        for i in range(n):
            a1 = 2 * math.pi * i / n
            a2 = 2 * math.pi * (i + 1) / n
            c1, s1, c2, s2 = math.cos(a1), math.sin(a1), math.cos(a2), math.sin(a2)
            rong_dao(*dhuli((0.42, 0.43, 0.44), J_Y))  # ring er rasta
            bindu(c1 * r1, J_Y + s1 * r1, 12); bindu(c1 * r2, J_Y + s1 * r2, 12)
            bindu(c2 * r2, J_Y + s2 * r2, 12); bindu(c2 * r1, J_Y + s2 * r1, 12)
            rong_dao(*dhuli(deyal, J_Y))  # baire r mukh
            bindu(c1 * r2, J_Y + s1 * r2, -24); bindu(c2 * r2, J_Y + s2 * r2, -24)
            bindu(c2 * r2, J_Y + s2 * r2, 12); bindu(c1 * r2, J_Y + s1 * r2, 12)
            rong_dao(*dhuli(deyal, J_Y))  # bhitorer mukh ar railing
            bindu(c1 * r1, J_Y + s1 * r1, -24); bindu(c2 * r1, J_Y + s2 * r1, -24)
            bindu(c2 * r1, J_Y + s2 * r1, 22); bindu(c1 * r1, J_Y + s1 * r1, 22)
            rong_dao(*dhuli((0.55, 0.56, 0.56), J_Y))  # niche
            bindu(c1 * r1, J_Y + s1 * r1, -24); bindu(c1 * r2, J_Y + s1 * r2, -24)
            bindu(c2 * r2, J_Y + s2 * r2, -24); bindu(c2 * r1, J_Y + s2 * r1, -24)
            if i % 2 == 0:  # majher sobuj bagan er dhar
                rong_dao(*dhuli((0.30, 0.55, 0.28), J_Y))
                rm = r1 + 14
                bindu(c1 * r1, J_Y + s1 * r1, 13); bindu(c1 * rm, J_Y + s1 * rm, 13)
                bindu(c2 * rm, J_Y + s2 * rm, 13); bindu(c2 * r1, J_Y + s2 * r1, 13)
    aanka_shesh()
    py = J_Y - r2 - 4  # portal underpass er mukh er upor beam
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
            ex = dik * (LANE_X_9 - 22)  # dui pashe gol chinho sobuj lal
            box(ex, py - 6, -2, 20, 2, 20, (0.10, 0.45, 0.25))
            box(ex, py - 7.5, -2, 9, 1, 9, (0.85, 0.15, 0.15))
        for dik in (-1, 1):
            lekha_3d("JULY 36 EXPRESSWAY", dik * (DIVIDER + LANE_X_9) / 2, py - 6, -26, 4.0, (1.0, 0.90, 0.36), True)  # sonali, raate jole
        box_shesh()
    underpass_bati_aanko(py)


def underpass_bati_aanko(py):  # asol 300 Feet er moto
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
                jole = (int(t * 10) + k) % 7 != 0  # chalti jhilik chase
                box(x, py - 7, -34, 6, 2, 4, (1.0, 0.95, 0.70) if jole else (0.55, 0.45, 0.25))
                x += dik * 11
                k += 1
            box(dik * (DIVIDER + LANE_X_9) / 2, py - 6.5, 9, LANE_X_9 - DIVIDER - 10, 1.5, 2.5,  # lekha r upore o patla alor patti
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
                        box(lx, y, -26, 16, 7, 2, (1.0, 0.98, 0.90))  # chhader alor panel
            y += 45
    y = J_NICH  # deyal er bati gobhir ongshe, dui pashe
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


SPEED_BREAKER = {1: [700, 1650, 2700], 2: [500, 1250, 2050], 3: [1150, 2900], 4: [1200, 2900],  # Speed breaker
                 5: [700, 2000, 2850], 6: [1200], 7: [450], 8: [600, 3500]}
SPEED_BREAKER_2 = {k: dui_bar(v) for (k, v) in SPEED_BREAKER.items()}
SB_ADH = 13.0  # breaker er y dike adhek chora dhal shoho
SB_UCHU = 5.0  # koto uchu
bump_baki = 0.0  # breaker e lafanor bakir somoy
bump_jor = 0.0  # lafano koto jore


def speed_breaker_gulo():
    return SPEED_BREAKER_2.get(level, [])


def breaker_uchu(y):  # y te rastar upor breaker koto uchu
    for by in speed_breaker_gulo():
        d = abs(y - by)
        if d < SB_ADH:
            return SB_UCHU * (1.0 if d < 5 else (SB_ADH - d) / (SB_ADH - 5))
    return 0.0


def speed_breaker_aanko():  # kalo holud dag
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
            rong_dao(r0 * 0.92, r1 * 0.92, r2 * 0.92)  # samner dhal
            bindu(xa, by - SB_ADH, z0); bindu(xb, by - SB_ADH, z0); bindu(xb, by - 5, z1); bindu(xa, by - 5, z1)
            rong_dao(r0, r1, r2)  # upor
            bindu(xa, by - 5, z1); bindu(xb, by - 5, z1); bindu(xb, by + 5, z1); bindu(xa, by + 5, z1)
            rong_dao(r0 * 0.7, r1 * 0.7, r2 * 0.7)  # pichoner dhal
            bindu(xa, by + 5, z1); bindu(xb, by + 5, z1); bindu(xb, by + SB_ADH, z0); bindu(xa, by + SB_ADH, z0)
    aanka_shesh()
    for by in gulo:  # rastar dhare sotorkota board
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


def speed_breaker_update(ager_y, dt):  # breaker paar holo? jore gele lafiye uthe
    global bump_baki, bump_jor, gari_goti, kapuni_baki
    if bump_baki > 0:
        bump_baki = max(0.0, bump_baki - dt)
    if gari_z > 1 or ure_ache():
        return
    for by in speed_breaker_gulo():
        if (ager_y - 44 < by <= gari_y - 44) and gari_goti > 40:
            bump_baki = 0.3  # pichoner chaka o breaker e uthlo
            bump_jor = 1.5 + 8.0 * min(1.0, abs(gari_goti) / GARI_MAX_GOTI) ** 2
            kapuni_baki = max(kapuni_baki, 0.06)
        if (ager_y < by <= gari_y) or (ager_y > by >= gari_y):
            jor = min(1.0, abs(gari_goti) / GARI_MAX_GOTI)
            bump_baki = 0.4
            bump_jor = 2.0 + 14.0 * jor * jor
            kapuni_baki = max(kapuni_baki, 0.05 + 0.12 * jor)  # chhoto jhakuni shob somoy
            if abs(gari_goti) > 160:
                gari_goti *= 0.6  # jore gele dhakka kheye goti kome
                kapuni_baki = max(kapuni_baki, 0.15 + 0.3 * jor)
                khobor_dao("Dhopash! Speed breaker - aste chalan", 1.2)


def rastar_hel(x, y, urche=0.0, adh=22.0):  # rastar dhal degree, ar y dike nak upore ar
    def h(yy):
        return breaker_uchu(yy) + j_niche(x, yy) * (1.0 - urche)
    return math.degrees(math.atan2(h(y + adh) - h(y - adh), 2 * adh))


gari_hel = 0.0  # amar rickshaw er dhal mosrin


def bump_uchu():  # breaker e lafano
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


def purbachal_pash_aanko():  # 300 Feet Purbachal July 36 Expressway
    global ek_pash
    shuru = max(gari_y - 500, CLIP_NICHE)
    shesh = min(gari_y + DEKHA + 600, CLIP_UPOR)
    KHAL = 420  # khaler chora
    S_IN = FUTPATH_X  # service road shuru x
    S_OUT = FUTPATH_X + SERVICE_CHORA  # service road shesh
    H_OUT = S_OUT + 50  # hatar rasta shesh, erpor khal
    PANI = -34
    aanka_shuru(GL_QUADS)
    for dik in (-1, 1):
        def q(xa, xb, z, rong):
            quad_v(min(dik * xa, dik * xb), shuru, max(dik * xa, dik * xb), shesh, z, rong)
        q(S_IN, S_OUT, 1, PITCH_RONG)  # service road
        q(S_IN + 4, S_IN + 8, 1.5, (0.95, 0.80, 0.15))  # kinarar holud dag
        q(S_OUT - 8, S_OUT - 4, 1.5, (0.95, 0.80, 0.15))
        q(S_OUT, H_OUT, 4, (0.72, 0.70, 0.66))  # hatar rasta concrete
        q(H_OUT + 40, H_OUT + KHAL - 40, PANI, (0.30, 0.48, 0.55))  # khal er pani
        q(H_OUT + KHAL + 50, 4000, 0.2, (0.66, 0.70, 0.46))  # opar er khola math
        q(H_OUT + KHAL, H_OUT + KHAL + 50, 3, (0.70, 0.68, 0.62))  # opar er hatar rasta
        for (x1, x2) in ((H_OUT, H_OUT + 40), (H_OUT + KHAL, H_OUT + KHAL - 40)):  # khaler dhalu par concrete block
            rong_dao(*dhuli((0.62, 0.60, 0.55), shuru))
            bindu(dik * x1, shuru, 3); bindu(dik * x1, shesh, 3)
            bindu(dik * x2, shesh, PANI); bindu(dik * x2, shuru, PANI)
    y = math.floor(shuru / 90) * 90  # service road er lane dag
    while y < min(shesh, gari_y + 1400):
        for dik in (-1, 1):
            for k in (1, 2):
                lx = dik * (S_IN + LANE_CHORA * k)
                quad_v(lx - 2, y, lx + 2, y + 40, 1.5, (0.88, 0.88, 0.86))
        y += 90
    aanka_shesh()
    ek_pash = True
    box_shuru()
    for i in range(8):  # service road er chhoto traffic
        dik = -1 if i % 2 == 0 else 1
        goti = 120 + 25 * (i % 3)
        ly = (i * 523 + dik * goti * level_somoy) % 4400 - 200
        if not dekha_jay(ly, 1800, 300):
            continue
        lx = dik * (S_IN + LANE_CHORA * (0.5 + (i // 2) % 3))
        rong = [(0.85, 0.12, 0.15), (0.95, 0.95, 0.95), (0.10, 0.45, 0.80), (0.15, 0.55, 0.25)][i % 4]
        if i % 4 == 3:  # CNG sobuj
            box(lx, ly, 22, 36, 60, 40, rong)
            box(lx, ly, 46, 38, 62, 6, (0.20, 0.20, 0.20))
        else:  # car
            box(lx, ly, 16, 60, 120, 24, rong)
            box(lx, ly - 6, 36, 52, 62, 18, (0.30, 0.38, 0.45))
    y = math.floor(shuru / 240) * 240  # sobuj fali te gach ar street light
    pul9 = []
    while y < shesh:
        if dekha_jay(y, 2000, 300):
            if raat() and y + 120 - gari_y < DEKHA and j_niche(60, y + 120) >= 0 and j_niche(-60, y + 120) >= 0:
                for d9 in (-1, 1):
                    pul9.append((d9 * (DIVIDER + 55.0), y + 120.0))  # median light main rastar bhitorer lane
                    pul9.append((d9 * (S_IN + 50.0), float(y)))  # sobuj falir light service road
            box(0, y + 120, 85, 5, 5, 170, (0.70, 0.70, 0.70))  # median e uchu dui hater street light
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
    y = math.floor(shuru / 80) * 80  # kashful khaler opar e
    while y < min(shesh, gari_y + 1000):
        n = int(y / 80)
        for dik in (-1, 1):
            fx = dik * (H_OUT + KHAL + 80 + (n * 13) % 40)
            box(fx, y, 10, 16, 16, 20, (0.55, 0.62, 0.38))
            box(fx, y, 24, 14, 14, 8, (0.95, 0.95, 0.92))
        y += 80
    y = 450.0  # khaler upor sada arch bridge
    while y < RASTA_LOMBA:
        if dekha_jay(y, 2000, 300):
            for dik in (-1, 1):
                mx = dik * (H_OUT + KHAL / 2)
                box(mx, y, 8, KHAL + 20, 40, 4, (0.90, 0.90, 0.88))  # pul er pat
                for t in range(-3, 4):
                    h = 22 + 14 * math.cos(t / 3.5 * 1.57)
                    box(mx + t * KHAL / 7.5, y - 20, h, KHAL / 7, 3, 6, (0.96, 0.96, 0.95))  # arch
        y += 700
    for fy in (700.0, 3450.0):  # rastar upor foot overbridge
        if not dekha_jay(fy, 2400, 300):
            continue
        RUPA = (0.78, 0.80, 0.82)
        GHOR = (0.62, 0.64, 0.66)
        DZ = 190
        w = S_OUT
        box(0, fy, DZ, 2 * w, 34, 8, (0.86, 0.86, 0.84), True)  # deck
        for side in (-1, 1):
            box(0, fy + side * 17, DZ + 14, 2 * w, 3, 4, RUPA)  # railing er upor er rel
        thaam = (-w, -(HALF + FUTPATH_CHORA / 2), 0.0, HALF + FUTPATH_CHORA / 2, w)
        for j in range(4):  # 4 ta arch span
            xa, xb = thaam[j], thaam[j + 1]
            n = 8
            for i in range(n):
                t0, t1 = i / n, (i + 1) / n
                xm = xa + (xb - xa) * (t0 + t1) / 2
                h = DZ + 22 + 60 * math.sin(math.pi * (t0 + t1) / 2)
                for side in (-1, 1):
                    box(xm, fy + side * 17, h, (xb - xa) / n + 3, 5, 6, RUPA)  # arch er rel
                    box(xa + (xb - xa) * t1, fy + side * 17, (DZ + h) / 2, 3, 3, h - DZ, GHOR)  # khaRa danda
        for x in thaam[1:4]:  # V pillar
            for k in (-1, 1):
                box(x + k * 10, fy, DZ / 2, 9, 12, DZ, (0.80, 0.80, 0.78))
            box(x, fy, DZ - 8, 40, 30, 10, (0.80, 0.80, 0.78))
        for dik in (-1, 1):  # siri rastar pashapashi
            sx = dik * (w + 22)
            box(sx, fy, DZ, 44, 40, 8, (0.86, 0.86, 0.84))  # landing
            for st in range(10):
                z = DZ - (st + 1) * DZ / 10
                box(sx, fy + 30 + st * 22, z + 4, 40, 22, 8, (0.84, 0.84, 0.82))
            box(sx + dik * 22, fy + 120, DZ / 2 + 10, 3, 260, 4, RUPA)  # siri r railing
            box(sx, fy + 250, DZ / 2, 12, 12, DZ, (0.80, 0.80, 0.78))  # siri r khuti
    for (bx, by, bu) in ((-2300, 900, 320), (-2050, 1500, 260), (-2500, 2300, 420),  # dure Purbachal er building
                         (2200, 1200, 300), (2450, 2000, 380), (2100, 2800, 340)):
        if dekha_jay(by, 3200, 600):
            box(bx, by, bu / 2, 140, 140, bu, (0.80, 0.80, 0.78))
    box_shesh()
    if pul9:
        alo_pul_aanko(pul9, 90.0, True)  # median er LED light er niche alo
    ek_pash = False


SOBJI_RONG = [(0.85, 0.12, 0.10), (0.62, 0.45, 0.25), (0.30, 0.62, 0.22), (0.42, 0.16, 0.45),  # Local Bazaar level 2
              (0.95, 0.50, 0.12), (0.18, 0.48, 0.14), (0.88, 0.80, 0.30), (0.95, 0.95, 0.88)]
TIRPAL_RONG = [(0.15, 0.35, 0.75), (0.90, 0.45, 0.10), (0.20, 0.55, 0.45), (0.70, 0.15, 0.15)]
_bazar_dokan = None


def bazar_dokan_gulo():
    global _bazar_dokan
    if _bazar_dokan is None:
        d = []  # 2 rastar signal breaker o dhori
        for dik, shuru in ((-1, 150.0), (1, 250.0)):
            bad = [(y, 80) for y in dui_bar([800, 1600])]  # signal er khuti dui pashe
            if dik < 0:
                bad += [(y, 140) for y in CHARGE_STATION_Y] + [(y - 90, 60) for y in SPEED_BREAKER_2.get(2, [])]
            gach_y = [gy for (gx, gy) in GACH if gx * dik > 0]
            y, k = shuru, 0
            while y < GATE_Y - 280:
                for sor in (0, 50, -50, 100, -100):
                    yy = y + sor
                    if yy > 380 and all(abs(yy - by) > r for (by, r) in bad) and all(abs(yy - gy) > 50 for gy in gach_y) \
                            and (not d or abs(yy - d[-1][1]) > 150 or d[-1][3] != dik):
                        dh = "mach" if k % 3 == 2 else ("alu" if k % 3 == 1 and k % 2 else "sobji")
                        d.append((dik * (HALF + 44), yy, dh, dik, k * 7 + (dik > 0)))
                        k += 1
                        break
                y += 200
        _bazar_dokan = d
    return _bazar_dokan


TOMATO, BEGUN, SHAK, GAJOR, KACHA_MORICH = (0.88, 0.12, 0.10), (0.40, 0.13, 0.45), (0.25, 0.60, 0.20), \
    (0.95, 0.50, 0.10), (0.20, 0.50, 0.15)
ALU_RONG, CHOT_RONG, DALA_RONG = (0.70, 0.52, 0.28), (0.66, 0.55, 0.34), (0.80, 0.66, 0.38)


def stup_aanko(x, y, rong, boro=1.0):  # chhoto chhoto box diye sobji r gol stup
    s = 6.5 * boro
    for (n, z) in ((3, 3.0), (2, 3.0 + s * 0.8), (1, 3.0 + s * 1.6)):
        for i in range(n):
            for j in range(n):
                k = ((i * 3 + j) % 3 - 1) * 0.06
                box(x + (i - (n - 1) / 2) * s, y + (j - (n - 1) / 2) * s, z + s * 0.4, s * 0.9, s * 0.9, s * 0.8,
                    (min(1.0, rong[0] + k), min(1.0, rong[1] + k), min(1.0, rong[2] + k)))


def samner_dala_aanko(x, y, dhoron, dik, bij, dur):  # dokan er samne futpath er khola jaygay
    global bostu_y
    bostu_y = y
    box_shuru()
    if dur > 450:
        for (i, r) in enumerate((TOMATO, SHAK) if dhoron != "mach" else ((0.80, 0.82, 0.86),) * 2):  # dure shudhu rongin dala kom box
            box(x, y - 40 + i * 32, 6, 22, 28, 8, r)
        box_shesh()
        return
    if dhoron == "mach":
        for i in range(2):
            ty = y - 40 + i * 32
            box(x, ty, 2.5, 24, 30, 3, DALA_RONG)  # bansher dala
            box(x, ty, 4.2, 20, 27, 0.6, (0.22, 0.55, 0.20))  # kolapata
            for j in range(4):
                mr = (0.86, 0.88, 0.92) if (i + j + bij) % 3 else (0.66, 0.50, 0.46)
                mx = x - 7.5 + j * 5
                box(mx, ty - 1, 6.2, 4, 17, 3.2, mr)  # mach er shorir
                box(mx, ty + 8.5, 6.0, 5, 3, 2.2, (0.45, 0.47, 0.52))  # lej
                box(mx, ty - 9.5, 6.4, 2.5, 2, 2, (0.20, 0.20, 0.22))  # matha chokh
        box(x, y - 62, 3, 10, 10, 6, (0.15, 0.40, 0.80))  # pani r gamla
    elif dhoron == "alu":
        for i, by in enumerate((y - 50, y - 30)):
            box(x, by, 10, 16, 16, 20, CHOT_RONG)  # chot er bosta
            box(x, by, 20.5, 17.5, 17.5, 2, (CHOT_RONG[0] * 0.8, CHOT_RONG[1] * 0.8, CHOT_RONG[2] * 0.8))  # mukh bhaj
            box(x, by, 22.5, 13, 13, 3, ALU_RONG)  # upore alu
            box(x - 3, by + 2, 25, 6, 6, 3, ALU_RONG)
        box(x, y - 6, 2, 22, 22, 2, DALA_RONG)
        stup_aanko(x, y - 6, ALU_RONG, 1.0)  # samne alu r stup
    else:
        rong = [(TOMATO, BEGUN, SHAK), (SHAK, GAJOR, TOMATO), (BEGUN, KACHA_MORICH, GAJOR)][bij % 3]
        for i in range(2):
            ty = y - 44 + i * 32
            box(x, ty, 2, 24, 28, 2, DALA_RONG)
            stup_aanko(x, ty, rong[i], 0.95)
            if rong[i] is SHAK:
                for k in range(3):
                    box(x - 6 + k * 6, ty + 8, 16, 3, 3, 8, (0.35, 0.70, 0.25))  # shak er pata uchu
    box_shesh()
    bostu_y = None


def bazar_dokan_aanko():
    global bostu_y, ek_pash
    kretar = []
    ek_pash = True  # sthir jinish shudhu camera r dike r pash
    bulb = []
    raat_e = raat()
    for (x, y, dhoron0, dik, bij) in bazar_dokan_gulo():
        if not dekha_jay(y, 1300, 250):
            continue
        dhoron = "sobji" if dhoron0 == "alu" else dhoron0
        if y - gari_y < 800:
            samner_dala_aanko(x - dik * 30, y, dhoron0, dik, bij, y - gari_y)
            if raat_e:
                bulb.append((x - dik * 23, y))
        bostu_y = y
        dur = y - gari_y
        kath = (0.50, 0.34, 0.20)
        bansh = (0.72, 0.60, 0.35)
        box_shuru()
        tr = TIRPAL_RONG[bij % len(TIRPAL_RONG)]
        if dur > 900:
            box(x, y, 9, 32, 110, 18, kath)  # dure shudhu choki ar tirpal 2 ta box
            box(x - dik * 2, y, 66, 40, 122, 6, tr)
            box_shesh()
            continue
        box(x, y, 12, 32, 110, 5, kath)  # choki
        if dur < 450:
            for (lx, ly) in ((-12, -48), (12, -48), (-12, 48), (12, 48)):
                box(x + lx, y + ly, 5, 3, 3, 10, kath)
        for ly in (-54, 54):  # samner bansher khuti
            box(x - dik * 16, y + ly, 32, 2.5, 2.5, 64, bansh)
            box(x + dik * 16, y + ly, 36, 2.5, 2.5, 72, bansh)
        box(x - dik * 2, y, 68, 40, 122, 2, tr)  # tirpal chhaoni
        box(x - dik * 21, y, 63, 2, 122, 10, (tr[0] * 0.8, tr[1] * 0.8, tr[2] * 0.8))  # jhule thaka dhar
        if dur > 550:
            for i in range(3):  # majh dure 3 ta rongin stup
                box(x, y - 36 + i * 36, 19, 26, 26, 8, SOBJI_RONG[(bij + i * 3) % len(SOBJI_RONG)]
                    if dhoron == "sobji" else (0.78, 0.80, 0.84))
        else:
            if dhoron == "sobji":
                for i in range(6):
                    r = SOBJI_RONG[(bij + i * 3) % len(SOBJI_RONG)]
                    sy = y - 45 + i * 18
                    box(x, sy, 18, 24, 15, 6, r)  # stup
                    box(x, sy, 22.5, 14, 9, 4, (r[0] * 1.08 if r[0] < 0.9 else r[0], r[1], r[2]))
                for i in range(3):  # niche bansher jhuri
                    box(x - dik * 24, y - 30 + i * 30, 5, 12, 12, 10, bansh)
                    box(x - dik * 24, y - 30 + i * 30, 10.5, 9, 9, 2,
                        SOBJI_RONG[(bij + i) % len(SOBJI_RONG)])
            else:
                box(x, y, 15, 30, 100, 1, (0.22, 0.55, 0.20))  # kolapata
                for i in range(3):
                    ty = y - 32 + i * 32
                    box(x, ty, 16.5, 26, 26, 2, (0.74, 0.76, 0.78))  # thala
                    for j in range(3):  # mach shorir ar lej
                        mr = (0.82, 0.84, 0.88) if (i + j + bij) % 2 else (0.62, 0.48, 0.45)
                        box(x - 6 + j * 6, ty, 19, 4, 16, 3, mr)
                        box(x - 6 + j * 6, ty + 9.5, 19, 3, 3, 2.5, (0.45, 0.47, 0.50))
                box(x, y + 47, 20, 10, 26, 5, (0.80, 0.82, 0.86))  # boro ilish
                box(x - dik * 22, y + 40, 8, 12, 12, 16, (0.15, 0.40, 0.80))  # nil balti
                box(x - dik * 22, y + 40, 16.5, 10, 10, 1, (0.55, 0.70, 0.80))  # pani
                box(x - dik * 14, y - 40, 6, 4, 14, 2, (0.45, 0.30, 0.18))  # boti r kath
                box(x - dik * 14, y - 38, 11, 1, 3, 10, (0.70, 0.72, 0.75))  # boti r dhar
            bx = x + dik * 24  # bikreta chokir pichone boshe ache
            box(bx, y, 9, 14, 16, 10, (0.30, 0.42, 0.30) if bij % 2 else (0.40, 0.25, 0.20))
            box(bx, y, 24, 12, 9, 18, (0.92, 0.92, 0.88) if bij % 3 else (0.85, 0.55, 0.20))
            box(bx, y, 38, 8, 8, 9, (0.55, 0.38, 0.25))
            box(bx, y, 43, 8.5, 8.5, 2.5, (0.08, 0.08, 0.08))
            if dur < 450:
                t = level_somoy + bij * 1.7
                h = max(0.0, math.sin(t * 1.3))  # bikreta r hat jinish tule kreta r dike
                hx = bx - dik * (6 + 26 * h)
                box((bx + hx) / 2, y + 6, 27 + 4 * h, abs(hx - bx) + 3, 3.5, 3.5, (0.55, 0.38, 0.25))
                box(hx, y + 6, 28 + 4 * h, 5, 5, 4, (0.30, 0.65, 0.20) if dhoron == "sobji" else (0.82, 0.84, 0.88))
                if dhoron == "sobji" and bij % 2:
                    for (ax, ay, az) in ((0, 0, 0), (5, 3, 0), (-4, 4, 0), (1, -4, 0), (2, 1, 4), (-2, -1, 4), (0, 2, 7)):
                        box(x + ax, y + 45 + ay, 21.5 + az, 5, 5, 4, (0.62, 0.45, 0.25))  # alu r stup
                if dhoron != "sobji" or bij % 2:  # daripalla dari palla
                    dx, dy = x - dik * 8, y - 8
                    kh = math.sin(t * 2.0) * 2.5
                    box(dx, dy, 58, 1, 1, 18, (0.25, 0.25, 0.25))  # dori
                    box(dx, dy, 49, 2, 26, 1.5, (0.35, 0.25, 0.15))  # dandi
                    for (o, dz) in ((-12, kh), (12, -kh)):
                        box(dx, dy + o, 44 + dz, 1, 1, 9, (0.25, 0.25, 0.25))
                        box(dx, dy + o, 39.5 + dz, 9, 9, 1.2, (0.72, 0.62, 0.30))  # pital er palla
        box_shesh()
        if dur < (250 if HALKA else 380):
            kon = 90 if dik < 0 else -90  # kreta 1 2 jon dokan er dike mukh kore
            kretar.append((x - dik * 30, y + 22, kon, bij, True))
            if bij % 2 == 0 and not HALKA:
                kretar.append((x - dik * 32, y + 46, kon, bij + 3, False))
    bostu_y = None
    ek_pash = False
    for (bx_, by_) in bulb:
        jola_box(bx_, by_, 53, 5, 5, 6, (1.0, 0.93, 0.62))  # raate tirpal er niche jhulonto bulb
    for (kx, ky, kon, bij, byag) in kretar:
        manush_aanko(kx, ky, kon, 0, JAMA_RONG[bij % len(JAMA_RONG)], (0.25, 0.30, 0.45))
        t = level_somoy + bij * 1.3
        s_ = 1 if kon > 0 else -1  # dokan er dik x
        bostu_y = ky
        box_shuru()
        if byag:
            box(kx, ky - 9, 22, 8, 4, 10, (0.80, 0.68, 0.40) if bij % 2 else (0.20, 0.55, 0.30))  # patner bajar er byag hate jhule ar
            box(kx, ky - 9, 27.5, 5, 3, 2, (0.30, 0.65, 0.20))
        r = max(0.0, math.sin(t * 1.1 + 1.5))  # hat bariye jinish dhore taka dey
        ax = kx + s_ * (8 + 12 * r)
        box((kx + ax) / 2, ky + 5, 44, abs(ax - kx) + 3, 3.5, 3.5, JAMA_RONG[bij % len(JAMA_RONG)])
        if r > 0.6 and bij % 3 == 0:
            box(ax, ky + 5, 45, 5, 3, 1, (0.35, 0.65, 0.40))  # taka r note
        box_shesh()
    bostu_y = None


ASAD_Y = 1150.0  # Mohammadpur Asad Gate


def asad_gate_aanko():  # Asad Gate
    global bostu_y
    y = ASAD_Y
    if not dekha_jay(y, DEKHA + 100, 300):
        return
    bostu_y = y
    gx = -HALF - 120  # futpath er opashe rasta r baame
    sada = (0.93, 0.93, 0.90)
    chhaya = (0.70, 0.70, 0.68)
    box_shuru()
    box(gx, y, 3, 200, 60, 6, (0.62, 0.60, 0.56))  # bedi
    for k in range(-3, 4):
        if k == 0:
            continue  # majhe khola path
        box(gx + k * 26, y, 75, 9, 14, 150, sada if k % 2 else chhaya)  # khara fin
    box(gx, y, 156, 210, 40, 14, sada)  # upor er chhad
    box(gx, y, 166, 170, 30, 6, chhaya)
    box(gx, y - 21, 135, 120, 2, 26, (0.10, 0.12, 0.14))  # kalo nam phalok
    px = -HALF - 22  # rastar upor nam er board
    bx = -HALF + 96
    by = y - 260
    box(px, by, 95, 7, 7, 190, (0.55, 0.57, 0.60))
    box((px + bx + 113) / 2, by, 186, bx + 113 - px, 5, 5, (0.55, 0.57, 0.60))
    box(bx, by, 155, 226, 3, 64, (0.97, 0.97, 0.95))
    box(bx, by - 0.5, 155, 220, 3, 58, (0.05, 0.42, 0.25))
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d("ASAD GATE", gx, y - 22.5, 138, 1.25, (0.95, 0.85, 0.45))
    lekha_3d("ASAD GATE", bx, by - 2.8, 162, 1.8, (1.0, 1.0, 0.96))
    lekha_3d("MOHAMMADPUR  LALMATIA", bx, by - 2.8, 137, 0.85, (1.0, 0.92, 0.40))
    aanka_shesh()
    bostu_y = None


MOHAM_JAYGA = [  # Mohammadpur er chena jayga
    (1750.0, "TOWN HALL BAZAR", "MOHAMMADPUR", "bazar", "Town Hall Bazar: macch-shobji-r hoi-choi, dhire chalan"),
    (2250.0, "SHIA MASJID", "MOHAMMADPUR", "masjid", "Shia Masjid: nil tile-er gombuj ar minar"),
    (2700.0, "BUS STAND", "GABTOLI  SADARGHAT", "bus", "Mohammadpur Bus Stand: \"Gabtoli! Gabtoli! Sadarghat!\""),
    (3150.0, "SAT MASJID ROAD", "SAT GAMBUJ MASJID", "satgombuj", "Sat Gambuj Masjid: 7 ta gombuj, Mughal amol-er (1680)"),
    (3550.0, "KRISHI MARKET", "JAPAN GARDEN CITY", "krishi", "Krishi Market-er kanchabajar, pichone Japan Garden City-r uchu building"),
]
moham_bola = set()


def moham_khali(y, adh):  # Mohammadpur e masjid bus stand er jaygay
    if level == 8:
        return JFP_Y - 420 < y + adh and y - adh < JFP_Y + 420  # Jamuna Future Park er jayga
    if level != 5:
        return False
    for (jy, _, _, d, _) in MOHAM_JAYGA:
        if d in ("masjid", "satgombuj", "bus") and jy - 200 < y + adh and y - adh < jy + 330:
            return True
    return False


def nam_board(y, boro, choto):  # baam futpath er khuti theke rastar upor
    global bostu_y
    px, bx, by = -HALF - 22, -HALF + 96, y - 260
    bostu_y = by
    box_shuru()
    box(px, by, 95, 7, 7, 190, (0.55, 0.57, 0.60))
    box((px + bx + 113) / 2, by, 186, bx + 113 - px, 5, 5, (0.55, 0.57, 0.60))
    box(bx, by, 155, 226, 3, 64, (0.97, 0.97, 0.95))
    box(bx, by - 0.5, 155, 220, 3, 58, (0.05, 0.42, 0.25))
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d(boro, bx, by - 2.8, 162, 1.8 if len(boro) < 12 else 1.4, (1.0, 1.0, 0.96))
    lekha_3d(choto, bx, by - 2.8, 137, 0.85, (1.0, 0.92, 0.40))
    aanka_shesh()


def moham_jayga_aanko():
    global bostu_y
    for (y, boro, choto, dhoron, _) in MOHAM_JAYGA:
        if not dekha_jay(y, DEKHA + 100, 300):
            continue
        nam_board(y, boro, choto)
        bostu_y = y
        gx = -FUTPATH_X - 30
        if dhoron in ("bazar", "krishi"):
            box_shuru()  # futpath er dhare rongin tirpal er
            for i in range(5):
                c = ((0.85, 0.20, 0.20), (0.15, 0.45, 0.80), (0.95, 0.70, 0.10), (0.20, 0.60, 0.30), (0.90, 0.45, 0.10))[i]
                sy = y - 120 + i * 60
                for (kx, ky) in ((-22, -24), (22, -24), (-22, 24), (22, 24)):
                    box(gx + kx, sy + ky, 25, 2, 2, 50, (0.45, 0.32, 0.18))
                box(gx, sy, 52, 54, 56, 3, c)  # tirpal
                box(gx, sy, 14, 40, 44, 6, (0.55, 0.40, 0.22))  # macha
                box(gx + 6, sy - 8, 20, 12, 12, 6, (0.30, 0.65, 0.25))  # shobji
                box(gx - 8, sy + 10, 20, 12, 12, 5, (0.75, 0.55, 0.20) if dhoron == "krishi" else (0.70, 0.72, 0.78))
            box_shesh()
            if dhoron == "krishi":
                box_shuru()  # pichone Japan Garden City
                for k in range(4):
                    tx, ty, uc = -HALF - 520 - (k % 2) * 140, y + 150 + k * 170, 380 + (k * 53) % 90
                    box(tx, ty, uc / 2, 120, 110, uc, (0.86, 0.82, 0.74))
                    for zz in range(40, int(uc) - 20, 36):
                        box(tx + 60.5, ty, zz, 1, 100, 10, (0.40, 0.48, 0.56))
                box_shesh()
        elif dhoron == "masjid":
            mx, my = -HALF - 150, y + 60
            box_shuru()
            box(mx, my, 70, 150, 140, 140, (0.93, 0.92, 0.86))
            box(mx + 75.5, my, 80, 1, 120, 12, (0.15, 0.45, 0.70))  # nil tile er patti
            box(mx + 75.5, my, 120, 1, 120, 12, (0.15, 0.45, 0.70))
            box(mx + 76, my, 40, 2, 34, 60, (0.30, 0.22, 0.16))  # dorja
            box(mx + 40, my - 80, 160, 22, 22, 320, (0.93, 0.92, 0.86))  # minar
            box(mx + 40, my - 80, 250, 26, 26, 8, (0.15, 0.45, 0.70))
            box_shesh()
            golok(mx, my, 160, 58, (0.20, 0.52, 0.78))  # boro nil gombuj
            golok(mx + 40, my - 80, 330, 15, (0.20, 0.52, 0.78))
            box_shuru()
            box(mx, my, 228, 4, 4, 26, (0.90, 0.75, 0.25))  # chura
            box_shesh()
        elif dhoron == "satgombuj":
            mx, my = -HALF - 140, y + 60  # Sat Gambuj lal badami nichu masjid
            it = (0.72, 0.38, 0.28)
            box_shuru()
            box(mx, my, 45, 110, 220, 90, it)
            box(mx + 55.5, my, 40, 1, 200, 10, (0.95, 0.92, 0.85))
            for cy in (-110, 110):
                for cx in (-55, 55):
                    box(mx + cx, my + cy, 70, 26, 26, 140, it)  # konar burj
            box_shesh()
            for cy in (-62, 0, 62):
                golok(mx, my + cy, 96, 34, (0.96, 0.95, 0.90))
            for cy in (-110, 110):
                for cx in (-55, 55):
                    golok(mx + cx, my + cy, 146, 16, (0.96, 0.95, 0.90))
        elif dhoron == "bus":
            box_shuru()  # futpath er opashe bus stand
            box(gx - 70, y + 20, 80, 80, 700, 4, (0.62, 0.64, 0.66))  # tin er chhauni
            for k in (-1, 1):
                for yy in (-300, 0, 300):
                    box(gx - 70 + k * 36, y + 20 + yy, 40, 4, 4, 80, (0.45, 0.47, 0.50))
            for i in range(3):
                bc = ((0.15, 0.55, 0.30), (0.80, 0.18, 0.15), (0.20, 0.40, 0.75))[i]
                by2 = y - 220 + i * 230
                box(gx - 70, by2, 40, 60, 200, 64, bc)
                box(gx - 70, by2, 52, 61, 180, 18, (0.20, 0.24, 0.30))
                box(gx - 70, by2, 16, 61, 200, 6, (0.95, 0.95, 0.95))
            box_shesh()
    bostu_y = None


JFP_Y = 5050.0  # Progoti Soroni level 8, Kuril er kache


def jfp_aanko():
    global bostu_y
    if not dekha_jay(JFP_Y, DEKHA + 300, 450):
        return
    bostu_y = JFP_Y
    x = -FUTPATH_X - 190
    box_shuru()
    box(x, JFP_Y, 80, 300, 780, 160, (0.86, 0.86, 0.84))  # mall er gaa
    for z in (28, 62, 96):
        box(x + 150.5, JFP_Y, z, 1, 760, 22, (0.25, 0.55, 0.62))  # nil sobuj kach er sari
    box(x + 120, JFP_Y, 95, 70, 160, 190, (0.30, 0.62, 0.70))  # majher pravesh kach
    box(x + 120, JFP_Y, 195, 74, 120, 12, (0.95, 0.95, 0.93))  # pravesh er mathar sada pata
    box(x + 157, JFP_Y, 20, 6, 70, 40, (0.15, 0.20, 0.25))  # dorja
    box(x + 152, JFP_Y, 152, 4, 560, 26, (0.95, 0.95, 0.93))  # nam er sada fita
    for dy in (-330, 330):
        box(x + 60, JFP_Y + dy, 90, 120, 60, 180, (0.78, 0.80, 0.82))  # dui pasher tower
    sy = JFP_Y - 400
    px = -FUTPATH_X - 90  # rastar dhare uchu pylon board
    box(px, sy, 70, 10, 10, 140, (0.55, 0.57, 0.60))
    box(px, sy - 4, 170, 300, 4, 70, (0.95, 0.95, 0.93))  # samne mukh kora nam er board
    box(px, sy - 4.5, 170, 292, 4, 62, (0.08, 0.28, 0.55))
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_pashe("JAMUNA FUTURE PARK", x + 154.5, JFP_Y, 155, 2.6, (0.10, 0.30, 0.55), jole=True)
    bostu_y = sy
    lekha_3d("JAMUNA", px, sy - 7, 178, 2.8, (1.0, 1.0, 0.96))
    lekha_3d("FUTURE PARK", px, sy - 7, 146, 2.2, (1.0, 0.85, 0.30))
    bostu_y = JFP_Y
    aanka_shesh()
    if JFP_Y - gari_y < 1100:
        for k in range(6):  # samne r chottore kenakata kore fera manush
            manush_aanko(x + 175 + (k % 2) * 12, JFP_Y - 150 + k * 55, -90 + (k % 3 - 1) * 60, 0,
                         ((0.85, 0.25, 0.45), (0.20, 0.40, 0.75), (0.95, 0.80, 0.25))[k % 3], (0.18, 0.18, 0.25))
    bostu_y = None


jfp_bola = [False]
tar_bola = set()


def moham_khobor():  # chhera tar er aage shotorko feature 9
    if obostha == "khela":
        for (ty, _) in chhera_tar():
            if ty not in tar_bola and 0 < ty - gari_y < 450:
                tar_bola.add(ty)
                khobor_dao("SABDHAN! SAMNE CHHERA TAR - pash diye jan", 2.8)
    if level == 8 and obostha == "khela" and not jfp_bola[0] and 0 < JFP_Y - gari_y < 500:
        jfp_bola[0] = True
        khobor_dao("Jamuna Future Park - deshe-r shobcheye boro shopping mall!", 3.0)
    if level != 5 or obostha != "khela":
        return
    for (y, boro, _, _, khobor) in MOHAM_JAYGA:
        if boro not in moham_bola and 0 < y - gari_y < 420:
            moham_bola.add(boro)
            khobor_dao(khobor, 3.0)


BUS_STOP = [(280.0, "300 FEET BUS STOP"), (3290.0, "KANCHAN BRIDGE"), (4280.0, "PURBACHAL"),  # 300 Feet Purbachal
            (5900.0, "BASHUNDHARA GATE"), (7290.0, "300 FEET BUS STOP")]


def bus_stop_aanko():
    global bostu_y
    for (i, (y, nam)) in enumerate(BUS_STOP):
        if not dekha_jay(y, 1300 if HALKA else DEKHA, 300):
            continue
        x = -HALF - 32
        bostu_y = y
        loha = (0.35, 0.38, 0.42)
        box_shuru()
        for (dx, dy) in ((-18, -60), (-18, 60), (18, -60), (18, 60)):
            box(x + dx, y + dy, 40, 4, 4, 80, loha)  # khuti
        box(x, y, 82, 52, 136, 4, (0.12, 0.45, 0.65))  # chhad nil tin
        box(x - 22, y, 50, 3, 130, 50, (0.75, 0.80, 0.84))  # pichoner deyal kach
        box(x - 20, y, 92, 3, 110, 16, (0.10, 0.25, 0.55))  # nam er board
        box(x - 6, y, 16, 16, 110, 4, (0.55, 0.40, 0.25))  # bench
        for dy in (-50, 0, 50):
            box(x - 6, y + dy, 8, 12, 4, 14, loha)
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_pashe(nam, x - 18.2, y, 88, 0.7, (1.0, 1.0, 1.0))
        aanka_shesh()
        bostu_y = None
        if y - gari_y < 900:
            n = 2 + (i * 3) % 3
            jama = ((0.85, 0.20, 0.25), (0.20, 0.45, 0.75), (0.95, 0.85, 0.30), (0.30, 0.60, 0.35))
            for k in range(n):
                py = y - 40 + k * 30
                if k % 2 == 0:
                    mat_dhoro()
                    sorao(0, 0, -16)  # bench e boshe
                    manush_aanko(x - 4, py, -90, 0, jama[k % 4], (0.20, 0.22, 0.30))
                    mat_chharo()
                else:
                    manush_aanko(x + 14, py, -90 + 30 * math.sin(time.time() * 0.5 + k), 0,
                                 jama[k % 4], (0.15, 0.15, 0.20))


def gram_batti_aanko():  # gramer rastar dhare bansher khuti te bulb
    raat_ekhon = raat()
    y = math.floor((gari_y - 300) / 360) * 360 + 180
    pul = []
    box_shuru()
    while y < gari_y + DEKHA:
        if dekha_jay(y, DEKHA + 100, 300) and y > 200:
            dik = -1 if int(y / 360) % 2 == 0 else 1
            x0 = rasta_kendro(y) + dik * (GRAM_HALF + 14)
            if not raat_ekhon or y - gari_y < 1100:
                box(x0, y, 55, 4, 4, 110, (0.62, 0.52, 0.30) if not raat_ekhon else (0.85, 0.74, 0.46))  # bansh
                box(x0 - dik * 12, y, 108, 26, 2.5, 2.5, (0.55, 0.45, 0.26))
            box(x0 - dik * 24, y, 102, 9, 9, 10, (1.0, 0.92, 0.60) if raat_ekhon else (0.85, 0.85, 0.80))
            if raat_ekhon and y - gari_y < DEKHA:
                pul.append((x0 - dik * 30, y))
        y += 360
    box_shesh()
    if pul:
        alo_pul_aanko(pul, 80.0, False)


def pash_aanko():
    if level == 1:
        gram_pash_aanko()
        gram_batti_aanko()
    elif level == 9:
        purbachal_pash_aanko()
        bus_stop_aanko()
    else:
        shohor_pash_aanko()
        if level == 4:
            shohor_flyover_aanko()  # shudhu Mirpur e mathar upor diye metro
        elif level == 5:
            asad_gate_aanko()
            moham_jayga_aanko()
        elif level == 2:
            bazar_dokan_aanko()
        elif level == 6:
            gulshan_circle_aanko()
        elif level == 8:
            jfp_aanko()
        elif level == 5:
            cha_dokan_aanko()


GRAM_BAM_LANE = -70.0  # gramer rasta r majh theke amar baam


def shuru_lane_x():  # amar chalanor lane er majh
    if level == 2:
        return -HALF + LANE_CHORA * 0.75
    return -HALF / 2 - DIVIDER / 2


def khola_rasta():  # bazar er rasta level 2
    return level == 2


def rastar_majh(y):
    return rasta_kendro(y) if level == 1 else 0.0


def rastar_adh():
    return GRAM_HALF if level == 1 else HALF


# FEATURE 1 Emon Rickshaw Driving and Steering


CAMERA_DURUTTO = 290  # gari theke pichone koto dure
CAMERA_UCHCHOTA = 135  # gari r upore koto uchu
CAMERA_SAMNE = 320  # gari r koto samne dike takabe
GARI_MAX_GOTI = 420.0
GARI_TWARON = 220.0  # W dhore rakhle proti second e koto goti
GARI_BRAKE = 380.0  # S dhore rakhle proti second e koto goti
GARI_GHARSHON = 6.0  # kichu na chaple khub dhire goti kome
PICHONE_SORBOCHCHO = 150.0  # pichone jaoar sorbochcho goti 12 km h
PICHONE_TWARON = 130.0  # S nicher arrow dhore rakhle pichone koto
JOR_BRAKE = 900.0  # Space shokto brake
GARI_GHURNI_MAX = 32.0  # samner chaka sorbochcho koto degree ghurbe
GARI_GHURNI_GOTI = 95.0  # A D dhorle chaka proti second e koto
GARI_GHURNI_FERA = 170.0  # chere dile chaka proti second e koto
GARI_TOKA_GHURNI = 0.5  # ek bar halka chap toka dile chaka
CHAP_PROTHOM = 0.55  # GLUT e key chhere dewar khobor key up
CHAP_REPEAT = 0.12
CHAKA_BASHARDHO = 12
GARI_MAP = 0.55  # amar rickshaw er map
gari_x = 0.0  # shuru te rastar majhe
gari_y = 300.0
gas_baki = 0.0  # W chepe ache dhora hobe aro koto second
brake_baki = 0.0  # S chepe ache dhora hobe aro koto second
ghuri_baki = 0.0  # A D chepe ache dhora hobe aro koto second
ghuri_dik = 0  # ar 1 bam, 1 dan
ghuri_dhora = False  # A D ki chepe dhora repeat eseche naki
ghuri_jor = 0.0  # A D koto khon chepe dhora
shesh_chap = {}  # kon key shesh kobe chapa hoyechilo
camera_dik = 0.0  # camera r kon
gari_dik = 0.0  # 0 ar Y dike mukh, bam dike barle positive
gari_goti = 0.0
jor_brake_baki = 0.0  # Space chepe rakhle koto shomoy shokto
gari_ghurni = 0.0  # samner chaka r ghurni degree
chaka_ghurni = 0.0  # chaka ghorar angle


def rasta_seema():  # gari x e kotodur jete parbe
    if level == 1:
        k = rasta_kendro(gari_y)
        return k - GRAM_HALF + 24, k + GRAM_HALF - 24
    if khola_rasta():
        return -HALF + 28, HALF - 28
    if level == 7 and U_SHURU - 30 < gari_y < U_LOOP + 40:
        return -HALF + 28, -U_BAIRE - GARI_ADH_CHORA - 4  # Badda r U loop er ramp divider er gaye
    return -HALF + 28, -DIVIDER - 26


def chaka_aanko(ghurni_shohoj):  # battery rickshaw er chaka
    mat_dhoro()
    ghorao(chaka_ghurni, 1, 0, 0)
    mat_dhoro()
    ghorao(90, 0, 1, 0)
    sorao(0, 0, -1.8)
    rong_dao(0.08, 0.08, 0.08)
    nol_aanko(CHAKA_BASHARDHO, CHAKA_BASHARDHO, 3.6, 24, 1)  # tyre
    rong_dao(0.78, 0.78, 0.80)
    sorao(0, 0, -0.3)
    nol_aanko(CHAKA_BASHARDHO - 2.5, CHAKA_BASHARDHO - 2.5, 4.2, 20, 1)  # rim
    mat_chharo()
    rong_dao(0.85, 0.85, 0.85)  # spoke patla ar majher hub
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


LED_RONG = [(1.0, 0.2, 0.2), (0.2, 1.0, 0.3), (0.2, 0.5, 1.0), (1.0, 0.9, 0.1),  # Dhakar battery auto rickshaw easy bike
            (1.0, 0.3, 0.9), (0.1, 1.0, 1.0)]


def led_sari(x1, x2, y, z, dhap=6, shuru=0):  # x1 theke x2 porjonto choto rongin LED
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


def alo_abha(pt, lomba, chora0, chora1, kinar, garam, N=4):  # headlight er halka abha
    majh = tuple(min(1.0, k + g) for k, g in zip(kinar, garam))
    for i in range(N):
        a, b = i / N, (i + 1) / N
        ca = tuple(m + (k - m) * a for m, k in zip(majh, kinar))
        cb = tuple(m + (k - m) * b for m, k in zip(majh, kinar))
        da, db = lomba * a, lomba * b
        wa, wb = chora0 + (chora1 - chora0) * a, chora0 + (chora1 - chora0) * b
        for sd in (-1, 1):
            glColor3f(*ca); bindu(*pt(da, 0)); glColor3f(*kinar); bindu(*pt(da, sd * wa))
            bindu(*pt(db, sd * wb)); glColor3f(*cb); bindu(*pt(db, 0))


def raat_alo_aanko():  # raate rickshaw er headlight rastay
    if not raat() or gari_z > 5:
        return
    dx, dy = samner_dik(gari_dik)  # Alo r rong samne ujjol
    px, py = -dy, dx
    z0 = 1.18 + gari_jomi_z()  # rastar thik upore
    t = DIN_RONG[2]
    d = dhuli(PITCH_RONG, gari_y)
    kinar = (d[0] * t[0], d[1] * t[1], d[2] * t[2])

    def pt(dd, w):
        y = gari_y + dy * (30 + dd) + py * w
        return (gari_x + dx * (30 + dd) + px * w, y, z0 + breaker_uchu(y))
    aanka_shuru(GL_QUADS)
    alo_abha(pt, 230, 22, 70, kinar, (0.30, 0.25, 0.10), 6)
    aanka_shesh()


GAMCHHA_RONG = ((0.86, 0.12, 0.16), (0.97, 0.93, 0.90), (0.86, 0.12, 0.16), (0.12, 0.45, 0.25))


def chalok_gamchha():  # Bangladesh er rickshawala r moto
    box_shuru()
    n = 10
    for i in range(n):  # mathar charpashe chekh kata bandh
        a = 2 * math.pi * i / n
        cx, cy = 7.3 * math.sin(a), 12 + 7.3 * math.cos(a)
        r = GAMCHHA_RONG[i % 4]
        box(cx, cy, 72, 4.6, 4.6, 2.6, r)
        box(cx * 0.97, 12 + (cy - 12) * 0.97, 74.4, 4.4, 4.4, 2.4, GAMCHHA_RONG[(i + 1) % 4])
    box(0, 4.3, 73.5, 5, 3, 5, (0.80, 0.10, 0.14))  # pichoner gint
    ure = min(1.0, abs(gari_goti) / 200.0)
    for (k, sx) in ((0, -1.6), (1, 1.6)):  # duita lej hawa y pichone ure, ektu dole
        dol = math.sin(time.time() * 6 + k * 1.7) * (0.6 + 1.6 * ure)
        for j in range(3):
            f = (j + 0.5) / 3
            box(sx + dol * f, 4 - ure * 5 * f, 70 - 7 * f * (1 - 0.5 * ure), 2.0, 1.2 + ure * 1.5, 3.0,
                GAMCHHA_RONG[(j + k) % 4])
    box(0, 6.8, 54, 1.2, 0.4, 18, (0.82, 0.82, 0.78))  # pith genji r garo seam
    box(0, 12, 63.5, 6, 5, 3, (0.55, 0.36, 0.22))  # ghar
    for sx in (-1, 1):
        box(sx * 9.5, 13, 60, 4, 6, 5, (0.95, 0.95, 0.92))  # genji r kandh
        box(sx * 10.5, 18, 56, 3.4, 9, 3.4, (0.55, 0.36, 0.22))  # upor hat
        box(sx * 10.5, 24, 52, 3.2, 8, 3.2, (0.55, 0.36, 0.22))  # nich hat handle er dike
    box(0, 14, 45.5, 16.5, 12.5, 3, (0.25, 0.45, 0.30))  # chekh lungi r komor
    box_shesh()


def rickshaw_aanko():
    raat_alo_aanko()
    mat_dhoro()
    jhakuni = 0.0  # kancha rastay jhakuni
    dol = 0.0
    if level == 1 and gari_goti > 5:
        jor = min(1.0, gari_goti / 250.0)
        jhakuni = (math.sin(gari_y * 0.11) + 0.5 * math.sin(gari_y * 0.37)) * 1.8 * jor
        dol = math.sin(gari_y * 0.07) * 2.5 * jor
    sorao(gari_x, gari_y, (CHAKA_BASHARDHO + ulta_uchu()) * GARI_MAP + jhakuni + gari_uthano + gari_z
          + gari_jomi_z() + bump_uchu())
    global gari_hel
    gari_hel += (rastar_hel(gari_x, gari_y, urar_bhag()) * 1.3 - gari_hel) * 0.35
    if abs(gari_hel) > 0.05:
        ghorao(gari_hel, 1, 0, 0)  # dhal e breaker e nak upore niche
    if abs(laf_kon) > 0.05:
        ghorao(laf_kon, 1, 0, 0)  # feature 7 thelagari r laf e nak upore
    ghorao(gari_dik, 0, 0, 1)
    kat = 0.0  # bak nile jore cholle rickshaw baire r
    if gari_z < 1 and ulta_baki <= 0:
        kat = gari_ghurni / 27.0 * min(1.0, abs(gari_goti) / 320.0) * 7.0
    ghorao(dol + kat, 0, 1, 0)
    ghorao(ulta_kon(), 0, 1, 0)  # feature 8 ulte jaoa
    ghorao(police_dol(), 0, 1, 0)  # feature 5 police dhore ultate chay
    if ura_obostha == "uthche":
        ghorao(10 * pakha, 1, 0, 0)  # feature 3 nak upore
    elif ura_obostha == "namche":
        ghorao(-5 * pakha, 1, 0, 0)
    boro_koro(GARI_MAP, GARI_MAP, GARI_MAP)  # puro model 80 percent rasta r tulonay

    pichon = -46  # pichoner panel er y


    box_shuru()  # niche chassis ar pa rakhar jayga
    box(0, -10, 4, 44, 80, 5, (0.15, 0.15, 0.17))
    box(0, 30, 6, 22, 30, 4, (0.85, 0.12, 0.12))

    box(0, -22, 26, 50, 48, 36, (0.95, 0.75, 0.10))  # holud dhar
    box(-25.5, -22, 26, 1, 40, 22, (0.85, 0.15, 0.15))  # bam pash lal dag
    box(25.5, -22, 26, 1, 40, 22, (0.85, 0.15, 0.15))  # dan pash lal dag
    box(0, -12, 46, 46, 22, 5, (0.25, 0.45, 0.85))  # nil seat er gadi
    box(0, -30, 58, 46, 6, 24, (0.25, 0.45, 0.85))  # heln dewar jayga

    box(0, pichon, 40, 52, 2, 64, (1.0, 0.82, 0.10))  # holud board
    box(0, pichon - 1.2, 66, 48, 1, 9, (0.85, 0.10, 0.15))  # upore lal patti
    box(0, pichon - 1.2, 66, 30, 1.2, 4, (1.0, 1.0, 1.0))  # baper rasta lekhar jayga
    box(0, pichon - 1.2, 47, 40, 1, 20, (0.98, 0.92, 0.75))  # poster duita mukh ar majhe lal dil
    box_shesh()
    golok(-11, pichon - 2.5, 48, 5.5, (0.80, 0.55, 0.35))
    box(-11, pichon - 3, 53, 10, 1, 3, (0.1, 0.1, 0.1))  # chul
    golok(11, pichon - 2.5, 48, 5.5, (0.85, 0.62, 0.42))
    box(11, pichon - 3, 53, 12, 1, 4, (0.1, 0.1, 0.1))
    golok(0, pichon - 2.5, 47, 2.8, (0.9, 0.1, 0.15))
    box_shuru()
    box(0, pichon - 1.2, 30, 48, 1, 8, (0.85, 0.12, 0.15))  # niche superhit lal sobuj patti
    box(0, pichon - 1.5, 30, 34, 1, 3, (1.0, 0.95, 0.4))
    box(0, pichon - 1.2, 21, 48, 1, 6, (0.10, 0.60, 0.30))
    box(-19, pichon - 1.5, 14, 8, 1.5, 5, (1.0, 0.1, 0.1))  # pichoner light ar number plate
    box(19, pichon - 1.5, 14, 8, 1.5, 5, (1.0, 0.1, 0.1))
    box(0, pichon - 1.5, 13, 18, 1.5, 6, (0.95, 0.95, 0.95))
    box_shesh()
    led_sari(-24, 24, pichon - 2, 73, 8)  # panel er charpashe LED
    led_sari(-24, 24, pichon - 2, 9, 8, shuru=3)
    led_khara(-26, pichon - 2, 10, 72, 8)
    led_khara(26, pichon - 2, 10, 72, 8, shuru=2)

    box_shuru()  # chad er khuti 4 ta ar samner kach er
    for sx in (-24, 24):
        box(sx, pichon + 2, 60, 2.5, 2.5, 40, (0.2, 0.2, 0.22))
        box(sx, 22, 54, 2.5, 2.5, 52, (0.2, 0.2, 0.22))
    if camera_dhoron == 2 and pichone_baki <= 0:
        box(0, 24, 70.5, 44, 1.5, 2, (0.2, 0.2, 0.22))  # jatri r chokhe samner kach sacchha
        box(0, 24, 45.5, 44, 1.5, 2, (0.2, 0.2, 0.22))
    else:
        box(0, 24, 58, 40, 1, 26, (0.70, 0.88, 0.95))  # windshield

    box(0, -11, 81, 56, 74, 4, (0.85, 0.10, 0.12))  # lal chad ar jhalor
    box(0, -11, 84, 44, 60, 3, (0.95, 0.30, 0.20))
    box_shesh()
    jhalor_rong = [(1.0, 0.85, 0.1), (0.1, 0.8, 0.3), (1.0, 1.0, 1.0), (0.2, 0.5, 1.0)]  # jhalor chader charpashe jhule thaka
    aanka_shuru(GL_QUADS)
    i = 0
    x = -26
    while x <= 26:
        rong_dao(*jhalor_rong[i % 4])  # pichoner jhalor
        bindu(x - 1.5, pichon - 2, 72.5); bindu(x + 1.5, pichon - 2, 72.5)
        bindu(x + 1.5, pichon - 2, 79.5); bindu(x - 1.5, pichon - 2, 79.5)
        rong_dao(*jhalor_rong[(i + 1) % 4])  # samner jhalor
        bindu(x - 1.5, 25, 72.5); bindu(x + 1.5, 25, 72.5)
        bindu(x + 1.5, 25, 79.5); bindu(x - 1.5, 25, 79.5)
        x += 6.5
        i += 1
    y = pichon
    while y <= 25:
        for (sx, j) in ((-28, 0), (28, 2)):  # dui pasher jhalor
            rong_dao(*jhalor_rong[(i + j) % 4])
            bindu(sx, y - 1.5, 72.5); bindu(sx, y + 1.5, 72.5)
            bindu(sx, y + 1.5, 79.5); bindu(sx, y - 1.5, 79.5)
        y += 8.5
        i += 1
    aanka_shesh()

    if not (camera_dhoron == 1 and pichone_baki <= 0):  # chalok rider
        box(0, 14, 40, 16, 12, 8, (0.15, 0.15, 0.6))  # lungi pa
        box(0, 12, 54, 16, 10, 20, (0.95, 0.95, 0.92))  # sada genji
        golok(0, 12, 70, 7, (0.55, 0.36, 0.22))  # matha
        box(0, 12, 76, 13, 13, 3, (0.1, 0.1, 0.1))  # chul
        chalok_gamchha()
        if battery <= 0 and ura_obostha is None:
            ph = math.radians(chaka_ghurni * 1.6)  # charge shesh chalok pedal mare
            box(0, 26, 22, 3, 3, 3, (0.25, 0.25, 0.25))  # pedal er chaka crank
            for (sx, o) in ((-6, 0.0), (6, math.pi)):
                k = math.sin(ph + o)
                box(sx, 21 + 3 * math.cos(ph + o), 36 + 5 * k, 5, 12, 5, (0.15, 0.15, 0.6))  # haantu
                box(sx, 27 + 4 * math.cos(ph + o), 24 + 4 * k, 5, 9, 3, (0.35, 0.22, 0.12))  # pa pedal e

    box(0, 40, 20, 20, 22, 20, (0.85, 0.12, 0.12))  # samner nak front nose ar headlight
    box(0, 51, 26, 14, 1, 6, (0.95, 0.8, 0.1))
    golok(0, 52, 34, 4.5, (1.0, 1.0, 0.75))

    for sx in (-27, 27):  # pichoner dui chaka
        mat_dhoro()
        sorao(sx, -32, 0)
        ghorao((-85 if sx > 0 else 85) * pakha, 0, 1, 0)  # feature 3 urle chaka bhitore bhanj hoy
        chaka_aanko(0)
        mat_chharo()

    mat_dhoro()  # samner chaka ar handlebar ek sathe ghure
    sorao(0, 50, 0)
    ghorao(gari_ghurni, 0, 0, 1)
    mat_dhoro()
    ghorao(85 * pakha, 0, 1, 0)  # samner chaka o bhanj hoy
    chaka_aanko(0)
    mat_chharo()
    box(0, -4, 24, 3, 3, 30, (0.75, 0.75, 0.8))
    box(0, -10, 44, 34, 3, 3, (0.15, 0.15, 0.15))
    mat_chharo()

    pakha_aanko()  # feature 3
    agun_dhakka_aanko()  # feature 3 urle nicher rocket er agun
    bidyut_gari_aanko()  # feature 9
    jatri_bosha_aanko()  # feature 6 jatri pichoner seat e

    mat_chharo()


GARI_ADH_CHORA, GARI_ADH_LOMBA = 15, 31  # amar auto rickshaw er ordhek map
horn_baki = 0.0


def horn_bajao():  # pip pip samner pothchari taratari hate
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


cam_z = 190.0  # camera r uchchota
auto_atka = 0.0  # cheat gari koto second dhore theme ache
auto_thik_bar = 0  # porpor koto bar atke gelo


def auto_soja_koro():  # cheat barbar atke gele
    global gari_x, gari_dik, gari_goti, gari_ghurni, dhakka_ghurni
    bam, dan = rasta_seema()
    k = rasta_kendro(gari_y) if level == 1 else 0.0
    if level == 1:
        chai = [k + GRAM_BAM_LANE, k + GRAM_BAM_LANE + 40, k]
    else:
        majh = shuru_lane_x()
        chai = [majh, majh + 90, majh - 90, majh + 45, majh - 45]
    for nx in chai:
        nx = max(bam, min(dan, nx))
        if auto_bondho_e(nx, gari_y):
            continue  # barricade er bhitore boshai na
        khali = True
        for t in traffic:
            if -70 < t["y"] - gari_y < 160 and abs(traffic_x(t) - nx) < GARI_ADH_CHORA + TRAFFIC_MAP[t["dhoron"]][0] / 2 + 6:
                khali = False
                break
        if khali:
            gari_x = nx
            break
    else:
        gari_x = gari_x  # khali jayga na pele jekhane ache sekhanei
    gari_dik = 0.0
    gari_ghurni = 0.0
    dhakka_ghurni = 0.0
    gari_goti = max(gari_goti, 0.0)
auto_ager_y = 0.0  # ager frame e gari kothay chhilo
auto_pichano = 0.0  # 0 hole cheat ektu pichiye nicche


def auto_khali_jayga(nx, ny):  # nx, ny te rickshaw boshale kono AI
    for t in traffic:
        if "ramp_s" in t:
            continue
        if abs(t["y"] - ny) < traffic_adh_y(t) + GARI_ADH_LOMBA + 8 and \
                abs(traffic_x(t) - nx) < traffic_adh_x(t) + GARI_ADH_CHORA + 6:
            return False
    return True


def auto_bondho_e(nx, ny):  # nx, ny kono rastar kaj chhera tar er
    off = nx - rastar_majh(ny)
    for (y1, y2, oa, ob, _) in bondho_jayga():
        if y1 - GARI_ADH_LOMBA - 10 < ny < y2 + GARI_ADH_LOMBA + 10 and \
                oa - GARI_ADH_CHORA - 4 < off < ob + GARI_ADH_CHORA + 4:
            return True
    return False


auto_jot_bar = 0


def auto_jot_chharao():
    global auto_jot_bar, gari_x, auto_pichano
    auto_jot_bar += 1
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():  # bondho jaygar rastar kaj samne pashe
        m = rastar_majh(gari_y)
        if y1 - 160 < gari_y < y2 + GARI_ADH_LOMBA and m + oa - GARI_ADH_CHORA - 20 < gari_x < m + ob + GARI_ADH_CHORA + 20:
            if auto_jot_bar < 2:
                auto_pichano = 1.3
                return
            bam, dan = rasta_seema()
            nx = max(bam, min(dan, m + khola_majh(oa, ob)))
            for ny in (gari_y, gari_y - 60, gari_y - 120):
                if auto_khali_jayga(nx, ny) and not auto_bondho_e(nx, ny):
                    gari_x = nx
                    globals()["gari_y"] = ny
                    return
            auto_pichano = 1.3  # khola pashe gari abar pichiye opekkha
            return
    kache = [t for t in traffic if -120 < t["y"] - gari_y < 380 and not t.get("bhanga") and "ramp_s" not in t]
    for t in traffic:  # samne bhanga gari pore thakle
        if t.get("bhanga") and -40 < t["y"] - gari_y < 220 and pasher_durotto(t) < GARI_ADH_CHORA + traffic_adh_x(t) + 6:
            bam, dan = rasta_seema()
            fak = GARI_ADH_CHORA + traffic_adh_x(t) + 12
            x0 = traffic_x(t)
            for nx in sorted((x0 - fak, x0 + fak), key=lambda v: abs(v - gari_x)):
                if bam <= nx <= dan and auto_khali_jayga(nx, gari_y) and not auto_bondho_e(nx, gari_y):
                    gari_x = nx
                    return
    if auto_jot_bar >= 3:
        for t in kache:  # tin bar chesta korar porew atke
            dy = t["y"] - gari_y
            if dy < -150 or dy > 700:
                t["y"] = gari_y + (2200 if t["goti"] >= 0 else -900)  # chokher baire sorale kichu dekha jay na
            elif not t.get("bhanga"):
                t["dhare"] = True  # chokher samner gari lafiye gayeb kori na
                t["lokkho"] = (-HALF + 14) if traffic_x(t) < gari_x else \
                    (-DIVIDER - 14 if level >= 2 else GRAM_HALF - 14)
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


def auto_chalao(dt):  # cheat X rasta r majh dhore nije chalay
    global gari_goti, gari_ghurni, gari_x, gari_dik, auto_atka, auto_thik_bar
    global auto_ager_y  # cheat er subidha
    auto_atka += dt  # 2.5 second e 40 unit o na egole
    if gari_y - auto_ager_y > 40 or gari_y < auto_ager_y - 500:  # egiyeche notun elaka
        auto_atka = 0.0
        auto_ager_y = gari_y
        auto_thik_bar = 0
    opekkha = charge_obostha is not None or samner_signal(gari_y, 230 + GARI_ADH_LOMBA) is not None  # lal batti charge jatri tola namano r
    if opekkha:
        auto_atka = 0.0
        auto_ager_y = gari_y
    if auto_atka > 2.5:
        auto_ager_y = gari_y
        auto_jot_chharao()  # samner atke thaka gari gulo ke soriye dei
        gari_dik *= 0.3
        auto_atka = 0.0
        auto_thik_bar += 1
        if auto_thik_bar >= 2:
            auto_soja_koro()  # dui bar eo chhara pelam na
            auto_thik_bar = 0
    samne = 140.0 if level != 1 else 100.0
    if level == 1:
        lokkho_x = rasta_kendro(gari_y + samne) + GRAM_BAM_LANE
    else:
        lokkho_x = shuru_lane_x()
    ulta_bam = ulta_dan = soja_bam = soja_dan = False  # samne traffic thakle pash kete jao
    samner_goti = None
    for t in traffic:
        if "ramp_s" in t:
            continue  # U loop er ramp e upore nama gari rastar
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
    if chhintai is not None and chhintai["dosha"] == "palache" and chhintai.get("loot", 0) > 0:  # cheat Fota Jahangir taka niye palale tar
        lokkho_x = chhintai["x"]
    th = thela()  # cheat Uttara y thelagari te jore uthe
    thela_dhoro = th is not None and (th[1] - 450 < gari_y < th[2] or lafa_vz is not None)
    if thela_dhoro:
        lokkho_x = th[0]
        samne = max(45.0, min(samne, th[1] - gari_y)) if gari_y < th[1] else samne
    pad_y = jatri_pad["y"] if (jatri is None and jatri_pad is not None) else (jatri["drop_y"] if jatri is not None else None)  # cheat jatri r sobuj pad er dike jao
    pad_x = jatri_pad_x(pad_y) if pad_y is not None else 0.0
    ss = samner_station()  # cheat battery kom 40 percent er niche hole
    agei_ura = level == 9 and ura_obostha is None and gari_y < 900  # 300 Feet e age uro, charge pore
    if ss is not None and ura_obostha is None and (battery < 40 or charge_obostha is not None) \
            and -30 < ss - gari_y < 500 and not agei_ura:
        pad_y, pad_x = ss, station_x(ss) + 75
    if pad_y is not None and not thela_dhoro and -30 < pad_y - gari_y < 500:
        lokkho_x = pad_x
        samne = max(70.0, min(samne, pad_y - gari_y + 40))
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():  # rastar kaj chhera tar
        if thela_dhoro:
            break
        if y1 - 420 < gari_y < y2 + GARI_ADH_LOMBA + 20:
            samne = max(45.0, min(samne, y1 - gari_y))  # kache ese gele beshi kore ghuro
            lokkho_x = rastar_majh(gari_y + samne) + khola_majh(oa, ob)
            pash_bondho = False
            break
    amar_k = rasta_kendro(gari_y) if level == 1 else 0.0  # pashe kono gari thakle oi dike sori na
    lokkho_k = rasta_kendro(gari_y + samne) if level == 1 else 0.0
    amar, chai = gari_x - amar_k, lokkho_x - lokkho_k
    for t in traffic:
        if "ramp_s" in t:
            continue  # U loop er ramp e upore nama gari rastar
        chora, lomba = TRAFFIC_MAP[t["dhoron"]]
        dy = t["y"] - gari_y
        if t["goti"] >= 0 and dy < -(lomba / 2 + GARI_ADH_LOMBA) + 8:
            continue  # puro pichoner gari amar pichone thame
        kache_ashe = max(0.0, gari_goti - t.get("ekhon", t["goti"])) * 0.8 if dy > 0 else 0.0
        if abs(dy) < lomba / 2 + GARI_ADH_LOMBA + 25 + kache_ashe or (level >= 2 and t["goti"] < 0 and 0 < dy < 300):
            fak = GARI_ADH_CHORA + chora / 2 + 10
            sora = level >= 2 and t["goti"] < 0 and dy > lomba / 2 + GARI_ADH_LOMBA  # samner ulta gari theke dure sore jao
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
    thamar_dur = gari_goti * gari_goti / (2 * GARI_BRAKE) + 90  # lal holud batti te stop line er aage
    line = samner_signal(gari_y, thamar_dur + GARI_ADH_LOMBA)
    if line is not None and (line - (gari_y + GARI_ADH_LOMBA) > 8 or gari_goti < 20):
        chai_goti = 0.0 if line - gari_y < 140 else 90.0
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():  # bondho jaygar samne esheo khola pashe
        if thela_dhoro:
            break
        dur = y1 - (gari_y + GARI_ADH_LOMBA)
        if -GARI_ADH_LOMBA < dur < gari_goti * gari_goti / (2 * GARI_BRAKE) + 140                 and amar + 26 > oa and amar - 26 < ob:
            if chai + 26 > oa and chai - 26 < ob:
                chai_goti = min(chai_goti, 0.0 if dur < 110 else 60.0)
            else:
                chai_goti = min(chai_goti, 0.0 if dur < 12 else max(25.0, min(70.0, dur)))
                if dur > 30:
                    chai_goti = max(chai_goti, 35.0)  # dhire cholte cholte ghure pashe jay
                elif abs(chai - amar) > 12:
                    chai_goti = -40.0  # beshi kache ektu pichiye jayga kore ghuro
    for p in pothchari:  # samne pothchari rasta paar korle thamo
        dy = p["y"] - gari_y
        if p["pora"] > 0 or not pothchari_rastay(p) or not 0 < dy < 140 + gari_goti * 0.8:
            continue
        if gari_goti > 60:  # pothchari amar kache pouchhanor somoy
            somoy = (dy + GARI_ADH_LOMBA) / gari_goti
        else:
            somoy = math.sqrt(2 * (dy + 2 * GARI_ADH_LOMBA) / GARI_TWARON)
        porer_x = pothchari_x(p) + p["dik"] * p["goti"] * somoy
        if min(abs(pothchari_x(p) - gari_x), abs(porer_x - gari_x)) < GARI_ADH_CHORA + 16 or                 (pothchari_x(p) - gari_x) * (porer_x - gari_x) < 0:
            chai_goti = 0.0
            if gari_goti < 60:
                horn_bajao()  # dhire theme thakle horn
    pash_kato = False  # thik samne kono gari thakle tar gotite
    for t in traffic:
        if "ramp_s" in t:
            continue  # U loop er ramp e upore nama gari rastar
        dy = t["y"] - gari_y
        fak = GARI_ADH_CHORA + TRAFFIC_MAP[t["dhoron"]][0] / 2 + (-2 if level == 1 else 4)
        if pasher_durotto(t) < fak or (level >= 2 and abs(t["lane"] - chai) < fak):
            lomba = TRAFFIC_MAP[t["dhoron"]][1]
            if t["goti"] >= 0 and 0 < dy < lomba / 2 + GARI_ADH_LOMBA + 60 + gari_goti * 0.3:
                if t.get("ekhon", t["goti"]) < 5 and abs(t["lane"] - chai) >= fak + 4:
                    pash_kato = True  # theme thaka gari r pash kete jao
                    chai_goti = min(chai_goti, 45.0 if dy > lomba / 2 + GARI_ADH_LOMBA + 30 else 0.0)
                else:
                    chai_goti = min(chai_goti, max(0.0, t.get("ekhon", t["goti"]) - 15))
            elif t["goti"] < 0 and 0 < dy < lomba / 2 + GARI_ADH_LOMBA + 140:
                if t.get("ekhon", t["goti"]) == 0 and abs(t["lane"] - chai) >= fak:
                    pash_kato = True  # theme thaka gari r pash diye dhire beriye
                    chai_goti = min(chai_goti, 45.0 if dy > lomba / 2 + GARI_ADH_LOMBA + 30 else 0.0)
                else:
                    chai_goti = 0.0
                    if not t.get("bhanga") and not t.get("dhare"):
                        t["dhare"] = True  # ulta gari samne
                        t["lokkho"] = (-HALF + 12) if amar > t["lane"] else \
                            (-DIVIDER - 12 if level >= 2 else GRAM_HALF - 12)
                        horn_bajao()
    if pash_kato and abs(chai - amar) > 8:
        chai_goti = max(chai_goti, 30.0)  # dhire cholte cholte ghure pash kete jay
    if pash_bondho:
        chai_goti = min(chai_goti, 0.0 if (ulta_bam or ulta_dan) else max(0.0, (samner_goti or 0.0) - 10))  # dui pashei gari
    if pad_y is not None and not thela_dhoro and -30 < pad_y - gari_y < 500:
        dur = pad_y - gari_y  # pad er kache dhire dhire theme jao
        px = pad_x
        if abs(gari_x - px) > 30:
            chai_goti = min(chai_goti, max(40.0, dur * 1.1))  # pad er dike ghure ghure jao
        else:
            chai_goti = min(chai_goti, 0.0 if dur < 25 else max(30.0, dur * 1.1))
    if chhintai is not None and chhintai["dosha"] == "palache" and chhintai.get("loot", 0) > 0:
        chai_goti = 420.0  # Fota r bike dhorte jore
    if level == 9:  # cheat 300 Feet e level 9 nije takeoff
        if ura_obostha is None and 330 < gari_y < 700 and charge_obostha is None:
            ura_shuru()  # goti battery jai hok, cheat ure
        elif ura_obostha == "urche":
            global gari_z
            chai_z = 265.0  # uchu tar 120 235 er upor diye
            gari_z += max(-URA_OTHA * dt, min(URA_OTHA * dt, chai_z - gari_z))
            if gari_y > 2620:
                ura_shuru()  # shesh tar periye landing
        if ura_obostha is None and gari_y < 700:
            chai_goti = max(chai_goti, 230.0)
    if thela_dhoro and lafa_vz is None and gari_y < th[2]:
        chai_goti = max(chai_goti, 340.0) if abs(gari_x - th[0]) < 30 else min(chai_goti, 150.0)
    if charge_obostha in ("lagano", "charge"):
        chai_goti = 0.0  # charge full na hoa porjonto dariye thako
    global auto_pichano
    if auto_pichano > 0:
        auto_pichano -= dt  # barricade e atke
        chai_goti = -70.0
        gari_ghurni *= 0.5
    if gari_goti > chai_goti:
        gari_goti = max(chai_goti, gari_goti - GARI_BRAKE * dt)
    elif gari_goti < chai_goti:
        gari_goti = min(chai_goti, gari_goti + GARI_TWARON * 1.5 * dt)
    auto_nirapotta(dt)


def auto_badha_gulo():  # cheat er nirapotta r jonno shob badha
    gulo = []
    for t in traffic:
        if "ramp_s" in t and t.get("z", 0.0) > 40:
            continue
        if abs(t["y"] - gari_y) > 420:
            continue
        c, l = TRAFFIC_MAP[t["dhoron"]]
        v = 0.0 if t.get("bhanga") else t.get("ekhon", t["goti"])
        gulo.append((traffic_x(t), t["y"], c / 2, l / 2, traffic_kon(t), t.get("pash_v", 0.0), v))
    a = ambulance
    if a is not None and abs(a["y"] - gari_y) < 420:
        v = 0.0 if a.get("bhanga") else a.get("goti", 0.0)
        gulo.append((a["x"], a["y"] + 1.0, AMB_ADH_C, AMB_ADH_L, a.get("bh_kon", 0.0), 0.0, v))
    if level == 6:
        for c in cross_gari:
            if abs(c["y"] - gari_y) < 300:
                v = 0.0 if c["thama"] > 0 else c["dik"] * c["goti"]
                gulo.append((c["x"], c["y"], 45.0, 22.0, 0.0, v, 0.0))
    return gulo


def auto_shokto_badha(ager_x, ager_y):  # cheat er shesh nirapotta
    global gari_x, gari_y, gari_goti
    gulo = auto_badha_gulo()
    def lage(x, y):
        a = math.radians(gari_dik)
        ami = chaarkona(x - 4 * math.sin(a), y + 4 * math.cos(a), GARI_ADH_CHORA + 1, GARI_ADH_LOMBA + 1, gari_dik)
        for (bx, by, bc, bl, bk, vx, vy) in gulo:
            if abs(by - y) < bl + 45 and chaarkona_bhed(ami, chaarkona(bx, by, bc, bl, bk)) is not None:
                return True
        return False
    if not lage(gari_x, gari_y) or lage(ager_x, ager_y):
        return  # notun jayga khali
    if not lage(ager_x, gari_y):
        gari_x = ager_x  # shudhu pashe sora bad
    elif not lage(gari_x, ager_y):
        gari_y = ager_y  # shudhu samne jawa bad
        gari_goti = 0.0
    else:
        gari_x, gari_y = ager_x, ager_y
        gari_goti = 0.0


def auto_dhakka_agam(gulo, ghurni, goti):  # amar gari ghurni ar goti niye cholle
    dik = gari_dik
    x, y = gari_x, gari_y
    shokti = max(-1.0, min(1.0, goti / 70.0)) * (1.0 - 0.4 * min(1.0, abs(goti) / GARI_MAX_GOTI))
    dt = 0.1
    for k in range(1, 8):
        dik += ghurni * 1.4 * shokti * dt
        dx, dy = samner_dik(dik)
        x += dx * goti * dt
        y += dy * goti * dt
        tau = k * dt
        a = math.radians(dik)
        ami = chaarkona(x - 4 * math.sin(a), y + 4 * math.cos(a), GARI_ADH_CHORA + 4, GARI_ADH_LOMBA + 5, dik)
        for (bx, by, bc, bl, bk, vx, vy) in gulo:
            if chaarkona_bhed(ami, chaarkona(bx + vx * tau, by + vy * tau, bc, bl, bk)) is not None:
                return tau, (bx, by, vy)
    return None, None


def auto_nirapotta(dt):  # cheat X chalu thakle Tesla kono gari
    global gari_goti, gari_ghurni
    if ure_ache() or lafa_vz is not None or thela_upor:
        return
    gulo = auto_badha_gulo()
    if not gulo:
        return
    tau, kar = auto_dhakka_agam(gulo, gari_ghurni, gari_goti)
    if tau is None:
        return
    if gari_goti < 0:
        global auto_pichano  # pichiye jete giye pichoner gari r gaye
        auto_pichano = 0.0
        gari_goti = min(0.0, gari_goti + GARI_BRAKE * 3 * dt)
        return
    tau0, kar0 = auto_dhakka_agam(gulo, 0.0, gari_goti)
    if tau0 is None:
        gari_ghurni *= 0.25  # ghurle lagto ghora bondho, soja cholo
        return
    bx, by, vy = kar0
    if by > gari_y - GARI_ADH_LOMBA:
        chai = max(0.0, min(vy, gari_goti) - 20.0) if vy > 0 else 0.0  # samne pashe samne
        if tau0 < 0.25 and gari_goti < 30:
            chai = -40.0
        gari_goti = max(chai, gari_goti - GARI_BRAKE * 2.2 * dt)
        for g2 in (GARI_GHURNI_MAX * 0.6, -GARI_GHURNI_MAX * 0.6):  # ghurle bachte pari? dui dike chesta
            t2, _ = auto_dhakka_agam(gulo, g2, max(gari_goti, 40.0))
            if t2 is None:
                gari_ghurni += (g2 - gari_ghurni) * min(1.0, 6 * dt)
                break
    else:
        gari_goti = min(GARI_MAX_GOTI, gari_goti + GARI_TWARON * dt)  # pichon theke ashche ektu jore egiye jao


def gari_update(dt):
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, chaka_ghurni, gari_z
    global gas_baki, brake_baki, ghuri_baki, jor_brake_baki, ghuri_dhora

    if gari_atka():
        gas_baki = ghuri_baki = brake_baki = 0.0  # charge ulte jaoa shock
        jor_brake_baki = 0.05  # theme jay pichone jay na
        gari_ghurni = 0.0
    sorbochcho = GARI_MAX_GOTI * (0.7 if level == 1 else 1.0)  # kancha rastay kom goti
    if ure_ache():
        sorbochcho = GARI_MAX_GOTI  # akashe rasta kharap na
    elif battery <= 0:
        sorbochcho = 90.0  # battery shesh pedal mere dhire dhire
    if ura_obostha == "urche" or (ura_obostha == "uthche" and pakha > 0.5):
        gari_goti = max(gari_goti, 220.0)  # feature 3 akashe W upore utho
        if gas_baki > 0:
            gari_z = min(URA_SORBOCHCHO, gari_z + URA_OTHA * dt)
            gas_baki -= dt
        elif brake_baki > 0:
            gari_z = max(URA_SORBONIMNO, gari_z - URA_OTHA * dt)
            brake_baki -= dt
    elif jor_brake_baki > 0:
        if gari_goti > 0:  # Space shokto brake
            gari_goti = max(0.0, gari_goti - JOR_BRAKE * dt)
        else:
            gari_goti = min(0.0, gari_goti + JOR_BRAKE * dt)
        jor_brake_baki -= dt
    elif gas_baki > 0:
        if gari_goti < 0:
            gari_goti = min(0.0, gari_goti + GARI_BRAKE * dt)  # pichone jacchilo age thamo
        else:
            twaron = GARI_TWARON * (1.0 - 0.5 * min(1.0, gari_goti / sorbochcho))  # mosrin twaron shuru te druto
            gari_goti = min(sorbochcho, gari_goti + twaron * dt)
        gas_baki -= dt
    elif brake_baki > 0:
        if gari_goti > 0:  # S nicher arrow
            gari_goti = max(0.0, gari_goti - GARI_BRAKE * dt)
        else:
            gari_goti = max(-PICHONE_SORBOCHCHO, gari_goti - PICHONE_TWARON * dt)
        brake_baki -= dt
    elif gari_goti < 0:
        gari_goti = min(0.0, gari_goti + GARI_BRAKE * 0.6 * dt)  # pichone jaoa chhere dile druto theme jay
    else:
        gari_goti = max(0.0, gari_goti - GARI_GHARSHON * dt)  # W chhere dileo goti thake cruise
    if gari_goti > sorbochcho:
        gari_goti = max(sorbochcho, gari_goti - GARI_BRAKE * dt)

    if auto_chalano and not gari_atka():
        auto_chalao(dt)
    elif ghuri_baki > 0:  # samner chaka A D dhore thakle mosrin
        global ghuri_jor  # mosrin ghora ek bar toka halka
        ghuri_jor = min(1.0, ghuri_jor + (2.2 if ghuri_dhora else 0.0) * dt)
        lokkho = ghuri_dik * GARI_GHURNI_MAX * max(GARI_TOKA_GHURNI, ghuri_jor)
        if lokkho * gari_ghurni < 0:
            k = 9.0  # ulta dike ghurale chaka druto majh periye
        else:
            k = 5.5
        gari_ghurni += (lokkho - gari_ghurni) * (1.0 - math.exp(-k * dt))
        ghuri_baki -= dt
    else:
        ghuri_jor = max(0.0, ghuri_jor - 3.0 * dt)  # chhere dile chaka mosrin bhabe
        gari_ghurni *= math.exp(-6.5 * dt)
        if abs(gari_ghurni) < 0.05:
            gari_ghurni = 0.0

    ghurar_shokti = max(-1.0, min(1.0, gari_goti / 70.0))  # pichone gele ulto dike ghore
    ghurar_shokti *= 1.0 - 0.4 * min(1.0, abs(gari_goti) / GARI_MAX_GOTI)
    gari_dik += gari_ghurni * 1.4 * ghurar_shokti * dt
    if abs(gari_ghurni) < 2.0 and gari_goti > 40 and not auto_chalano and not ure_ache():  # chaka soja thakle gari halka bhabe rastar
        tofat = (rastar_dik(gari_y) - gari_dik + 180.0) % 360.0 - 180.0
        if abs(tofat) < 30.0:
            gari_dik += tofat * (1.0 - math.exp(-1.6 * dt))

    dx, dy = samner_dik(gari_dik)  # A D chhere dile gari jototuku ghurechilo
    ager_y = gari_y
    ager_x = gari_x
    gari_x += dx * gari_goti * dt
    gari_y += dy * gari_goti * dt
    if auto_chalano and not ure_ache() and lafa_vz is None:
        auto_shokto_badha(ager_x, ager_y)  # cheat kono garir gaye kokhono uthe na
    speed_breaker_update(ager_y, dt)

    bam_seema, dan_seema = rasta_seema()  # rasta r bhitore rakha
    if level == 7:
        bam_seema = brac_bam(bam_seema, ager_x)  # BRAC gate diye campus e dhoka
    pash_gati = dx * gari_goti  # x dike kon dike jacchi
    if ((gari_x < bam_seema and pash_gati < 0) or (gari_x > dan_seema and pash_gati > 0)) and (level != 7 or gari_x > -HALF):
        tofat = ((gari_dik - rastar_dik(gari_y) + 180.0) % 360.0) - 180.0  # deyal kinare ghsa
        if abs(tofat) < 90:
            gari_dik -= tofat * min(1.0, 3.0 * dt)
    gari_x = max(bam_seema, min(dan_seema, gari_x))
    gari_y = max(20.0, min(RASTA_LOMBA - 20.0, gari_y))

    chaka_ghurni += (gari_goti * dt / CHAKA_BASHARDHO) * 57.2958  # chaka ghure


def chap_somoy(nam):  # ei key ki repeat hocche chepe dhora
    ekhon = time.time()
    ager = shesh_chap.get(nam, 0.0)
    shesh_chap[nam] = ekhon
    if ekhon - ager < 0.15:
        return CHAP_REPEAT
    return CHAP_PROTHOM


def chalano_key(key):  # feature 1 W Up gas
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
        jor_brake_baki = chap_somoy("space")  # Space shokto brake
        gas_baki = brake_baki = 0.0
    elif key in (b'a', b'A'):
        ghuri_baki = chap_somoy("a")
        ghuri_dhora = ghuri_dik == 1 and ghuri_baki == CHAP_REPEAT
        ghuri_dik = 1
        police_jhakuni(1)  # feature 5 police dhorle jhakuni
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


def camera_key(key):  # C camera bodlao
    global camera_dhoron, pichone_baki, cam_dur
    if key in (b'q', b'Q', b'e', b'E', b'[', b']', b'-', b'=', b'+', b'_'):  # Q camera kache
        cam_dur = max(0.6, min(2.0, round(cam_dur + (0.1 if key in (b'e', b'E', b']', b'=', b'+') else -0.1), 1)))
        khobor_dao("Camera dur: %d%%  ( Q kache  /  E dure )" % int(cam_dur * 100 + 0.5), 1.2)
        return True
    if key in (b'c', b'C'):
        camera_dhoron = (camera_dhoron + 1) % len(CAMERA_DHORON)
        khobor_dao("Camera: " + CAMERA_DHORON[camera_dhoron][4], 1.5)
        return True
    if key in (b'v', b'V'):
        pichone_baki = chap_somoy("v")
        return True
    return False


CAMERA_DHORON = [(200, 115, 400, 40, "Pichon theke"),  # racing game chase cam
                 (-17, 44, 400, 28, "Chalok-er chokh"),
                 (13.5, 48, 400, 22, "Jatri-r seat theke (Passenger seat)"),
                 (120, 520, 120, 0, "Upor theke")]
PICHONE_DEKHA = (-230, 110, -200, 30)  # V chepe dhorle
POLICE_DEKHA = (640, 330, 300, 0)  # police tara korle
URA_DEKHA = (560, 210, 420, -120)  # urle gari r niche takiye traffic dekha
camera_dhoron = 0
pichone_baki = 0.0
cam_maan = [200.0, 115.0, 400.0, 40.0]
cam_dur = 1.0  # ba diye pichon theke
cam_gari_x = 0.0  # camera je x ke dhore
cam_agam = 0.0  # bak nile camera ektu age i shei dike takay
cam_fov = float(fovY)  # jore chalale drishti ektu choora hoy


def camera_update(dt):
    global camera_dik, cam_gari_x, cam_agam, cam_fov
    camera_dik += (gari_dik - camera_dik) * (1.0 - math.exp(-5.0 * dt))  # frame rate e soman mosrin
    agam_lokkho = gari_ghurni * 0.45 * min(1.0, abs(gari_goti) / 150.0) if gari_goti > 0 else 0.0  # look ahead chaka jedike ghurano
    cam_agam += (agam_lokkho - cam_agam) * min(1.0, 3.0 * dt)
    fov_lokkho = fovY + 7.0 * min(1.0, max(0.0, gari_goti) / GARI_MAX_GOTI) ** 1.5
    cam_fov += (fov_lokkho - cam_fov) * min(1.0, 2.0 * dt)
    if abs(gari_x - cam_gari_x) > 300:  # pash e sorle camera ektu dhire dhore
        cam_gari_x = gari_x
    cam_gari_x += (gari_x - cam_gari_x) * (1.0 - math.exp(-6.5 * dt))
    lokkho = PICHONE_DEKHA if pichone_baki > 0 else CAMERA_DHORON[camera_dhoron]
    if police is not None and pichone_baki <= 0 and camera_dhoron == 0 and obostha == "khela":
        lokkho = POLICE_DEKHA  # tara korle camera pichone upore jay
    elif ura_obostha is not None and pichone_baki <= 0 and camera_dhoron == 0:
        lokkho = URA_DEKHA  # feature 3 urle camera pichone sore
    if level == 7 and camera_dhoron == 0 and pichone_baki <= 0 and U_LOOP - 350 < gari_y < U_SHESH + 150:
        lokkho = (lokkho[0], min(lokkho[1], 120.0), lokkho[2], lokkho[3])  # U loop er niche
    if camera_dhoron == 0 and pichone_baki <= 0 and cam_dur != 1.0:
        lokkho = (lokkho[0] * cam_dur, lokkho[1] * (0.5 + 0.5 * cam_dur), lokkho[2], lokkho[3])
    if camera_dhoron == 0 and pichone_baki <= 0:
        dx, dy = samner_dik(camera_dik)  # pichoner bus truck camera r niche chole
        ex, ey = cam_gari_x - dx * lokkho[0], gari_y - dy * lokkho[0]
        chai_uchu = 0.0
        for t in traffic:
            if "ramp_s" in t or not -lokkho[0] - 200 < t["y"] - gari_y < 0:
                continue
            if abs(traffic_x(t) - ex) < traffic_adh_x(t) + 35 and abs(t["y"] - ey) < traffic_adh_y(t) + 45:
                chai_uchu = max(chai_uchu, TRAFFIC_UCHU.get(t["dhoron"], 50) + 110.0)
        if chai_uchu > lokkho[1]:
            lokkho = (lokkho[0] * 0.6, chai_uchu - 10.0, lokkho[2] * 0.45, 0.0)  # niche takiye rickshaw porday rakhe
    for i in range(4):
        cam_maan[i] += (lokkho[i] - cam_maan[i]) * min(1.0, 7.0 * dt)


def camera_thik_koro():
    global cam_x, cam_y, cam_dekha, loc_cam, cam_pichone, cam_pash
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(cam_fov, JANALA_W / JANALA_H, 3, 7000)  # near 3 depth e dur er dag lane jhilik
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    kon = gari_dik if camera_dhoron in (1, 2) and pichone_baki <= 0 else camera_dik  # bhetorer camera chalok jatri hole
    dx, dy = samner_dik(kon)
    pichon, uchu, samne, takano_z = cam_maan
    gx = gari_x if camera_dhoron in (1, 2) and pichone_baki <= 0 else cam_gari_x  # pichon theke dekha camera gari r x ke
    ex = gx - dx * pichon
    ey = gari_y - dy * pichon
    if camera_dhoron == 0:
        m = rastar_majh(ey)  # camera rastar upor e thake
        a = rastar_adh() - (40 if level == 1 else 95)
        if level == 7 and gari_x < -HALF + 20:
            ex = max(-FUTPATH_X - 230, min(m + a, ex))  # BRAC campus er uthon e camera o dhoke
        else:
            ex = max(m - a, min(m + a, ex))
    ez = uchu + gari_z * 0.9
    takano_z += gari_z * 0.9
    if level == 9:
        mati_bhag = 1.0 - urar_bhag()  # urle camera ar dhal e name na
        ez -= (j_dhal(ey) * 0.5 + j_dhal(gari_y) * 0.5) * mati_bhag
        takano_z -= j_dhal(gari_y + dy * samne) * mati_bhag
        if math.hypot(ex, ey - J_Y) < J_RING[1] + 30 and j_dhal(ey) * mati_bhag > 100:  # roundabout ring er niche camera ring er
            ez = min(ez, -45.0)
    if kapuni_baki > 0:
        jor = 6.0 * kapuni_baki  # dhakka lagle porda kape
        ex += random.uniform(-jor, jor)
        ez += random.uniform(-jor, jor)
    if camera_dhoron == 2 and pichone_baki <= 0:
        ex -= dy * 6.5  # jatri seat er bam dike bose
        ey += dx * 6.5
        gx -= dy * 6.5
    cam_x, cam_y = ex, ey
    global cam_z
    cam_z = ez
    if camera_dhoron == 0 and pichone_baki <= 0 and abs(cam_agam) > 0.05:
        dx, dy = samner_dik(kon + cam_agam)  # bak er dike age takano
    tx = gx + dx * samne
    ty = gari_y + dy * samne
    if camera_dhoron == 2 and pichone_baki <= 0:
        ty += dx * 6.5
    cam_dekha = (ex, ey, ez, tx, ty, takano_z)
    cam_pichone = ty < ey  # V chepe pichone dekhchi
    cam_pash = abs(ty - ey) < 0.85 * math.hypot(tx - ex, ty - ey)
    loc_cam = (ex, ey, ez)  # jogot e camera
    LOC_STACK.clear()
    gluLookAt(ex, ey, ez, tx, ty, takano_z, 0, 0, 1)

# FEATURE 2 Emon Roadside Charging Sequence

battery = 100.0
BATTERY_KHOROCH = 0.012  # proti unit pothe koto percent
BATTERY_URA = 7.0  # urle proti second e koto percent
CHARGE_GOTI = 22.0  # charge hole proti second e koto percent
CHARGE_STATION_Y = dui_bar([1000.0, 2150.0, 3450.0])  # protita elakay tinta


def station_gulo():  # charge point er y
    if level == 3:
        return dui_bar([1350.0, 2150.0, 3450.0])
    if level == 7:
        return dui_bar([500.0, 3180.0, 3850.0])  # BRAC gate 1250 ar U loop 1750 3070 er
    if level == 8:
        return dui_bar([1400.0, 2250.0, 3450.0])
    if level == 9:
        return dui_bar([650.0, 3400.0, 3750.0])  # underpass er dhal gorto r baire
    return CHARGE_STATION_Y


def samner_station():  # samner ba ekhon je pad e achi charge
    for sy in station_gulo():
        if sy - gari_y > -60:
            return sy
    return None


charge_obostha = None  # None, lagano jhilik shuru
charge_baki = 0.0
charge_station = None  # kon station e


def station_x(y):  # station rastar baam dhare
    if level == 1:
        return rasta_kendro(y) - GRAM_HALF - 38
    return -HALF - 34


def charge_kache():  # kon station er kache theme ache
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


charge_abar_na = False  # cable khulle zone theke na beriye abar
CABLE_SOMOY = 0.9  # cable box theke beriye rickshaw e giye
charge_lekha_ghori = 0.0  # AMAR CHARGE. lekha abar kokhon bhasbe


def load_shedding(y):  # amar oboidho charge er jonno ashpasher
    return charge_obostha == "charge" and charge_station is not None and abs(y - charge_station) < 1300


def charge_shajano_aanko(x, sy):  # feature 2 er shundor animation
    t = time.time()
    ax, ay, az = x + 24, sy, 72
    bx, by, bz = gari_x - 7, gari_y - 6, 60 * GARI_MAP + gari_z
    f = 1.0
    if charge_obostha == "lagano":
        f = max(0.0, min(1.0, 1.0 - charge_baki / CABLE_SOMOY))
        f = f * f * (3 - 2 * f)
    px, py, pz = ax + (bx - ax) * f, ay + (by - ay) * f, az + (bz - az) * f
    aanka_shuru(GL_QUADS)
    n = 8  # jhule thaka mota kalo cable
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
    box(px, py, pz, 4, 7, 4, (0.85, 0.12, 0.10))  # plug lal
    if charge_obostha == "charge":
        for k in range(3):  # cable er gaye choto jhilik dana cable bey
            u = ((t * 1.6 + k / 3.0) % 1.0)
            cx = ax + (px - ax) * u
            cy = ay + (py - ay) * u
            cz = az + (pz - az) * u - math.sin(math.pi * u) * 22 + 1.5
            box(cx, cy, cz, 3.2, 3.2, 3.2, (1.0, 1.0, 0.6), True)
        k = 30 + 6 * math.sin(t * 8)  # charger box er charpashe kapa nil alo
        box(ax - 7, ay, az, 1, k, k * 1.15, (0.55, 0.85, 1.0), True)
        zb = 64 + gari_z + gari_jomi_z() + 50 * GARI_MAP  # 3D battery bar kalo frame ar 10 ghor
        gx = gari_x
        box(gx, gari_y, zb, 58, 3, 16, (0.10, 0.10, 0.12))
        box(gx + 31, gari_y, zb, 4, 3, 7, (0.10, 0.10, 0.12))  # battery r matha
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


def charge_lekha_update(dt):  # charge cholar somoy majhe majhe upore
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
    global gari_goti
    global charge_obostha, charge_baki, battery, taka, charge_station, charge_abar_na, lifespan, tar_chhera
    if charge_obostha is None:
        kache = charge_kache() is not None  # feature 2 Baper Rasta r moto
        if not kache:
            charge_abar_na = False
        elif obostha == "khela" and abs(gari_goti) < 40 and (battery < 97 or lifespan < 97) and not charge_abar_na:
            gari_goti = 0.0  # pad e dhire ashlei 3 km h er kom nije
            charge_shuru()
        return
    if charge_obostha in ("lagano", "charge") and abs(gari_goti) > 5:
        charge_thamao()  # chaliye dile cable nije khule jay
        charge_abar_na = False  # abar thamle abar lagbe
    charge_baki -= dt
    if charge_obostha == "lagano" and charge_baki <= 0:
        charge_obostha = "charge"
    elif charge_obostha == "charge":
        battery = min(100.0, battery + CHARGE_GOTI * dt)  # free bil dibe jonogon
        tar_chhera = False  # notun tar jora holo
        lifespan = min(100.0, lifespan + CHARGE_GOTI * 0.6 * dt)  # charge er sathe mestori Lifespan o bare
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
        battery = max(22.0 if auto_chalano else 0.0, battery - BATTERY_URA * dt)
    else:
        age = battery
        battery = max(0.0, battery - gari_goti * dt * BATTERY_KHOROCH * din_kothin(0.10, 1.3))
        if auto_chalano and battery < 22.0:
            battery = 22.0  # cheat charge point e pouchhanor aage
        if age > 20 >= battery:
            khobor_dao("Battery 20%! Samner oboidho charging point-e thamun", 2.5)
        elif age > 0 >= battery:
            khobor_dao("Charge shesh, pedal mere cholche auto...", 2.5)


def charge_station_aanko():  # oboidho charging point
    global bostu_y
    for sy in station_gulo():
        if not dekha_jay(sy, 1700, 300):
            continue
        x = station_x(sy)
        bostu_y = sy
        px = x + 75  # rastar dhare pad
        quad_aanko(px - 38, sy - 60, px + 38, sy + 60, 1.6, (1.0, 0.80, 0.08))
        k = -60
        while k < 60:
            quad_aanko(px - 38, sy + k, px + 38, sy + k + 7, 1.65, (0.08, 0.08, 0.08))
            k += 15
        quad_aanko(px - 30, sy - 50, px + 30, sy + 50, 1.7, (0.14, 0.14, 0.15))
        quad_aanko(px - 6, sy - 22, px + 9, sy + 4, 1.8, (1.0, 0.85, 0.10))
        quad_aanko(px - 9, sy - 4, px + 6, sy + 22, 1.8, (1.0, 0.85, 0.10))
        box_shuru()
        box(x + 4, sy, 80, 7, 7, 160, (0.42, 0.33, 0.22))  # khuti bash er moto badami ar upore
        box(x + 4, sy, 156, 6, 70, 5, (0.38, 0.30, 0.20))
        box(x + 16, sy, 70, 16, 26, 30, (0.45, 0.42, 0.38))  # mortcha dhora box charger ar lal holud
        box(x + 24.2, sy, 78, 1, 18, 8, (0.85, 0.12, 0.12))
        jole = int(time.time() * 3) % 2 == 0
        dekhao = (charge_obostha == "charge" and charge_station == sy and jole)
        box(x + 24.2, sy, 66, 1, 10, 5, (0.30, 1.0, 0.45) if dekhao else (0.12, 0.35, 0.18), True)
        box(x - 26, sy - 34, 118, 92, 1.5, 30, (1.0, 0.85, 0.10))  # holud board
        box(x - 26, sy - 34, 100, 92, 1.5, 9, (0.80, 0.08, 0.10))
        box(x - 68, sy - 34, 70, 3, 3, 120, (0.30, 0.30, 0.32))
        box(x + 16, sy - 34, 70, 3, 3, 120, (0.30, 0.30, 0.32))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("OBOIDHO CHARGING", x - 26, sy - 35, 113, 0.78, (0.08, 0.08, 0.08))
        lekha_3d("BIL DIBE JONOGON", x - 26, sy - 35, 97.5, 0.5, (1.0, 1.0, 1.0))
        rong_dao(0.08, 0.08, 0.08)
        for (dy, dz) in ((-30, 0), (30, -3)):  # main line theke hook kora tar jot paka
            fita(x + 4, sy + dy, 158 + dz, x + 4, sy + dy * 6, 150 + dz, 0.8)
        fita(x + 4, sy + 2, 156, x + 14, sy + 4, 86, 0.7)
        fita(x + 5, sy - 3, 156, x + 18, sy - 6, 86, 0.7)
        aanka_shesh()
        if charge_station == sy and charge_obostha in ("lagano", "charge"):  # charge hocche box theke gari r chhad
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


def charge_shuru_level():  # notun elakay charge chhilo na
    global charge_obostha, charge_station, charge_abar_na
    charge_abar_na = False
    charge_obostha = None
    charge_station = None


def charge_key(key):  # feature 2 charging zone e thamle emnitei
    if False:
        if charge_obostha is None:
            charge_shuru()
        else:
            charge_thamao()
        return True
    return False

# FEATURE 3 Emon Rickshaw Takeoff, Flight, and Landing


URA_UCHU = 175.0  # takeoff er por ei uchchotay thame
URA_SORBOCHCHO = 320.0  # W chepe sorbochcho koto upore
URA_SORBONIMNO = 70.0  # S chepe akashe sorbonimno
URA_OTHA = 95.0  # W S e proti second e koto othe name
ura_obostha = None  # None, uthche, urche, namche
gari_z = 0.0  # mati theke koto uchute
pakha = 0.0  # pakha koto khula 0 1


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
    if battery < 35 and not auto_chalano:  # cheat X e battery goti r shorto nei
        khobor_dao("Urte holo battery 35% lagbe", 1.5)
        return
    if gari_goti < 180 and not auto_chalano:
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
        if battery <= 8 and not auto_chalano:
            ura_obostha = "namche"
            khobor_dao("Battery kom! Joruri landing", 1.8)
    elif ura_obostha == "namche":
        nimno = 0.0
        if level == 9 and j_dhal(gari_y) > 30 and math.hypot(gari_x, gari_y - J_Y) < J_RING[1] + 120:
            nimno = 70.0  # ring er upore ring periye tarpor namo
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


def pakha_aanko():  # gari r local e gari ar y dike mukh kora
    if pakha <= 0.01:
        return
    w = 70 * pakha
    box_shuru()
    for s in (-1, 1):
        box(s * (28 + w / 2), -4, 46, w, 34, 3, (0.82, 0.84, 0.88))
        box(s * (28 + w - 4), -4, 48, 8, 36, 4, (0.85, 0.12, 0.15))  # pakhar matha lal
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


def agun_jibh(x, y, kon_x, kon_y, r, lomba, rong):  # ekta agun er jibh
    mat_dhoro()
    sorao(x, y, 0)
    ghorao(180 + kon_x, 1, 0, 0)
    ghorao(kon_y, 0, 1, 0)
    glColor3f(*rong)  # agun bikel raate o ujjol tint chara
    nol_aanko(r, 0.0, lomba, 8, 1)
    mat_chharo()


def agun_dhakka_aanko():  # Rickshaw urle feature 3 nicher dui
    if ura_obostha not in ("uthche", "urche", "namche") or gari_z < 1:
        return
    jor = 1.0
    if ura_obostha == "uthche":
        jor = 1.7  # takeoff e shobcheye jore
    elif ura_obostha == "namche":
        jor = 0.75
    t = time.time()
    for nx in (-15, 15):
        mat_dhoro()
        sorao(nx, 2, -4)
        glColor3f(0.22, 0.22, 0.25)  # nozzle kalo dhusor chhoto nol
        mat_dhoro()
        sorao(0, 0, -3)
        nol_aanko(9.0, 7.0, 6, 12, 1)
        mat_chharo()
        sorao(0, 0, -3)
        kap = 0.85 + 0.3 * random.random()
        L = 75 * jor * kap
        agun_jibh(0, 0, 0, 0, 6.5, L * 1.15, (1.0, 0.97, 0.80))  # majh sada holud
        for i in range(4):
            a = i * 90 + t * 260
            dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
            agun_jibh(dx * 3.5, dy * 3.5, -dy * 9, dx * 9, 5.0,
                      L * (0.70 + 0.2 * math.sin(t * 23 + i)), (1.0, 0.55, 0.08))  # komola
        for i in range(5):
            a = i * 72 + 36 - t * 190
            dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
            agun_jibh(dx * 6.5, dy * 6.5, -dy * 20, dx * 20, 4.2,
                      L * (0.38 + 0.15 * math.sin(t * 31 + i * 2)), (0.92, 0.18, 0.05))  # baire lal
        box_shuru()  # phuliki ujjol chhoto kona niche pore
        for i in range(3):
            fz = -(L * 0.6 + ((t * 300 + i * 37 + nx * 3) % (L * 0.9)))
            box(random.uniform(-10, 10), random.uniform(-10, 10), fz, 3.0, 3.0, 3.0, (1.0, 0.92, 0.45), True)
        box_shesh()
        mat_chharo()
    if gari_z < 70 and ura_obostha in ("uthche", "namche"):  # takeoff landing er shomoy matir kache
        nich = -(CHAKA_BASHARDHO + gari_z / GARI_MAP)  # local e mati koto niche
        box_shuru()
        for i in range(7):
            a = math.radians(i * 51 + t * 40)
            dur = 26 + (t * 60 + i * 13) % 30
            sz = 10 + (dur - 26) * 0.6
            g = 0.55 + 0.05 * (i % 3)
            box(math.cos(a) * dur, math.sin(a) * dur, nich + sz / 2, sz, sz, sz * 0.7, (g, g, g * 1.02), True)
        box_shesh()


def ura_chhaya_aanko():  # urle matite gol chhaya uchute gele choto
    if gari_z <= 2:
        return
    r = 40 * max(0.4, 1 - gari_z / 400.0)
    aanka_shuru(GL_QUADS)
    cx = gari_x + gari_z * 0.15
    z = 1.9
    if level == 9:
        d = math.hypot(cx, gari_y - J_Y)
        if J_RING[0] - 10 < d < J_RING[1] + 10 and j_dhal(gari_y) > 60:
            z = 13.5  # ring er chhader upor chhaya
        else:
            z = 1.9 + j_niche(cx, gari_y)  # underpass er tol e chhaya
    gol_chhaya(cx, gari_y, r, z, rong_gun(GRAM_MATI if level == 1 else PITCH_RONG, 0.5))
    aanka_shesh()


def ura_shuru_level():  # notun elakay mati te, chaka khola
    global ura_obostha, gari_z, pakha
    ura_obostha = None
    gari_z = 0.0
    pakha = 0.0


def ura_key(key):  # feature 3 F ura abar F landing
    if key in (b'f', b'F'):
        ura_shuru()
        return True
    return False

# FEATURE 4 Shuvo Moving Traffic and Wrong Way Rickshaws


TRAFFIC_MAP = {"rickshaw": (30, 70), "auto": (30, 60), "van": (34, 80), "cng": (36, 64),  # Protita gari dict
               "car": (46, 90), "bus": (60, 210), "truck": (62, 170), "bike": (16, 40),
               "pickup": (44, 100)}
BORO_GARI = ("bus", "truck", "pickup")  # Bus, truck, pickup er sathe dhakka dile
traffic = []
traffic_level = 0  # kon level er traffic bana ache


def traffic_x(t):
    if level == 1:
        return rasta_kendro(t["y"]) + t["lane"]
    return t["lane"]


def pasher_durotto(t):  # gari ar amar majhe pasher x durotto
    if level == 1:
        return abs(t["lane"] - (gari_x - rasta_kendro(gari_y)))
    return abs(t["lane"] - gari_x)


def traffic_onno_lane(lane):
    if level == 1:
        return 30 if lane < 0 else -32
    if lane > 0:
        return HALF - 45 if lane < HALF / 2 + DIVIDER / 2 else DIVIDER + 45  # odik theke asha gari o pasher lane e
    return -HALF + 45 if lane > -HALF / 2 - DIVIDER / 2 else -DIVIDER - 45


def traffic_notun(samne=True):  # gari r samne ba pichone ekta notun gari
    rongin = [(0.85, 0.12, 0.15), (0.10, 0.45, 0.80), (0.95, 0.95, 0.95), (0.15, 0.15, 0.17),
              (0.70, 0.72, 0.74), (0.95, 0.70, 0.10)]
    ulta_bhag = min(0.65, 0.30 + 0.04 * level)  # level barle ulta rickshaw bare
    r = random.random()
    if level == 1:
        if r < 0.45:  # gramer chora rasta divider nei
            d = (random.choice(["rickshaw", "rickshaw", "van", "cng", "bike", "car", "pickup"]), 85 + random.uniform(-12, 12),
                 -random.uniform(90, 160))
        else:
            d = (random.choice(["rickshaw", "rickshaw", "van", "cng", "bike"]), -85 + random.uniform(-10, 10),
                 random.uniform(60, 110))
    else:
        n_lane = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
        majh = [DIVIDER + (HALF - DIVIDER) * (i + 0.5) / n_lane for i in range(n_lane)]
        bam_lane = tuple(-m for m in majh)  # amar dike r lane gula
        dan_lane = tuple(majh)  # odik theke asha lane divider er opare
        ulta_p = 0.0  # Amar dike r lane diye ulta asha battery
        ny = gari_y + 1600
        if level == 4:
            ulta_p = ulta_bhag * 0.55
        if r < ulta_p:  # Badda y nicher rasta diye keu ulta ase na
            lx = bam_lane[0] if level == 7 else random.choice(bam_lane)  # Badda y ramp er pash diye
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
        y = gari_y + random.uniform(min(DEKHA + 40, 1950), 2050)  # aanka r shimana DEKHA r opare jonmay
    else:
        y = gari_y - random.uniform(380, 450)
    t = {"dhoron": dhoron, "lane": lane, "lokkho": lane, "y": y, "goti": goti,
         "rong": random.choice(rongin), "thama": 0.0, "dhakka_baki": 0.0, "sotorko": False}
    if dhoron == "pickup" and level >= 3 and random.random() < 0.4:
        t["rup"] = "police"  # DMP r police pickup pichone police boshe
        t["rong"] = (0.10, 0.16, 0.38)
    return t


def traffic_jayga_ache(t, notun_lane):  # t gari notun lane e sorle onno kono garir
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    for o in traffic:
        if o is t:
            continue
        oc, ol = TRAFFIC_MAP[o["dhoron"]]
        if abs(o["y"] - t["y"]) < (lomba + ol) / 2 + 8:
            fak = (chora + oc) / 2 + 3
            if abs(o["lane"] - notun_lane) < fak and abs(o["lane"] - notun_lane) < abs(o["lane"] - t["lane"]) + 0.01:
                return False
    amar_off = gari_x - rasta_kendro(gari_y) if level == 1 else gari_x  # amar rickshaw er gaye o lane bodle uthe
    if abs(t["y"] - gari_y) < lomba / 2 + GARI_ADH_LOMBA + 10 and \
            abs(notun_lane - amar_off) < chora / 2 + GARI_ADH_CHORA + 4 and \
            abs(notun_lane - amar_off) < abs(t["lane"] - amar_off) + 0.01:
        return False
    return True


def TRAFFIC_SHONKHA():  # rastay ek sathe koyta gari
    return 3 + level + min(4, 2 * (din - 1))  # protita notun din e ektu beshi


def traffic_shuru():  # level shuru te rastay kichu gari bichiye
    global traffic, traffic_level
    traffic = []
    traffic_level = level
    n = TRAFFIC_SHONKHA()
    for i in range(n):
        t = traffic_notun()
        t["y"] = gari_y + 450 + i * (1450.0 / n) + random.uniform(-40, 40)
        traffic.append(t)


def traffic_update(dt):
    global gari_goti, gari_y, gari_z
    if traffic_level != level or not traffic:
        traffic_shuru()
    n = TRAFFIC_SHONKHA()
    bhanga_update(dt)  # dhakka khawa gari pichhle ghure thame
    if level == 7:
        uloop_jan_update(dt)
    for t in traffic:
        if "ramp_s" in t:
            uloop_jan_chalao(t, dt)  # U loop er ramp diye namche
            continue
        if "u_opekkha" in t:
            if gari_y < U_SHURU - 250:
                t["ekhon"] = 0.0
                continue
            del t["u_opekkha"]
        if t["thama"] > 0:
            t["thama"] -= dt
        else:
            goti = t["goti"]
            if goti > 0:  # same lane e samne dhir gari thakle tar
                for o in traffic:
                    if o is not t and abs(o["lane"] - t["lane"]) < TRAFFIC_MAP[t["dhoron"]][0] / 2 + traffic_adh_x(o) + 4 \
                            and 0 < o["y"] - t["y"] < TRAFFIC_MAP[t["dhoron"]][1] / 2 + traffic_adh_y(o) + 70:
                        goti = min(goti, max(0.0, o.get("ekhon", o["goti"])))
                        if o.get("bhanga") and abs(t["lokkho"] - t["lane"]) < 1 and level >= 2:
                            t["lokkho"] = traffic_onno_lane(t["lokkho"])  # samne bhanga gari pore ache
                chora, lomba = TRAFFIC_MAP[t["dhoron"]]
                if samner_signal(t["y"] + lomba / 2, 70) is not None:  # lal holud batti te stop line er aage
                    goti = 0.0
                if samne_pothchari(traffic_x(t), t["y"] + lomba / 2, chora / 2 + 12, 80):  # samne pothchari rasta paar hole thame
                    goti = 0.0
                if pasher_durotto(t) < GARI_ADH_CHORA + chora / 2 and \
                        0 < gari_y - t["y"] < GARI_ADH_LOMBA + lomba / 2 + 160:
                    faka = gari_y - t["y"] - (GARI_ADH_LOMBA + lomba / 2)
                    amar_vy = gari_goti * samner_dik(gari_dik)[1]  # ami ulta dike gele
                    goti = min(goti, max(0.0, amar_vy) + max(0.0, faka - (60.0 if t["dhoron"] in ("bus", "truck") else 25.0)) * 2.2)  # boro gari beshi fak
                    if goti < 30 or amar_vy < -10:
                        t["amar_pichone"] = t.get("amar_pichone", 0.0) + dt
                        if (t["amar_pichone"] > 1.5 or amar_vy < -10) and abs(t["lokkho"] - t["lane"]) < 1 and level >= 2:  # ami ulta pothe mukhomukhi ashle deri na
                            t["lokkho"] = traffic_onno_lane(t["lane"])
                            t["amar_pichone"] = 0.0
                    else:
                        t["amar_pichone"] = 0.0
            else:
                chora = TRAFFIC_MAP[t["dhoron"]][0]  # ulta rickshaw amake samne dekhle onno
                fak = GARI_ADH_CHORA + chora / 2
                amar_off = gari_x - rasta_kendro(gari_y) if level == 1 else gari_x
                if abs(t["lokkho"] - amar_off) < fak and 0 < t["y"] - gari_y < max(260.0, abs(t["goti"]) * 1.6) \
                        and not t.get("dhare"):
                    onno = traffic_onno_lane(t["lokkho"])
                    if abs(onno - amar_off) >= fak:
                        t["lokkho"] = onno
                if pasher_durotto(t) < fak - 4 and 0 < t["y"] - gari_y < 400:
                    goti = max(goti, -max(0.0, t["y"] - gari_y - 90) * 1.2)  # samne ami brake kore dhire ashe
                if pasher_durotto(t) < fak - 4 and 0 < t["y"] - gari_y < 130:
                    goti = 0.0
                    t["opekkha"] = t.get("opekkha", 0.0) + dt  # beshikkhon dariye thakle
                    if level == 1 and t["opekkha"] > 1.2:
                        t["lokkho"] = 125 if t["lane"] >= 0 else -125
                for o in traffic:  # ulta gari samne kono gari mukhomukhi
                    if o is not t and abs(o["lane"] - t["lokkho"]) < 30 and 0 < t["y"] - o["y"] < 140                             and not t.get("dhare"):
                        onno = traffic_onno_lane(t["lokkho"])
                        majhe_ami = min(t["lane"], onno) - fak < amar_off < max(t["lane"], onno) + fak
                        if majhe_ami and -120 < t["y"] - gari_y < 450:
                            if t["y"] - o["y"] < 100:
                                goti = 0.0
                        else:
                            t["lokkho"] = onno
                        break
                tx = traffic_x(t)  # ulta gari o pothchari r gaye uthe jay na
                samne_y = t["y"] - TRAFFIC_MAP[t["dhoron"]][1] / 2
                for p in pothchari:
                    if p["pora"] <= 0 and pothchari_rastay(p) and 0 < samne_y - p["y"] < 80 \
                            and abs(pothchari_x(p) - tx) < chora / 2 + 12:
                        goti = 0.0
            if bondho_traffic(t, dt) == "thamo":
                goti = 0.0  # bondho jaygar aage opekkha feature 7 9
            if police_samne(t):
                goti = 0.0  # rastay police
            badha = amb_badha(t)
            if badha:
                if level >= 2 and abs(t["lokkho"] - t["lane"]) < 1:
                    t["lokkho"] = traffic_onno_lane(t["lane"])  # bhanga ambulance er pash diye jao
                if badha == 2:
                    goti = 0.0
            if t["goti"] < 0 and goti == 0 and level >= 2 and t["lane"] < 0:  # shohore ulta rickshaw beshikkhon atke
                t["chepe"] = t.get("chepe", 0.0) + dt
                if t["chepe"] > 2.5 and not t.get("dhare"):
                    t["dhare"] = True
                    t["lokkho"] = -DIVIDER - 12 if t["lane"] > -HALF / 2 - DIVIDER / 2 else -HALF + 12
            sb_f_chai = traffic_breaker_gun(t, goti)  # speed breaker age theke dhire dhire goti
            sb_f = t.get("sb_f", 1.0)
            if sb_f_chai < sb_f:
                sb_f = max(sb_f_chai, sb_f - 1.6 * dt)
            else:
                sb_f = min(sb_f_chai, sb_f + (0.45 if t["dhoron"] in ("bus", "truck") else 0.7) * dt)
            t["sb_f"] = sb_f
            goti *= sb_f
            if goti != 0 and gari_gaye_uthbe(t, t["y"] + goti * dt):
                goti = 0.0  # onno gari nije amar rickshaw er gaye uthe
            ager_ty = t["y"]
            t["y"] += goti * dt
            traffic_breaker_dhakka(t, ager_ty, dt)
            t["ekhon"] = goti
            t["atke"] = t.get("atke", 0.0) + dt if goti == 0 else 0.0  # jot jam chhutano
            dy_ami = t["y"] - gari_y
            if t["atke"] > (3.0 if t["goti"] < 0 else 10.0) and (dy_ami > 1800 or dy_ami < -600):
                t["bad"] = True
            pash_v = 0.0  # lane bodlale ghure ghure dhire sore
            if abs(t["lane"] - t["lokkho"]) > 0.5:
                gati = min(80.0, 12.0 + abs(goti) * 0.35)
                dik_l = 1.0 if t["lokkho"] > t["lane"] else -1.0
                notun = t["lane"] + dik_l * min(gati * dt, abs(t["lokkho"] - t["lane"]))
                if traffic_jayga_ache(t, notun) and not pothchari_pashe(t, notun) \
                        and not gari_gaye_uthbe(t, t["y"], x=traffic_x(t) + (notun - t["lane"]), kon=traffic_kon(t) + (-8.0 if notun > t["lane"] else 8.0) * (1 if t["goti"] >= 0 else -1)):
                    pash_v = (notun - t["lane"]) / dt if dt > 0 else 0.0
                    t["lane"] = notun
            t["pash_v"] = t.get("pash_v", 0.0) + (pash_v - t.get("pash_v", 0.0)) * min(1.0, 8 * dt)
        t["dhakka_baki"] = max(0.0, t["dhakka_baki"] - dt)

        if t["dhoron"] in BORO_GARI and not t["sotorko"] and 0 < t["y"] - gari_y < 500 \
                and pasher_durotto(t) < 70:
            t["sotorko"] = True
            khobor_dao("Samne %s! Dhakka dile khela shesh" % t["dhoron"], 1.8)
        if t["goti"] < 0 and not t["sotorko"] and 0 < t["y"] - gari_y < 600 \
                and pasher_durotto(t) < 60:
            t["sotorko"] = True
            khobor_dao("Shabdhan! Ulta dike " + ("battery rickshaw" if t["dhoron"] == "auto" else t["dhoron"]) + " ashche", 1.8)

        chora, lomba = TRAFFIC_MAP[t["dhoron"]]  # dhakka mapa dui chaarkona mile gele
        if bondho_traffic(t, dt) == "bad":
            t["bad"] = True
        bhed = amar_traffic_bhed(t)
        if bhed is not None and ure_ache() and gari_z > TRAFFIC_UCHU.get(t["dhoron"], 60) * 0.55:
            gari_z = float(TRAFFIC_UCHU.get(t["dhoron"], 60))  # urte urte namar somoy garir chhade
            continue
        if bhed is not None and auto_chalano:
            amar_thelo(bhed, 1.5)  # cheat Tesla nirapode chole
            if t["y"] > gari_y:
                gari_goti = min(gari_goti, max(0.0, t.get("ekhon", t["goti"])))
            continue
        if bhed is not None and t["dhakka_baki"] <= 0 and ulta_baki <= 0:
            t["dhakka_baki"] = 2.0
            nam = {"rickshaw": "Rickshaw", "auto": "Battery rickshaw", "van": "Van", "cng": "CNG", "car": "Private car",
                   "bus": "Bus", "truck": "Truck", "pickup": "Pickup", "bike": "Motorcycle"}[t["dhoron"]]
            if t["dhoron"] in BORO_GARI and auto_chalano:
                khobor_dao("Cheat: %s-er dhakka, kichu holo na!" % nam, 1.2)  # cheat chalu boro garir dhakkao kichu
            elif t["dhoron"] in BORO_GARI:
                t["thama"] = 1.2  # bus truck pickup er sathe dhakka
                truck_dhakka(nam)
                return
            elif not t.get("bhanga"):
                ami_ulta = abs(gari_dik) > 90 or (level == 1 and gari_x > rasta_kendro(gari_y)) \
                    or (khola_rasta() and gari_x > 0)
                gari_bhengo(t, nam, ami_ulta)
                if t["dhoron"] == "bike":
                    bhasao("EKTU LAGSE, TATE KI HOISE?", traffic_x(t), t["y"] - 20, 60, 2.2,
                           (1.0, 0.92, 0.25), 1.5)
            gari_goti *= 0.25  # dhakka lagle amar goti kome
            amar_thelo(bhed, 6.0)
        elif bhed is not None:
            amar_thelo(bhed, 1.0)  # dhakka r porer 2 second eo bhanga
            if t.get("bhanga") and amar_traffic_bhed(t) is not None:
                bhanga_shoriye_rakho(t)  # dheyal kaj e thekle o bhanga gari r
            if t["y"] > gari_y and abs(bhed[1]) > abs(bhed[0]):
                gari_goti = min(gari_goti, max(0.0, t.get("ekhon", t["goti"])))

    traffic[:] = [t for t in traffic if min(gari_y - 480, cam_y - 300) < t["y"] < gari_y + 2100  # dure chole gele bad
                  and (t["y"] < GATE_Y + 100 or t["y"] - gari_y < DEKHA)
                  and not t.get("bad")]
    while len(traffic) < n:
        t = traffic_notun()
        if t["y"] > GATE_Y - 60:
            break
        for _ in range(6):  # jonmanor jaygay onno gari thakle ektu
            if traffic_lage(t) is None:
                break
            t["y"] += 60.0 if t["y"] > gari_y else -60.0
        traffic.append(t)
    traffic_bondho_theke_faak()
    traffic_amar_theke_faak()
    traffic_faak_rakho()  # shesh e pichoner gari ke samner pichone
    traffic_kon_shoho_faak()  # ar ghora kon shoho chaarkona y o jate


TRAFFIC_UCHU = {"bus": 80, "truck": 80, "car": 34, "cng": 46, "bike": 40, "auto": 55, "pickup": 50,  # ghorano chaarkona rotation shoho dhakka
                "rickshaw": 60, "van": 40}


def amar_thelo(bhed, beshi):  # amar rickshaw ke gari theke ber kore dey
    global gari_x, gari_y
    n = math.hypot(bhed[0], bhed[1])
    if n < 1e-6:
        return
    gari_x += bhed[0] * (n + beshi) / n
    gari_y += bhed[1] * (n + beshi) / n


def traffic_kon(t):  # gari r lomba dik ar y theke koto degree
    kon = 0.0
    if level == 1:
        k1 = rasta_kendro(t["y"] - 10)
        k2 = rasta_kendro(t["y"] + 10)
        kon = -math.degrees(math.atan2(k2 - k1, 20))
    pv = t.get("pash_v", 0.0)
    if abs(pv) > 1:
        bak = math.degrees(math.atan2(pv, max(abs(t.get("ekhon", t["goti"])), 40.0)))
        mx = 8.0 if t["dhoron"] in ("bus", "truck") else 15.0
        kon -= max(-mx, min(mx, bak)) * (1 if t["goti"] >= 0 else -1)
    if t.get("ramp_kon") is not None:
        kon = t["ramp_kon"]
    if t.get("bhanga"):
        kon += t["bh_kon"]
    return kon


def chaarkona(x, y, adh_c, adh_l, kon):
    a = math.radians(kon)
    return (x, y, adh_c, adh_l, math.cos(a), math.sin(a))


def traffic_chaarkona(t, beshi=0.0):
    c, l = TRAFFIC_MAP[t["dhoron"]]
    return chaarkona(traffic_x(t), t["y"], c / 2 + beshi, l / 2 + beshi, traffic_kon(t))


def amar_chaarkona():
    a = math.radians(gari_dik)
    return chaarkona(gari_x - 4 * math.sin(a), gari_y + 4 * math.cos(a), GARI_ADH_CHORA, GARI_ADH_LOMBA, gari_dik)


def chaarkona_bhed(A, B):  # A ar B mile gele A ke B theke ber korar
    ax, ay, ac, al, aco, asi = A
    bx, by, bc, bl, bco, bsi = B
    dx, dy = ax - bx, ay - by
    kom, nx, ny = 1e9, 0.0, 0.0
    for (ux, uy) in ((aco, asi), (-asi, aco), (bco, bsi), (-bsi, bco)):
        ra = ac * abs(aco * ux + asi * uy) + al * abs(-asi * ux + aco * uy)
        rb = bc * abs(bco * ux + bsi * uy) + bl * abs(-bsi * ux + bco * uy)
        d = dx * ux + dy * uy
        o = ra + rb - abs(d)
        if o <= 0:
            return None
        if o < kom:
            kom = o
            sg = 1.0 if d >= 0 else -1.0
            nx, ny = ux * sg, uy * sg
    return (nx * kom, ny * kom)


def traffic_adh_x(t):  # ghora gari x dike ordhek koto chora
    c, l = TRAFFIC_MAP[t["dhoron"]]
    if not t.get("bhanga") and abs(t.get("pash_v", 0.0)) <= 1 and level != 1:
        return c / 2
    a = math.radians(traffic_kon(t))
    return c / 2 * abs(math.cos(a)) + l / 2 * abs(math.sin(a))


def traffic_adh_y(t):
    c, l = TRAFFIC_MAP[t["dhoron"]]
    if not t.get("bhanga") and abs(t.get("pash_v", 0.0)) <= 1 and level != 1:
        return l / 2
    a = math.radians(traffic_kon(t))
    return c / 2 * abs(math.sin(a)) + l / 2 * abs(math.cos(a))


def amar_traffic_bhed(t):  # amar rickshaw ar gari t mile geche?
    if gari_z >= TRAFFIC_UCHU.get(t["dhoron"], 60) - 2:
        return None
    if abs(t["y"] - gari_y) > 200 or abs(traffic_x(t) - gari_x) > 160:
        return None
    return chaarkona_bhed(amar_chaarkona(), traffic_chaarkona(t, -2.0))


def traffic_lage(t):  # t er gaye kon gari lege ache
    c, l = TRAFFIC_MAP[t["dhoron"]]
    x = traffic_x(t)
    for o in traffic:
        if o is t or "ramp_s" in o:
            continue
        if abs(traffic_x(o) - x) < c / 2 + traffic_adh_x(o) + 2 and abs(o["y"] - t["y"]) < l / 2 + traffic_adh_y(o) + 6:
            return o
    return None


def traffic_amar_theke_faak():  # kono gari pichon theke
    amar_off = gari_x - rasta_kendro(gari_y) if level == 1 else gari_x
    for t in traffic:
        if "ramp_s" in t or t.get("bad") or t.get("bhanga"):
            continue  # bhanga gari nore na
        if abs(t["lane"] - amar_off) >= GARI_ADH_CHORA + traffic_adh_x(t) - 2:
            continue
        fak = GARI_ADH_LOMBA + traffic_adh_y(t) + 2  # nak ghurano gari r kona o dhori
        if t["goti"] > 0:
            if t["y"] < gari_y + 4 and gari_y + 4 - t["y"] < fak:
                dhire_y(t, gari_y + 4 - fak, 10.0)  # dhire, lafiye na
                t["ekhon"] = min(t.get("ekhon", 0.0), max(0.0, gari_goti))
        elif t["y"] >= gari_y + 4 and t["y"] - (gari_y + 4) < fak:
            dhire_y(t, gari_y + 4 + fak, 10.0)  # mukhomukhi gari amar samne theme jay
            t["ekhon"] = 0.0
            if abs(t["lokkho"] - t["lane"]) < 1 and level >= 2:
                t["lokkho"] = traffic_onno_lane(t["lane"])


def traffic_bondho_theke_faak():  # shesh rokkha kono gari rastar kaj
    for t in traffic:
        if "ramp_s" in t or t.get("bad"):
            continue
        c, l = TRAFFIC_MAP[t["dhoron"]]
        x = t["lane"]
        for (y1, y2, oa, ob, _) in bondho_jayga():
            if x + c / 2 - 2 > oa and x - c / 2 + 2 < ob and t["y"] + l / 2 > y1 and t["y"] - l / 2 < y2:
                if t["goti"] >= 0:
                    dhire_y(t, y1 - l / 2 - 1)
                else:
                    dhire_y(t, y2 + l / 2 + 1)
                t["ekhon"] = 0.0
                if abs(t["lokkho"] - t["lane"]) < 1 and level >= 2:
                    t["lokkho"] = traffic_onno_lane(t["lane"])


def traffic_kon_shoho_faak():  # shesh dhap lane bodlate nak ghurano
    gulo = [t for t in traffic if "ramp_s" not in t and not t.get("bad")]
    for _ in range(2):  # ekta sorale pichoner arekta r gaye lagte
        traffic_kon_shoho_faak_ek(gulo)


def traffic_kon_shoho_faak_ek(gulo):
    for i in range(len(gulo)):
        a = gulo[i]
        for j in range(i + 1, len(gulo)):
            b = gulo[j]
            if abs(a["y"] - b["y"]) > 260 or abs(traffic_x(a) - traffic_x(b)) > 130:
                continue
            bhed = chaarkona_bhed(traffic_chaarkona(a), traffic_chaarkona(b))
            if bhed is None:
                continue
            if a.get("bhanga") and b.get("bhanga"):  # kake sorabo bhanga nore na
                continue
            if a.get("bhanga") or b.get("bhanga"):
                m = b if a.get("bhanga") else a
                o = a if m is b else b
            elif (a["goti"] > 0) == (b["goti"] > 0):
                age = (a["y"] > b["y"]) if a["goti"] > 0 else (a["y"] < b["y"])
                m, o = (b, a) if age else (a, b)
            else:
                m, o = (a, b) if a["goti"] < 0 else (b, a)
            dik = 1.0 if m["y"] >= o["y"] else -1.0
            m["y"] += dik * (math.hypot(bhed[0], bhed[1]) + 2.0)
            if m["goti"] * dik < 0:
                m["ekhon"] = 0.0


def dhire_y(t, ny, sheema=7.0):  # gari ke ek lafe sorano hoto
    d = max(-sheema, min(sheema, ny - t["y"]))
    if d and not gari_gaye_uthbe(t, t["y"] + d):
        t["y"] += d


def traffic_faak_rakho():  # shesh nirapotta
    for i in range(len(traffic)):
        a = traffic[i]
        if "ramp_s" in a or a.get("bad"):
            continue
        ac, al = TRAFFIC_MAP[a["dhoron"]]
        ax = traffic_x(a)
        for j in range(i + 1, len(traffic)):
            b = traffic[j]
            if "ramp_s" in b or b.get("bad"):
                continue
            if abs(traffic_x(b) - ax) >= traffic_adh_x(a) + traffic_adh_x(b) + 1:
                continue
            fak = traffic_adh_y(a) + traffic_adh_y(b) + 4
            if abs(a["y"] - b["y"]) >= fak:
                continue
            if a.get("bhanga") and b.get("bhanga"):
                continue
            if a.get("bhanga") or b.get("bhanga"):
                bh, ch = (a, b) if a.get("bhanga") else (b, a)  # bhanga araari pore thaka gari nore na
                if ch["goti"] > 0:
                    dhire_y(ch, bh["y"] - fak if ch["y"] < bh["y"] + fak * 0.5 else bh["y"] + fak)
                else:
                    dhire_y(ch, bh["y"] + fak if ch["y"] > bh["y"] - fak * 0.5 else bh["y"] - fak)
                ch["ekhon"] = 0.0
                if abs(ch["lokkho"] - ch["lane"]) < 1 and level >= 2:
                    ch["lokkho"] = traffic_onno_lane(ch["lane"])
                continue
            if a["goti"] > 0 and b["goti"] > 0:
                samne, pichone = (a, b) if a["y"] > b["y"] else (b, a)
                dhire_y(pichone, samne["y"] - fak)
                pichone["ekhon"] = min(pichone.get("ekhon", 0.0), samne.get("ekhon", samne["goti"]))
            elif a["goti"] < 0 and b["goti"] < 0:
                samne, pichone = (a, b) if a["y"] < b["y"] else (b, a)  # ulta dike samne niche
                dhire_y(pichone, samne["y"] + fak)
            else:
                u, s2 = (a, b) if a["goti"] < 0 else (b, a)  # mukhomukhi ulta r gari pichiye jay
                dhire_y(u, s2["y"] + fak if u["y"] >= s2["y"] else s2["y"] - fak)
                if not u.get("dhare"):
                    u["lokkho"] = traffic_onno_lane(u["lokkho"])


bhasa_lekha = []  # dict
chalok_kotha = None  # line1, line2, baki
CHALOK_BULI = [("TORE MAIRA AMI GHUMAMU,", "AMAR GHUM HOY NA!"),
               ("AMI TANTESI,", "DEKHTESEN NA?")]
chalok_ager_buli = -1
chalok_deri = 0.0  # 0 hole etokkhon pore rickshawala jobab
masud_gona = 0  # ei khelay koto bar pothchari ke dhakka
ai_bola_y = set()  # Gulshan e kon kon AI CAMERA signal par
ai_bola_baki = False  # bola baki
ai_ager_y = 0.0
MASUD_BULI = [("BHALO HOYE JAO", "MASUD!"), ("MASUD, TUMI AR", "BHALO HOILA NA!")]


def chalok_bolo():  # manush ke dhakka dile rickshawala ulta
    global chalok_kotha, chalok_ager_buli
    i = random.choice([k for k in range(len(CHALOK_BULI)) if k != chalok_ager_buli])
    chalok_ager_buli = i
    chalok_kotha = (CHALOK_BULI[i][0], CHALOK_BULI[i][1], 2.8)


def bhasao(text, x, y, z, somoy=2.0, rong=(1.0, 0.95, 0.2), pixel=1.6):
    bhasa_lekha.append({"text": text, "x": x, "y": y, "z": z, "baki": somoy, "mot": somoy,
                        "rong": rong, "pixel": pixel * 0.7})  # bhasa lekha chhoto


michil_bola = [False]


def bhasa_update(dt):
    global chalok_kotha, chalok_deri, ai_bola_baki, ai_ager_y
    if level == 7 and obostha == "khela" and not michil_bola[0] and 0 < BRAC_Y - gari_y < 350 \
            and chalok_kotha is None and chalok_deri <= 0:
        michil_bola[0] = True
        chalok_kotha = ("MAMA, STUDENT HOILE", "BHARA HALF!", 3.0)
    moham_khobor()
    if level == 5 and obostha == "khela" and not michil_bola[0] and 0 < ASAD_Y - gari_y < 500:
        michil_bola[0] = True
        khobor_dao("Asad Gate - 1969-er shohid Asad-er name (age chhilo Ayub Gate)", 3.0)
    if level == 4 and obostha == "khela" and not michil_bola[0] and 0 < STN_Y1 - gari_y < 500:
        michil_bola[0] = True
        khobor_dao("Shewrapara Metro Station - mathar upor MRT Line 6", 3.0)
    if level == 3 and obostha == "khela" and not michil_bola[0] and 0 < 950 - gari_y < 600:
        michil_bola[0] = True
        khobor_dao("Samne michil! \"DABI MANTE HOBE\" - dan lane diye ghure jan", 3.0)
        if chalok_kotha is None:
            chalok_kotha = ("ABAR MICHIL, MAMA!", "AJKE BARI FIRTE RAAT HOBE!", 2.8)
    if level == 6 and obostha == "khela":
        for sg in signals:  # AI CAMERA CHOLCHE board er niche diye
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
            chalok_bolo()  # pothchari r kothar por rickshawala r jobab
    if chalok_kotha is not None:
        chalok_kotha = (chalok_kotha[0], chalok_kotha[1], chalok_kotha[2] - dt)
        if chalok_kotha[2] <= 0:
            chalok_kotha = None
    for b in bhasa_lekha:
        b["baki"] -= dt
    bhasa_lekha[:] = [b for b in bhasa_lekha if b["baki"] > 0]


def bhasa_aanko():  # lekha upore uthe
    if chalok_kotha is not None and obostha != "shuru":
        kotha_bubble(gari_x - 10, gari_y - 6, 74 + gari_z, chalok_kotha[0], chalok_kotha[1], px=0.68)  # chhoto bubble
    if not bhasa_lekha:
        return
    t = time.time()
    aanka_shuru(GL_QUADS)
    for b in bhasa_lekha:
        f = 1.0 - b["baki"] / b["mot"]  # 0 tarpor 1
        z = b["z"] + 70 * f
        px = b["pixel"] * (1.0 if f < 0.75 else max(0.2, 1.0 - (f - 0.75) * 3.2))
        x = b["x"] + math.sin(t * 3 + b["y"]) * 4
        w = len(b["text"]) * 6 * px
        glColor3f(0.08, 0.08, 0.10)  # pichone kalo patti pora sohoj
        bindu(x - w / 2 - 4, b["y"] + 0.5, z - 3); bindu(x + w / 2 + 4, b["y"] + 0.5, z - 3)
        bindu(x + w / 2 + 4, b["y"] + 0.5, z + 7 * px + 3); bindu(x - w / 2 - 4, b["y"] + 0.5, z + 7 * px + 3)
        r, g, bb = b["rong"]
        jhilik = 0.82 + 0.18 * math.sin(t * 9)
        lekha_3d(b["text"], x, b["y"], z, px, (min(1.0, r * jhilik + 0.1), g * jhilik, bb * jhilik))
    aanka_shesh()


def bhanga_shoriye_rakho(t):  # bhenge beke jaoa gari amar rickshaw er
    def thik_ache(nx, ny):
        off = nx - rastar_majh(ny)
        if any(y1 - traffic_adh_y(t) < ny < y2 + traffic_adh_y(t) and oa - traffic_adh_x(t) < off < ob + traffic_adh_x(t)
               for (y1, y2, oa, ob, _) in bondho_jayga()):
            return False
        return not any(o is not t and "ramp_s" not in o and abs(o["y"] - ny) < traffic_adh_y(o) + traffic_adh_y(t)
                       and abs(traffic_x(o) - nx) < traffic_adh_x(o) + traffic_adh_x(t) for o in traffic)
    bhed = chaarkona_bhed(amar_chaarkona(), traffic_chaarkona(t, 0.0))
    if bhed is None:
        return
    n = math.hypot(bhed[0], bhed[1]) or 1.0
    step = min(n + 0.5, 3.0)
    ux, uy = -bhed[0] / n, -bhed[1] / n  # gari amar theke dure r dike
    nx, ny = traffic_x(t) + ux * step, t["y"] + uy * step
    if thik_ache(nx, ny):
        t["lane"] += ux * step
        t["lokkho"] = t["lane"]
        t["y"] = ny
    else:
        amar_thelo(bhed, 3.0)


def bhanga_update(dt):  # dhakka khawa gari
    for t in traffic:
        if not t.get("bhanga") or "bh_kon_lokkho" not in t:
            continue
        k = min(1.0, 6.0 * dt)
        t["bh_kon"] += (t["bh_kon_lokkho"] - t["bh_kon"]) * k
        t["bh_hel"] += (t["bh_hel_lokkho"] - t["bh_hel"]) * k
        vx, vy = t.get("bh_vx", 0.0), t.get("bh_vy", 0.0)
        if abs(vx) + abs(vy) > 2:
            nx, ny = t["lane"] + vx * dt, t["y"] + vy * dt
            ox = traffic_x(t) + vx * dt
            boddho = any(y1 - traffic_adh_y(t) < ny < y2 + traffic_adh_y(t)
                         and oa - traffic_adh_x(t) < ox - rastar_majh(ny) < ob + traffic_adh_x(t)
                         for (y1, y2, oa, ob, _) in bondho_jayga())
            boddho = boddho or any(o is not t and "ramp_s" not in o and abs(o["y"] - ny) < traffic_adh_y(o) + traffic_adh_y(t)
                                   and abs(traffic_x(o) - ox) < traffic_adh_x(o) + traffic_adh_x(t) for o in traffic)
            boddho = boddho or abs(ox - rastar_majh(ny)) > rastar_adh() - traffic_adh_x(t)  # rastar baire na
            if boddho:
                vx = vy = 0.0
            else:
                t["lane"], t["y"] = nx, ny
                t["lokkho"] = t["lane"]
                f = math.exp(-5.0 * dt)  # rastar gharshan
                vx, vy = vx * f, vy * f
            t["bh_vx"], t["bh_vy"] = vx, vy


def gari_bhengo(t, nam, ami_ulta):  # dhakka khaoa choto gari bhenge rastay
    global khoti, kapuni_baki, lifespan
    t["bhanga"] = True
    t["thama"] = 1e9
    t["ekhon"] = 0.0
    t["bh_kon_lokkho"] = random.uniform(18, 35) * random.choice([-1, 1])  # ghure bekiye thake
    t["bh_hel_lokkho"] = random.uniform(8, 14) * random.choice([-1, 1])  # ek pashe hele pore
    t["bh_kon"] = 0.0
    t["bh_hel"] = 0.0
    dx, dy = traffic_x(t) - gari_x, t["y"] - gari_y
    l = math.hypot(dx, dy) or 1.0
    jor = min(240.0, 70.0 + abs(gari_goti) * 0.45)
    t["bh_vx"], t["bh_vy"] = dx / l * jor, dy / l * jor
    t["rong"] = rong_gun(t["rong"], 0.65)  # dhulomakha, kalche
    khotir_taka = 300 if t["dhoron"] == "car" else 150
    if ami_ulta:
        khotir_taka *= 2  # ulta dike chalate giye bhanle khoti dui
    khoti += khotir_taka
    kapuni_baki = 0.35
    if not auto_chalano:
        lifespan = max(0.0, lifespan - 5.0)
        if lifespan <= 0:
            khela_shesh("Lifespan shesh (onek gari-te dhakka)")
    khobor_dao("%s bhenge gelo!%s  Jatiyo khoti +%d, Lifespan -5%%" % (nam, " (ulta dike!)" if ami_ulta else "", khotir_taka), 2.2)
    jatri_kosto()


def bhanga_aanko(t, x, y):  # bhanga garir pashe tukra kach plastic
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


traffic_cholo = 0.0  # ekhon je gari aanka hocche se koto dur


def traffic_chaka(x, y, z=6, w=4, r=12):  # sohoj chaka kalo choto box
    global lagano
    box(x, y, z, w, r, r, (0.08, 0.08, 0.08))
    if bostu_y is not None and abs(bostu_y - gari_y) > 450:
        return  # dure hub bolt dekha jay na
    lagano = True  # hub bolt chaka r gaye
    kon = -traffic_cholo / (r * 0.5)  # gorie chola dur radius kon radian
    dy, dz = math.cos(kon) * r * 0.30, math.sin(kon) * r * 0.30
    for pash in (1, -1):
        if (pash > 0 and loc_cam[0] <= x + w / 2) or (pash < 0 and loc_cam[0] >= x - w / 2):  # shudhu camera r dike r pash
            continue
        bx = x + pash * (w / 2 + 0.3)
        box(bx, y, z, 0.6, r * 0.34, r * 0.34, (0.62, 0.63, 0.66))  # hub
        box(bx + pash * 0.3, y + dy, z + dz, 0.6, r * 0.16, r * 0.16, (0.90, 0.90, 0.92))  # bolt
        box(bx + pash * 0.3, y - dy, z - dz, 0.6, r * 0.16, r * 0.16, (0.90, 0.90, 0.92))
    lagano = False


def gol_chaka(x, y, z=6, w=4, r=12):  # rickshaw battery auto van er GOL
    if bostu_y is not None and abs(bostu_y - gari_y) > LOD_DUR:
        traffic_chaka(x, y, z, w, r)
        return
    box_shesh()  # glBegin er bhitore gluCylinder chole na
    R = r / 2.0
    mat_dhoro()
    sorao(x, y, z)
    ghorao(math.degrees(-traffic_cholo / R), 1, 0, 0)  # gorie chola dur radius kon
    mat_dhoro()
    ghorao(90, 0, 1, 0)  # cylinder er aksh z tarpor chaka r axle x
    sorao(0, 0, -w / 2.0)
    rong_dao(0.08, 0.08, 0.08)
    nol_aanko(R, R, w, 18, 1)  # tyre baire
    sorao(0, 0, -0.25)
    rong_dao(0.70, 0.71, 0.74)
    nol_aanko(R * 0.70, R * 0.70, w + 0.5, 14, 1)  # rim
    mat_chharo()
    rong_dao(0.10, 0.10, 0.10)  # tyre er dui pasher kalo patti
    aanka_shuru(GL_QUADS)
    for pash in (-w / 2.0 - 0.05, w / 2.0 + 0.05):
        for i in range(18):
            a0, a1 = 2 * math.pi * i / 18, 2 * math.pi * (i + 1) / 18
            c0, s0, c1, s1 = math.cos(a0), math.sin(a0), math.cos(a1), math.sin(a1)
            bindu(pash, R * 0.80 * c0, R * 0.80 * s0)
            bindu(pash, R * c0, R * s0)
            bindu(pash, R * c1, R * s1)
            bindu(pash, R * 0.80 * c1, R * 0.80 * s1)
    aanka_shesh()
    for kon in (0, 60, 120):  # 3 ta spoke chaka r sathe ghore
        mat_dhoro()
        ghorao(kon, 1, 0, 0)
        box_shuru()
        box(0, 0, 0, w * 0.35, R * 1.4, 0.8, (0.80, 0.80, 0.82))
        box_shesh()
        mat_chharo()
    box_shuru()
    box(0, 0, 0, w + 1.0, R * 0.36, R * 0.36, (0.85, 0.15, 0.15))  # lal hub ghora bojha jay
    box_shesh()
    mat_chharo()
    box_shuru()  # baki gari r box gulo abar ek glBegin e


def gari_khol(w, profile, z0, rong, kom=1.0):  # gari r shorir box na
    r0, r1, r2 = dhuli(rong, 0.0)
    r0, r1, r2 = r0 * kom, r1 * kom, r2 * kom
    rong_f = RONG_EKHON if GOBHIRATA_CHALU else rong_dao
    lx, ly, lz = loc_cam
    hx = w / 2.0
    n = len(profile)
    for i in range(n - 1):  # upor er mukh
        ya, za = profile[i]
        yb, zb = profile[i + 1]
        dy, dz = yb - ya, zb - za
        l = math.hypot(dy, dz) or 1.0
        ny, nz = -dz / l, dy / l  # bahirer dik upor samne pichon
        if (ly - ya) * ny + (lz - za) * nz <= 0:
            continue
        k = 0.70 + 0.30 * nz + (0.22 * -ny if ny < 0 else -0.05 * ny)
        rong_f(r0 * k, r1 * k, r2 * k)
        bindu(-hx, ya, za); bindu(hx, ya, za); bindu(hx, yb, zb); bindu(-hx, yb, zb)
    for (pash, k) in ((-1, 0.80), (1, 0.62)):  # dui pash
        if (pash < 0 and lx >= -hx) or (pash > 0 and lx <= hx):
            continue
        rong_f(r0 * k, r1 * k, r2 * k)
        x = pash * hx
        for i in range(n - 1):
            ya, za = profile[i]
            yb, zb = profile[i + 1]
            bindu(x, ya, z0); bindu(x, yb, z0); bindu(x, yb, zb); bindu(x, ya, za)
    ya, za = profile[0]  # pichoner ar samner chapta mukh
    if ly < ya and za > z0:
        rong_f(r0 * 0.92, r1 * 0.92, r2 * 0.92)
        bindu(-hx, ya, z0); bindu(hx, ya, z0); bindu(hx, ya, za); bindu(-hx, ya, za)
    yb, zb = profile[-1]
    if ly > yb and zb > z0:
        rong_f(r0 * 0.70, r1 * 0.70, r2 * 0.70)
        bindu(-hx, yb, z0); bindu(-hx, yb, zb); bindu(hx, yb, zb); bindu(hx, yb, z0)


def gari_chaka(x, y, z, w, r):  # car bus truck er gol chaka
    if bostu_y is not None and abs(bostu_y - gari_y) > LOD_DUR:
        traffic_chaka(x, y, z, w, r)
        return
    box_shesh()
    R = r / 2.0
    mat_dhoro()
    sorao(x, y, z)
    ghorao(math.degrees(-traffic_cholo / R), 1, 0, 0)
    mat_dhoro()
    ghorao(90, 0, 1, 0)
    sorao(0, 0, -w / 2.0)
    rong_dao(0.07, 0.07, 0.07)
    nol_aanko(R, R, w, 16, 1)  # tyre er gaa
    mat_chharo()
    aanka_shuru(GL_QUADS)
    N = 14
    for pash in (-1, 1):
        if (pash < 0 and loc_cam[0] >= -w / 2.0) or (pash > 0 and loc_cam[0] <= w / 2.0):
            continue  # ulto pasher mukh dekha jay na
        px = pash * (w / 2.0 + 0.05)
        for i in range(N):
            a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
            c0, s0, c1, s1 = math.cos(a0), math.sin(a0), math.cos(a1), math.sin(a1)
            rong_dao(0.10, 0.10, 0.11)  # tyre er pasher deyal
            bindu(px, R * 0.62 * c0, R * 0.62 * s0); bindu(px, R * c0, R * s0)
            bindu(px, R * c1, R * s1); bindu(px, R * 0.62 * c1, R * 0.62 * s1)
            rong_dao(0.72, 0.73, 0.76)  # rupali hub cap
            bindu(px, 0.0, 0.0); bindu(px, 0.0, 0.0)
            bindu(px, R * 0.62 * c1, R * 0.62 * s1); bindu(px, R * 0.62 * c0, R * 0.62 * s0)
        rong_dao(0.20, 0.20, 0.22)  # hub cap e duita kalo dag
        px2 = px + pash * 0.05
        for s in (-1, 1):
            cy, cz = s * R * 0.36, 0.0
            d = R * 0.11
            bindu(px2, cy - d, cz - d); bindu(px2, cy + d, cz - d); bindu(px2, cy + d, cz + d); bindu(px2, cy - d, cz + d)
    aanka_shesh()
    mat_chharo()
    box_shuru()


KACH = (0.20, 0.27, 0.34)  # gari r kach garo nilche


def car_aanko(rong):  # sedan Toyota r moto niche shorir
    for (cx, cy) in ((-21, -28), (21, -28), (-21, 28), (21, 28)):
        box(cx * 1.04, cy, 12, 2.6, 19, 10, (0.06, 0.06, 0.07))  # chaka r arch kalo
        gari_chaka(cx, cy, 8, 5, 16)
    gari_khol(46, [(-45, 16), (-43, 23), (-37, 25.5), (-25, 26), (18, 26), (36, 23.5), (43, 21), (45, 16)], 6, rong)
    gari_khol(40, [(-25, 26.2), (-16, 39), (7, 39.5), (19, 26.2)], 26, KACH)  # cabin kach
    box(0, -4.5, 39.8, 39.2, 22, 1.4, rong)  # chhad
    for s in (-1, 1):
        box(s * 20.1, -4, 32.5, 0.8, 3.2, 13, rong_gun(rong, 0.85))  # B pillar
        box(s * 23.08, -4, 16, 0.3, 0.9, 16, rong_gun(rong, 0.55))  # dorja r dag
        box(s * 23.08, 17, 22, 0.3, 4, 0.9, rong_gun(rong, 0.55))  # dorja r hatol
        box(s * 24.5, 17.5, 27.5, 3.5, 3, 2.6, rong_gun(rong, 0.9))  # aayna
    box(0, 45.2, 11, 46.5, 2.6, 6, (0.16, 0.16, 0.17))  # samner bumper
    box(0, -45.2, 11, 46.5, 2.6, 6, (0.16, 0.16, 0.17))  # pichoner bumper
    box(0, 45.4, 18, 18, 1.2, 4.5, (0.10, 0.10, 0.11))  # grill
    for s in (-1, 1):
        box(s * 15.5, 45.3, 18.5, 10, 1.2, 3.6, (1.0, 1.0, 0.85), True)  # headlight
        box(s * 16.5, -45.3, 19.5, 9, 1.2, 4, (0.92, 0.08, 0.08), True)  # tail light
    box(0, -45.9, 11.5, 12, 0.8, 4, (0.95, 0.95, 0.93))  # number plate


def cng_aanko():  # CNG sobuj auto rickshaw
    sobuj = (0.10, 0.52, 0.24)
    gari_chaka(-16, -18, 7, 4, 14)
    gari_chaka(16, -18, 7, 4, 14)
    gari_chaka(0, 25, 7, 4, 14)
    gari_khol(36, [(-32, 20), (-30, 27), (14, 27), (24, 24), (31, 17), (32, 10)], 6, sobuj)
    gari_khol(34, [(-30, 27.2), (-29, 50), (12, 50), (22, 27.2)], 27, (0.14, 0.16, 0.15))  # bhitor andhar
    gari_khol(35, [(-31, 50), (-30, 54), (11, 54), (13, 50)], 49.5, (0.10, 0.10, 0.10))  # kalo chhad
    box(0, 17, 38.5, 30, 0.8, 20, KACH)  # samner kach
    for s in (-1, 1):
        box(s * 17.3, -9, 38, 0.6, 30, 20, (0.30, 0.34, 0.32))  # lohar jali r dorja
        box(s * 17.3, -9, 38, 0.8, 1.2, 20, sobuj)
        box(s * 18.8, 18, 33, 3, 2.5, 2, (0.12, 0.12, 0.12))  # aayna
    box(0, 32.3, 15, 7, 1.2, 5, (1.0, 1.0, 0.85), True)  # headlight
    box(0, -32.4, 16, 12, 0.8, 5, (0.95, 0.95, 0.93))  # number plate
    for s in (-1, 1):
        box(s * 13, -32.3, 22, 5, 0.8, 3, (0.92, 0.08, 0.08), True)


def bus_khol(rong, uchu=76, jhalor=None):  # bus er shorir samne halka dhalu boro kach
    gari_khol(60, [(-105, 16), (-105, uchu - 4), (-102, uchu), (98, uchu), (103, uchu - 6), (105, uchu - 30), (105, 16)], 12, rong)
    box(0, 0, 12, 60.4, 206, 6, (0.12, 0.12, 0.13))  # kalo skirt


def bus_chaka():
    for (cx, cy) in ((-27, -70), (27, -70), (-27, 70), (27, 70)):
        box(cx * 1.12, cy, 17, 2.6, 30, 18, (0.05, 0.05, 0.06))  # arch
        gari_chaka(cx, cy, 13, 7, 26)


def bus_janala(z, uchu, rong_kach=KACH, shuru=-92, shesh=88, dorja=True):  # dui pashe alada alada janala majhe khuti
    n = 8
    l = (shesh - shuru) / n
    for s in (-1, 1):
        for i in range(n):
            cy = shuru + l * (i + 0.5)
            if dorja and s < 0 and i == n - 1:
                continue
            box(s * 30.15, cy, z, 0.5, l - 3.5, uchu, rong_kach)
    if dorja:
        box(-30.2, shesh - l / 2, z - uchu / 2 + 4 + (uchu + 26) / 2 - 13, 0.6, l - 4, uchu + 26, (0.16, 0.18, 0.20))


def bus_samne(uchu=76, board=(0.10, 0.10, 0.10)):
    box(0, 104.6, uchu - 24, 54, 1.0, 30, KACH)  # boro samner kach
    box(0, 104.8, uchu - 6, 44, 1.0, 6, board)  # route board
    box(0, 105.4, 18, 60, 2, 8, (0.16, 0.16, 0.17))  # bumper
    box(0, 105.3, 27, 24, 1.0, 6, (0.12, 0.12, 0.13))  # grill
    for s in (-1, 1):
        box(s * 21, 105.3, 27, 9, 1.2, 5, (1.0, 1.0, 0.85), True)  # headlight
        box(s * 31.5, 96, uchu - 22, 2, 3, 10, (0.12, 0.12, 0.12))  # aayna r danda
        box(s * 31.5, 99, uchu - 30, 2.5, 3, 7, (0.15, 0.15, 0.15))  # aayna
        box(s * 23, -105.3, 26, 7, 1.2, 9, (0.92, 0.08, 0.08), True)  # tail light
    box(0, -105.4, 18, 60, 2, 8, (0.16, 0.16, 0.17))  # pichoner bumper
    box(0, -105.4, uchu - 20, 50, 1.0, 20, KACH)  # pichoner kach


def truck_aanko():  # Bangladesh er rongin Tata truck
    for (cx, cy) in ((-28, 60), (28, 60), (-28, -38), (28, -38), (-28, -62), (28, -62)):
        box(cx * 1.1, cy, 19, 2.6, 26, 20, (0.05, 0.05, 0.06))
        gari_chaka(cx, cy, 13, 7, 26)
    cab = (0.12, 0.42, 0.62)
    gari_khol(58, [(36, 20), (36, 76), (40, 80), (78, 80), (84, 70), (85, 54), (86, 20)], 14, cab)  # cabin
    box(0, 85.6, 64, 50, 1.0, 16, KACH)  # samner kach
    box(0, 86.4, 36, 40, 1.0, 14, (0.14, 0.14, 0.15))  # grill
    box(0, 87, 20, 60, 3, 9, (0.85, 0.85, 0.82))  # chrome bumper
    for s in (-1, 1):
        box(s * 23, 86.4, 38, 8, 1.2, 6, (1.0, 1.0, 0.85), True)  # headlight
        box(s * 29.4, 60, 58, 0.5, 26, 16, KACH)  # pasher janala
        box(s * 33, 78, 60, 2.5, 3, 12, (0.12, 0.12, 0.12))  # aayna
    box(0, 0, 16, 56, 160, 6, (0.12, 0.12, 0.12))  # chassis
    body = (0.92, 0.55, 0.10)
    gari_khol(62, [(-85, 22), (-85, 72), (34, 72), (34, 22)], 20, body)  # kather body
    for (z, r) in ((30, (0.85, 0.12, 0.12)), (44, (0.98, 0.85, 0.15)), (58, (0.15, 0.40, 0.80))):
        for s in (-1, 1):
            box(s * 31.2, -25, z, 0.4, 116, 4, r)  # nokshar patti
        box(0, -85.3, z, 58, 0.4, 4, r)
    gari_khol(62, [(-85, 72), (-82, 84), (-60, 92), (10, 92), (30, 84), (34, 72)], 72, (0.80, 0.14, 0.12))  # tirpal
    box(0, -86, 40, 40, 0.6, 12, (0.98, 0.95, 0.80))  # SABDHAN pata
    for s in (-1, 1):
        box(s * 25, -85.6, 26, 6, 1.0, 5, (0.92, 0.08, 0.08), True)


def pickup_aanko(rong, police=False):  # pickup nicher shorir e samne hood
    for (cx, cy) in ((-22, -32), (22, -32), (-22, 32), (22, 32)):
        box(cx * 1.06, cy, 13, 2.6, 20, 12, (0.05, 0.05, 0.06))
        gari_chaka(cx, cy, 9, 5, 18)
    gari_khol(44, [(-50, 18), (-49, 30), (8, 30), (36, 30), (47, 27), (50, 20)], 8, rong)
    cab0 = -6 if police else 8
    gari_khol(42, [(cab0, 30.2), (cab0 + 2, 52), (26, 52.5), (36, 30.2)], 30, KACH)  # cabin kach
    box(0, (cab0 + 2 + 26) / 2, 52.8, 41.4, 26 - cab0 - 2, 1.5, rong)  # chhad
    for s in (-1, 1):
        box(s * 21.1, 16, 41, 0.8, 3, 21, rong_gun(rong, 0.85))  # pillar
        if police:
            box(s * 21.1, 2, 41, 0.8, 3, 21, rong_gun(rong, 0.85))
        box(s * 23.5, 33, 34, 3, 3, 2.5, rong_gun(rong, 0.9))  # aayna
    dala_shesh = cab0 - 2
    box(0, (-48 + dala_shesh) / 2, 30.3, 39, dala_shesh + 48, 0.8, (0.14, 0.14, 0.15))  # dala r bhitor andhar
    box(0, 50.3, 16, 45, 2, 6, (0.16, 0.16, 0.17))  # bumper
    box(0, 50.4, 24, 18, 1.0, 5, (0.10, 0.10, 0.11))  # grill
    box(0, -50.3, 16, 45, 2, 6, (0.16, 0.16, 0.17))
    for s in (-1, 1):
        box(s * 15, 50.3, 24.5, 9, 1.2, 4, (1.0, 1.0, 0.85), True)
        box(s * 18, -50.3, 25, 6, 1.0, 6, (0.95, 0.15, 0.10), True)
    return dala_shesh


def bike_aanko(rong):  # motorcycle patla gol chaka spoke
    gol_chaka(0, -15, 8, 2.5, 16)
    gol_chaka(0, 15, 8, 2.5, 16)
    box(0, 0, 12, 4, 26, 4, (0.20, 0.20, 0.22))  # frame
    box(0, 5, 22, 9, 12, 8, rong)  # tank
    box(0, -7, 22, 8, 14, 4, (0.08, 0.08, 0.09))  # seat
    box(3.5, -12, 11, 2.5, 14, 2.5, (0.70, 0.70, 0.72))  # silencer
    box(0, 14, 20, 2, 2, 16, (0.55, 0.55, 0.58))  # samner fork
    box(0, 13, 29, 16, 2, 2, (0.15, 0.15, 0.15))  # handle
    box(0, 16, 24, 4, 1.2, 4, (1.0, 1.0, 0.85), True)  # headlight
    box(0, -3, 34, 11, 8, 16, (0.25, 0.30, 0.55))  # chalok er jama
    box(0, 4, 34, 10, 10, 3, (0.25, 0.30, 0.55))  # hat handle er dike
    for s in (-1, 1):
        box(s * 5, 1, 22, 3.5, 12, 3.5, (0.20, 0.22, 0.30))  # pa
    box(0, -2, 47, 10, 10, 10, (0.85, 0.15, 0.15))  # helmet
    box(0, 2.8, 47, 8, 1, 4, (0.10, 0.10, 0.12))  # visor


def bus_lekha(text, cy, z, px, rong=(0.97, 0.97, 0.95)):  # bus er dui pashe lekha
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
    traffic_cholo = y if t["goti"] >= 0 else -y  # nijer samner dike koto dur elo
    if level == 1:
        k1 = rasta_kendro(y - 10)
        k2 = rasta_kendro(y + 10)
        kon = -math.degrees(math.atan2(k2 - k1, 20))
    else:
        kon = 0.0
    if t["goti"] < 0:
        kon += 180
    pv = t.get("pash_v", 0.0)  # lane bodlanor somoy gari nak ghuriye sore
    if abs(pv) > 1:
        bak = math.degrees(math.atan2(pv, max(abs(t.get("ekhon", t["goti"])), 40.0)))
        mx = 8.0 if t["dhoron"] in ("bus", "truck") else 15.0  # boro gari kom ghore araari dekhay na
        kon -= max(-mx, min(mx, bak)) * (1 if t["goti"] >= 0 else -1)
    rong = t["rong"]
    bostu_y = y  # dhuli te asol y lagbe local y na
    if t.get("ramp_kon") is not None:
        kon = t["ramp_kon"]  # U loop er ramp er bak dhore mukh
    mat_dhoro()
    bz, bhel = traffic_bump(t)
    sorao(x, y, t.get("z", 0.0) + bz)
    ghorao(kon, 0, 0, 1)
    if bhel:
        ghorao(bhel, 1, 0, 0)  # speed breaker e nak upore niche
    if t.get("ramp_hel"):
        ghorao(t["ramp_hel"], 1, 0, 0)  # dhal e nak niche
    if t.get("bhanga"):
        ghorao(t["bh_kon"], 0, 0, 1)
        ghorao(t["bh_hel"], 0, 1, 0)
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    if t["dhoron"] == "bus" and "rup" not in t:
        t["rup"] = random.choice(["sadharon", "sadharon", "dotola", "pink"]) if level >= 3 else "sadharon"  # shohore BRTC r lal dotola bus ar
        if random.random() < (0.5 if level in (7, 8) else (0.12 if level >= 3 else 0.0)):  # BRAC University r chhatro bus
            t["rup"] = "brac"
            t["rong"] = rong = (0.90, 0.91, 0.92)
        if t["rup"] == "dotola":
            t["rong"] = rong = (0.78, 0.08, 0.08)
        elif t["rup"] == "pink":
            t["rong"] = rong = (0.93, 0.42, 0.66)
    if y - gari_y > 750:
        uchu = {"bus": 80, "truck": 80, "car": 34, "cng": 46, "bike": 40, "auto": 55, "pickup": 50}.get(t["dhoron"], 60)  # dure shudhu ekta rongin box
        if t.get("rup") == "dotola":
            uchu = 150
        box(0, 0, uchu / 2, chora, lomba, uchu, rong)
        mat_chharo()
        bostu_y = None
        return
    quad_aanko(-chora / 2 + 3, -lomba / 2, chora / 2 + 8, lomba / 2, 1.7,  # matite chhaya
               rong_gun(GRAM_MATI if level == 1 else PITCH_RONG, 0.6))
    if raat() and y - gari_y < 700 and not t.get("bhanga"):
        tr = DIN_RONG[2]  # raate samner headlight rastay holdete alo
        dd = dhuli(PITCH_RONG, y)
        kinar = (dd[0] * tr[0], dd[1] * tr[1], dd[2] * tr[2])
        zz = 1.08 + (id(t) // 16 % 5) * 0.02  # rastar dag er niche, kichu dheke fele na
        f = lomba / 2
        aanka_shuru(GL_QUADS)
        alo_abha(lambda dd, w: (w, f + 2 + dd, zz), 120, chora / 2 + 4, chora / 2 + 26,
                 kinar, (0.20, 0.17, 0.07), 3)
        aanka_shesh()
    d = t["dhoron"]
    if d == "auto":
        boro_koro(0.68, 0.68, 0.68)  # amar rickshaw er soman
    box_shuru()
    if d == "auto":
        gol_chaka(-22, -24, 11, 2.5, 22)  # battery rickshaw easy bike
        gol_chaka(22, -24, 11, 2.5, 22)
        gol_chaka(0, 34, 11, 2.5, 22)
        box(0, -8, 5, 40, 70, 5, (0.15, 0.15, 0.17))  # chassis
        box(0, -18, 24, 44, 44, 30, rong)  # jatri r box rongin
        box(-22.5, -18, 24, 1, 36, 18, (0.85, 0.15, 0.15))
        box(22.5, -18, 24, 1, 36, 18, (0.85, 0.15, 0.15))
        box(0, -10, 42, 40, 22, 5, (0.25, 0.45, 0.85))  # nil seat
        if "manush" not in t:
            t["manush"] = (random.choice([(0.95, 0.95, 0.90), (0.30, 0.45, 0.75), (0.80, 0.35, 0.25), (0.35, 0.60, 0.40)]),  # chalok er jama r rong ar pichone koy jon
                           random.choice([(0.20, 0.55, 0.30), (0.25, 0.30, 0.60), (0.45, 0.30, 0.20)]),
                           random.choice([0, 1, 1, 2]))
        jama, lungi, n_jatri = t["manush"]
        box(0, 22, 38, 14, 10, 18, jama)  # chalok er jama
        box(0, 22, 25, 14, 10, 8, lungi)  # lungi
        box(0, 22, 52, 10, 10, 10, (0.55, 0.36, 0.22))  # matha
        box(0, 21, 58, 11, 11, 3, (0.08, 0.06, 0.05))  # kalo chul
        box(0, 22, 46, 12, 11, 3, (0.85, 0.30, 0.25))  # golay gamchha
        for sx in (-9, 9):
            box(sx, 28, 42, 3, 12, 3, jama)  # hat handle e
        box(0, 32, 44, 26, 3, 3, (0.15, 0.15, 0.15))  # handle
        for k in range(n_jatri):
            jx = -10 if n_jatri == 2 and k == 0 else (10 if n_jatri == 2 else 0)
            box(jx, -12, 52, 12, 10, 16, ((0.70, 0.25, 0.45), (0.90, 0.75, 0.30))[k])  # jatri r jama
            box(jx, -12, 64, 8, 8, 8, (0.55, 0.38, 0.25))  # jatri r matha
        for sx in (-21, 21):
            box(sx, -38, 52, 2.5, 2.5, 40, (0.2, 0.2, 0.22))  # chader khuti
            box(sx, 28, 50, 2.5, 2.5, 46, (0.2, 0.2, 0.22))
        box(0, 30, 67, 36, 1, 8, (0.70, 0.88, 0.95))  # samner kach
        box(0, -6, 74, 50, 70, 4, (0.85, 0.10, 0.12))  # lal chad
        jole = int(time.time() * 5 + t["y"]) % 2
        box(0, 40, 30, 10, 2, 8, (1.0, 1.0, 0.75) if jole else (0.75, 0.75, 0.55), True)  # headlight
        box(-14, 34, 70, 6, 2, 4, (1.0, 0.2, 0.2) if jole else (0.2, 1.0, 0.3), True)  # LED
        box(14, 34, 70, 6, 2, 4, (0.2, 0.5, 1.0) if jole else (1.0, 0.9, 0.1), True)
    elif d == "rickshaw":
        gol_chaka(-13, -18, 9, 2, 18)  # cycle rickshaw
        gol_chaka(13, -18, 9, 2, 18)
        gol_chaka(0, 26, 9, 2, 18)
        box(0, -16, 22, 28, 22, 8, rong)  # seat er box
        box(0, -12, 30, 26, 14, 4, (0.85, 0.12, 0.40))  # gadi
        box(0, -24, 48, 30, 4, 36, (0.10, 0.10, 0.12))  # hood pichone
        box(0, -16, 66, 30, 18, 3, (0.10, 0.10, 0.12))  # hood er chad
        box(0, -27, 40, 24, 1, 18, (0.95, 0.80, 0.15))  # hood e rongin chhobi
        box(0, 8, 14, 4, 40, 3, (0.40, 0.40, 0.42))  # frame
        box(0, 22, 40, 10, 8, 14, (0.95, 0.95, 0.90))  # chalok er shorir
        box(0, 22, 30, 10, 8, 8, (0.20, 0.30, 0.65))  # lungi
        box(0, 22, 52, 8, 8, 8, (0.55, 0.36, 0.22))  # matha
        box(0, 30, 36, 20, 2, 2, (0.15, 0.15, 0.15))  # handle
    elif d == "van":
        gol_chaka(-15, -20, 9, 2, 18)
        gol_chaka(15, -20, 9, 2, 18)
        gol_chaka(0, 30, 9, 2, 18)
        box(0, -12, 20, 34, 50, 3, (0.55, 0.40, 0.25))  # kather pata tan
        box(-8, -18, 30, 14, 20, 16, (0.85, 0.80, 0.70))  # bosta
        box(8, -6, 28, 12, 16, 12, (0.30, 0.55, 0.25))  # sobji r jhuri
        box(0, 26, 40, 10, 8, 14, (0.90, 0.85, 0.80))
        box(0, 26, 52, 8, 8, 8, (0.55, 0.36, 0.22))
    elif d == "cng":
        cng_aanko()
    elif d == "car":
        car_aanko(rong)
    elif d == "bus" and t.get("rup") == "dotola":
        bus_chaka()  # BRTC dotola lal
        bus_khol(rong, 146)
        bus_janala(56, 20)
        bus_janala(118, 22, dorja=False)
        box(0, 0, 92, 60.6, 208, 5, (0.96, 0.96, 0.94))  # sada dag
        box(0, 104.6, 120, 52, 1.0, 22, KACH)  # uporer samner kach
        bus_samne(76)
        if y - gari_y < 500:
            bus_lekha("BRTC", -20, 72, 1.6)
    elif d == "bus" and t.get("rup") == "brac":
        nil = (0.12, 0.16, 0.42)  # BRAC University chhatro bus
        bus_chaka()
        bus_khol(rong, 74)
        bus_janala(58, 18, (0.16, 0.19, 0.24))
        box(0, 0, 18, 60.5, 200, 4, nil)  # nicher nil dag
        bus_samne(74, nil)
        box(0, -105.5, 40, 40, 0.8, 8, nil)  # pichone nil plate
        if y - gari_y < 500:
            bus_lekha("BRAC UNIVERSITY", -4, 27, 1.15, nil)
    elif d == "bus" and t.get("rup") == "pink":
        bus_chaka()  # BRTC mohila bus
        bus_khol(rong, 76)
        bus_janala(56, 18, (0.25, 0.30, 0.40))
        box(0, 0, 42, 60.6, 206, 4, (0.97, 0.97, 0.97))  # sada dag
        bus_samne(76)
        if y - gari_y < 500:
            bus_lekha("MOHILA BUS", -10, 28, 1.4)
    elif d == "bus":
        bus_chaka()
        bus_khol(rong, 76)
        bus_janala(56, 18)
        box(0, 0, 40, 60.6, 206, 3, rong_gun(rong, 0.7))  # gaa er dag
        bus_samne(76)
    elif d == "truck":
        truck_aanko()
    elif d == "pickup" and t.get("rup") == "police":
        nil = rong  # DMP police double cab pickup
        pickup_aanko(nil, True)
        for sx in (-1, 1):
            box(sx * 22.15, 6, 24, 0.4, 84, 3.5, (0.95, 0.95, 0.95))  # sada patti dui pashe
        box(0, 11, 54.5, 30, 8, 2.5, (0.15, 0.15, 0.17))  # batti r bar er base
        for (i, (px, py)) in enumerate(((-11, -16), (11, -24), (-9, -38))):
            box(px, py, 36, 12, 10, 12, (0.40, 0.42, 0.44))  # iron grey shirt boshe
            box(px, py, 46, 8, 8, 8, (0.70, 0.50, 0.36))  # matha
            box(px, py, 51.5, 9, 9, 3, (0.10, 0.10, 0.12))  # kalo cap
        if y - gari_y < 600:
            lekha_3d("POLICE", 0, -50.9, 31, 0.55, (1.0, 1.0, 1.0))
        box_shesh()
        ph = (time.time() + (id(t) % 97) * 0.13) % 6.0  # lal nil batti majhe majhe 6 s er 2.5 s
        jole = ph < 2.5
        jh = int(time.time() * 6) % 2 == 0
        l_c = (1.0, 0.08, 0.06) if (jole and jh) else (0.35, 0.05, 0.05)
        n_c = (0.10, 0.30, 1.0) if (jole and not jh) else (0.05, 0.08, 0.32)
        jola_box(-8, 11, 57.5, 14, 6, 4, l_c)
        jola_box(8, 11, 57.5, 14, 6, 4, n_c)
        box_shuru()
    elif d == "pickup":
        pickup_aanko(rong)  # pickup samne cabin
        box(-8, -24, 37, 18, 26, 13, (0.62, 0.50, 0.30))  # bosta
        box(9, -32, 35, 16, 20, 10, (0.55, 0.45, 0.28))
    elif d == "bike":
        bike_aanko(rong)
    box_shesh()
    mat_chharo()
    bostu_y = None

ambulance = None
amb_ghori = [40.0]
AMB_GOTI = 200.0  # onno garir motoi goti car 90 200


AMB_ADH_C, AMB_ADH_L = 26.0, 57.0  # ambulance er ordhek chora lomba


def amb_chaarkona(a):
    return chaarkona(a["x"], a["y"] + 1.0, AMB_ADH_C, AMB_ADH_L, a.get("bh_kon", 0.0))


def amb_dhakka_dekho(a):  # amar rickshaw ambulance er gaye lagle
    global khoti, kapuni_baki, gari_goti
    if ure_ache():
        return False
    bhed = chaarkona_bhed(amar_chaarkona(), amb_chaarkona(a))
    if bhed is None:
        return False
    if auto_chalano:
        amar_thelo(bhed, 1.5)  # cheat ambulance o bhange na
        return False
    a["bhanga"] = True
    a["goti"] = 0.0
    a["somoy_bh"] = 0.0
    a["bh_kon"] = 0.0
    a["bh_kon_lokkho"] = random.uniform(10, 20) * (1 if gari_x > a["x"] else -1)
    dx, dy = a["x"] - gari_x, a["y"] - gari_y
    l = math.hypot(dx, dy) or 1.0
    jor = min(160.0, 50.0 + abs(gari_goti) * 0.3 + a.get("goti", 0) * 0.2)
    a["bh_vx"], a["bh_vy"] = dx / l * jor, dy / l * jor
    amar_thelo(bhed, 4.0)
    gari_goti *= 0.25
    dhakka_khelo(15, "Ambulance-e dhakka! Rogi-r jibon jhunkite", 500)
    return True


def amb_bhanga_update(a, dt):  # bhanga ambulance
    global ambulance
    a["somoy_bh"] = a.get("somoy_bh", 0.0) + dt
    a["bh_kon"] += (a["bh_kon_lokkho"] - a["bh_kon"]) * min(1.0, 6.0 * dt)
    vx, vy = a.get("bh_vx", 0.0), a.get("bh_vy", 0.0)
    if abs(vx) + abs(vy) > 2:
        nx, ny = a["x"] + vx * dt, a["y"] + vy * dt
        if -HALF + AMB_ADH_C < nx < -DIVIDER - AMB_ADH_C and not any(
                nx + AMB_ADH_C > oa and nx - AMB_ADH_C < ob and ny + AMB_ADH_L > y1 and ny - AMB_ADH_L < y2
                for (y1, y2, oa, ob, _) in bondho_jayga()):
            a["x"], a["y"] = nx, ny
            f = math.exp(-4.5 * dt)
            a["bh_vx"], a["bh_vy"] = vx * f, vy * f
        else:
            a["bh_vx"] = a["bh_vy"] = 0.0
    bhed = None if ure_ache() else chaarkona_bhed(amar_chaarkona(), amb_chaarkona(a))
    if bhed is not None:
        amar_thelo(bhed, 1.0)  # shokto badha bhitor diye jawa jay na
    if a["y"] < gari_y - 1500 or a["y"] > gari_y + 2000:
        ambulance = None


def amb_badha(t):  # traffic er samne nijer lane e bhanga
    a = ambulance
    if a is None or not a.get("bhanga"):
        return 0
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    if abs(a["x"] - traffic_x(t)) > chora / 2 + AMB_ADH_C + 4:
        return 0
    dik = 1.0 if t["goti"] >= 0 else -1.0
    fak = (a["y"] - t["y"]) * dik - lomba / 2 - AMB_ADH_L
    if fak < -lomba or fak > 220:
        return 0
    return 2 if fak < 40 else 1


def ambulance_update(dt):
    global ambulance, taka, aj_aay, khoti
    if level < 3 or (level == 9 and random.random() < 0.5 * dt) or obostha != "khela" or ure_ache():
        return
    if ambulance is None:
        amb_ghori[0] -= dt
        if amb_ghori[0] <= 0 and gari_y < GATE_Y - 1400 and gari_y > 400:
            amb_ghori[0] = random.uniform(55.0, 90.0) * (2.0 if level == 9 else 1.0)
            ax = max(-HALF + 40, min(-DIVIDER - 40, gari_x))
            ay = gari_y - 450
            if any(ax + 24 > oa and ax - 24 < ob and ay + 120 > y1 and ay - 40 < y2  # rastar kaj chhera tar er bhitore
                   for (y1, y2, oa, ob, _) in bondho_jayga()):
                amb_ghori[0] = 3.0
                return
            ambulance = {"x": ax, "y": ay, "goti": AMB_GOTI, "atke": 0.0, "bola": False, "hishab": False}
        return
    a = ambulance
    if a.get("bhanga"):
        amb_bhanga_update(a, dt)
        return
    if amb_dhakka_dekho(a):
        return
    lokkho = AMB_GOTI
    samne = []  # samne amar rickshaw eki lane e ba onno
    if abs(gari_x - a["x"]) < GARI_ADH_CHORA + 24 and gari_y > a["y"] + AMB_ADH_L:  # ambulance o amake kokhono pichon theke
        samne.append((gari_y, max(0.0, gari_goti), True))
    for t in traffic:
        if t["goti"] > 0 and abs(traffic_x(t) - a["x"]) < 46 and t["y"] > a["y"] and not t.get("bhanga"):
            samne.append((t["y"], t.get("ekhon", t["goti"]), False))
    for (y1, y2, oa, ob, _) in bondho_jayga():  # rastar kaj chhera tar michil
        dur = y1 - (a["y"] + 30)
        if -60 < dur < 360 and a["x"] + 22 > oa and a["x"] - 22 < ob:
            nx = ob + 40 if ob + 40 < -DIVIDER - 20 else oa - 40
            if -HALF + 20 < nx < -DIVIDER - 20:
                a["sore_x"] = nx
            elif dur > 0:
                samne.append((y1 - 10 + 30, 0.0, False))
    if samne:
        ny, ng, ami = min(samne)
        if ny - a["y"] < 170:
            lokkho = min(lokkho, ng)
            a["goti"] = min(a["goti"], ng + max(0.0, ny - a["y"] - 120) * 2.0)
            a["y"] = min(a["y"], max(a["y"] - 3.0, ny - (AMB_ADH_L + 36)))  # samner gari r gaye uthe na
            if ami:
                a["atke"] += dt
    if a["atke"] >= 1.2 and a.get("sore_x") is None:
        for nx in ((a["x"] + 90, a["x"] - 90) if a["x"] < -HALF / 2 else (a["x"] - 90, a["x"] + 90)):  # amar pichone beshikkhon dariye thake na
            if not (-HALF + 22 < nx < -DIVIDER - 22):
                continue
            if any(t["goti"] > 0 and abs(traffic_x(t) - nx) < 50 and -260 < t["y"] - a["y"] < 260 for t in traffic):
                continue
            a["sore_x"] = nx
            a["ferot_x"] = a["x"]
            break
    if a.get("ferot_x") is not None and a["y"] > gari_y + 220 and abs(a["x"] - a.get("sore_x", a["x"])) < 1:
        a["sore_x"] = a.pop("ferot_x")  # pash katar por nijer lane e ferot
    if a["atke"] >= 3.0 and not a.get("shasti"):
        a["shasti"] = True  # 3 s atke rakhle
        if not auto_chalano:
            khoti += 100
            khobor_dao("Ambulance atke rekhechilen! Jatiyo khoti +100", 2.2)
        if a.get("sore_x") is None:
            a["sore_x"] = a["x"] + (90 if a["x"] < -HALF / 2 else -90)
    if a.get("sore_x") is not None:
        baki_x = a["sore_x"] - a["x"]  # mosrin lane bodol
        v = min(75.0, 25.0 + abs(baki_x) * 1.2)
        nx = a["x"] + max(-v * dt, min(v * dt, baki_x))
        amar_gaye = not ure_ache() and chaarkona_bhed(amar_chaarkona(), chaarkona(nx, a["y"] + 1.0, AMB_ADH_C + 2, AMB_ADH_L + 2, 0.0))
        if not amar_gaye and not any(nx + 20 > oa and nx - 20 < ob and a["y"] + 32 > y1 and a["y"] - 32 < y2
                   for (y1, y2, oa, ob, _) in bondho_jayga()):
            a["x"] = nx  # pash e sorte giye o kaj er bhitore dhoke
    a["goti"] += (lokkho - a["goti"]) * min(1.0, 3.0 * dt)
    notun_y = a["y"] + a["goti"] * dt
    if not ure_ache() and chaarkona_bhed(amar_chaarkona(), chaarkona(a["x"], notun_y + 1.0, AMB_ADH_C + 2, AMB_ADH_L + 2, 0.0)):
        notun_y = a["y"]  # ambulance o amar gaye nije uthe na
        a["goti"] = min(a["goti"], max(0.0, gari_goti))
    for (y1, y2, oa, ob, _) in bondho_jayga():
        if a["x"] + 20 > oa and a["x"] - 20 < ob and notun_y + 32 > y1 and a["y"] - 32 < y2:
            notun_y = min(notun_y, y1 - 33)  # kaj er bhitor diye jay na
            a["goti"] = 0.0
    a["y"] = notun_y
    if not a["bola"] and 0 < gari_y - a["y"] < 520:
        a["bola"] = True
        khobor_dao("AMBULANCE ASHCHE! Dane-baame sore jayga din", 2.8)
    if not a["hishab"] and a["y"] > gari_y + 40:
        a["hishab"] = True
        if not a.get("shasti"):
            taka += 20
            aj_aay += 20
            khobor_dao("BHALO KAJ! Ambulance-ke jayga dilen  +20 taka", 2.2)
    if a["y"] > gari_y + 1600 or a["y"] > GATE_Y - 100 or a["y"] < gari_y - 1500:
        ambulance = None  # ami onek egiye gele pichone hariye jay


def ambulance_aanko():
    global bostu_y
    a = ambulance
    if a is None or not dekha_jay(a["y"], 1900, 700):
        return
    x, y = a["x"], a["y"]
    if raat():
        tr = DIN_RONG[2]
        dd = dhuli(PITCH_RONG, y)
        kinar = (dd[0] * tr[0], dd[1] * tr[1], dd[2] * tr[2])
        aanka_shuru(GL_QUADS)
        alo_abha(lambda d0, w: (x + w, y + 60 + d0, 1.16), 130, 30, 52, kinar, (0.20, 0.17, 0.07), 3)
        aanka_shesh()
    bostu_y = y
    sada = (0.96, 0.96, 0.94)
    lal = (0.88, 0.10, 0.10)
    bhanga = a.get("bhanga", False)
    if bhanga:
        sada = (0.72, 0.72, 0.70)  # dhulo makha, chot khawa
        mat_dhoro()
        sorao(x, y, 0)
        ghorao(a.get("bh_kon", 0.0), 0, 0, 1)  # dhakkay beke gese
        ghorao(4.0 * (1 if a.get("bh_kon", 0) > 0 else -1), 0, 1, 0)
        sorao(-x, -y, 0)
    box_shuru()
    global traffic_cholo
    traffic_cholo = y  # chaka ghorar jonno koto dur elo
    for (wx, wy) in ((-24, -34), (24, -34), (-24, 34), (24, 34)):
        gari_chaka(x + wx, y + wy, 9, 6, 18)  # gol chaka
    box(x, y - 10, 40, 52, 90, 52, sada)  # pichoner boro box
    box(x, y + 45, 30, 50, 24, 34, sada)  # samner nak
    box(x, y + 40, 52, 48, 12, 20, (0.18, 0.24, 0.30))  # samner kach
    box(x, y - 10, 30, 52.6, 90.6, 7, lal)  # lal patti
    box(x, y - 55.6, 50, 6, 1, 18, lal); box(x, y - 55.6, 50, 18, 1, 6, lal)  # pichone lal cross
    for sx in (-26.6, 26.6):
        box(x + sx, y - 10, 52, 1, 18, 6, lal); box(x + sx, y - 10, 52, 1, 6, 18, lal)  # pashe cross
    box(x, y + 22, 68, 40, 10, 3, (0.20, 0.20, 0.22))  # batti r base
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d("AMBULANCE", x, y - 56.2, 31, 0.75, (0.88, 0.10, 0.10))
    aanka_shesh()
    if bhanga:
        box_shuru()  # siren bondho, samne theke dhoa uthe
        box(x, y + 57.2, 30, 30, 1.0, 14, (0.25, 0.25, 0.27))
        box(x + 12, y + 41, 64.5, 10, 8, 2, (0.30, 0.05, 0.05))
        box(x - 12, y + 41, 64.5, 10, 8, 2, (0.05, 0.08, 0.25))
        tt = a.get("somoy_bh", 0.0)
        for k in range(5):
            f = ((tt * 0.6 + k * 0.2) % 1.0)
            r = 0.55 + 0.25 * f
            sz = 8 + 16 * f
            box(x + math.sin(k * 2.3 + tt) * 6, y + 50 - f * 10, 50 + f * 60, sz, sz, sz * 0.8, (r, r, r))
        box_shesh()
        mat_chharo()
        bostu_y = None
        return
    jhilik = int(time.time() * 6) % 2 == 0  # chhade lal nil batti palakrome jole
    lal_c = (1.0, 0.08, 0.06) if jhilik else (0.30, 0.04, 0.04)
    nil_c = (0.10, 0.30, 1.0) if not jhilik else (0.04, 0.08, 0.30)
    raat_e = kal() == 2
    for (bx, c) in ((-11, lal_c), (11, nil_c)):
        if raat_e and c[0] + c[2] > 1.0:
            jola_box(x + bx, y + 22, 74, 20, 14, 10, tuple(k * 0.55 for k in c))
        jola_box(x + bx, y + 22, 73, 16, 9, 7, c)
    bostu_y = None


def traffic_aanko():
    if obostha == "shuru":
        return
    for t in traffic:
        if dekha_jay(t["y"], 1900, 350):
            nich = j_niche(traffic_x(t), t["y"])
            if nich < 0 or (level == 9 and J_SHURU - 40 < t["y"] < J_SHESH + 40):
                mat_dhoro()
                sorao(0, 0, nich)  # 300 Feet er underpass e neme jay
                hel = rastar_hel(traffic_x(t), t["y"], 0.0, TRAFFIC_MAP[t["dhoron"]][1] * 0.4)
                if abs(hel) > 0.1 and "ramp_s" not in t:
                    tx, ty = traffic_x(t), t["y"]
                    sorao(tx, ty, 0)
                    ghorao(hel, 1, 0, 0)  # dhal er sathe gari o hele
                    sorao(-tx, -ty, 0)
                traffic_ek_aanko(t)
                mat_chharo()
                continue
            traffic_ek_aanko(t)
            if t.get("bhanga") and t["y"] - gari_y < 900:
                bhanga_aanko(t, traffic_x(t), t["y"])


uloop_jan_somoy = 0.0  # U loop theke porer battery rickshaw


def uloop_jan_update(dt):  # Badda U loop ghure asha battery rickshaw
    global uloop_jan_somoy
    uloop_jan_somoy -= dt
    if uloop_jan_somoy > 0:
        return
    if gari_y < U_SHURU - 900:
        return  # BRAC er kache ekhono keu namche na
    if sum(1 for t in traffic if "ramp_s" in t or "u_opekkha" in t) >= 4:
        return
    uloop_jan_somoy = random.uniform(2.5, 4.5)
    seema = gari_y + 2050
    i = len(U_POTH) - 1
    while i > 0 and U_POTH[i][1] > seema:
        i -= 1
    if U_POTH[i][1] - gari_y < DEKHA + 60:
        return  # loop er matha chokher samne
    t = traffic_notun()
    t.update(dhoron="auto", goti=-95.0, ramp_s=U_POTH_S[i], sotorko=False)
    uloop_jan_chalao(t, 0.0)
    traffic.append(t)


def uloop_jan_chalao(t, dt):
    if gari_y < U_SHURU - 250 and t["ramp_s"] - 95.0 * dt < 260.0 + 45.0 * t.get("ram_k", 0):
        if "ram_k" not in t:  # ami ekhono BRAC er dike
            t["ram_k"] = sum(1 for o in traffic if "ram_k" in o)
        t["ekhon"] = 0.0
        return
    t["ramp_s"] -= 95.0 * dt
    if t["ramp_s"] <= 0:
        del t["ramp_s"]  # matite namlam ebar sadharon ulta gari
        t["z"], t["ramp_kon"], t["ramp_hel"] = 0.0, None, 0.0
        t["lane"] = -U_BAHU
        n_lane = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
        t["lokkho"] = -(DIVIDER + (HALF - DIVIDER) * 0.5 / n_lane)
        t["y"] = U_SHURU
        t["goti"] = -random.uniform(85, 115)
        if gari_y < U_SHURU - 250:
            t["u_opekkha"] = True  # ami ekhono BRAC gate er dike
            t["y"] = U_SHURU - 40 * sum(1 for o in traffic if "u_opekkha" in o)
            t["ekhon"] = 0.0
        return
    x, y, z, kon, hel = uloop_bindu(t["ramp_s"])
    t["lane"] = t["lokkho"] = x
    t["y"], t["z"], t["ramp_kon"], t["ramp_hel"] = y, z, kon, hel
    t["ekhon"] = t["goti"]


SB_GARI = {"bus": (45.0, 280.0, 2.6, 2.2, 1.5, 1.5), "truck": (45.0, 280.0, 2.6, 2.2, 1.5, 1.5),  # onno gari o speed breaker mane
           "pickup": (55.0, 220.0, 1.7, 2.0, 2.4, 1.0), "car": (60.0, 200.0, 1.4, 1.8, 2.8, 0.9),
           "van": (50.0, 180.0, 1.2, 1.6, 3.0, 0.8), "cng": (50.0, 180.0, 1.1, 1.6, 3.2, 0.8),
           "auto": (48.0, 180.0, 1.1, 1.6, 3.2, 0.8), "rickshaw": (45.0, 160.0, 1.0, 1.5, 3.4, 0.7),
           "bike": (55.0, 160.0, 0.8, 1.4, 3.6, 0.6)}


def traffic_breaker_gun(t, goti):  # gari r samne niche breaker thakle gotir
    if goti == 0 or t.get("bhanga") or "ramp_s" in t:
        return 1.0
    gulo = speed_breaker_gulo()
    if not gulo:
        return 1.0
    sb_goti, age, _, _, _, _ = SB_GARI.get(t["dhoron"], SB_GARI["car"])
    lomba = TRAFFIC_MAP[t["dhoron"]][1]
    dik = 1 if goti > 0 else -1
    gun = 1.0
    for by in gulo:
        d = (by - t["y"]) * dik - lomba / 2  # samner bumper theke breaker koto samne
        if d < -lomba - SB_ADH - 6 or d > age:
            continue  # onek pichone paar ba onek samne
        cap = min(1.0, sb_goti / max(1.0, abs(goti)))
        if d > 25:
            k = (d - 25) / (age - 25)  # dur theke kache 1 tarpor cap
            cap = cap + (1.0 - cap) * k * k
        gun = min(gun, cap)
    return gun


def traffic_breaker_dhakka(t, ager_y, dt):  # samner pichoner chaka breaker e uthlei
    if "sb_t" in t:
        t["sb_t"] += dt
    if t.get("bhanga") or "ramp_s" in t or ager_y == t["y"]:
        return
    lomba = TRAFFIC_MAP[t["dhoron"]][1]
    dik = 1 if t["y"] > ager_y else -1
    for by in speed_breaker_gulo():
        for ax in (0.36, -0.36):  # samner chaka, pichoner chaka
            a0 = ager_y + dik * ax * lomba
            a1 = t["y"] + dik * ax * lomba
            if (a0 < by <= a1) or (a1 <= by < a0):
                t["sb_t"] = 0.0
                t["sb_jor"] = 0.6 + 0.4 * min(1.0, abs(t["y"] - ager_y) / max(dt, 1e-3) / 60.0)
                t["sb_ax"] = 1 if ax > 0 else -1


def traffic_bump(t):  # z, nak er kat
    if "sb_t" not in t and not speed_breaker_gulo():
        return 0.0, 0.0
    lomba = TRAFFIC_MAP[t["dhoron"]][1]
    adh = lomba * 0.36
    dik = 1 if t["goti"] >= 0 else -1
    hs = breaker_uchu(t["y"] + dik * adh)  # samner chaka r nicher uchchota
    hp = breaker_uchu(t["y"] - dik * adh)  # pichoner chaka
    z = (hs + hp) / 2
    hel = math.degrees(math.atan2(hs - hp, 2 * adh))
    st = t.get("sb_t")
    if st is not None:
        _, _, uchu, kat, hz, somoy = SB_GARI.get(t["dhoron"], SB_GARI["car"])
        if st < somoy:
            f = st / somoy
            kome = (1.0 - f) * (1.0 - f) * t.get("sb_jor", 1.0)
            dola = math.sin(2 * math.pi * hz * st)
            z += uchu * kome * abs(dola)
            hel += kat * kome * math.cos(2 * math.pi * hz * st) * t.get("sb_ax", 1)
        else:
            del t["sb_t"]
    return z, hel

# FEATURE 5 Shuvo Traffic Signal, Police Chase, and Battery Wire Cut

SIGNAL_SABUJ, SIGNAL_HOLUD, SIGNAL_LAL = 6.0, 1.5, 5.0  # Shohorer level e 2 ar rastay signal
SIGNAL_CHOKRO = SIGNAL_SABUJ + SIGNAL_HOLUD + SIGNAL_LAL
POLICE_BESHI = 70.0  # police amar cheye eto beshi gotite douray
POLICE_PASH_GOTI = 35.0  # police pashe x eto taratari sorte pare
POLICE_SOMOY = 10.0  # eto second dhorte na parle police chere
POLICE_BIRATI = (50.0, 70.0)  # Gulshan traffic zone e eto second por por
signals = []  # y, somoy chokro te kothay
signal_level = 0
signal_ager_y = 0.0
police = None  # dict x, y, somoy ba None
police_ghori = 20.0  # porer bar police tara korte aro koto
gari_uthano = 0.0  # gari ke koto uchute tule ache


def signal_rong(s):  # 0 sabuj, 1 holud, 2 lal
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
            sy = [800]  # U loop er kache signal nei
        if level == 3:
            sy = [1600, 2400]  # Uttara y 800 te oborodh er thelagari
        if level == 9:
            sy = [500, 3550]  # 300 Feet majhe underpass roundabout
        for y in dui_bar(sy):
            signals.append([float(y), random.uniform(0, SIGNAL_CHOKRO)])


def samner_signal(y, dur=150):  # y er samne dur er moddhe lal holud signal
    for s in signals:
        if 0 < s[0] - y < dur and signal_rong(s) != 0:
            return s[0]
    return None


POLICE_ULTANO_SOMOY = 5.0  # dhorar por eto second e ultiye fele
POLICE_TAR_JORIMANA = 200  # tar kete dile cha pani taka
police_pora = None  # hat fosko pore jaoa police
POLICE_KATA_SOMOY = 2.2  # tar katar animation koto second
police_ferot = None  # tar kete police hete fire jacche
tar_chhera = False  # battery r tar kata


def police_dhora_update(dt):  # police rickshaw er gaye dhore ultate
    global police, police_pora, police_ghori, gari_goti, kapuni_baki, battery, taka, police_ferot, tar_chhera
    p = police
    if p.get("katche") is not None:
        p["katche"] += dt  # police rickshaw er pichone bose battery r
        gari_goti = 0.0
        p["x"] = gari_x - 30
        p["y"] = gari_y - 30
        if int(p["katche"] * 5) % 2 == 0:
            kapuni_baki = max(kapuni_baki, 0.05)
        if p["katche"] >= POLICE_KATA_SOMOY:
            battery = 0.0
            tar_chhera = True
            cha_pani = min(max(0, taka), POLICE_TAR_JORIMANA)  # pocket e jotota ache minus hoy na
            taka -= cha_pani
            police_ferot = [p["x"], p["y"], 3.0]
            police = None
            police_ghori = max(police_ghori, 45.0)
            kapuni_baki = 0.4
            khobor_dao("Mama tar kete dilo! Charge shesh, %d taka cha-pani. Pedal mere charge point-e jan" % cha_pani, 3.5)
        return
    ghura = abs((gari_dik - p["dik_ager"] + 180) % 360 - 180)
    p["dik_ager"] = gari_dik
    p["chhuta"] += ghura * 0.3 + max(0.0, abs(gari_goti) - 60) * 0.04 * dt
    p["ultano"] += 100.0 / POLICE_ULTANO_SOMOY * dt
    gari_goti = max(-60.0, min(gari_goti, 120.0))  # police jhule ache gari dhire chole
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
        p["katche"] = 0.0  # Baper Rasta r moto
        police_pora = None
        khobor_dao("Police: \"Lal batti bhangso? Tar kati!\"", 2.2)


def police_jhakuni(dik):  # police jonota dhore thakle dane tarpor bame
    for d in (police if (police is not None and police.get("dhoreche")) else None, jonota_dhora):
        if d is not None and d.get("shesh_dik") != dik:
            d["shesh_dik"] = dik
            d["chhuta"] += 14.0


def police_dol():  # police jonota dhorle rickshaw ek pashe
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
    for s in signals:  # lal batti te stop line paar korle police
        if signal_ager_y < s[0] <= gari_y:
            if signal_rong(s) == 2 and not ure_ache() and not auto_chalano:
                if level == 6:
                    ai_flash_baki = 0.45  # AI camera r flash, tarpor police
                if police is None:
                    police = {"x": -DIVIDER - 20, "y": gari_y - 260, "somoy": 0.0}  # signal er police i divider theke neme
                    khobor_dao("Phuuurrrr! (bashi) Lal batti bhenggechen! Dane-bame kete palan!", 2.5)
                else:
                    police["somoy"] = 0.0
        elif 0 < s[0] - gari_y < 260 and signal_rong(s) == 2 and gari_goti > 60 and not ure_ache():
            khobor_dao("Lal batti! Thamun - sobuj hobe %d s pore" % math.ceil(sobuj_baki(s)), 0.6)
    signal_ager_y = gari_y
    cross_update(dt)
    if police_pora is not None:
        police_pora = None if police_pora[2] <= dt else (police_pora[0], police_pora[1], police_pora[2] - dt)
    if police_ferot is not None:
        police_ferot[1] -= 70 * dt  # hete pichone signal er dike fire jay
        police_ferot[2] -= dt
        if police_ferot[2] <= 0:
            police_ferot = None

    if GULSHAN_EMNI_TARA and police is None and level == 6 and not auto_chalano and not ure_ache() and charge_obostha is None \
            and not jonota and ulta_baki <= 0 and gari_goti > 60 and gari_y < GATE_Y - 700:
        police_ghori -= dt
        if police_ghori <= 0:
            police_ghori = random.uniform(*POLICE_BIRATI) / din_kothin(0.25, 1.6)
            police = {"x": gari_x, "y": gari_y - 320, "somoy": 0.0}
            khobor_dao("Phuuurrrr! Traffic police tara korche! Dane-bame kete palan!", 2.5)

    if police is not None and police.get("dhoreche"):
        police_dhora_update(dt)
    elif police is not None:
        police["somoy"] += dt  # police shoja pichone dourie amar cheye
        dy = gari_y - police["y"]
        dx = gari_x - police["x"]
        goti = max(abs(gari_goti) + POLICE_BESHI + min(40.0, 15.0 * (din - 1)), 260.0) if dy > 60 else abs(gari_goti)
        police["y"] = min(police["y"] + goti * dt, gari_y - 40)
        dhap = POLICE_PASH_GOTI * dt
        police["x"] += max(-dhap, min(dhap, dx))
        if abs(gari_y - police["y"]) < 95 and abs(gari_x - police["x"]) < 32 and not ure_ache():  # thik pichone kichukkhon 1 s lege thakte
            police["dhora"] = police.get("dhora", 0.0) + dt
        else:
            police["dhora"] = max(0.0, police.get("dhora", 0.0) - 1.5 * dt)
        if police["dhora"] > 1.5:
            police["dhoreche"] = True  # Baper Rasta r moto
            police["ultano"] = 0.0
            police["chhuta"] = 0.0
            police["dik_ager"] = gari_dik
            kapuni_baki = 0.3
            khobor_dao("Police rickshaw dhoreche, ultate chaiche!", 1.0)
        elif police["somoy"] > POLICE_SOMOY:
            police = None
            khobor_dao("Dane-bame kete police-ke fanki dilen!", 2.0)


ai_flash_baki = 0.0  # Gulshan AI camera r sada flash koto baki
GULSHAN_EMNI_TARA = False  # True hole Gulshan e police majhe majhe


def sobuj_baki(s):  # lal holud thakle sobuj hote koto second
    t = s[1] % SIGNAL_CHOKRO
    return max(0.0, SIGNAL_CHOKRO - t) if t >= SIGNAL_SABUJ else 0.0


def signal_khuti(x, y, s, dik):  # khuti ar upore hat rastar upor ar 3 ta
    rong = signal_rong(s)
    box(x, y, 120, 6, 6, 240, (0.25, 0.27, 0.28))  # hat ar batti camera r uchu 190 upore
    hat_x = x + dik * 70
    box(x + dik * 35, y, 236, 76, 4, 4, (0.25, 0.27, 0.28))
    box(hat_x, y, 210, 18, 10, 52, (0.10, 0.10, 0.10))
    for (i, z) in enumerate((226, 210, 194)):  # upor lal, majhe holud, niche sabuj
        jole = (i == 0 and rong == 2) or (i == 1 and rong == 1) or (i == 2 and rong == 0)
        r = [(1.0, 0.12, 0.10), (1.0, 0.80, 0.10), (0.15, 1.0, 0.35)][i]
        box(hat_x, y - 5.5, z, 11, 1, 11, r if jole else rong_gun(r, 0.22), True)
    if rong != 0 and 0 < y - gari_y < 900:
        box(hat_x + dik * 20, y, 210, 22, 6, 20, (0.05, 0.05, 0.05))  # batti r pashe countdown
        lekha_3d("%d" % math.ceil(sobuj_baki(s)), hat_x + dik * 20, y - 3.4, 203, 2.6,
                 (1.0, 0.25, 0.15) if rong == 2 else (1.0, 0.85, 0.15), True)
    if level == 6:
        bx = hat_x - dik * 6  # Gulshan batti r upore nil board AI
        box(bx, y, 266, 178, 3, 24, (0.05, 0.22, 0.55))
        box(bx, y + 0.2, 266, 183, 2.6, 29, (0.92, 0.92, 0.92))  # sada kinara
        lekha_3d("AI CAMERA CHOLCHE", bx, y - 1.8, 260.0, 1.65, (1.0, 1.0, 1.0), True)
        flash = ai_flash_baki > 0  # asol Dhaka r AI traffic camera r moto
        kache = y - gari_y < (400 if HALKA else 750)
        for cx in ((x + dik * 22, x + dik * 50) if kache else (x + dik * 45,)):
            ai_box_camera(cx, y, 168, flash)
        if kache:
            px = x - dik * 2
            py = y - 70
            box(px, py, 105, 5, 5, 210, (0.62, 0.63, 0.64))  # camera r khuti
            box(px + dik * 12, py, 208, 24, 4, 4, (0.62, 0.63, 0.64))  # hat
            box(px, py - 3, 120, 10, 1.2, 12, (0.05, 0.30, 0.70))  # nil AI plate
            box(px, py - 3.4, 120, 7, 1, 7, (0.95, 0.95, 0.95))
            dx = px + dik * 22
            box(dx, py, 202, 8, 8, 8, (0.93, 0.93, 0.92))  # dome er mathar gaa
            box(dx, py, 195, 13, 13, 6, (0.93, 0.93, 0.92))
            box(dx, py, 190, 11, 11, 4, (0.12, 0.13, 0.16))  # kalo kacher dome
            box(dx, py, 187.5, 7, 7, 2, (0.12, 0.13, 0.16))
            ai_box_camera(px + dik * 4, py, 218, flash)  # khuti r mathay box camera


def ai_box_camera(cx, y, z, flash):  # sada box camera ANPR
    box(cx, y + 4, z + 5.5, 3, 3, 5, (0.55, 0.56, 0.58))  # bracket
    box(cx, y, z, 8, 18, 7.5, (0.94, 0.94, 0.93))  # gaa
    box(cx, y - 1, z + 4.6, 10, 21, 1.6, (0.86, 0.86, 0.85))  # chhauni samne beriye
    box(cx, y - 9.2, z, 7, 0.8, 6.5, (0.20, 0.22, 0.25))  # IR ring
    box(cx, y - 9.7, z, 4, 0.8, 4, (0.03, 0.03, 0.06))  # lens
    if int(time.time() * 2 + cx) % 2 == 0:
        box(cx + 2.8, y - 9.9, z + 2.4, 1.2, 0.6, 1.2, (1.0, 0.1, 0.1), True)  # lal REC batti
    if flash:
        k = 10 + 50 * min(0.45, ai_flash_baki)  # lal batti bhangle camera chobi tole
        box(cx, y - 11, z, k, 1, k, (1.0, 1.0, 1.0), True)
        box(cx, y - 11.5, z, k * 0.5, 1, k * 0.5, (1.0, 1.0, 0.85), True)


cross_gari = []  # chourastar ara ari rastar gari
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


def cross_update(dt):  # amar lal batti hole ara ari rastar gari
    global gari_y, gari_goti, cross_gari, cross_level
    if level != 6:
        if cross_gari:  # ara ari gari shudhu Gulshan level 6 er
            cross_gari = []
            cross_level = 0
        return
    if cross_level != level or (not cross_gari and signals):
        cross_shuru()
    for g in cross_gari:
        g["dhakka_baki"] = max(0.0, g["dhakka_baki"] - dt)
        if not ure_ache() and abs(gari_y - g["y"]) < 120:  # ara ari gari shokto badha thama thakleo
            bhed = chaarkona_bhed(amar_chaarkona(), chaarkona(g["x"], g["y"], 45.0, 22.0, 0.0))
            if bhed is not None:
                amar_thelo(bhed, 1.0)
                if gari_y < g["y"] and abs(bhed[1]) > abs(bhed[0]):
                    gari_goti = min(gari_goti, 0.0)
        if g["thama"] > 0:
            g["thama"] -= dt
            continue
        lal = g["si"] < len(signals) and signal_rong(signals[g["si"]]) == 2
        notun = g["x"] + g["dik"] * g["goti"] * dt
        thamar_x = -g["dik"] * (FUTPATH_X + 60)  # amar rastar aager stop line
        samne = g["x"] + g["dik"] * 45
        if not lal and g["dik"] * (thamar_x - samne) >= 0 and g["dik"] * (thamar_x - (notun + g["dik"] * 45)) < 0:
            notun = thamar_x - g["dik"] * 45  # sabuj na stop line e dariye opekkha
        if abs(gari_y - g["y"]) < 23 + GARI_ADH_LOMBA + 25 and 0 < g["dik"] * (gari_x - g["x"]) < 45 + GARI_ADH_CHORA + 70:
            notun = g["x"]  # chourastay amar gari ache
        for o in cross_gari:  # samner garir pichone fak rakho
            if o is not g and o["y"] == g["y"] and 0 < g["dik"] * (o["x"] - g["x"]) < 120:
                notun = g["x"] if g["dik"] * (o["x"] - notun) < 110 else notun
        g["x"] = notun
        if g["x"] > 2600:
            g["x"] = -2600.0
        elif g["x"] < -2600:
            g["x"] = 2600.0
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
    if level != 6 or cross_level != level:
        return  # shudhu Gulshan er chourastay aanka hoy
    for g in cross_gari:
        if not dekha_jay(g["y"], 1900, 300) or abs(g["x"] - gari_x) > 1800:
            continue
        bostu_y = g["y"]
        mat_dhoro()
        sorao(g["x"], g["y"], 0)
        ghorao(-90 * g["dik"], 0, 0, 1)  # nak x er dike
        box_shuru()
        if g["y"] - gari_y > LOD_DUR:
            box(0, 0, 18, 44, 90, 22, g["rong"])  # dure shudhu shorir ar chhad
            box(0, -4, 32, 38, 48, 14, rong_gun(g["rong"], 0.9))
            box_shesh()
            mat_chharo()
            continue
        global traffic_cholo
        traffic_cholo = g["x"] * g["dik"]
        for (cx, cy) in ((-20, -30), (20, -30), (-20, 30), (20, 30)):
            gari_chaka(cx, cy, 8, 6, 16)  # gol chaka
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
        aanka_shuru(GL_QUADS)  # stop line ar zebra crossing rastar upor
        quad_v(-HALF, y - 4, -DIVIDER, y, 1.6, (0.95, 0.95, 0.95))
        x = -HALF + 6
        while x < HALF - 10:
            if abs(x) > DIVIDER + 2:
                quad_v(x, y + 40, x + 12, y + 72, 1.6, (0.93, 0.93, 0.90))
            x += 22
        aanka_shesh()
        box_shuru()
        signal_khuti(-HALF - 30, y, s, 1)
        box(0, y + 25, 4, 2 * DIVIDER + 2, 30, 8, (0.95, 0.95, 0.95))  # police er bedi divider er upor
        box(0, y + 25, 8.4, 2 * DIVIDER - 4, 26, 0.8, (0.85, 0.12, 0.12))  # bedi r upore lal dag
        box_shesh()
        if police is None or abs(police["y"] - y) > 600:  # signal e dariye thaka traffic police
            traffic_police_aanko(0, y + 25, 180, False, signal_rong(s) == 2)
    if police is not None:
        police_aanko()
    if police_ferot is not None:
        traffic_police_aanko(police_ferot[0], police_ferot[1], 180, True)
    if tar_chhera and battery < 20:
        chhera_tar_rickshaw_aanko()
    if police_pora is not None and dekha_jay(police_pora[1], 1500, 500):
        px, py = police_pora[0], police_pora[1]  # hat fosko pore jaoa police rastay shuye
        mat_dhoro()
        sorao(px, py, 4)
        ghorao(90, 0, 1, 0)
        sorao(-px, -py, 0)
        traffic_police_aanko(px, py, 0, False)
        mat_chharo()


def jola_box(x, y, z, sx, sy, sz, rong):  # alo jola box LED batti
    a, b, c = sx / 2.0, sy / 2.0, sz / 2.0
    glBegin(GL_QUADS)
    glColor3f(*rong)
    for (p, q, r2, s2) in (((-a, -b), (a, -b), (a, -b), (-a, -b)), ((a, -b), (a, b), (a, b), (a, -b)),
                           ((a, b), (-a, b), (-a, b), (a, b)), ((-a, b), (-a, -b), (-a, -b), (-a, b))):
        glVertex3f(x + p[0], y + p[1], z - c); glVertex3f(x + q[0], y + q[1], z - c)
        glVertex3f(x + r2[0], y + r2[1], z + c); glVertex3f(x + s2[0], y + s2[1], z + c)
    glVertex3f(x - a, y - b, z + c); glVertex3f(x + a, y - b, z + c)
    glVertex3f(x + a, y + b, z + c); glVertex3f(x - a, y + b, z + c)
    glEnd()


def lal_lathi_rong():  # traffic police er lal LED lathi
    j = 0.80 + 0.20 * math.sin(time.time() * 4.0)
    if kal() == 2:
        return (1.0, 0.10 + 0.12 * j, 0.06 * j), (0.55 * j, 0.02, 0.02)
    return (0.95 * j + 0.05, 0.10, 0.08), (0.55, 0.05, 0.05)


def traffic_police_aanko(x, y, kon, dourache, thamao_hat=False):  # Dhaka r traffic police DMP notun dress
    t = time.time()
    dol = math.sin(t * 12) * 32 if dourache else 0.0
    if not dourache and y - gari_y > LOD_DUR:
        box_shuru()  # dure pa, jacket
        box(x, y, 17, 16, 9, 34, (0.76, 0.66, 0.47))
        box(x, y, 52, 22, 13, 30, (0.78, 1.0, 0.12))
        box(x, y, 76, 12, 12, 14, (0.12, 0.15, 0.32))
        box_shesh()
        if kal() == 2 or y - gari_y < 1300:
            jol, aura = lal_lathi_rong()  # dure o lal lathi ta jole
            if kal() == 2:
                jola_box(x + 13, y, 66, 5.5, 5.5, 28, aura)
            jola_box(x + 13, y, 66, 3.2, 3.2, 26, jol)
        return
    mat_dhoro()
    sorao(x, y, 0)
    ghorao(kon, 0, 0, 1)
    for (px, d) in ((-5, dol), (5, -dol)):  # pa dui pa ulto dike dole
        mat_dhoro()
        sorao(px, 0, 34)
        ghorao(d, 1, 0, 0)
        box_shuru()
        box(0, 0, -17, 8, 9, 34, (0.76, 0.66, 0.47))  # khaki pant
        box(0, 3, -33, 9, 14, 4, (0.07, 0.07, 0.07))  # kalo juta
        box_shesh()
        mat_chharo()
    box_shuru()
    box(0, 0, 38, 19, 11, 8, (0.45, 0.36, 0.20))  # kalo badami belt
    box(0, 0, 52, 20, 12, 22, (0.62, 0.64, 0.42))  # olive shirt
    box(0, 0, 53, 22, 13, 18, (0.78, 1.0, 0.12))  # reflective jacket
    box(0, 0, 50, 22.6, 13.6, 2.4, (0.88, 0.88, 0.90))  # rupali patti
    box(0, 0, 57, 22.6, 13.6, 2.4, (0.88, 0.88, 0.90))
    box(0, 0, 66, 6, 6, 5, (0.70, 0.50, 0.36))  # gola
    box(0, 0, 74, 11, 11, 12, (0.72, 0.52, 0.38))  # matha
    box(0, 6, 75, 7, 1, 2, (0.10, 0.10, 0.10))  # chokh
    box(0, 0, 82, 13, 13, 5, (0.12, 0.15, 0.32))  # garo nil cap
    box(0, 7, 80.5, 12, 5, 1.5, (0.08, 0.08, 0.10))  # cap er samner chhauni
    box(0, 6.6, 83, 4, 1, 3, (0.95, 0.78, 0.20))  # sonali badge
    box(2, 6, 70, 3, 5, 2, (0.85, 0.85, 0.85))  # bashi
    box(-5, 6.9, 58, 10, 0.8, 6, (0.08, 0.16, 0.45))  # bukey garo nil DMP badge sada lekha
    box(0, -6.9, 56, 14, 0.8, 7, (0.08, 0.16, 0.45))
    box_shesh()
    if y - gari_y < 500:
        aanka_shuru(GL_QUADS)
        lekha_3d("DMP", -5, 6.4, 56.6, 0.28, (1.0, 1.0, 1.0))
        aanka_shesh()
    lathi = dourache
    for (hx, d) in ((-13, -dol), (13, dol)):  # hat
        mat_dhoro()
        sorao(hx, 0, 62)
        if thamao_hat and hx > 0:
            ghorao(170, 1, 0, 0)  # dan hat upore thamun!
        elif not dourache and hx > 0:
            ghorao(105 + math.sin(t * 1.6 + x * 0.01) * 35, 0, 1, 0)  # lal lathi upore dhire dhire nare
            ghorao(-20, 1, 0, 0)
        else:
            ghorao(d, 1, 0, 0)
        box_shuru()
        box(0, 0, -8, 6, 6, 16, (0.62, 0.64, 0.42))  # hata
        box(0, 0, -19, 6.5, 6.5, 6, (0.97, 0.97, 0.97))  # sada gloves
        if lathi and hx > 0:
            box(0, 8, -22, 3, 30, 3, (0.35, 0.22, 0.10))  # hate lathi baton
        if not dourache and hx > 0:
            box(0, 0, -25, 3.4, 3.4, 7, (0.06, 0.06, 0.07))  # lal lathi r kalo hatol
        box_shesh()
        if not dourache and hx > 0:
            jol, aura = lal_lathi_rong()  # lal LED traffic lathi
            if kal() == 2:
                jola_box(0, 0, -42, 5.2, 5.2, 29, aura)  # raater ghire thaka alo r abha
            jola_box(0, 0, -42, 3.0, 3.0, 27, jol)
        mat_chharo()
    mat_chharo()


def chhera_tar_rickshaw_aanko():  # tar kata hole rickshaw er pichone
    global bostu_y
    bostu_y = gari_y
    mat_dhoro()
    sorao(gari_x, gari_y, 0)
    ghorao(gari_dik, 0, 0, 1)
    dol = math.sin(time.time() * 7) * 3
    box_shuru()
    box(-5 + dol, -22, 14, 2, 2, 14, (0.85, 0.10, 0.10))
    box(4 - dol, -22, 15, 2, 2, 12, (0.08, 0.08, 0.08))
    box(-5 + dol, -22, 7, 3, 3, 2, (0.75, 0.70, 0.60))  # chhera mathar tama
    box(4 - dol, -22, 9, 3, 3, 2, (0.75, 0.70, 0.60))
    box_shesh()
    mat_chharo()
    bostu_y = None


def police_aanko():  # lal batti bhangle
    global bostu_y
    x, y = police["x"], police["y"]
    if not dekha_jay(y, 1900, 700):
        return
    bostu_y = y
    gol_chhaya_ekta(x, y)
    if police.get("katche") is not None:
        traffic_police_aanko(x, y, -60, False, True)  # rickshaw er pichone dariye plas diye tar
        t = time.time()
        box_shuru()
        bx, by = gari_x - 8, gari_y - 24
        for i in range(7):
            a = t * 23 + i * 0.9
            r = 5 + (i * 7 + int(t * 30)) % 9
            box(bx + math.cos(a) * r, by + math.sin(a * 1.3) * 3, 26 + abs(math.sin(a)) * r,
                2.2, 2.2, 2.2, (1.0, 0.95, 0.35) if i % 2 else (1.0, 0.55, 0.10), True)
        box(x + 10, y + 10, 34, 9, 3, 3, (0.85, 0.10, 0.10))  # lal hatol er plas
        box(gari_x, gari_y - 2, 112, 96, 1.5, 20, (0.97, 0.97, 0.95))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("TAR KATCHE!", gari_x, gari_y - 3, 106, 1.4, (0.75, 0.05, 0.05))
        aanka_shesh()
    elif police.get("dhoreche"):
        traffic_police_aanko(x, y, -90, False, True)  # rickshaw er gaye hat diye dhore ache
    else:
        traffic_police_aanko(x, y, 0, True)
    mat_dhoro()  # pickup ektu pichone
    sorao(x + 50, y - 160, 0)
    quad_aanko(-24, -50, 30, 50, 1.7, rong_gun(PITCH_RONG, 0.6))
    box_shuru()
    for (cx, cy) in ((-24, -30), (24, -30), (-24, 30), (24, 30)):
        box(cx, cy, 9, 4, 18, 18, (0.08, 0.08, 0.08))
    box(0, 0, 20, 50, 100, 20, (0.18, 0.28, 0.62))  # garo nil shorir
    box(0, 0, 22, 51, 70, 5, (0.95, 0.95, 0.95))  # sada patti
    box(0, 22, 40, 44, 40, 18, (0.20, 0.30, 0.64))  # samner cabin
    box(0, 42, 40, 38, 1.5, 13, (0.30, 0.42, 0.52))  # kach
    box(0, 0, 32, 30, 2, 5, (0.95, 0.95, 0.95))  # POLICE patti
    jole = int(time.time() * 6) % 2
    box(-10, 22, 51, 18, 9, 6, (1.0, 0.1, 0.1) if jole else (0.35, 0.05, 0.05), True)
    box(10, 22, 51, 18, 9, 6, (0.1, 0.3, 1.0) if not jole else (0.05, 0.1, 0.35), True)
    box_shesh()
    mat_chharo()
    bostu_y = None


GULSHAN_BANNER_SOMOY = 3.6
CONFETTI = [((i * 137) % 1000 / 1000.0, (i * 71) % 100 / 100.0, i % 5) for i in range(46)]


def gulshan_banner_aanko(W, H):  # Gulshan e dhukle
    t = level_somoy
    shuru = min(1.0, t / 0.35)
    shesh = min(1.0, max(0.0, (GULSHAN_BANNER_SOMOY - t) / 0.35))
    f = min(shuru, shesh)
    f = 1 - (1 - f) ** 3  # ease out
    cx, cy = W / 2, H - 132  # chhoto ar sadharon
    w, h = 400 * f, 64 * f
    if f < 0.05:
        return
    ui_golkona(cx - w / 2 - 3, cy - h / 2 - 3, cx + w / 2 + 3, cy + h / 2 + 3, 14, (0.85, 0.10, 0.25), -0.42)
    ui_golkona(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 12, (0.99, 0.97, 0.90), -0.41)
    if f > 0.9:
        t1 = "CONGRATULATIONS!"
        p = 2.4
        ui_blok(t1, cx - ui_blok_w(t1, p) / 2, cy + 2, p, (0.85, 0.10, 0.25), (0.95, 0.45, 0.10), z=-0.38)
        t2 = "APNI OVIJAT ELAKAY ESHE PORECHEN"
        ui_lekha(cx - ui_lekha_w(t2) / 2, cy - 24, t2, (0.08, 0.10, 0.32))
    rong = ((0.95, 0.15, 0.25), (1.0, 0.80, 0.10), (0.15, 0.65, 0.35), (0.20, 0.45, 0.95), (0.95, 0.45, 0.75))  # confetti rongin chaarkona ar ful upor
    for (i, (fx, fv, k)) in enumerate(CONFETTI):
        y = H - ((t * (90 + 80 * fv) + fv * 160) % (H * 0.30))
        x = W * (0.33 + 0.34 * fx) + math.sin(t * 3 + i) * 10
        a = t * 4 + i
        d1, d2 = math.cos(a) * 6, math.sin(a) * 6
        if i % 9 == 0:
            ui_ful(x, y, 12, rong[k], (1.0, 0.85, 0.15))
        else:
            ui_char([(x - d1, y - d2), (x + d2, y - d1), (x + d1, y + d2), (x - d2, y + d1)], rong[k], -0.36)
    ui_bondho()

# FEATURE 6 Shuvo Pedestrian Collision and Crowd Chase


JONOTA_GOTI = 150.0  # 12 km h tar beshi gotite chalale palano
jonota_dhora = None  # jonota rickshaw dhore ultate chaiche
JONOTA_SOMOY = 10.0
pothchari = []
pothchari_level = 0
jonota = []  # tara kora manush
jonota_somoy = 0.0
JAMA_RONG = [(0.85, 0.20, 0.25), (0.20, 0.45, 0.80), (0.95, 0.95, 0.92), (0.95, 0.75, 0.15),
             (0.30, 0.60, 0.35), (0.55, 0.30, 0.60), (0.90, 0.50, 0.20)]


def pothchari_notun(samne=True):  # rastar ek pash theke onno pashe hete jabe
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
            y = J_SHESH + random.uniform(100, 400)  # underpass er upor diye rasta paar hoy na
    return {"off": -dik * adh, "y": y, "dik": dik, "goti": random.uniform(35, 55),
            "opekkha": random.uniform(0.0, 3.0), "jama": random.choice(JAMA_RONG),
            "lungi": random.choice([(0.20, 0.30, 0.60), (0.30, 0.30, 0.32), (0.45, 0.25, 0.20)]),
            "zebra": zebra, "pora": 0.0, "dhakka": False, "pa": random.uniform(0, 6)}


def pothchari_x(p):
    return rastar_majh(p["y"]) + p["off"]


def pothchari_lage_gari(p):  # ekhon kono AI gari r gaye bhitore ache?
    px = pothchari_x(p)
    for t in traffic:
        if "ramp_s" in t or abs(t["y"] - p["y"]) > 140:
            continue
        if abs(t["y"] - p["y"]) < traffic_adh_y(t) + 2 and abs(traffic_x(t) - px) < traffic_adh_x(t) + 2:
            return t
    return None


def pothchari_gari_bame(p, off):  # off e dariye thakle pothchari kono AI
    px = rastar_majh(p["y"]) + off
    for t in traffic:
        if "ramp_s" in t or abs(t["y"] - p["y"]) > 140:
            continue
        if abs(t["y"] - p["y"]) < traffic_adh_y(t) + 7 and abs(traffic_x(t) - px) < traffic_adh_x(t) + 7:
            return True
    return False


def pothchari_pashe(t, notun_lane):  # lane bodlate gele notun jaygay kono
    tx = notun_lane + (rasta_kendro(t["y"]) if level == 1 else 0.0)
    for p in pothchari:
        if p["pora"] > 0 or not pothchari_rastay(p):
            continue
        if abs(p["y"] - t["y"]) < traffic_adh_y(t) + 8 and abs(pothchari_x(p) - tx) < traffic_adh_x(t) + 8:
            return True
    return False


def pothchari_gari_badha(p, notun_off):  # hatle gari r gaye dhuke jabe
    m = rastar_majh(p["y"])
    for t in traffic:
        if "ramp_s" in t or abs(t["y"] - p["y"]) > traffic_adh_y(t) + 7:
            continue
        tx = traffic_x(t)
        if abs(tx - (m + notun_off)) < traffic_adh_x(t) + 7 and abs(tx - (m + notun_off)) <= abs(tx - (m + p["off"])):
            return True
    return False


def pothchari_rastay(p):
    return abs(p["off"]) < rastar_adh() + 4


def pothchari_shuru():
    global pothchari, pothchari_level, jonota, jonota_dhora
    pothchari_level = level
    jonota = []
    jonota_dhora = None
    pothchari = [pothchari_notun(False) for i in range(3 + level)]


def samne_pothchari(x, y, chora, age):  # x, y theke samne age r moddhe kono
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
    majh = rastar_majh(y)  # lokjon rastar dui pash futpath dokan
    for i in range(7 + level):
        dik = -1 if i % 2 else 1
        jx = majh + dik * (rastar_adh() + random.uniform(30, 110))
        jy = y - random.uniform(60, 260)  # pichon pash theke dourie ashe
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
            p["y"] += p["hat_dik"] * 38 * dt  # rasta paar hoye geche
            p["pa"] += dt * 6
            continue
        if p["pora"] <= 0 and abs(p["off"]) > paar_shima:
            p["paar"] = True
            p["off"] = (1 if p["off"] > 0 else -1) * (paar_shima - 6)
            p["hat_dik"] = random.choice((-1, 1))
            continue
        if p["pora"] > 0:
            p["pora_t"] = p.get("pora_t", 9.0) + dt
            if "chhitke" in p:  # dhakka kheye ahoto
                d = p["chhitke"] - p["off"]
                p["off"] += max(-260 * dt, min(260 * dt, d))
            continue
        if p["opekkha"] > 0 and not pothchari_rastay(p):
            p["opekkha"] -= dt
            continue
        if p["zebra"] is not None and not pothchari_rastay(p) and signal_rong(p["zebra"]) != 2:  # zebra te sabuj batti te gari cholche
            continue
        px = pothchari_x(p)  # hantar pothe amar gari r gaye lagle
        samne_ami = -20 < gari_y - p["y"] < 40 + GARI_ADH_LOMBA and abs(gari_x - (px + p["dik"] * 20)) < GARI_ADH_CHORA + 8
        if samne_ami:
            if gari_goti < 15 and p["y"] < gari_y + GARI_ADH_LOMBA + 16:
                p["y"] += 45 * dt
                p["pa"] += dt * 7
            continue
        if not pothchari_rastay(p) and -GARI_ADH_LOMBA - 20 < p["y"] - gari_y < 120 + gari_goti * 0.9 \
                and gari_goti > 40:
            continue
        druto = 1.0
        if pothchari_rastay(p) and -GARI_ADH_LOMBA < p["y"] - gari_y < 260 and gari_goti > 40:
            druto = 2.6  # gari ashche dekhe dourie paar hoy
        notun_off = p["off"] + p["dik"] * p["goti"] * druto * dt
        lage = pothchari_lage_gari(p)
        if lage is not None:
            p["off"] += (1.0 if pothchari_x(p) >= traffic_x(lage) else -1.0) * 140.0 * dt  # gari pash theke gaye ese gele
            continue
        if pothchari_gari_badha(p, notun_off):
            continue  # samne AI gari gaye na dhuke gari r pashe
        p["off"] = notun_off
        p["pa"] += dt * 7 * druto
        if abs(gari_goti) > 70 and not ure_ache() \
                and abs(gari_x - px) < GARI_ADH_CHORA + 3 \
                and abs(p["off"]) < rastar_adh() + 8 \
                and abs(p["y"] - (gari_y + 4)) < GARI_ADH_LOMBA + 6:
            if auto_chalano:
                p["off"] += p["dik"] * 60  # cheat pothchari lafiye sore jay
                continue
            p["pora"] = 1.0
            p["pora_t"] = 0.0
            p["dhakka"] = True
            masud_gona += 1  # pora r sathe sathe pothchari chilla dey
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
    adh = rastar_adh() + 30  # rasta paar hoye gele ba pichone pore gele
    for p in pothchari:  # paar hoye footpath e hata manush shudhu
        if not p.get("paar") and abs(p["off"]) > adh:
            p["paar"] = True
            p["off"] = (1 if p["off"] > 0 else -1) * (adh - 6)
            p["hat_dik"] = random.choice((-1, 1))
    pothchari[:] = [p for p in pothchari if (abs(p["off"]) <= adh or p.get("paar"))
                    and min(gari_y - 450, cam_y - 300) < p["y"] < gari_y + 2100
                    and not (p.get("paar") and p["y"] > gari_y + DEKHA + 50)]
    while sum(1 for p in pothchari if not p.get("paar")) < 2 + level // 2:
        pothchari.append(pothchari_notun())

    if jonota:  # jonota r tara
        jonota_somoy += dt
        dhorlo = False
        for j in jonota:
            dx, dy = gari_x - j["x"], gari_y - j["y"]
            d = math.hypot(dx, dy)
            if d > 1:
                j["x"] += dx / d * j["goti"] * dt
                j["y"] += dy / d * j["goti"] * dt
            j["pa"] += dt * 12
            if d < 40 and jonota_somoy > 2.0:  # prothom 2 second palanor shujog
                dhorlo = True
        dure = min(gari_y - j["y"] for j in jonota)
        if dhorlo and jonota_dhora is None:
            jonota_dhora = {"ultano": 0.0, "chhuta": 0.0, "dik_ager": gari_dik}  # Baper Rasta r moto
            kapuni_baki = 0.4
            khobor_dao("Jonota dhore felche, ultate chaiche!", 1.0)
        if jonota_dhora is not None:
            jd = jonota_dhora
            ghura = abs((gari_dik - jd["dik_ager"] + 180) % 360 - 180)
            jd["dik_ager"] = gari_dik
            jd["chhuta"] += ghura * 0.3 + max(0.0, abs(gari_goti) - 60) * 0.04 * dt
            jd["ultano"] += 100.0 / 5.0 * dt
            gari_goti = max(-60.0, min(gari_goti, 110.0))
            for j in jonota[:3]:  # samner 3 jon gari te jhule ache
                j["x"] += (gari_x + (j["x"] - gari_x) * 0.3 - j["x"]) * min(1.0, 6 * dt)
            if jd["chhuta"] >= 100:
                for j in jonota:
                    j["x"] += (j["x"] - gari_x) * 1.5  # jhakunite chhitke pore
                    j["y"] -= 120
                jonota = []
                jonota_dhora = None
                kapuni_baki = 0.3
                khobor_dao("Jhakunite jonota chhitke porlo! Palan!", 2.0)
            elif jd["ultano"] >= 100:
                jonota_dhora = None  # spec jonota ghire dhore ultiye dile Game
                lifespan = 0.0
                kapuni_baki = 1.0
                khela_shesh("Jonota-r hate gonopituni")
        elif jonota_dhora is None and (jonota_somoy > JONOTA_SOMOY or dure > 500):
            jonota = []
            khobor_dao("Jonota-ke pichone fele palalen!", 2.0)


def pothchari_pora_aanko(p, x):  # dhakka pa r upor bhor diye kat hoye
    global bostu_y
    t = p.get("pora_t", 9.0)
    if p.get("masud") and t < 2.0 and obostha != "shuru":
        kotha_bubble(x, p["y"], 62, p["masud"][0], p["masud"][1], (0.10, 0.20, 0.65))  # ahoto pothchari r mathar upore kothar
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
        ghorao(88 * f * sgn, 0, 1, 0)  # pa r kach theke kat hoye pore
        if t < 0.4:
            ghorao(25 * math.sin(t * 20), 0, 0, 1)  # porar shomoy ektu ghure
        sorao(-x, -p["y"], 0)
        manush_aanko(x, p["y"], 0, 0, p["jama"], p["lungi"])
        mat_chharo()
    else:
        kon = -math.degrees(math.atan2(gari_x - x, gari_y - p["y"]))
        manush_aanko(x, p["y"], kon, 0, p["jama"], p["lungi"], t < 6.0 and int(t * 6) % 2 == 0, False)
    bostu_y = p["y"]
    box_shuru()
    if t < 1.2:
        g = t / 1.2  # dhulo r megh
        for i in range(6):
            a = i * 1.047 + 0.4
            d = 8 + 26 * g
            sz = 7 * (1.0 - g) + 2
            box(x + sgn * 24 + math.cos(a) * d, p["y"] + math.sin(a) * d, 3 + 10 * g, sz, sz, sz,
                (0.62, 0.58, 0.50))
    if 0.3 < t < 2.4:
        hx = x + sgn * 44 * f  # matha r charpashe cartoon tara holud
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


FOTA_PALANO_SOMOY = 12.0  # Mohammadpur level 5
chhintai = None  # Fota Jahangir dict
chhintai_shesh = False  # ei level e ekbar hoye geche kina


def chhintai_update(dt):  # dhap ashche tarpor kata samne thamay
    global chhintai, chhintai_shesh, taka, kapuni_baki, gari_goti
    if level != 5:
        chhintai = None  # chhintai SHUDHU Mohammadpur level 5 e
        return
    if chhintai is None:
        if not chhintai_shesh and gari_y > 1250 and obostha == "khela" and not ure_ache():
            chhintai = {"x": gari_x + 60, "y": gari_y - 380, "goti": 0.0, "dosha": "ashche",
                        "somoy": 0.0, "loot": 0, "ghushi": 0,
                        "kon": 0.0, "hel": 0.0, "chaka": 0.0, "dhulo": [], "dhulo_t": 0.0}
            khobor_dao("Pichone bike-e duijon... Fota Jahangir ashche!", 2.5)
        return
    c = chhintai
    c["somoy"] += dt
    ager_x, ager_y = c["x"], c["y"]
    samne_fak = GARI_ADH_LOMBA + 34  # rickshaw er nak theke koto samne gele
    if c["dosha"] == "ashche":
        c["goti"] = max(abs(gari_goti) + 150, 280.0)  # pichon theke druto ese dan pash diye
        c["y"] += c["goti"] * dt
        c["x"] += (gari_x + 58 + math.sin(c["somoy"] * 2.2) * 6 - c["x"]) * min(1.0, 3 * dt)
        if c["y"] > gari_y + 30:
            c["dosha"] = "kata"
            c["somoy"] = 0.0
            khobor_dao("Fota Jahangir auto thamaise!", 2.5)
    elif c["dosha"] == "kata":
        lokkho_y = gari_y + max(95.0, samne_fak + 26)  # age rickshaw er samne egiye jay
        c["y"] += (lokkho_y - c["y"]) * min(1.0, 5 * dt)
        if c["y"] - gari_y > samne_fak:
            c["x"] += (gari_x - 6 - c["x"]) * min(1.0, 4 * dt)
        else:
            c["x"] = max(c["x"], gari_x + 44)
        gari_goti = max(0.0, gari_goti - 520 * dt) if gari_goti > 0 else min(0.0, gari_goti + 520 * dt)
        samne_ache = c["x"] - gari_x < 16 or c["somoy"] > 2.2  # bike rickshaw er samne ese gelo
        if abs(gari_goti) < 5 and c["somoy"] > 0.6 and samne_ache:
            gari_goti = 0.0
            c["dosha"] = "ghushi"
            c["somoy"] = 0.0
            khobor_dao("Apnar cheharay ekta chor chor bhab ache!", 2.0)
    elif c["dosha"] == "ghushi":
        gari_goti = 0.0  # 1 samne dariye taka chay 2 shongi neme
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
        c["goti"] = min(310.0, c["goti"] + 160 * dt)  # bike niye samne palay
        c["y"] += c["goti"] * dt
        c["x"] += (-HALF / 2 - DIVIDER / 2 - c["x"]) * min(1.0, 0.8 * dt)
        if c["loot"] > 0 and not ure_ache() and abs(c["x"] - gari_x) < 38 \
                and abs(c["y"] - gari_y) < GARI_ADH_LOMBA + 24:
            taka += c["loot"]
            khobor_dao("Taka uddhar! %d taka ferot, Fota Jahangir bike niye pore gelo!" % c["loot"], 3.0)
            c["loot"] = 0
            c["dosha"] = "pora"
            c["somoy"] = 0.0
            c["pora_goti"] = c["goti"] * 0.6  # pore giye ektu hechre jay
            kapuni_baki = 0.4
            gari_goti *= 0.4
        elif c["somoy"] > FOTA_PALANO_SOMOY or c["y"] - gari_y > 1300:
            if c["loot"] > 0:
                khobor_dao("Fota Jahangir taka niye palalo!", 2.0)
            chhintai = None
            chhintai_shesh = True
            return
    else:  # pora bike shoho pore hechre thame
        v = c.get("pora_goti", 0.0)
        c["y"] += v * dt
        c["pora_goti"] = max(0.0, v - 420 * dt)
        if gari_y - c["y"] > 500 or c["somoy"] > 15:
            chhintai = None
            chhintai_shesh = True
            return
    vx, vy = (c["x"] - ager_x) / max(dt, 1e-4), (c["y"] - ager_y) / max(dt, 1e-4)  # chola r dik, hela
    goti_ekhon = math.hypot(vx, vy)
    c["chaka"] += goti_ekhon * dt
    ager_kon = c["kon"]
    if c["dosha"] != "pora" and goti_ekhon > 25:
        lokkho_kon = -math.degrees(math.atan2(vx, vy))
        lokkho_kon = max(-70.0, min(70.0, lokkho_kon))
        c["kon"] += (lokkho_kon - c["kon"]) * min(1.0, 7 * dt)
    ghora = (c["kon"] - ager_kon) / max(dt, 1e-4)  # degree second
    hel_lokkho = 0.0 if c["dosha"] == "pora" else max(-28.0, min(28.0, -ghora * 0.35 * min(1.0, goti_ekhon / 120)))
    c["hel"] += (hel_lokkho - c["hel"]) * min(1.0, 6 * dt)
    c["dhulo_t"] -= dt  # brake er dhulo kata ar pore giye hechre
    brake = (c["dosha"] == "kata" and goti_ekhon > 40) or (c["dosha"] == "pora" and c.get("pora_goti", 0) > 20)
    if brake and c["dhulo_t"] <= 0:
        c["dhulo_t"] = 0.08
        dx, dy = samner_dik(c["kon"])
        c["dhulo"].append([c["x"] - dx * 26 + random.uniform(-4, 4), c["y"] - dy * 26, 0.0])
    for d in c["dhulo"]:
        d[2] += dt
    c["dhulo"] = [d for d in c["dhulo"] if d[2] < 0.8]


def shongi_jayga(c):  # ghushi r somoy shongi kothay
    dx, dy = samner_dik(c["kon"])
    bx, by = c["x"] - dx * 14, c["y"] - dy * 14  # bike er pichoner seat
    lx, ly = gari_x - 40, gari_y + 6  # rickshaw er bam pash chalok er pashe
    t = c["somoy"]
    if c["dosha"] != "ghushi" or t < 0.15 or t > 5.1:
        return bx, by, c["kon"], False, True
    def hata(f, ax, ay, bx2, by2):
        f = max(0.0, min(1.0, f))
        f = f * f * (3 - 2 * f)
        return ax + (bx2 - ax) * f, ay + (by2 - ay) * f
    if t < 0.85:
        x, y = hata((t - 0.15) / 0.7, bx, by, lx, ly)
        kon = -math.degrees(math.atan2(lx - bx, ly - by))
        return x, y, kon, True, False
    if t < 4.4:
        jhuk = 0.0  # ghushi r somoy ektu samne jhuke lunge
        for k in (1.5, 2.3):
            if k - 0.15 < t < k + 0.25:
                jhuk = math.sin(math.pi * (t - (k - 0.15)) / 0.4) * 7
        return lx + jhuk, ly, -90.0, False, False
    x, y = hata((t - 4.4) / 0.7, lx, ly, bx, by)
    kon = -math.degrees(math.atan2(bx - lx, by - ly))
    return x, y, kon, True, False


def fota_bike_aanko(c):  # Fota Jahangir er motorcycle
    global traffic_cholo
    pora = c["dosha"] == "pora"
    mat_dhoro()
    sorao(c["x"], c["y"], 0)
    ghorao(c["kon"], 0, 0, 1)
    if pora:
        f = min(1.0, c["somoy"] / 0.45)
        f = f * f
        sorao(0, 0, 5 * f)
        ghorao(80 * f, 0, 1, 0)  # kat hoye pore jay
    else:
        ghorao(c["hel"], 0, 1, 0)  # bake hela
        if c["dosha"] == "palache" and c["somoy"] < 0.9:
            uthe = math.sin(math.pi * c["somoy"] / 0.9) * 14
            sorao(0, -24, 0)
            ghorao(uthe, 1, 0, 0)  # wheelie pichoner chaka r upor samne othe
            sorao(0, 24, 0)
    box_shuru()
    traffic_cholo = c["chaka"]
    for cy in (-24, 24):
        gol_chaka(0, cy, 11, 6, 22)  # gol chaka ghore
    box(0, 0, 24, 12, 48, 12, (0.75, 0.08, 0.10))  # lal body
    box(0, -6, 31, 11, 22, 4, (0.08, 0.08, 0.09))  # seat
    box(0, 22, 36, 26, 3, 3, (0.15, 0.15, 0.15))  # handle
    box(0, 26, 22, 2.5, 2.5, 22, (0.55, 0.55, 0.58))  # samner fork
    box(0, 27, 30, 8, 2, 6, (1.0, 0.95, 0.6), True)  # headlight
    box(4, -30, 16, 3, 16, 3, (0.70, 0.70, 0.72))  # silencer
    _, _, _, _, shongi_bike = shongi_jayga(c)
    shongi_bike = shongi_bike and not pora  # pore gele duijon i rastay chhitke pore
    if pora:
        box_shesh()
        mat_chharo()
        return
    box(0, 4, 42, 16, 12, 20, (0.10, 0.10, 0.12))  # kalo shirt
    box(0, 6, 58, 9, 9, 9, (0.55, 0.38, 0.25))  # matha
    box(0, 10.8, 59, 8, 1, 2.5, (0.02, 0.02, 0.02))  # kalo chosma
    box(0, 6, 63.5, 9.5, 9.5, 2.5, (0.05, 0.05, 0.05))  # chul
    box(-9, 13, 40, 3.5, 16, 3.5, (0.10, 0.10, 0.12))  # hat handle e
    box(9, 13, 40, 3.5, 16, 3.5, (0.10, 0.10, 0.12))
    for s in (-1, 1):
        box(s * 7, 6, 26, 4, 14, 4, (0.20, 0.22, 0.35))  # pa jeans peg e
    if shongi_bike:
        box(0, -14, 40, 15, 11, 18, (0.85, 0.85, 0.80))  # shongi sada genji
        box(0, -14, 29, 15, 12, 8, (0.20, 0.45, 0.30))  # chek lungi sobuj
        box(0, -14, 54, 8.5, 8.5, 8.5, (0.50, 0.34, 0.22))
        box(0, -13, 59, 9, 9, 2.5, (0.05, 0.05, 0.05))
        box(10, -14, 52, 3.5, 3.5, 13, (0.50, 0.34, 0.22))  # shongi r dan hat upore tola
        box_shesh()
        chapati_aanko(10, -14, 60, 1.0)
        box_shuru()
    box_shesh()
    mat_chharo()


def chhintai_dhulo_aanko(c):  # brake pore jaoar dhulo
    if not c["dhulo"]:
        return
    box_shuru()
    for (x, y, boyosh) in c["dhulo"]:
        f = boyosh / 0.8
        s = (4 + 8 * f) * (1.0 - 0.5 * f * f)  # boro hoy, shesh e chhoto hoye mile jay
        r = 0.58 + 0.12 * f  # rastar rong er kachakachi halka dhushor
        box(x, y, 2 + 5 * f, s, s, s * 0.55, (r, r * 0.98, r * 0.94))
    box_shesh()


def chapati_aanko(x, y, z, map_):  # chapati boro dao
    nach = math.sin(time.time() * 5.0) * 18
    mat_dhoro()
    sorao(x, y, z)
    ghorao(nach, 0, 1, 0)
    m = map_
    box_shuru()
    box(0, 0, 4 * m, 3 * m, 3 * m, 9 * m, (0.30, 0.18, 0.08))  # kather hatol
    box(0, 0, 9 * m, 3.6 * m, 4 * m, 1.6 * m, (0.15, 0.15, 0.16))  # hatol er mukh loha
    for (k, (zz, dy, ch)) in enumerate(((14, 0.0, 6.0), (20, 0.8, 7.0), (26, 1.8, 8.0), (31, 3.0, 8.5))):
        box(0, dy * m, zz * m, 1.2 * m, ch * m, 6.2 * m, (0.78, 0.80, 0.84))  # choora rupali fola baka
    box_shesh()
    jola_box(0, -3.2 * m, 22 * m, 1.5 * m, 1.2 * m, 22 * m, (0.97, 0.98, 1.0))  # dhar er ujjol rekha
    mat_chharo()


def fota_kotha_aanko(x, y):  # Fota Jahangir er mather upore cartoon er
    kotha_bubble(x, y, 100, "TAKA POISA GOHONA JA ASE,", "BHALOY BHALOY DIYA DEN!", px=1.0)


def kotha_bubble(x, y, zc, l1, l2, rong2=(0.75, 0.05, 0.05), px=1.45):  # cartoon kothar bubble
    global bostu_y
    bostu_y = y
    w = max(len(l1), len(l2)) * 6 * px + 14
    h = 2 * 7 * px + 16
    sada = (0.98, 0.98, 0.96)
    by = y - 4
    box_shuru()
    box(x, by, zc, w, 1.5, h - 8, sada)  # majh
    box(x, by, zc, w - 8, 1.5, h, sada)  # upor nich kona gol dekhay
    box(x, by, zc, w - 3, 1.5, h - 3, sada)
    for i in range(4):  # lej Fota r mukher dike nama
        box(x - w * 0.22 + i * 2.5, by, zc - h / 2 - 2 - i * 3, 9 - i * 2, 1.5, 3.2, sada)
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d(l1, x, by - 1.2, zc + 2, px, (0.05, 0.05, 0.05))
    lekha_3d(l2, x, by - 1.2, zc - 7 * px - 4, px, rong2)
    aanka_shesh()
    bostu_y = None


def chhintai_aanko():
    global bostu_y
    if level != 5 or chhintai is None or not dekha_jay(chhintai["y"], 1900, 400):
        return  # shudhu Mohammadpur e
    c = chhintai
    fota_bike_aanko(c)
    if c["dosha"] == "kata" or (c["dosha"] == "ghushi" and c["somoy"] < 2.6):
        fota_kotha_aanko(c["x"], c["y"])
    chhintai_dhulo_aanko(c)
    if c["dosha"] == "ghushi":
        sx, sy, skon, hatche, bike_e = shongi_jayga(c)  # shongi bike theke neme hete ase
        if not bike_e:
            t = c["somoy"]
            pa = t * 11 if hatche else 0.0
            ragi = (not hatche) and any(k - 0.15 < t < k + 0.25 for k in (1.5, 2.3))
            manush_aanko(sx, sy, skon, pa, (0.85, 0.85, 0.80), (0.20, 0.45, 0.30), ragi or not hatche, False)
            bostu_y = c["y"]
            if not hatche:  # shongi r arek hate chapati
                box_shuru()
                kx, ky = sx + 4, sy + 10
                box(kx, ky, 50, 3.2, 3.2, 12, (0.50, 0.34, 0.22))
                box_shesh()
                chapati_aanko(kx, ky, 56, 1.0)
        if "loot_somoy" in c and c.get("loot", 0) > 0:  # pocket theke noter tara rickshaw theke
            f = min(1.0, (c["somoy"] - c["loot_somoy"]) / 1.4)
            hx, hy = sx, sy  # shongi r hat
            if f < 1.0:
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
            elif not bike_e:
                box_shuru()  # shongi taka r bundle mathar upor tule
                box(hx + 10, hy, 70, 3.5, 3.5, 18, (0.50, 0.34, 0.22))
                box(hx + 10, hy, 82, 18, 10, 8, (0.30, 0.68, 0.32))
                box_shesh()
            box_shuru()  # mathar upore lal board koto taka gelo
            box(c["x"], c["y"] - 2, 104, 100, 1.5, 22, (0.97, 0.90, 0.30))
            box_shesh()
            aanka_shuru(GL_QUADS)
            lekha_3d("-%d TAKA" % c["loot"], c["x"], c["y"] - 3, 97, 1.6, (0.75, 0.05, 0.05))
            aanka_shesh()
        bostu_y = None
    elif c["dosha"] == "palache" and c.get("loot", 0) > 0 and c["y"] - gari_y < 900:
        bostu_y = c["y"]
        fx, fy = samner_dik(c["kon"])
        hx, hy = c["x"] + 9 * fy - 14 * fx, c["y"] - 9 * fx - 14 * fy  # bike er sathe ghora jayga
        box_shuru()
        box(hx, hy, 66, 3, 3, 14, (0.50, 0.34, 0.22))  # shongi r tola hat
        box(hx, hy, 76, 16, 9, 7, (0.30, 0.68, 0.32))  # taka r bundle
        box(c["x"], c["y"] - 2, 104, 100, 1.5, 22, (0.97, 0.90, 0.30))
        box_shesh()
        aanka_shuru(GL_QUADS)
        lekha_3d("-%d TAKA" % c["loot"], c["x"], c["y"] - 3, 97, 1.6, (0.75, 0.05, 0.05))
        aanka_shesh()
        bostu_y = None
    elif c["dosha"] == "pora":
        f = min(1.0, c["somoy"] / 0.5)  # duijon bike theke chhitke dui pashe pore
        for (dx, j) in ((-30, (0.10, 0.10, 0.12)), (28, (0.85, 0.85, 0.80))):
            px, py = c["x"] + dx * f, c["y"] + 10 + 18 * f
            mat_dhoro()
            sorao(px, py, 3 + 14 * math.sin(math.pi * f) )
            ghorao(90 * f, 1, 0, 0)
            sorao(-px, -py, 0)
            manush_aanko(px, py, 0, 0, j, (0.25, 0.25, 0.28))
            mat_chharo()


JATRI_DHORON = [  # Taka aay jatri Baper Rasta r moto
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
jatri_pad = None  # opekkha kora jatri
jatri = None  # gari te jatri dict
jatri_thama = 0.0  # pad e koto second theme achi
jatri_birati = 2.0  # porer jatri asar aage
aj_aay = 0  # ei khelay jatri theke koto taka aay holo


def jatri_pad_x(y):  # amar lane er baam dhare futpath er pashe
    if level == 1:
        return rasta_kendro(y) - GRAM_HALF + 42
    return -HALF + 45


def jatri_jayga_khali(y):  # ei y te pad rakha jay?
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
        return False  # underpass e futpath nei
    return True


def jatri_y_khojo(y0, y1):  # y0.y1 er moddhe khali jayga
    for (a, b) in ((y0, y1), (y0, y1 + 500)):
        for i in range(14):
            y = random.uniform(a, b)
            if jatri_jayga_khali(y):
                return y
    return None


def jatri_pad_e(y):  # gari ki ei pad er upore theme ache?
    return abs(gari_y - y) < 65 and abs(gari_x - jatri_pad_x(y)) < 60 and abs(gari_goti) < 25 \
        and not ure_ache()


def jatri_kosto():  # gari dhakka khele dile jatri kosto pay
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
            jatri_pad = None  # pash kete gelen jatri onno gari nilo
            jatri_birati = 3.0
            return
        if jatri_pad_e(jatri_pad["y"]):
            jatri_thama += dt
            if jatri_thama > JATRI_UTHA_SOMOY:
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
    jatri["somoy"] -= dt  # jatri gari te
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
            jatri_namche[0] = {"x": gari_x - 14, "y": gari_y - 10, "t": 0.0, "dhoron": jatri["dhoron"]}
            jatri = None
            jatri_thama = 0.0
            jatri_birati = 2.5
    else:
        jatri_thama = 0.0
        if gari_y - jatri["drop_y"] > 250:
            khobor_dao("Jatri: \"Namar jayga periye gelen! Bhara nai!\"", 2.5)
            jatri = None
            jatri_birati = 3.0


JATRI_UTHA_SOMOY = 1.3  # jatri hete eshe uthte koto second lage
jatri_namche = [None]  # neme hete chole jacche


def jatri_namche_update(dt):
    n = jatri_namche[0]
    if n is not None:
        n["t"] += dt
        if n["t"] > 3.0 or abs(n["y"] - gari_y) > 900:
            jatri_namche[0] = None


def jatri_shuru_level():
    global jatri_pad, jatri, jatri_thama, jatri_birati
    jatri_namche[0] = None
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
    quad_aanko(x - 12, y - 4, x + 12, y + 2, 1.8, (0.95, 0.95, 0.92))  # majhe sada Tk chinho dui dag
    quad_aanko(x - 3, y - 24, x + 3, y + 2, 1.8, (0.95, 0.95, 0.92))
    uthanama = 6 * math.sin(time.time() * 3)  # upore bhase thaka sobuj tir
    box_shuru()
    box(x, y, 60, 2, 2, 120, (0.30, 1.0, 0.45), True)
    box(x, y, 128 + uthanama, 16, 16, 16, (0.30, 1.0, 0.45) if ase_jatri else (1.0, 0.85, 0.15), True)
    box_shesh()
    if ase_jatri:
        d = JATRI_DHORON[dhoron]
        sx, sy = x - 40, y  # kerb er dhare dariye hat tule dake
        f = 0.0
        if jatri_pad is not None and jatri_pad["y"] == y and jatri_thama > 0:
            f = min(1.0, jatri_thama / JATRI_UTHA_SOMOY)
        if f < 0.92:
            tx, ty = gari_x - 16, gari_y - 6
            px, py = sx + (tx - sx) * f, sy + (ty - sy) * f
            kon = -90 if f == 0 else -math.degrees(math.atan2(tx - sx, ty - sy))
            manush_aanko(px, py, kon, time.time() * 9 if f > 0 else 0, d[3], (0.25, 0.25, 0.30), f == 0, False)
            if f == 0 and y - gari_y < 900:
                box_shuru()
                box(sx, y - 2, 86, 92, 1.5, 15, (0.99, 0.96, 0.88))
                box_shesh()
                aanka_shuru(GL_QUADS)
                lekha_3d("MAMA, JABEN?", sx, y - 3, 81, 0.9, (0.08, 0.10, 0.32))
                aanka_shesh()


def jatri_aanko():
    n = jatri_namche[0]
    if n is not None:
        d = JATRI_DHORON[n["dhoron"]]  # neme futpath er dike hete jay
        f = min(1.0, n["t"] / 1.2)
        px = n["x"] - 70 * f
        manush_aanko(px, n["y"] + 10 * f, 90 if f < 1 else 180, time.time() * 9 if f < 1 else 0, d[3], (0.25, 0.25, 0.30), False, False)
    if jatri_pad is not None:
        jatri_pad_aanko(jatri_pad["y"], True, jatri_pad["dhoron"])
    if jatri is not None:
        jatri_pad_aanko(jatri["drop_y"], False, 0)


def jatri_bosha_aanko():  # gari r local e
    if jatri is None:
        return
    d = JATRI_DHORON[jatri["dhoron"]]
    box_shuru()
    box(0, -14, 54, 16, 12, 9, (0.25, 0.25, 0.30))  # kol pa
    box(0, -22, 67, 16, 9, 18, d[3])  # shorir
    box(0, -22, 81, 9, 9, 9, (0.58, 0.40, 0.26))  # matha
    box(0, -22.5, 86, 9.5, 9.5, 2.5, (0.08, 0.08, 0.08))  # chul
    if jatri["dhoron"] == 0:
        box(13, -12, 56, 10, 10, 8, (0.55, 0.25, 0.10))  # khalamma r bajar er bag
        box(13, -12, 62, 6, 6, 5, (0.40, 0.15, 0.45))  # begun
    box_shesh()


# FEATURE 7 Nowrin Level Transitions and Roadwork Diversion

_bondho_cache = {}


def rastar_kaj():  # shohorer level 3 ar e rastar kaj
    if level < 3 or level == 9:
        return []  # 300 feet e rastar kaj nei
    if level == 8:
        return [(y1 + d, y2 + d, sd) for d in (0.0, ANSH) for (y1, y2, sd) in ((950.0, 1100.0, -1), (1750.0, 1900.0, 1), (2550.0, 2700.0, -1))]
    if level == 7:
        return [(3520.0, 3670.0, -1)]  # BRAC campus 1250 ar U loop
    if level == 3:
        return [(950.0, 1100.0, -1)]  # Uttara rastar kaj na
    return []  # rastar kaj shudhu Progoti Soroni te


def kaj_seema(s, tar=False):  # shohore bondho jaygar x seema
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


def khola_majh(oa, ob):  # bondho jaygar pasher khola jaygar majh
    if level == 1:
        return 40.0 if oa < 0 else -40.0
    if oa <= -HALF + 1:
        return (ob - DIVIDER) / 2  # bam pash bondho
    return (-HALF + oa) / 2  # dan pash bondho


kaj_dhakka_baki = 0.0  # rastar kaj er barricade e barbar dhakka


def bondho_e_dhuklo(dhoron_chai):  # gari ki ei dhoroner bondho jaygay
    if ure_ache():
        return None
    off = gari_x - rastar_majh(gari_y)
    for (y1, y2, oa, ob, dhoron) in bondho_jayga():
        if dhoron == dhoron_chai and gari_y + GARI_ADH_LOMBA > y1 and gari_y - GARI_ADH_LOMBA < y2 \
                and off + 24 > oa and off - 24 < ob:
            return (y1, y2, oa, ob)
    return None


def bondho_theke_berao(y1, oa, ob):  # bondho jayga theke gari ke baire thele
    global gari_y, gari_x, gari_goti
    gari_goti *= 0.15
    if gari_y < y1 + 10:
        gari_y = y1 - GARI_ADH_LOMBA - 4  # samne theke pichone thele dey
    else:
        majh = rastar_majh(gari_y)  # pash theke dhukle khola pashe sore
        gari_x = majh + (ob + 25 if oa <= -HALF + 1 or (level == 1 and oa < 0) else oa - 25)


def kaj_update(dt):  # feature 7 rastar kaj er barricade e
    global kaj_dhakka_baki
    kaj_dhakka_baki = max(0.0, kaj_dhakka_baki - dt)
    thela_update(dt)
    jayga = bondho_e_dhuklo("kaj")
    if jayga is not None:
        if kaj_dhakka_baki <= 0:
            kaj_dhakka_baki = 1.5
            dhakka_khelo(12, "Rastar kaj-er barricade-e dhakka", 300)
        bondho_theke_berao(jayga[0], jayga[2], jayga[3])


def gari_gaye_uthbe(t, ny, x=None, kon=None):  # gari t notun y ny te gele amar
    if ure_ache() or gari_atka() and ulta_baki > 0:
        return False
    c, l = TRAFFIC_MAP[t["dhoron"]]
    tx = traffic_x(t) if x is None else x
    if abs(ny - gari_y) > l / 2 + 60 or abs(tx - gari_x) > c / 2 + 60:
        return False
    k = traffic_kon(t) if kon is None else kon
    ami = amar_chaarkona()
    ami = (ami[0], ami[1], ami[2] + 2.0, ami[3] + 2.0, ami[4], ami[5])
    notun = chaarkona_bhed(ami, chaarkona(tx, ny, c / 2, l / 2, k))
    if notun is None:
        return False
    ekhon = chaarkona_bhed(ami, chaarkona(traffic_x(t), t["y"], c / 2, l / 2, traffic_kon(t)))
    if ekhon is None:
        return True  # ekhon lage na, gele lagbe
    return math.hypot(*notun) > math.hypot(*ekhon) + 0.01  # aro bhitore dhukbe


def police_samne(t):  # gari r samne nijer lane e kono police
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    tx = traffic_x(t)
    dik = 1.0 if t["goti"] >= 0 else -1.0
    samne_y = t["y"] + dik * lomba / 2
    gulo = []
    if police is not None:
        gulo.append((police["x"], police["y"]))
    if police_ferot is not None:
        gulo.append((police_ferot[0], police_ferot[1]))
    if police_pora is not None:
        gulo.append((police_pora[0], police_pora[1]))
    for (px, py) in gulo:
        if abs(px - tx) < chora / 2 + 14 and 0 < (py - samne_y) * dik < 70:
            return True
    return False


def bondho_traffic(t, dt):  # traffic o bondho jayga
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
            if t["lane"] + chora / 2 > oa and t["lane"] - chora / 2 < ob and 0 <= samne < 90:  # lane bodle shesh na hole pashe gari
                return "thamo"
            continue
        if t["y"] - gari_y > 1800 or t["y"] - gari_y < -600:
            return "bad"  # shudhu chokher baire thakle shoriye dei
        if 0 < samne < 120:
            return "thamo"
    return None


def michil_aanko(oa, ob, y1, y2):  # Uttara r michil bam ordhek PURO bondho
    t = time.time()
    jama = [(0.95, 0.95, 0.92), (0.15, 0.45, 0.25), (0.85, 0.15, 0.15), (0.20, 0.30, 0.60),
            (0.92, 0.78, 0.25), (0.55, 0.30, 0.55)]
    upore = lafa_vz is not None and y1 - 120 < gari_y < y2 + 60
    n = 0
    y = y1 + 34
    sari = 0
    while y < y2 - 10 and n < 60:
        x = oa + 16 + (13 if sari % 2 else 0)  # sari gulo ekta arekta r fake fake
        while x < ob - 12 and n < 60:
            j = (int(x) * 7 + int(y) + sari) % len(jama)
            kon = 180 if not upore else -math.degrees(math.atan2(gari_x - x, gari_y - y))
            manush_aanko(x + 4 * math.sin(t * 2 + n), y + 3 * math.sin(t * 3 + n), kon, t * 5 + n,
                         jama[j], (0.25, 0.25, 0.28), upore or n % 3 == 0, False)
            x += 26
            n += 1
        y += 24
        sari += 1
    box_shuru()
    box(ob - 3, (y1 + y2) / 2, 30, 2.5, y2 - y1 - 10, 2.5, (0.78, 0.66, 0.38))  # khola diker dhare bansh er beda
    for by in (y1 + 10, (y1 + y2) / 2, y2 - 10):
        box(ob - 3, by, 18, 2.5, 2.5, 36, (0.70, 0.58, 0.32))
    box_shesh()
    cx = (oa + ob) / 2  # banner duita lathi r upore
    w = min(ob - oa - 30, 200)
    box_shuru()
    box(cx - w / 2, y1 + 28, 40, 2, 2, 80, (0.45, 0.30, 0.15))
    box(cx + w / 2, y1 + 28, 40, 2, 2, 80, (0.45, 0.30, 0.15))
    box(cx, y1 + 28, 66, w, 1.5, 26, (0.85, 0.10, 0.12))
    box_shesh()
    aanka_shuru(GL_QUADS)
    lekha_3d("DABI MANTE HOBE", cx, y1 + 26.5, 58, min(2.0, (w - 10) / 90), (1.0, 1.0, 1.0))
    aanka_shesh()
    box_shuru()  # samne bansher barricade ar purono tyre er
    box(cx, y1 + 8, 22, ob - oa - 8, 3, 3, (0.78, 0.66, 0.38))  # anubhumik bansh
    box(cx, y1 + 8, 36, ob - oa - 8, 3, 3, (0.78, 0.66, 0.38))
    for bx in (oa + 8, cx, ob - 8):
        box(bx, y1 + 8, 22, 3, 3, 44, (0.70, 0.58, 0.32))  # khara bansh
    for k, tx in enumerate((oa + 30, cx - 20, ob - 30)):
        for h in range(2 + k % 2):
            box(tx, y1 - 6, 4 + h * 8, 20, 20, 7, (0.08, 0.08, 0.09))  # tyre
            box(tx, y1 - 6, 4 + h * 8, 10, 10, 7.4, (0.30, 0.30, 0.32))
    plac = [(oa + 40, y1 + 70), (cx + 10, y1 + 110), (ob - 40, y1 + 75)]
    for (px, py) in plac:
        box(px, py, 60, 2, 2, 40, (0.45, 0.30, 0.15))
        box(px, py - 1, 86, 64, 1.5, 22, (0.97, 0.96, 0.90))
    box_shesh()
    aanka_shuru(GL_QUADS)
    for i, (px, py) in enumerate(plac):
        lekha_3d(("AMADER", "DABI", "NAYYO")[i], px, py - 2, 90, 1.0, (0.80, 0.08, 0.10))
        lekha_3d(("DABI", "MANTE HOBE", "BICHAR CHAI")[i], px, py - 2, 80, 0.6, (0.10, 0.12, 0.35))
    aanka_shesh()


def excavator_aanko(x, y, dik):  # holud excavator
    t = time.time()
    mat_dhoro()
    sorao(x, y, 0)
    box_shuru()
    box(-18, 0, 7, 10, 70, 14, (0.15, 0.15, 0.15))  # chain
    box(18, 0, 7, 10, 70, 14, (0.15, 0.15, 0.15))
    box(0, 0, 22, 52, 56, 18, (0.95, 0.75, 0.10))  # body
    box(-10, -8, 44, 22, 26, 26, (0.95, 0.75, 0.10))  # cabin
    box(-10, -21.5, 46, 18, 1, 18, (0.35, 0.50, 0.60))  # cabin er kach
    box(14, 14, 34, 18, 18, 8, (0.20, 0.20, 0.20))  # engine
    box_shesh()
    sorao(10, -20, 34)  # boom kandh theke upore samne
    ghorao(dik * 0, 0, 0, 1)
    ghorao(-(40 + 12 * math.sin(t * 1.2)), 1, 0, 0)
    box(0, 0, 32, 8, 8, 64, (0.95, 0.72, 0.08))
    sorao(0, 0, 64)
    ghorao(-(70 + 25 * math.sin(t * 1.2 + 1.0)), 1, 0, 0)
    box(0, 0, 25, 6, 6, 50, (0.95, 0.72, 0.08))
    sorao(0, 0, 50)
    ghorao(-(30 + 35 * math.sin(t * 1.2 + 2.0)), 1, 0, 0)
    box(0, 4, 4, 16, 14, 12, (0.30, 0.30, 0.30))  # bucket
    mat_chharo()


def rastar_kaj_aanko():
    global bostu_y
    for (y1, y2, s) in rastar_kaj():
        if not dekha_jay(y1, 1900, 300) and not dekha_jay(y2, 1900, 300):
            continue
        oa, ob = kaj_seema(s)
        seema = ob if s < 0 else oa  # khola lane er dike barricade
        bostu_y = y1
        if level == 3:
            michil_aanko(oa, ob, y1, y2)  # Uttara michil rasta atkeche
            thela_aanko()  # samne dhalu thelagari
        else:
            quad_aanko(oa + 14, y1 + 30, ob - 14, y2 - 30, 1.7, (0.30, 0.22, 0.16))  # khora gorto ar mati r stup
            quad_aanko(oa + 22, y1 + 40, ob - 22, y2 - 40, 1.8, (0.16, 0.12, 0.09))
            for k in range(3):
                golok(oa + 30 + (k * 23) % (ob - oa - 50), y1 + 45 + k * (y2 - y1 - 80) / 2.0, 6, 16, (0.48, 0.36, 0.22))
            if level == 8:
                excavator_aanko((oa + ob) / 2, (y1 + y2) / 2, 1 if s < 0 else -1)
        box_shuru()
        y = y1  # dorakata barricade lal sada khola
        i = 0
        while y < y2:
            box(seema, y + 15, 14, 4, 28, 12, (0.95, 0.30, 0.05) if i % 2 == 0 else (0.97, 0.97, 0.95))
            box(seema, y + 3, 6, 3, 3, 12, (0.20, 0.20, 0.20))
            y += 30
            i += 1
        for yy in (y1, y2):  # shuru r ar sesh er barricade
            box((oa + ob) / 2, yy, 14, ob - oa - 6, 4, 12, (0.95, 0.30, 0.05))
            box((oa + ob) / 2, yy - 0.5, 14, (ob - oa) * 0.5, 4, 4, (0.97, 0.97, 0.95))
        by = y1 - 260  # diversion board aage, futpath e
        bx = -HALF - 30
        box(bx, by, 40, 4, 4, 80, (0.30, 0.30, 0.32))
        box(bx + 3, by, 92, 2, 90, 44, (1.0, 0.55, 0.05))

        tir = 1 if s < 0 else -1  # ar x dike na x dike
        box(bx + 4.4, by, 84, 1, 40, 6, (0.10, 0.10, 0.10))
        box(bx + 4.4, by + tir * 18, 88, 1, 10, 4, (0.10, 0.10, 0.10))
        box(bx + 4.4, by + tir * 18, 80, 1, 10, 4, (0.10, 0.10, 0.10))
        lekha_pashe("DIVERSION", bx + 4.6, by, 98, 1.45, (0.10, 0.10, 0.10))  # board er sathe i
        if level == 8:
            mx, bw = (oa + ob) / 2, (ob - oa) * 0.72  # barricade er upore holud kaj er board
            for o in (-bw / 2 + 4, bw / 2 - 4):
                box(mx + o, y1 + 1, 30, 3, 3, 40, (0.30, 0.30, 0.32))
            box(mx, y1 - 2.5, 40, bw + 4, 2, 34, (0.10, 0.10, 0.10))
            box(mx, y1 - 3.5, 40, bw, 2, 30, (1.0, 0.82, 0.08))
            px = min(1.6, (bw - 8) / (14 * 6))
            lekha_3d("KAJ CHOLCHE", mx, y1 - 5, 45, px, (0.10, 0.10, 0.10))
            lekha_3d("PROGOTI SORONI", mx, y1 - 5, 31, px, (0.75, 0.10, 0.08))
        box_shesh()
        for k in range(6):  # cone er sari rasta shoru hocche
            f = k / 5.0
            cx = oa + 10 + (seema - oa - 10) * f if s < 0 else ob - 10 - (ob - 10 - seema) * f
            cone(cx, y1 - 140 + f * 130)
        mx = (oa + ob) / 2  # kormi ar excavator
        manush_aanko(mx - 20, y1 + 70, 30, time.time() * 4, (1.0, 0.50, 0.05), (0.25, 0.25, 0.30))
        manush_aanko(mx + 15, y2 - 60, -150, 0, (1.0, 0.50, 0.05), (0.25, 0.25, 0.30))
        if level == 8 or (y2 - y1) > 180:
            ex, ey = mx, (y1 + y2) / 2
            bostu_y = ey
            box_shuru()
            box(ex, ey, 10, 30, 50, 12, (0.15, 0.15, 0.15))  # chain
            box(ex, ey, 30, 34, 40, 22, (0.95, 0.75, 0.10))  # shorir
            box(ex - 6, ey - 8, 52, 18, 18, 22, (0.95, 0.75, 0.10))  # cabin
            box(ex - 6, ey - 8, 53, 19, 14, 12, (0.30, 0.42, 0.52))
            box(ex + 8, ey + 30, 60, 6, 50, 6, (0.95, 0.75, 0.10))  # hat
            box(ex + 8, ey + 56, 38, 6, 6, 46, (0.95, 0.75, 0.10))
            box(ex + 8, ey + 60, 14, 16, 12, 10, (0.30, 0.30, 0.30))  # balti
            box_shesh()
        bostu_y = None


def kaj_shuru_level():
    global kaj_dhakka_baki, lafa_vz, thela_upor
    kaj_dhakka_baki = 0.0
    lafa_vz = None
    thela_upor = False
    global laf_kon, laf_lafano, laf_dhulo
    laf_kon, laf_lafano, laf_dhulo = 0.0, False, []


THELA_UCHU = 38.0  # Uttara r oborodh er samne thelagari ramp
THELA_LAF_GOTI = 230.0  # er cheye jore uthle laf diye oborodh paar
MAATIR_TAN = 520.0  # laf er por niche nama gravity
lafa_vz = None  # laf dile upor niche goti None laf nei
thela_upor = False


def thela():
    if level != 3:
        return None
    for (y1, y2, s) in rastar_kaj():
        oa, ob = kaj_seema(s)
        return ((oa + ob) / 2, y1 - 150, y1 - 40)
    return None


laf_kon = 0.0  # laf er somoy rickshaw er nak koto degree
laf_goti = 0.0  # laf er somoy samner goti
laf_lafano = False  # matite pore ekbar chhoto lafano hoyeche
laf_dhulo = []  # namar somoy dhulo x, y, boyosh


def laf_kon_update(dt):  # thelay uthle nak dhal er sathe upore
    global laf_kon, laf_dhulo
    if thela_upor:
        th = thela()
        lokkho = math.degrees(math.atan2(THELA_UCHU, th[2] - th[1])) if th else 0.0
    elif lafa_vz is not None:
        lokkho = max(-16.0, min(18.0, lafa_vz / 260.0 * 18.0))
    else:
        lokkho = 0.0
    laf_kon += (lokkho - laf_kon) * min(1.0, 7 * dt)
    for d in laf_dhulo:
        d[2] += dt
    laf_dhulo = [d for d in laf_dhulo if d[2] < 0.9]


def thela_update(dt):  # thelagari te uthle gari dhal beye upore
    global gari_z, lafa_vz, thela_upor, kapuni_baki, laf_lafano, laf_goti, gari_goti, gari_y
    laf_kon_update(dt)
    if lafa_vz is not None:
        if gari_z > 0.5 and laf_goti > 0:
            gari_goti = laf_goti  # akashe goti eki thake
        gari_z += lafa_vz * dt
        lafa_vz -= MAATIR_TAN * dt
        if gari_z <= 0:
            gari_z = 0.0
            if lafa_vz < -150:
                kapuni_baki = 0.3
                for k in range(10):  # charpashe dhulo ore
                    a = 2 * math.pi * k / 10
                    laf_dhulo.append([gari_x + math.cos(a) * 26, gari_y + math.sin(a) * 34, 0.0])
                if not laf_lafano:
                    laf_lafano = True
                    lafa_vz = -lafa_vz * 0.22  # chhoto ekta lafiye thame spring er moto
                    khobor_dao("Dhap! Oborodh paar!", 1.5)
                    return
            lafa_vz = None
            laf_lafano = False
        return
    th = thela()
    if th is None or ura_obostha is not None:
        return
    tx, ty1, ty2 = th
    upore = abs(gari_x - tx) < 34 and ty1 <= gari_y <= ty2 and (gari_goti > 0 or thela_upor)
    if upore:
        thela_upor = True
        gari_z = THELA_UCHU * (gari_y - ty1) / (ty2 - ty1)
    elif thela_upor:
        thela_upor = False
        if gari_y > ty2 and gari_goti > THELA_LAF_GOTI:
            kaj = [k for k in rastar_kaj()]  # laf shob somoy michil er onek pore nambe
            michil_shesh = kaj[0][1] if kaj else ty2 + 200
            dur = max(120.0, michil_shesh + 170.0 - gari_y)
            T = 1.1  # shob gotite eki rokom sundor laf
            laf_goti = dur / T
            lafa_vz = (MAATIR_TAN * T * T / 2.0 - gari_z) / T
            gari_goti = laf_goti
            khobor_dao("Thelay chore URAAAN!", 1.5)
        elif gari_y > ty2:
            gari_y = ty2 - 1.0  # aste uthle thelagari r matha theke
            gari_goti = -170.0
            gari_z = THELA_UCHU
            thela_upor = True
            khobor_dao("Aste uthle laf hoy na! Pichone neme abar JORE uthun", 2.0)
        else:
            lafa_vz = 0.0  # pash pichon diye neme gele shudhu niche
    elif 0 < ty1 - gari_y < 450 and gari_goti > 60:
        khobor_dao("Samne oborodh! Thelagari-te jore uthe uran, na hole pash diye jan", 0.6)


def thela_aanko():  # kather thelagari dhalu kore rakha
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
    for i in range(7):  # kather pata
        box(-27 + i * 9, lomba / 2, 2, 7.5, lomba, 3, (0.60, 0.42, 0.24) if i % 2 else (0.52, 0.36, 0.20))
    box(-29, lomba / 2, 4, 3, lomba + 30, 4, (0.40, 0.28, 0.16))  # pasher kath ar hatol
    box(29, lomba / 2, 4, 3, lomba + 30, 4, (0.40, 0.28, 0.16))
    box_shesh()
    mat_chharo()
    box_shuru()
    for sx in (-33, 33):  # boro kather chaka shesh mathay
        box(tx + sx, ty2 - 8, THELA_UCHU / 2 + 2, 4, 40, 40, (0.30, 0.20, 0.12))
        box(tx + sx, ty2 - 8, THELA_UCHU / 2 + 2, 4.5, 8, 8, (0.55, 0.55, 0.58))
    box(tx, ty2 - 8, THELA_UCHU / 2 + 2, 66, 3, 3, (0.30, 0.30, 0.32))  # chaka r rod
    box_shesh()
    bostu_y = None
    if laf_dhulo:
        box_shuru()
        for (dx, dy, boyosh) in laf_dhulo:
            f = boyosh / 0.9
            sz = (5 + 12 * f) * (1.0 - 0.6 * f * f)
            r = 0.58 + 0.14 * f
            box(dx + (dx - gari_x) * f * 0.8, dy + (dy - gari_y) * f * 0.6, 3 + 6 * f, sz, sz, sz * 0.6,
                (r, r * 0.97, r * 0.92))
        box_shesh()


GATE_Y = 2 * ANSH  # elakar shesh er gate checkpoint
DHOKA_DUR = 380  # gate periye eto dur gele


def notun_elakay_dhuko():  # feature 7 gate checkpoint periye shoja
    global gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, camera_dik, cam_gari_x, traffic
    global lifespan, dhakka
    purono_level = level
    purono_y = gari_y
    goti, dik, ghurni, cdik = gari_goti, gari_dik, gari_ghurni, camera_dik
    dhore_rakho = []
    if purono_level >= 2:
        dhore_rakho = [t for t in traffic if -300 < t["y"] - gari_y < 700  # shohor theke shohor
                       and not ("ramp_s" in t or "u_opekkha" in t or (t["lane"] < 0 and t["goti"] < 0))]
    sor_x = rastar_majh(GATE_Y)
    x_purono = gari_x
    jibon, dh = lifespan, dhakka
    level_shuru(purono_level + 1)
    lifespan, dhakka = jibon, dh  # Lifespan nije bare na
    gari_y = (purono_y - GATE_Y)  # gate notun elakar 0 board samne
    bam, dan = rasta_seema()  # porer elaka gate er opare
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
    global ambulance
    moham_bola.clear()
    jfp_bola[0] = False
    tar_bola.clear()
    ambulance = None
    amb_ghori[0] = random.uniform(15.0, 35.0)
    global level, gari_x, gari_y, gari_dik, gari_goti, gari_ghurni, camera_dik  # notun level rickshaw shuru te
    global lifespan, dhakka, level_somoy, obostha, gas_baki, brake_baki, ghuri_baki, jor_brake_baki
    global ai_bola_baki, ai_ager_y, chalok_kotha
    if chalok_kotha is not None and "AI CAMERA" in chalok_kotha[0]:
        chalok_kotha = None  # Gulshan er AI CAMERA kotha porer elakay
    ai_bola_y.clear()
    michil_bola[0] = False
    ai_bola_baki = False
    ai_ager_y = -1e9
    global traffic_level, signal_level, pothchari_level, police, jonota, gari_uthano, police_ferot, tar_chhera
    global chhintai, chhintai_shesh, jonota_dhora
    level = n
    rastar_map_thik_koro()
    gari_y = 300.0
    if level == 1:
        gari_x = rasta_kendro(gari_y) + GRAM_BAM_LANE  # gramer rastay o baam lane e
    else:
        gari_x = shuru_lane_x()
    gari_dik = 0.0
    camera_dik = 0.0
    gari_goti = 0.0
    gari_ghurni = 0.0
    gas_baki = brake_baki = ghuri_baki = jor_brake_baki = 0.0
    lifespan = 100.0
    dhakka = 0
    level_somoy = 0.0
    obostha = "khela"
    traffic_level = 0  # notun level abar shuru
    signal_level = 0  # signal, pothchari o notun kore
    pothchari_level = 0
    police = None
    police_ferot = None
    tar_chhera = False
    jonota = []
    jonota_dhora = None
    gari_uthano = 0.0
    chhintai = None
    chhintai_shesh = False
    jatri_shuru_level()  # feature 6 jatri
    charge_shuru_level()  # feature 2
    ura_shuru_level()  # feature 3
    kaj_shuru_level()  # feature 7
    ulta_shuru_level()  # feature 8
    bidyut_shuru_level()  # feature 9
    if not NOTUN_SHESH_UI:
        khobor_dao("Level %d: %s" % (level, LEVEL_NAM[level]), 3.0)


def gate_x():
    return rasta_kendro(GATE_Y) if level == 1 else -HALF / 2


def gate_aanko():  # level er shesh e torun shajano gate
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
    box(k, y, 150, adh * 2 + 30, 6, 34, (0.10, 0.55, 0.28))  # sobuj banner
    box(k, y - 3.5, 150, adh * 2 + 10, 1, 24, (0.85, 0.12, 0.15))  # lal majhe
    if level < 9:  # banner e porer elakar nam
        nam_lekha = LEVEL_NAM[level + 1].upper().replace(" AND ", " ").split(" / ")[0]
    else:
        nam_lekha = "SHESH! PURBACHAL"
    pixel = min(3.0, (adh * 2 - 10) / (len(nam_lekha) * 6 + 2))
    aanka_shuru(GL_QUADS)
    lekha_3d(nam_lekha, k, y - 4.6, 150 - 3.5 * pixel, pixel, (1.0, 0.95, 0.80))
    aanka_shesh()
    n = 14  # gada ful er mala jhule ache
    for i in range(n + 1):
        f = i / float(n)
        x = k - adh + 2 * adh * f
        jhul = 18 * math.sin(math.pi * f)
        golok(x, y - 5, 130 - jhul, 3.5, (1.0, 0.55, 0.05) if i % 2 else (1.0, 0.80, 0.10))
    adh_r = adh - 22  # rastay sada kalo shesh dag
    aanka_shuru(GL_QUADS)
    for j in range(int(adh_r * 2 / 12)):
        x1 = k - adh_r + j * 12
        for r in range(2):
            rong = (0.95, 0.95, 0.95) if (j + r) % 2 == 0 else (0.08, 0.08, 0.08)
            quad_v(x1, y - 12 + r * 12, x1 + 12, y + r * 12, 1.6, rong)
    aanka_shesh()


def porer_elaka_aanko():  # feature 7 Baper Rasta r moto
    global level, gari_y, gari_x, CLIP_NICHE
    asol = (level, gari_y, gari_x)
    sor_x = rastar_majh(GATE_Y)  # gramer aka baka rasta r majh shohore 0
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

# FEATURE 8 Nowrin Vehicle Collision Response and Rollover


ULTA_SOMOY = 2.8
ulta_baki = 0.0
ulta_dik = 1
ghora_somoy = 0.0  # koto second dhore beshi jore ghurche
dhakka_ghurni = 0.0  # dhakka r por gari koto jore ghurche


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


truck_shesh_baki = 0.0  # truck dhakka r por ulte jaoar animation


truck_nam = "Truck"


def truck_dhakka(nam="Truck"):  # bus truck pickup er sathe dhakka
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


def ulta_kon():  # ulte jaoar somoy gari koto degree gorieche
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


def ulta_uchu():  # gorie jaoar somoy gari r shobcheye nicher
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


def ulta_update(dt):  # feature 8 truck dhakka r por Game Over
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
    if abs(dhakka_ghurni) > 0.5:  # dhakka r por jhakuni diye ghora
        gari_dik += dhakka_ghurni * dt
        dhakka_ghurni *= math.exp(-7 * dt)
    if ulta_baki <= 0 and not ure_ache() and abs(gari_ghurni) > 27 and gari_goti > 250:  # beshi gotite puro ghurale ulte jay
        ghora_somoy += dt
        if 0.15 < ghora_somoy < 0.15 + dt * 1.5:
            khobor_dao("Sabdhan! Ulte jacchen!", 1.0)
        if ghora_somoy > 0.5:
            ghora_somoy = 0.0
            ulte_jao("Jore ghurte giye auto ulte gelo!")
    else:
        ghora_somoy = max(0.0, ghora_somoy - dt)


def ulta_shahajjo_aanko():  # gari ulte gele 2 jon lok ese thele soja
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


def din_kothin(proti, sorbochcho):  # notun din e kothin er gun
    return min(sorbochcho, 1.0 + proti * (din - 1))


def arek_khep():  # K level 9 er por abar gramer rasta theke
    global din, din_banner, battery, aj_aay
    din += 1
    battery = 100.0
    aj_aay = 0
    level_shuru(1)
    din_banner = 5.0


def abar_shuru():  # R chaple puro khela notun kore
    global taka, khoti, auto_chalano, battery, aj_aay, din, mot_somoy, mot_jatri, din_banner, masud_gona
    din, mot_somoy, mot_jatri, din_banner = 1, 0.0, 0, 0.0
    masud_gona = 0
    taka = SHURU_TAKA
    aj_aay = 0
    battery = 100.0
    khoti = 0
    auto_chalano = False
    level_shuru(1)


def dhakka_khelo(koto, karon, khotir_taka=0):  # onno feature gulo
    global lifespan, dhakka, khoti, kapuni_baki
    global dhakka_ghurni
    if auto_chalano:
        kapuni_baki = 0.25  # cheat X chalok
        khobor_dao("Dhakka! %s  (cheat: mafi)" % karon, 1.2)
        return
    lifespan = max(0.0, lifespan - 10)  # spec protiti sadharon dhakka y Lifespan
    dhakka += 1
    if ulta_baki <= 0:  # feature 8 dhakka r dhakkay gari jhakuni
        dhakka_ghurni = random.choice([-1, 1]) * random.uniform(60, 120)
    khoti += khotir_taka
    kapuni_baki = 0.4
    global lal_baki
    lal_baki = 0.35
    khobor_dao("Dhakka! %s  (%d/10)" % (karon, dhakka))
    jatri_kosto()
    if dhakka >= 10 or lifespan <= 0:
        khela_shesh("10 ta dhakka / Lifespan shesh")

# FEATURE 9 Nowrin Power Line Hazards and Electrical Crash Animation

URA_TAR_Y = {1: [2350.0]}  # Bondho jayga y1, y2, oa, ob, dhoron


def chhera_tar():  # y, pash ekta chhera tar rastar ek
    if level == 7:
        return [(650.0, 1)]  # U loop er aage dan lane e
    if level == 9:
        return [(3450.0, -1)]  # underpass er pore
    return [(1950.0, -1 if level % 2 else 1)]


def uchu_tar():
    if level == 1:
        return [2350.0]
    if level == 9:
        return [1100.0, 1600.0, 2100.0, 2550.0]  # 300 feet urar pothe onek tar
    if level == 7:
        return [3350.0]  # U loop er pore
    return [1350.0] + ([2600.0] if level >= 4 else [])


TAR_CHORA = 55.0  # chhera tar rastay koto chora jayga jure


def tar_seema(s):  # chhera tar er mati te pora ongsho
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
        ura_obostha = "pore"  # urontu obosthay shock niche pore jabe
        dhakka_khelo(30, karon, 500)
        khela_shesh("Bidyut-er tar-e shock: " + karon)
        return
    lifespan = max(0.0, lifespan - 20)  # rastay pora chhera tar
    khoti += 500
    khobor_dao(karon + "  (Lifespan -20%)", 2.0)
    if lifespan <= 0:
        khela_shesh("Bidyut-er tar-e shock: " + karon)


def bidyut_update(dt):  # feature 9 shock er shomoy gona
    global bidyut_baki, gari_z, ura_obostha, pakha
    if bidyut_baki > 0:
        bidyut_baki = max(0.0, bidyut_baki - dt)
    if ura_obostha == "pore":
        gari_z = max(0.0, gari_z - 260 * dt)  # shock kheye uronto gari pore jacche
        pakha = max(0.0, pakha - dt * 2)
        if gari_z <= 0:
            ura_obostha = None
    jayga = bondho_e_dhuklo("tar")
    if jayga is not None:
        if auto_chalano:
            khobor_dao("Cheat: tar-er pash theke sorano holo", 1.0)  # cheat e shock nei
        else:
            shock_khao("Chhera tar-e shock! 11000 volt")
        bondho_theke_berao(jayga[0], jayga[2], jayga[3])
    if ure_ache() and ura_obostha != "pore":  # uronto gari uchu tar e
        for y in uchu_tar():
            if 0 < y - gari_y < 450 and 110 < gari_z < 235:
                khobor_dao("Samne bidyut-er tar! W chepe upore uthun!", 0.6)
        for y in uchu_tar():
            if abs(gari_y - y) < 14 and 120 < gari_z < 220:
                shock_khao("Uchu tar-e lege shock!")
                break


def tar_aanko():
    global bostu_y
    for (y, s) in chhera_tar():  # 1 chhera tar
        if not dekha_jay(y, 1700, 300):
            continue
        bostu_y = y
        majh = rastar_majh(y)
        ta, tb = tar_seema(s)
        if level == 1:
            kx = majh + s * (GRAM_HALF + 18)
            mati = (majh + tb, majh + ta) if s > 0 else (majh + ta, majh + tb)  # khuti r dik theke rastar bhitore
        else:
            kx = -HALF - 12 if s < 0 else -DIVIDER - 4
            mati = (ta, tb) if s < 0 else (tb, ta)
        khuti_rong = (0.42, 0.33, 0.24) if level == 1 else (0.55, 0.55, 0.53)
        box_shuru()
        box(kx, y, 62, 6, 6, 124, khuti_rong)
        box(kx, y, 118, 26, 3, 3, khuti_rong)
        bdx = kx - s * 10 if level == 1 else kx  # sotorkota board BIPOD! 11000 VOLT
        box(bdx, y - 40, 30, 3, 3, 60, (0.30, 0.30, 0.32))
        box(bdx, y - 41.5, 58, 30, 1, 22, (0.90, 0.10, 0.10))
        box(bdx, y - 42.2, 58, 24, 1, 5, (0.97, 0.97, 0.95))
        box(bdx, y - 42.2, 66, 6, 1, 4, (1.0, 0.85, 0.10))
        box_shesh()
        aanka_shuru(GL_QUADS)  # tar khuti r matha theke jhule mati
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
        if dekha_jay(y, 900, 300):  # tar er matha theke phuliki ar choto jhilik
            phuliki(mati[1], y + 8 * math.sin(n * 1.7), 2, 10, 7)
            if random.random() < 0.5:
                aanka_shuru(GL_QUADS)
                rong_dao(0.7, 0.9, 1.0)
                jhilik_rekha(mati[1], y, 2, mati[1] + random.uniform(-15, 15), y + random.uniform(-15, 15), 14, 3, 0.6)
                aanka_shesh()
    for y in uchu_tar():  # 2 uchu tar dui pashe lohar tower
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
            box(tx, y, 160, 16, 1.5, 14, (0.90, 0.10, 0.10))  # lal board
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


def bidyut_gari_aanko():  # gari r local e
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
        t = time.time()  # kalo dhoa upore uthche
        for i in range(4):
            f = ((t * 0.8 + i * 0.25) % 1.0)
            golok(-10 + i * 6, -10 + 6 * math.sin(i + t), 70 + f * 80, 6 + f * 10,
                  (0.25 + f * 0.4, 0.25 + f * 0.4, 0.27 + f * 0.4))


def bidyut_shuru_level():
    global bidyut_baki
    bidyut_baki = 0.0

# SADHARON 5 common
def idle():
    global ager_somoy, camera_dik, fps, fps_gona, fps_shuru, DEKHA, DEKHA_LOKKHO
    global obostha, level_somoy, khobor_baki, kapuni_baki, pichone_baki, goti_dekhano, lal_baki
    ekhon = time.time()
    if ager_somoy is None:
        ager_somoy = ekhon
        fps_shuru = ekhon
    dt = min(0.07, ekhon - ager_somoy)  # dhir PC te o khela dhir hoye jay na
    ager_somoy = ekhon

    fps_gona += 1  # FPS mapa dhir PC hole kom dur porjonto
    if ekhon - fps_shuru >= 1.0:
        fps = fps_gona / (ekhon - fps_shuru)
        fps_gona = 0
        fps_shuru = ekhon
        nich, upor = (750, 1000) if HALKA else (1150, 1600)  # lokkho 60 FPS kom hole dur er jinish kom
        if fps < 50 and DEKHA_LOKKHO > nich:
            DEKHA_LOKKHO -= 100
        elif fps > 60 and DEKHA_LOKKHO < upor:
            DEKHA_LOKKHO += 100
        DEKHA_LOKKHO = max(nich, min(upor, DEKHA_LOKKHO))
    DEKHA += max(-40.0 * dt, min(40.0 * dt, DEKHA_LOKKHO - DEKHA))  # dur er shima dhire dhire sore

    khobor_baki = max(0.0, khobor_baki - dt)
    kapuni_baki = max(0.0, kapuni_baki - dt)
    lal_baki = max(0.0, lal_baki - dt)
    pichone_baki = max(0.0, pichone_baki - dt)
    goti_dekhano += (kmh() - goti_dekhano) * min(1.0, dt * 8)  # meter er kata mosrin
    camera_update(dt)  # Feature 1 Emon camera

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
        ambulance_update(dt)  
        bhasa_update(dt)  
        charge_lekha_update(dt) 
        signal_update(dt)
        pedestrian_update(dt)
        chhintai_update(dt)
        jatri_update(dt)
        jatri_namche_update(dt)  
        if level >= 9 and gari_y >= GATE_Y:  # gate checkpoint paar holo
            obostha = "jitse"
        elif level < 9 and gari_y >= GATE_Y + DHOKA_DUR:
            notun_elakay_dhuko()  # Feature 7 Nowrin gate paar tarpor porer level
    global din_banner
    if din_banner > 0:
        din_banner = max(0.0, din_banner - dt)
    glutPostRedisplay()


def keyboard_listener(key, x, y):  # shob key ekhane ase
    if sadharon_key(key):
        return
    if camera_key(key):  # feature 1 C, V
        return
    if obostha != "khela":
        return
    if charge_key(key):  # feature 2 E
        return
    if horn_key(key):  # feature 1 H
        return
    if gari_atka():  # ulte geche shock chalano jay na
        return
    if ura_key(key):  # feature 3 F
        return
    chalano_key(key)  # feature 1 W S Space A D, X cheat


def grafix_bodlao():  # G graphics HIGH tarpor LOW
    global HALKA, LOD_DUR, CHHOTO_DUR, CHHOTO_ANUPAT, DEKHA_LOKKHO
    HALKA = not HALKA
    if HALKA:
        LOD_DUR, CHHOTO_DUR, CHHOTO_ANUPAT = 450.0, 250.0, 0.02
        DEKHA_LOKKHO = 900
    else:
        LOD_DUR, CHHOTO_DUR, CHHOTO_ANUPAT = 900.0, 450.0, 0.012
        DEKHA_LOKKHO = 1400
    khobor_dao("GRAPHICS: " + ("LOW (beshi FPS)" if HALKA else "HIGH") + "  [G]", 2.0)


def sadharon_key(key):  # R notun kore shuru
    global obostha
    if key in (b'r', b'R'):
        abar_shuru()
        return True
    if key in (b'g', b'G'):
        grafix_bodlao()
        return True
    if key in (b'm', b'M'):  # M brishti chalu bondho
        brishti_bodlao()
        return True
    if key in (b'n', b'N'):  # din raat er chabi ek jaygay bodlalei hoy
        din_raat_bodlao()
        return True
    if obostha == "jitse" and key in (b'b', b'B'):
        obostha = "hishab"  # bari firi din er hishab dekhe khela shesh
        return True
    if obostha == "jitse" and key in (b'k', b'K'):
        arek_khep()  # arek khep abar gram theke, porer din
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


def chhobi2d(x1, y1, x2, y2, rong, z=-0.5):  # 2D chaarkona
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


def porda(lines, rong=(0.08, 0.10, 0.14)):  # majhkhane boro panel
    w, h = 520, 40 + 30 * len(lines)
    x1 = (JANALA_W - w) / 2
    y1 = (JANALA_H - h) / 2
    chhobi2d(x1 - 4, y1 - 4, x1 + w + 4, y1 + h + 4, (0.98, 0.78, 0.12))
    chhobi2d(x1, y1, x1 + w, y1 + h, rong, -0.45)
    y = y1 + h - 40
    for (text, r, font) in lines:
        lekha(x1 + 30, y, text, r, font)
        y -= 30


KMH_BHAG = 12.0  # khelar goti 12 km h
goti_dekhano = 0.0  # speedometer e dhire dhire sora km h


def kmh():
    return abs(gari_goti) / KMH_BHAG


SAT_SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd",
           "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def gol_chouko(x1, y1, x2, y2, r, z):  # gol kona chaarkona
    for (a1, b1, a2, b2) in ((x1 + r, y1, x2 - r, y2), (x1, y1 + r, x1 + r, y2 - r), (x2 - r, y1 + r, x2, y2 - r)):
        bindu(a1, b1, z); bindu(a2, b1, z); bindu(a2, b2, z); bindu(a1, b2, z)
    for (kx, ky, shuru) in ((x2 - r, y2 - r, 0), (x1 + r, y2 - r, 90), (x1 + r, y1 + r, 180), (x2 - r, y1 + r, 270)):
        for i in range(4):
            t1, t2 = math.radians(shuru + i * 22.5), math.radians(shuru + (i + 1) * 22.5)
            bindu(kx, ky, z)
            bindu(kx + math.cos(t1) * r, ky + math.sin(t1) * r, z)
            bindu(kx + math.cos(t2) * r, ky + math.sin(t2) * r, z)
            bindu(kx + math.cos(t2) * r, ky + math.sin(t2) * r, z)


def sat_ank(text, x, y, w, h, t, z):  # 7 segment er moto mota digital shonkha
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


def speedometer_aanko(x2, y1):  # electric gari r driving display er moto
    W, H = 196.0, 96.0
    x1, y2 = x2 - W, y1 + H
    v = int(goti_dekhano + 0.5)
    pichone = gari_goti < -1
    aanka_shuru(GL_QUADS)
    rong_dao(0.55, 0.57, 0.60)
    gol_chouko(x1 - 2, y1 - 2, x2 + 2, y2 + 2, 14, -0.56)  # patla kinara
    rong_dao(0.94, 0.95, 0.96)
    gol_chouko(x1, y1, x2, y2, 12, -0.55)  # fikka sada panel
    txt = str(v)  # boro goti 7 segment, majh bam e
    dw, dh, dt = 17.0, 34.0, 4.0
    tw = len(txt) * dw + (len(txt) - 1) * dt * 1.3
    rong_dao(*((0.80, 0.12, 0.10) if v >= 32 else (0.10, 0.11, 0.13)))
    sat_ank(txt, x1 + 58 - tw / 2, y1 + 26, dw, dh, dt, -0.5)
    rx1, rx2, ry1, ry2 = x1 + 118, x2 - 10, y1 + 30, y2 - 8  # dane lane e rickshaw upor theke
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
    rong_dao(0.10, 0.10, 0.10)  # chaka
    for (wx, wy) in ((-9, -10), (9, -10), (0, 13)):
        bindu(mx + wx - 2, my + wy - 3, -0.51); bindu(mx + wx + 2, my + wy - 3, -0.51)
        bindu(mx + wx + 2, my + wy + 3, -0.51); bindu(mx + wx - 2, my + wy + 3, -0.51)
    rong_dao(0.98, 0.78, 0.12)  # holud shorir
    bindu(mx - 8, my - 13, -0.5); bindu(mx + 8, my - 13, -0.5); bindu(mx + 8, my + 10, -0.5); bindu(mx - 8, my + 10, -0.5)
    rong_dao(0.85, 0.15, 0.12)  # lal chhad
    bindu(mx - 7, my - 11, -0.49); bindu(mx + 7, my - 11, -0.49); bindu(mx + 7, my + 2, -0.49); bindu(mx - 7, my + 2, -0.49)
    bx, by = x1 + 118, y1 + 10  # battery r chinho
    rong_dao(0.35, 0.37, 0.40)
    bindu(bx, by, -0.53); bindu(bx + 26, by, -0.53); bindu(bx + 26, by + 12, -0.53); bindu(bx, by + 12, -0.53)
    bindu(bx + 26, by + 3, -0.53); bindu(bx + 29, by + 3, -0.53); bindu(bx + 29, by + 9, -0.53); bindu(bx + 26, by + 9, -0.53)
    rong_dao(0.94, 0.95, 0.96)
    bindu(bx + 1.5, by + 1.5, -0.52); bindu(bx + 24.5, by + 1.5, -0.52); bindu(bx + 24.5, by + 10.5, -0.52); bindu(bx + 1.5, by + 10.5, -0.52)
    bh = max(0.0, min(1.0, battery / 100.0))
    rong_dao(*((0.20, 0.72, 0.30) if battery > 40 else ((0.92, 0.70, 0.10) if battery > 20 else (0.90, 0.18, 0.12))))
    bindu(bx + 3, by + 3, -0.51); bindu(bx + 3 + 20 * bh, by + 3, -0.51); bindu(bx + 3 + 20 * bh, by + 9, -0.51); bindu(bx + 3, by + 9, -0.51)
    aanka_shesh()
    gear = "R" if pichone else ("P" if v == 0 and abs(gari_goti) < 1 else "D")  # gear sari P R N D
    for i, g in enumerate("PRND"):
        if g == gear:
            r = (0.85, 0.15, 0.12) if g == "R" else (0.08, 0.09, 0.11)
        else:
            r = (0.70, 0.72, 0.75)
        lekha(x1 + 14 + i * 22, y2 - 22, g, r)
    lekha(x1 + 38, y1 + 8, "km/h", (0.45, 0.47, 0.50))
    lekha(bx + 34, by - 1, "%d%%" % int(battery), (0.25, 0.27, 0.30))

PURANO_UI = False
NOTUN_SHESH_UI = True  # game over level card jitse bari
UI_KHOLA = [False]  # glBegin GL QUADS khola ache?
LEVEL_RONG = [None, (0.35, 0.75, 0.30), (0.95, 0.55, 0.15), (0.30, 0.65, 0.95), (0.85, 0.25, 0.55), (0.60, 0.40, 0.90),
              (0.15, 0.75, 0.70), (0.95, 0.35, 0.30), (1.0, 0.70, 0.10), (0.20, 0.55, 1.0)]
LEVEL_KOTHA = [None, "Matir rasta, dhulo ar gorur gari", "Bajar-er bhir: shobji, macch, dor-dam",
               "Shohore dhukchi: Uttara-r chora rasta", "Metro-r niche Mirpur: ulta gari shabdhan!",
               "Asad Gate periye Mohammadpur", "Gulshan: AI camera dekhche!", "BRAC periye Badda U-loop",
               "Progoti Soroni: rastar kaj cholche", "300 Feet: ura shuru, Purbachal shesh!"]


def ui_v(x, y, z):
    if not UI_KHOLA[0]:
        glBegin(GL_QUADS)
        UI_KHOLA[0] = True
    glVertex3f(x, y, z)


def ui_bondho():
    if UI_KHOLA[0]:
        glEnd()
        UI_KHOLA[0] = False


def ui_lekha(x, y, s, c=(1, 1, 1), chhaya=False):
    ui_bondho()
    lekha(x, y, s, c)
    if chhaya:
        lekha(x + 1, y - 1, s, (0.0, 0.0, 0.0))  # depth chhaya shudhu faka jaygay pore


def ui_lekha_w(s):
    w = 0.0
    for ch in s:
        w += 12.5 if ch in "MW" else (11.8 if ch.isupper() else (10.0 if ch.isdigit() else (5.0 if ch in " .,:!'-/()ijl" else 9.6)))
    return w


def ui_q(x1, y1, x2, y2, c, z=-0.30):
    glColor3f(*c)
    ui_v(x1, y1, z); ui_v(x2, y1, z); ui_v(x2, y2, z); ui_v(x1, y2, z)


def ui_char(p, c, z=-0.30):
    glColor3f(*c)
    for (x, y) in p:
        ui_v(x, y, z)


def ui_gol(cx, cy, r, c, z=-0.30, n=16):
    glColor3f(*c)
    for i in range(n):
        a1, a2 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        ui_v(cx, cy, z); ui_v(cx + r * math.cos(a1), cy + r * math.sin(a1), z)
        ui_v(cx + r * math.cos(a2), cy + r * math.sin(a2), z); ui_v(cx + r * math.cos(a2), cy + r * math.sin(a2), z)


def ui_ring(cx, cy, r1, r2, c, z=-0.30, n=20, a0=0, a1=360):
    glColor3f(*c)
    for i in range(n):
        t1 = math.radians(a0 + (a1 - a0) * i / n)
        t2 = math.radians(a0 + (a1 - a0) * (i + 1) / n)
        ui_v(cx + r1 * math.cos(t1), cy + r1 * math.sin(t1), z); ui_v(cx + r2 * math.cos(t1), cy + r2 * math.sin(t1), z)
        ui_v(cx + r2 * math.cos(t2), cy + r2 * math.sin(t2), z); ui_v(cx + r1 * math.cos(t2), cy + r1 * math.sin(t2), z)


def ui_golkona(x1, y1, x2, y2, r, c, z=-0.30):
    glColor3f(*c)
    for (a1, b1, a2, b2) in ((x1 + r, y1, x2 - r, y2), (x1, y1 + r, x1 + r, y2 - r), (x2 - r, y1 + r, x2, y2 - r)):
        ui_v(a1, b1, z); ui_v(a2, b1, z); ui_v(a2, b2, z); ui_v(a1, b2, z)
    for (kx, ky, shuru) in ((x2 - r, y2 - r, 0), (x1 + r, y2 - r, 90), (x1 + r, y1 + r, 180), (x2 - r, y1 + r, 270)):
        for i in range(4):
            t1, t2 = math.radians(shuru + i * 22.5), math.radians(shuru + (i + 1) * 22.5)
            ui_v(kx, ky, z); ui_v(kx + math.cos(t1) * r, ky + math.sin(t1) * r, z)
            ui_v(kx + math.cos(t2) * r, ky + math.sin(t2) * r, z); ui_v(kx + math.cos(t2) * r, ky + math.sin(t2) * r, z)


def ui_blok_w(text, p):
    return (len(text) * 6 - 1) * p


def ui_blok(text, x, y, p, upor, nich=None, kinara=None, chhaya=None, z=-0.30):  # game er pixel font AKKHOR diye boro
    tukra = lekha_tukra(text)
    if chhaya:
        glColor3f(*chhaya)
        o = p * 0.55
        for (a, b, r) in tukra:
            ui_v(x + a * p + o, y + r * p - o, z - 0.04); ui_v(x + b * p + o, y + r * p - o, z - 0.04)
            ui_v(x + b * p + o, y + (r + 1) * p - o, z - 0.04); ui_v(x + a * p + o, y + (r + 1) * p - o, z - 0.04)
    if kinara:
        glColor3f(*kinara)
        o = max(1.5, p * 0.28)
        for (a, b, r) in tukra:
            ui_v(x + a * p - o, y + r * p - o, z - 0.02); ui_v(x + b * p + o, y + r * p - o, z - 0.02)
            ui_v(x + b * p + o, y + (r + 1) * p + o, z - 0.02); ui_v(x + a * p - o, y + (r + 1) * p + o, z - 0.02)
    for (a, b, r) in tukra:
        c = upor if (nich is None or r >= 3) else nich
        glColor3f(*c)
        ui_v(x + a * p, y + r * p, z); ui_v(x + b * p, y + r * p, z)
        ui_v(x + b * p, y + (r + 1) * p, z); ui_v(x + a * p, y + (r + 1) * p, z)


def ui_kach(x1, y1, x2, y2, r, tint=(0.93, 0.96, 1.0), ghon=False, z=-0.44):  # ghon False 1 2 sari halka kach
    glColor3f(*tint)
    hh, dhap = (3, 4) if ghon == 2 else ((2, 3) if ghon else (1, 2))
    y = y1
    while y < y2:
        dy = min(y - y1, y2 - y)
        ins = 0.0 if dy >= r else r - math.sqrt(max(0.0, r * r - (r - dy) ** 2))
        ui_v(x1 + ins, y, z); ui_v(x2 - ins, y, z); ui_v(x2 - ins, y + hh, z); ui_v(x1 + ins, y + hh, z)
        y += dhap
    ui_q(x1 + r, y2 - 2, x2 - r, y2, (1, 1, 1), z + 0.01)
    ui_q(x1, y1 + r, x1 + 2, y2 - r, (1, 1, 1), z + 0.01)
    ui_q(x1 + r, y1, x2 - r, y1 + 2, (0.35, 0.40, 0.48), z + 0.01)
    ui_q(x2 - 2, y1 + r, x2, y2 - r, (0.55, 0.60, 0.68), z + 0.01)
    ui_ring(x1 + r, y2 - r, r - 2, r, (1, 1, 1), z + 0.01, 6, 90, 180)
    ui_ring(x2 - r, y2 - r, r - 2, r, (0.85, 0.88, 0.95), z + 0.01, 6, 0, 90)
    ui_ring(x1 + r, y1 + r, r - 2, r, (0.55, 0.60, 0.68), z + 0.01, 6, 180, 270)
    ui_ring(x2 - r, y1 + r, r - 2, r, (0.35, 0.40, 0.48), z + 0.01, 6, 270, 360)


def ui_card(x1, y1, x2, y2, accent, ful=False):
    ui_kach(x1, y1, x2, y2, 14, (0.05, 0.07, 0.11), 2)
    rong = [(0.95, 0.15, 0.20), (1.0, 0.80, 0.10), (0.15, 0.65, 0.35), (0.20, 0.45, 0.95)]  # upore patla rickshaw art rong er dag
    w = (x2 - x1 - 28) / 4.0
    for k in range(4):
        ui_q(x1 + 14 + k * w, y2 - 3, x1 + 14 + (k + 1) * w, y2, rong[k] if accent is None else (accent if k % 2 == 0 else rong[k]), -0.42)
    if ful:
        ui_ful(x1 + 6, y2 - 6, 26, (0.95, 0.20, 0.45), (1.0, 0.85, 0.15))
        ui_ful(x2 - 6, y2 - 6, 26, (0.95, 0.20, 0.45), (1.0, 0.85, 0.15))


def ui_screen_dim(x1, y1, x2, y2, dhap=2):  # blending chhara drishyo aabchha
    glColor3f(0.0, 0.0, 0.0)
    y = y1
    while y < y2:
        ui_v(x1, y, -0.49); ui_v(x2, y, -0.49); ui_v(x2, y + 1, -0.49); ui_v(x1, y + 1, -0.49)
        y += dhap


def ui_key(x, y, k, c=(0.94, 0.95, 0.97), tc=(0.08, 0.09, 0.12)):
    lw = ui_lekha_w(k)  # asol lekhar chora
    w = max(30, 14 + lw)
    ui_golkona(x, y - 3, x + w, y + 27, 6, (0.40, 0.42, 0.46), -0.30)
    ui_golkona(x, y, x + w, y + 27, 6, c, -0.29)
    ui_lekha(x + (w - lw) / 2, y + 8, k, tc)
    return w


def ic_hriday(cx, cy, s, c=(0.95, 0.25, 0.30)):  # chhoto icon cx, cy majh, s map
    ui_gol(cx - s * 0.25, cy + s * 0.12, s * 0.28, c); ui_gol(cx + s * 0.25, cy + s * 0.12, s * 0.28, c)
    ui_char([(cx - s * 0.52, cy + 0.08 * s), (cx + s * 0.52, cy + 0.08 * s), (cx, cy - s * 0.5), (cx, cy - s * 0.5)], c)
    ui_gol(cx - s * 0.30, cy + s * 0.22, s * 0.08, (1, 0.75, 0.78), -0.29)


def ic_pin(cx, cy, s, c=(0.30, 0.62, 1.0)):
    ui_gol(cx, cy + s * 0.15, s * 0.32, c)
    ui_char([(cx - s * 0.28, cy + s * 0.02), (cx + s * 0.28, cy + s * 0.02), (cx, cy - s * 0.5), (cx, cy - s * 0.5)], c)
    ui_gol(cx, cy + s * 0.15, s * 0.13, (0.05, 0.08, 0.12), -0.29)


def ic_battery(cx, cy, s, bhag, c):
    ui_q(cx - s * 0.5, cy - s * 0.28, cx + s * 0.42, cy + s * 0.28, (0.40, 0.42, 0.46))
    ui_q(cx + s * 0.42, cy - s * 0.12, cx + s * 0.52, cy + s * 0.12, (0.40, 0.42, 0.46))
    ui_q(cx - s * 0.43, cy - s * 0.21, cx + s * 0.35, cy + s * 0.21, (0.08, 0.09, 0.11), -0.29)
    ui_q(cx - s * 0.40, cy - s * 0.18, cx - s * 0.40 + s * 0.72 * bhag, cy + s * 0.18, c, -0.28)


def ic_bijli(cx, cy, s, c=(1.0, 0.85, 0.15)):
    ui_char([(cx + s * 0.10, cy + s * 0.5), (cx - s * 0.30, cy - s * 0.05), (cx + s * 0.02, cy - s * 0.05), (cx + s * 0.02, cy - s * 0.05)], c)
    ui_char([(cx - s * 0.02, cy + s * 0.05), (cx + s * 0.30, cy + s * 0.05), (cx - s * 0.10, cy - s * 0.5), (cx - s * 0.10, cy - s * 0.5)], c)
    ui_q(cx - s * 0.05, cy - s * 0.06, cx + s * 0.06, cy + s * 0.06, c)


def ic_ghori(cx, cy, s):
    ui_gol(cx, cy, s * 0.45, (0.92, 0.93, 0.95)); ui_gol(cx, cy, s * 0.36, (0.12, 0.14, 0.18), -0.29)
    ui_q(cx - s * 0.03, cy, cx + s * 0.03, cy + s * 0.28, (0.92, 0.93, 0.95), -0.28)
    ui_q(cx, cy - s * 0.03, cx + s * 0.22, cy + s * 0.03, (1.0, 0.8, 0.2), -0.28)


def ic_poisa(cx, cy, s):
    ui_gol(cx, cy, s * 0.45, (0.85, 0.62, 0.10)); ui_gol(cx, cy, s * 0.36, (1.0, 0.82, 0.25), -0.29)
    ui_blok("T", cx - s * 0.17, cy - s * 0.22, s * 0.065, (0.6, 0.4, 0.05), z=-0.28)


def ic_cone(cx, cy, s):
    ui_char([(cx - s * 0.32, cy - s * 0.38), (cx + s * 0.32, cy - s * 0.38), (cx + s * 0.06, cy + s * 0.45), (cx - s * 0.06, cy + s * 0.45)], (1.0, 0.45, 0.10))
    ui_q(cx - s * 0.20, cy - s * 0.05, cx + s * 0.20, cy + s * 0.08, (0.95, 0.95, 0.95), -0.29)
    ui_q(cx - s * 0.45, cy - s * 0.48, cx + s * 0.45, cy - s * 0.38, (0.25, 0.25, 0.28))


def ic_dhakka(cx, cy, s, c=(1.0, 0.35, 0.25)):
    for k in range(8):
        a = math.radians(k * 45 + 22.5); r = s * (0.5 if k % 2 == 0 else 0.32)
        b = math.radians(k * 45 + 67.5); r2 = s * (0.32 if k % 2 == 0 else 0.5)
        ui_char([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r2 * math.cos(b), cy + r2 * math.sin(b)), (cx, cy)], c)
    ui_gol(cx, cy, s * 0.2, (1.0, 0.85, 0.3), -0.29)


def ic_shurjo(cx, cy, s):
    for k in range(8):
        a = math.radians(k * 45)
        ui_char([(cx + s * 0.30 * math.cos(a - 0.25), cy + s * 0.30 * math.sin(a - 0.25)), (cx + s * 0.52 * math.cos(a), cy + s * 0.52 * math.sin(a)),
                 (cx + s * 0.30 * math.cos(a + 0.25), cy + s * 0.30 * math.sin(a + 0.25)), (cx, cy)], (1.0, 0.78, 0.15))
    ui_gol(cx, cy, s * 0.30, (1.0, 0.88, 0.25), -0.29)


def ic_chand(cx, cy, s, pichon):
    ui_gol(cx, cy, s * 0.42, (0.95, 0.95, 0.80)); ui_gol(cx + s * 0.18, cy + s * 0.12, s * 0.36, pichon, -0.29)


def ic_rickshaw(cx, cy, s):
    ui_q(cx - s * 0.45, cy - s * 0.05, cx + s * 0.25, cy + s * 0.30, (1.0, 0.80, 0.12))
    ui_q(cx - s * 0.50, cy + s * 0.30, cx + s * 0.30, cy + s * 0.42, (0.85, 0.12, 0.12))
    ui_q(cx + s * 0.25, cy + s * 0.0, cx + s * 0.45, cy + s * 0.18, (0.20, 0.45, 0.85))
    for wx in (-0.30, 0.38):
        ui_ring(cx + s * wx, cy - s * 0.18, s * 0.08, s * 0.16, (0.08, 0.08, 0.08), -0.29, 12)


def ic_tara(cx, cy, s, c):
    for k in range(5):
        a = math.radians(90 + k * 72); b1 = math.radians(90 + k * 72 - 36); b2 = math.radians(90 + k * 72 + 36)
        ui_char([(cx, cy), (cx + s * 0.4 * math.cos(b1), cy + s * 0.4 * math.sin(b1)), (cx + s * math.cos(a), cy + s * math.sin(a)),
                 (cx + s * 0.4 * math.cos(b2), cy + s * 0.4 * math.sin(b2))], c)


def ui_tir_key(x, y, dik):  # arrow key er keycap bhitore tir tribhuj
    w = 30
    ui_golkona(x, y - 3, x + w, y + 27, 6, (0.40, 0.42, 0.46), -0.30)
    ui_golkona(x, y, x + w, y + 27, 6, (0.94, 0.95, 0.97), -0.29)
    cx, cy, r = x + w / 2, y + 13.5, 7
    c = (0.08, 0.09, 0.12)
    if dik == "u":
        p = [(cx - r, cy - 4), (cx + r, cy - 4), (cx, cy + 6), (cx, cy + 6)]
    elif dik == "d":
        p = [(cx - r, cy + 4), (cx, cy - 6), (cx, cy - 6), (cx + r, cy + 4)]
    elif dik == "l":
        p = [(cx + 4, cy - r), (cx + 4, cy + r), (cx - 6, cy), (cx - 6, cy)]
    else:
        p = [(cx - 4, cy - r), (cx + 6, cy), (cx + 6, cy), (cx - 4, cy + r)]
    ui_char(p, c, -0.28)
    return w


def ui_ful(cx, cy, s, c1, c2):  # rickshaw art er ful
    for k in range(6):
        a = math.radians(k * 60)
        ui_gol(cx + s * 0.45 * math.cos(a), cy + s * 0.45 * math.sin(a), s * 0.32, c1, -0.38, 12)
    ui_gol(cx, cy, s * 0.30, c2, -0.37, 12)
    ui_gol(cx, cy, s * 0.12, (0.2, 0.5, 0.9), -0.36, 8)


def ui_rickshaw_art_patti(x1, x2, y, z=-0.40):  # rongin hira r sari
    rong = [(0.95, 0.15, 0.20), (1.0, 0.80, 0.10), (0.15, 0.65, 0.35), (0.20, 0.45, 0.95)]
    i = x1
    while i < x2:
        c = rong[int((i - x1) // 40) % 4]
        ui_char([(i, y), (i + 20, y + 18), (i + 40, y), (i + 20, y - 18)], c, z)
        i += 40


def ui_shuru_porda():  # shuru r porda rickshaw art
    W, H = JANALA_W, JANALA_H
    ui_q(0, H - 235, W, H - 40, (0.10, 0.05, 0.12), -0.42)
    ui_rickshaw_art_patti(0, W, H - 40)
    ui_rickshaw_art_patti(0, W, H - 235)
    ui_q(0, H - 41, W, H - 39, (1.0, 0.85, 0.2), -0.39)
    ui_q(0, H - 236, W, H - 234, (1.0, 0.85, 0.2), -0.39)
    for fx in (70, W - 70):
        ui_ful(fx, H - 140, 34, (0.95, 0.20, 0.45), (1.0, 0.85, 0.15))
    t, p = "TESLA CHAALAI", 11
    ui_blok(t, W / 2 - ui_blok_w(t, p) / 2, H - 185, p, (1.0, 0.92, 0.25), (1.0, 0.50, 0.10), (0.25, 0.04, 0.04), (0.0, 0.0, 0.0))
    rx, ry = W / 2 - 360, H - 300
    ui_char([(rx, ry), (rx + 720, ry), (rx + 700, ry + 44), (rx - 20, ry + 44)], (0.85, 0.08, 0.10), -0.35)
    ui_char([(rx - 20, ry + 44), (rx - 60, ry + 30), (rx - 40, ry + 14), (rx, ry)], (0.60, 0.04, 0.06), -0.36)
    ui_char([(rx + 700, ry + 44), (rx + 740, ry + 30), (rx + 760, ry + 14), (rx + 720, ry)], (0.60, 0.04, 0.06), -0.36)
    x, y, w2, h = W / 2 - 430, 96, 860, 322
    ui_golkona(x - 3, y - 3, x + w2 + 3, y + h + 3, 16, (1.0, 0.80, 0.12), -0.43)
    ui_golkona(x, y, x + w2, y + h, 14, (0.10, 0.06, 0.12), -0.42)
    s1, s2 = "APNAR SHONTAN-KE TESLA DIN:", "NO LICENSE, NO BRAKE!"
    ui_lekha(rx + 40, ry + 15, s1, (1, 1, 1), True)
    ui_lekha(rx + 40 + ui_lekha_w(s1) + 18, ry + 15, s2, (1.0, 0.88, 0.2), True)
    dol = [("CHALANO", [("W|u", "jore"), ("S|d", "brake"), ("A D|lr", "ghoro"), ("SPACE", "jore brake"), ("H", "horn")]),
           ("CAMERA", [("C", "camera bodlao"), ("V", "pichone dekho"), ("Q E", "camera kache / dure"), ("N", "din / raat"), ("G", "graphics")]),
           ("SPECIAL", [("F", "ura: W upore, S niche"), ("M", "brishti"), ("P", "thamao"), ("R", "abar shuru"), ("X", "cheat"), ("K B", "arek khep / bari")])]
    cw = w2 / 3
    for i, (nam, keys) in enumerate(dol):
        gx = x + 24 + i * cw
        ui_q(gx, y + h - 42, gx + cw - 48, y + h - 40, (1.0, 0.80, 0.12), -0.40)
        ui_lekha(gx, y + h - 34, nam, (1.0, 0.80, 0.12))
        for j, (k, l) in enumerate(keys):
            ky = y + h - 82 - j * 41
            akkhor, _, tir = k.partition("|")
            kw = ui_key(gx, ky, akkhor)
            if tir:
                ui_lekha(gx + kw + 5, ky + 8, "/", (0.92, 0.92, 0.92))
                kw += 16
                for t in tir:
                    kw += ui_tir_key(gx + kw, ky, t) + 4
            ui_lekha(gx + kw + 10, ky + 8, l, (0.92, 0.92, 0.92))
    ui_lekha(x + 24, y + 18, "Charge: pad-e dhire thamlei nije hoy", (0.65, 0.70, 0.75))
    jhilik = int(time.time() * 2.5) % 2 == 0
    s = "ENTER  chepe rastay namun"
    w = ui_lekha_w(s) + 70
    ui_golkona(W / 2 - w / 2 - 6, 32, W / 2 + w / 2 + 6, 84, 26, (1, 1, 1) if jhilik else (0.95, 0.20, 0.45), -0.41)
    ui_golkona(W / 2 - w / 2, 38, W / 2 + w / 2, 78, 20, (1.0, 0.82, 0.10), -0.40)
    ui_lekha(W / 2 - w / 2 + 35, 52, s, (0.15, 0.05, 0.05))


KREM_HUD = True  # upor er HUD card


def ui_krem_card(x1, y1, x2, y2):  # krem card gol kona
    raat_hoy = kal() == 2
    krem = (0.93, 0.87, 0.74) if raat_hoy else (0.99, 0.96, 0.88)
    ui_golkona(x1 - 2, y1 - 3, x2 + 2, y2 + 2, 14, (0.85, 0.62, 0.15), -0.45)
    ui_golkona(x1, y1, x2, y2, 12, krem, -0.44)
    rong = [(0.92, 0.15, 0.22), (1.0, 0.74, 0.08), (0.12, 0.62, 0.32), (0.20, 0.42, 0.92)]
    w = (x2 - x1 - 24) / 8.0
    for k in range(8):
        ui_q(x1 + 12 + k * w, y2 - 6, x1 + 12 + (k + 1) * w, y2 - 1, rong[k % 4], -0.43)
    return krem


def ui_hud_upor():  # upor baam level badge ar nam ar din ar
    W, H = JANALA_W, JANALA_H
    lr = LEVEL_RONG[level]
    if KREM_HUD:
        lekha1, lekha2, rail = (0.08, 0.10, 0.32), (0.45, 0.14, 0.20), (0.80, 0.77, 0.70)
        sobuj, komla, khali = (0.05, 0.50, 0.18), (0.80, 0.35, 0.02), (0.80, 0.77, 0.70)
        pichon = ui_krem_card(14, H - 150, 420, H - 14)
        chhaya = False
    else:
        lekha1, lekha2, rail = (1, 1, 1), (0.75, 0.78, 0.82), (0.20, 0.22, 0.26)
        sobuj, komla, khali = (0.4, 1.0, 0.5), (1.0, 0.75, 0.4), (0.25, 0.27, 0.32)
        pichon = (0.05, 0.07, 0.11)
        ui_card(14, H - 150, 420, H - 14, lr)
        chhaya = True
    ui_gol(56, H - 56, 30, lr, -0.40); ui_gol(56, H - 56, 24, (1, 1, 1) if KREM_HUD else pichon, -0.39)
    ui_blok(str(level), 56 - ui_blok_w(str(level), 4) / 2, H - 70, 4, lr if KREM_HUD else (1, 1, 1), z=-0.36)
    if kal() == 2:
        ic_chand(108, H - 72, 22, pichon)
    else:
        ic_shurjo(108, H - 72, 22)
    ic_ghori(40, H - 113, 22)
    ic_poisa(140, H - 113, 22)
    ic_cone(270, H - 113, 22)
    ic_dhakka(40, H - 139, 20)
    for i in range(10):
        c = (0.92, 0.20, 0.15) if i < dhakka else khali
        ui_golkona(58 + i * 22, H - 146, 76 + i * 22, H - 134, 4, c, -0.40)
    ui_q(28, H - 94, 406, H - 93, rail, -0.42)
    ui_lekha(98, H - 46, LEVEL_NAM[level].upper(), lekha1, chhaya)
    ui_lekha(126, H - 78, "DIN %d  -  %s" % (din, DIN_KAL[kal()]), lekha2)
    ui_lekha(58, H - 119, "%d s" % int(level_somoy), lekha1)
    ui_lekha(158, H - 119, "%d" % taka, lekha1)
    ui_lekha(158 + ui_lekha_w("%d" % taka) + 8, H - 119, "+%d" % aj_aay, sobuj)
    ui_lekha(288, H - 119, "%d" % khoti, komla)
    ui_lekha(290, H - 145, "DHAKKA %d/10" % dhakka, (0.85, 0.12, 0.10) if dhakka >= 7 else lekha2)
    x1 = W - 330  # upor dan
    ss = samner_station() if ura_obostha is None else None
    y_niche = H - (186 if ss is not None else 150)
    if KREM_HUD:
        ui_krem_card(x1, y_niche, W - 14, H - 14)
    else:
        ui_card(x1, y_niche, W - 14, H - 14, (0.30, 0.33, 0.38))
    br = (0.15, 0.72, 0.28) if battery > 40 else ((0.95, 0.65, 0.05) if battery > 20 else (0.92, 0.15, 0.12))
    lr2 = (0.15, 0.72, 0.28) if lifespan > 50 else ((0.95, 0.65, 0.05) if lifespan > 25 else (0.92, 0.15, 0.12))
    sari = [(ic_hriday, "LIFESPAN", lifespan / 100.0, "%d%%" % int(lifespan), lr2),
            (ic_pin, "GONTOBBO", (gari_y - 300) / (GATE_Y - 300), "%d m baki" % max(0, int((GATE_Y - gari_y) / 4)), (0.20, 0.50, 0.95)),
            (None, "BATTERY" + ("  (urche!)" if ura_obostha is not None else ""), battery / 100.0, "%d%%" % int(battery), br)]
    for i, (ic, nam, f, val, c) in enumerate(sari):
        ry = H - 50 - i * 44
        if ic is None:
            ic_battery(x1 + 26, ry, 26, max(0.0, min(1.0, f)), c)
        else:
            ic(x1 + 26, ry, 26)
        ui_golkona(x1 + 50, ry - 16, W - 30, ry - 8, 4, rail, -0.40)
        ui_golkona(x1 + 50, ry - 16, x1 + 50 + (W - 30 - x1 - 50) * max(0.03, min(1.0, f)), ry - 8, 4, c, -0.39)
        ui_lekha(x1 + 50, ry + 2, nam, lekha2)
        ui_lekha(W - 30 - ui_lekha_w(val), ry + 2, val, lekha1)
    if ss is not None:
        kom = battery < 30 and int(time.time() * 3) % 2 == 0
        ui_golkona(x1 + 14, H - 180, W - 28, H - 150, 15, (1.0, 0.55, 0.15) if kom else (1.0, 0.82, 0.12), -0.40)
        ic_bijli(x1 + 34, H - 165, 22, (0.15, 0.10, 0.02))
        ui_lekha(x1 + 52, H - 171, "CHARGE POINT  %d m" % max(0, int((ss - gari_y) / 4)), (0.12, 0.08, 0.02))


def ui_ujjol_panel(x1, y1, x2, y2):  # ujjol cream panel
    ui_golkona(x1 - 6, y1 - 6, x2 + 6, y2 + 6, 20, (1.0, 0.80, 0.12), -0.45)
    ui_golkona(x1 - 2, y1 - 2, x2 + 2, y2 + 2, 18, (0.85, 0.10, 0.25), -0.44)
    ui_golkona(x1, y1, x2, y2, 16, (0.99, 0.95, 0.86), -0.43)
    ui_rickshaw_art_patti(x1 + 30, x2 - 30, y2 - 22, -0.42)
    ui_rickshaw_art_patti(x1 + 30, x2 - 30, y1 + 22, -0.42)
    for (fx, fy) in ((x1, y1), (x2, y1), (x1, y2), (x2, y2)):
        ui_ful(fx, fy, 30, (0.95, 0.20, 0.45), (1.0, 0.85, 0.15))


def ui_ribbon(cx, cy, w, h, rong, gaar):
    ui_char([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2 - 20, cy + h / 2), (cx - w / 2 - 20, cy + h / 2)], rong, -0.38)
    ui_char([(cx - w / 2 - 20, cy + h / 2), (cx - w / 2 - 60, cy + h / 2 - 16), (cx - w / 2 - 40, cy - h / 2 + 4), (cx - w / 2, cy - h / 2)], gaar, -0.39)
    ui_char([(cx + w / 2 - 20, cy + h / 2), (cx + w / 2 + 20, cy + h / 2 - 16), (cx + w / 2 + 40, cy - h / 2 + 4), (cx + w / 2, cy - h / 2)], gaar, -0.39)


def ui_chip(x, y, w, ic, nam, maan, rong):  # rongin chip icon ar nam chhoto ar maan
    ui_golkona(x, y, x + w, y + 40, 12, rong, -0.40)
    ui_golkona(x + 3, y + 3, x + w - 3, y + 37, 10, (1.0, 1.0, 1.0), -0.39)
    ui_gol(x + 22, y + 20, 15, rong, -0.38)
    ic(x + 22, y + 20, 22)
    return (x + 44, y + 13, nam, maan)


def ui_chip_lekha(tt, w_naam=118):
    x, y, nam, maan = tt
    ui_lekha(x, y, nam, (0.45, 0.30, 0.30))
    ui_lekha(x + w_naam, y, maan, (0.10, 0.05, 0.08))


def ui_level_card():  # notun elakay dhukle choto, sadharon card
    W, H = JANALA_W, JANALA_H
    lr = LEVEL_RONG[level]
    t = level_somoy
    nam = LEVEL_NAM[level].upper().replace(" AND ", " - ")
    p = min(3.2, 330.0 / (len(nam) * 6))
    w = max(300.0, ui_blok_w(nam, p) + 110)
    h = 58.0
    sor = 0.0 if t > 0.35 else (1.0 - t / 0.35) ** 2 * 120
    if t > 2.7:
        sor = ((t - 2.7) / 0.5) ** 2 * 120
    cx = W / 2
    cy = H - 50 + sor
    ui_golkona(cx - w / 2 - 3, cy - h / 2 - 3, cx + w / 2 + 3, cy + h / 2 + 3, 15, lr, -0.42)  # sadharon gol kona card
    ui_golkona(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 13, (0.99, 0.97, 0.90), -0.41)
    gx = cx - w / 2 + 34
    ui_gol(gx, cy, 21, lr, -0.40); ui_gol(gx, cy, 17, (1.0, 1.0, 1.0), -0.39)
    ui_blok(str(level), gx - ui_blok_w(str(level), 3) / 2, cy - 10, 3, lr, z=-0.35)
    ui_blok(nam, gx + 32, cy - 2, p, (0.85, 0.10, 0.20), (0.60, 0.05, 0.15), z=-0.35)
    ui_lekha(gx + 32, cy - 22, "DIN %d - %s" % (din, DIN_KAL[kal()]), (0.35, 0.22, 0.22))


def ui_khela_shesh():
    W, H = JANALA_W, JANALA_H
    x1, x2, y1, y2 = W / 2 - 360, W / 2 + 360, H / 2 - 210, H / 2 + 150
    ui_ujjol_panel(x1, y1, x2, y2)
    ui_ribbon(W / 2, y2 - 70, 560, 84, (0.85, 0.08, 0.10), (0.60, 0.04, 0.06))
    t, p = "GAME OVER", 9
    ui_blok(t, W / 2 - ui_blok_w(t, p) / 2 - 10, y2 - 100, p, (1, 1, 1), (1.0, 0.88, 0.30), chhaya=(0.40, 0.0, 0.0), z=-0.33)
    sari = [(ic_rickshaw, "LEVEL", "%d  %s" % (level, LEVEL_NAM[level]), (0.95, 0.55, 0.15)),
            (ic_pin, "DURATTO", "%d m" % max(0, int((gari_y - 300) / 4)), (0.30, 0.62, 1.0)),
            (ic_dhakka, "DHAKKA", "%d / 10" % dhakka, (0.95, 0.25, 0.30)),
            (ic_cone, "KHOTI", "%d taka" % khoti, (0.15, 0.65, 0.35))]
    tt = []
    for i, (ic, a, b, c) in enumerate(sari):
        tt.append(ui_chip(x1 + 40 + (i % 2) * 330, y1 + 120 - (i // 2) * 52, 310, ic, a, b, c))
    for t2 in tt:
        ui_chip_lekha(t2, 100)
    s = "LICENSE CHARA EMONI HOY, MAMA!"
    ui_lekha(W / 2 - ui_lekha_w(s) / 2, y2 - 150, s, (0.80, 0.08, 0.10))
    ui_lekha(W / 2 - ui_lekha_w(shesh_karon) / 2, y2 - 176, shesh_karon, (0.25, 0.15, 0.15))
    kw = ui_key(W / 2 - 110, y1 + 30, "R", (0.85, 0.10, 0.12), (1, 1, 1))
    ui_lekha(W / 2 - 110 + kw + 10, y1 + 38, "chepe abar khelo", (0.25, 0.15, 0.15))


def ui_jitse(hishab=False):
    W, H = JANALA_W, JANALA_H
    rng = random.Random(4 + int(time.time() * 3) % 3)  # konfetti ektu nore
    for i in range(120):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        c = rng.choice([(1, 0.3, 0.3), (1, 0.85, 0.2), (0.3, 0.9, 0.4), (0.3, 0.6, 1), (1, 0.5, 0.9)])
        a = rng.uniform(0, 6.28); s = rng.uniform(4, 9)
        ui_char([(x, y), (x + s * math.cos(a), y + s * math.sin(a)), (x + s * math.cos(a) - 4 * math.sin(a), y + s * math.sin(a) + 4 * math.cos(a)),
                 (x - 4 * math.sin(a), y + 4 * math.cos(a))], c, -0.30)
    x1, x2, y1, y2 = W / 2 - 400, W / 2 + 400, H / 2 - 240, H / 2 + 220
    ui_ujjol_panel(x1, y1, x2, y2)
    for i, sx in enumerate((-90, 0, 90)):
        ic_tara(W / 2 + sx, y2 - 50 + (10 if i == 1 else 0), 32 if i == 1 else 26, (1.0, 0.70, 0.10))
    ui_ribbon(W / 2, y2 - 125, 640, 70, (0.15, 0.60, 0.35), (0.08, 0.40, 0.22))
    t = "BARI FIRLAM!" if hishab else "PURBACHAL POUCHHE GECHI!"
    p = 6 if hishab else 4.4
    ui_blok(t, W / 2 - ui_blok_w(t, p) / 2 - 10, y2 - 125 - 3.5 * p, p, (1, 1, 1), (1.0, 0.92, 0.45), chhaya=(0.05, 0.25, 0.10), z=-0.33)
    m = int(mot_somoy)
    sari = [(ic_poisa, "AJKER AAY", "+%d taka" % aj_aay, (1.0, 0.70, 0.10)), (ic_poisa, "HATE TAKA", "%d taka" % taka, (1.0, 0.70, 0.10)),
            (ic_rickshaw, "JATRI", "%d jon" % mot_jatri, (0.95, 0.55, 0.15)), (ic_cone, "KHOTI", "%d taka" % khoti, (0.15, 0.65, 0.35)),
            (ic_ghori, "SOMOY", "%d min %d s" % (m // 60, m % 60), (0.30, 0.62, 1.0)), (ic_dhakka, "DHAKKA", "%d" % dhakka, (0.95, 0.25, 0.30))]
    tt = []
    for i, (ic, a, b, c) in enumerate(sari):
        tt.append(ui_chip(x1 + 50 + (i % 2) * 360, y2 - 240 - (i // 2) * 52, 340, ic, a, b, c))
    for t2 in tt:
        ui_chip_lekha(t2, 120)
    s = "AJKER HISHAB" if hishab else "DIN %d SHESH" % din
    ui_lekha(W / 2 - ui_lekha_w(s) / 2, y2 - 190, s, (0.60, 0.05, 0.15))
    if hishab:
        kw = ui_key(W / 2 - 150, y1 + 40, "ENTER", (0.85, 0.10, 0.12), (1, 1, 1))
        ui_lekha(W / 2 - 150 + kw + 10, y1 + 48, "notun kore khelun", (0.25, 0.15, 0.15))
    else:
        kw = ui_key(W / 2 - 340, y1 + 40, "K", (0.85, 0.10, 0.12), (1, 1, 1))
        ui_lekha(W / 2 - 340 + kw + 10, y1 + 48, "arek khep (Din %d, %s)" % (din + 1, DIN_KAL[din % 3].lower()), (0.25, 0.15, 0.15))
        kw = ui_key(W / 2 + 160, y1 + 40, "B", (0.85, 0.10, 0.12), (1, 1, 1))
        ui_lekha(W / 2 + 160 + kw + 10, y1 + 48, "bari firi", (0.25, 0.15, 0.15))


def hud_aanko():
    tint_chalu(False)  # HUD er lekha asol rong e
    if GOBHIRATA_CHALU:
        glClear(GL_DEPTH_BUFFER_BIT)  # HUD shob 3D jinisher upore dekhabe
    hud_shuru()
    H, W = JANALA_H, JANALA_W
    boro = GLUT_BITMAP_HELVETICA_18
    choto = GLUT_BITMAP_HELVETICA_18
    holud = (1.0, 0.85, 0.2)
    if obostha == "shuru" and not PURANO_UI:
        ui_shuru_porda()
        ui_bondho()
    elif obostha == "shuru":
        porda([("TESLA CHAALAI", holud, GLUT_BITMAP_HELVETICA_18),
               ("Apnar shontan-ke Tesla din: no license, no brake!", (1, 1, 1), choto),
               ("W / Up : jore      S / Down : brake      A D / < > : ghoro", (0.9, 0.9, 0.9), choto),
               ("C : camera bodlao    V : pichone dekho    P : thamao", (0.9, 0.9, 0.9), choto),
               ("F : ura / landing    H : horn", (0.9, 0.9, 0.9), choto),
               ("X : cheat (auto)     R : abar shuru     N : din / raat", (0.9, 0.9, 0.9), choto),
               ("Enter chepe rastay namun", holud, boro)])
    else:
        if not PURANO_UI and (obostha in ("khela", "thama") or not NOTUN_SHESH_UI):
            ui_hud_upor()
            ui_bondho()
        if PURANO_UI:  # upore baame level, goti, somoy
            chhobi2d(0, H - 112, 400, H, (0.06, 0.07, 0.09))
            lekha(12, H - 26, "Level %d: %s   Din %d (%s)" % (level, LEVEL_NAM[level], din, DIN_KAL[kal()].capitalize()),
                  holud, boro)
            lekha(12, H - 52, "Goti: %d km/h%s   Somoy: %d s" % (int(kmh() + 0.5), "  (R) pichone" if gari_goti < -1 else "",
                                                           int(level_somoy)), (1, 1, 1), choto)
            lekha(12, H - 77, "Taka: %d (aay %d)   Jatiyo khoti: %d" % (taka, aj_aay, khoti), (1, 1, 1), choto)
            lekha(12, H - 102, "Dhakka: %d / 10" % dhakka, (1, 0.6, 0.6) if dhakka >= 7 else (1, 1, 1), choto)
            lr = (0.2, 0.85, 0.3) if lifespan > 50 else ((0.95, 0.75, 0.1) if lifespan > 25 else (0.95, 0.2, 0.15))  # upore dane lifespan ar doorotto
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
        if obostha == "khela" and jatri is not None:  # jatri taka aay
            d = JATRI_DHORON[jatri["dhoron"]]
            rng = (0.5, 1.0, 0.6) if jatri["somoy"] > 0 else (1.0, 0.5, 0.4)
            lekha(W / 2 - 230, 66, "JATRI: %s  ->  namao %d m samne  (%s)" % (
                d[0], max(0, int((jatri["drop_y"] - gari_y) / 4)),
                "%d s" % int(jatri["somoy"]) if jatri["somoy"] > 0 else "LATE!"), rng, choto)
        elif obostha == "khela" and jatri_pad is not None:
            lekha(W / 2 - 200, 66, "Jatri dariye ache %d m samne: sobuj pad-e thamun" % max(0, int((jatri_pad["y"] - gari_y) / 4)),
                  (0.5, 1.0, 0.6), choto)
        if obostha == "khela":  # chhoto nirdesh charge ura bipod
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
            m = 6 + 60 * min(0.35, lal_baki)  # dhakka porda r charpashe lal frame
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
        jhilik = int(time.time() * 4) % 2 == 0  # police jonota tara korle upore majhe
        if police is not None and obostha == "khela":
            d = max(0, int((gari_y - police["y"]) / 4))
            chhobi2d(W / 2 - 185, H - 100, W / 2 + 185, H - 66, (0.10, 0.15, 0.55) if jhilik else (0.55, 0.08, 0.08))
            if police.get("katche") is not None:
                lekha(W / 2 - 160, H - 89, "POLICE BATTERY-R TAR KATCHE!", (1, 1, 1), boro)
            elif police.get("dhoreche"):
                lekha(W / 2 - 175, H - 89, "POLICE DHORECHE! A-D chepe jhakan!", (1, 1, 1), boro)
                ak = (police.get("shesh_dik") or 0) > 0  # boro kore A tarpor D kon key chapte hobe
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
            if KREM_HUD and not PURANO_UI:
                w = ui_lekha_w(khobor) + 56  # krem pill sonali kinara
                ny = 0 if (W / 2 - w / 2 - 2 > 430 and W / 2 + w / 2 + 2 < W - 340) else 56  # lomba khobor dui pasher HUD card er
                if ny and W / 2 + w / 2 + 2 > W - 340 and ura_obostha is None and samner_station() is not None:
                    ny = 92  # dane charge point pill o ache
                ui_golkona(W / 2 - w / 2 - 2, H - 142 - ny, W / 2 + w / 2 + 2, H - 106 - ny, 17, (0.85, 0.62, 0.15), -0.45)
                ui_golkona(W / 2 - w / 2, H - 140 - ny, W / 2 + w / 2, H - 108 - ny, 15, (0.99, 0.96, 0.88), -0.44)
                ui_gol(W / 2 - w / 2 + 18, H - 124 - ny, 7, (0.92, 0.15, 0.22), -0.43)
                ui_gol(W / 2 - w / 2 + 18, H - 124 - ny, 3, (1.0, 0.80, 0.10), -0.42)
                ui_lekha(W / 2 - w / 2 + 34, H - 130 - ny, khobor, (0.08, 0.10, 0.32))
                ui_bondho()
            else:
                chhobi2d(W / 2 - w / 2, H - 140, W / 2 + w / 2, H - 108, (0.06, 0.07, 0.09))
                lekha(W / 2 - w / 2 + 20, H - 130, khobor, holud, boro)
        if level_somoy < 3.2 and obostha == "khela" and NOTUN_SHESH_UI:
            ui_level_card()
            ui_bondho()
        if obostha == "khela_shesh" and NOTUN_SHESH_UI:
            ui_khela_shesh()
            ui_bondho()
        elif obostha in ("jitse", "hishab") and NOTUN_SHESH_UI:
            ui_jitse(obostha == "hishab")
            ui_bondho()
        elif obostha == "thama":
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
        if level == 6 and obostha == "khela" and level_somoy < GULSHAN_BANNER_SOMOY and not PURANO_UI:
            gulshan_banner_aanko(W, H)  # Feature 5 Shuvo
        if din_banner > 0 and obostha == "khela":
            w = 380
            t = "DIN %d  -  %s" % (din, DIN_KAL[kal()])
            t2 = "Traffic beshi, police aro druto!"
            if KREM_HUD and not PURANO_UI:
                ui_golkona(W / 2 - w / 2 - 4, H / 2 + 96, W / 2 + w / 2 + 4, H / 2 + 184, 18, (0.85, 0.62, 0.15), -0.45)
                ui_golkona(W / 2 - w / 2, H / 2 + 100, W / 2 + w / 2, H / 2 + 180, 16, (0.99, 0.96, 0.88), -0.44)
                ui_rickshaw_art_patti(W / 2 - w / 2 + 30, W / 2 + w / 2 - 30, H / 2 + 180, -0.43)
                ui_ful(W / 2 - w / 2, H / 2 + 180, 22, (0.95, 0.20, 0.45), (1.0, 0.85, 0.15))
                ui_ful(W / 2 + w / 2, H / 2 + 180, 22, (0.95, 0.20, 0.45), (1.0, 0.85, 0.15))
                ui_lekha(W / 2 - ui_lekha_w(t) / 2, H / 2 + 140, t, (0.75, 0.08, 0.15))
                ui_lekha(W / 2 - ui_lekha_w(t2) / 2, H / 2 + 114, t2, (0.08, 0.10, 0.32))
                ui_bondho()
            else:
                chhobi2d(W / 2 - w / 2 - 4, H / 2 + 96, W / 2 + w / 2 + 4, H / 2 + 184, (0.98, 0.78, 0.12))
                chhobi2d(W / 2 - w / 2, H / 2 + 100, W / 2 + w / 2, H / 2 + 180, (0.08, 0.10, 0.14), -0.45)
                lekha(W / 2 - 6 * len(t), H / 2 + 150, t, holud, boro)
                lekha(W / 2 - 5 * len(t2), H / 2 + 116, t2, (1, 1, 1), boro)
    hud_shesh()


def show_screen():
    tint_chalu(True)  # bikel raat er rong din anujayi
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, JANALA_W, JANALA_H)

    camera_thik_koro()

    global bhitore_sajao, dol_bondho
    akash_aanko()  # akash shobar pichone, tai shoja aanka
    if GOBHIRATA_CHALU:
        glClear(GL_DEPTH_BUFFER_BIT)  # akash shob somoy pichone thakuk
    painter_shuru(*cam_dekha)  # ekhon theke shob jinish list e jome
    global rekord
    if GOBHIRATA_CHALU:
        rekord = False  # depth test chalu
    porer_elaka = level < 9 and gari_y + DEKHA > GATE_Y - 100
    global CLIP_UPOR
    if porer_elaka:
        CLIP_UPOR = GATE_Y  # ei elakar jinish gate porjonto
    rasta_aanko()
    pash_aanko()
    nam_board_aanko()
    brac_aanko()
    gate_aanko()  # Feature 7 Nowrin gate checkpoint
    bhitore_sajao = True  # gari manush bhitorer ongsho o dur theke
    traffic_aanko()  # Feature 4 Shuvo
    ambulance_aanko()  # Feature 4 Shuvo
    bhitore_sajao = False
    signal_aanko()  # Feature 5 Shuvo signal ar police
    bhitore_sajao = True
    pedestrian_aanko()  # Feature 6 Shuvo
    chhintai_aanko()  # Feature 6 Shuvo
    jatri_aanko()  # Feature 6 Shuvo
    bhitore_sajao = False
    charge_station_aanko()  # Feature 2 Emon
    rastar_kaj_aanko()  # Feature 7 Nowrin michil excavator barricade
    tar_aanko()  # Feature 9 Nowrin bidyut er tar
    ura_chhaya_aanko()  # Feature 3 Emon urar chhaya
    ulta_shahajjo_aanko()  # Feature 8 Nowrin
    CLIP_UPOR = 1e9
    if porer_elaka:
        porer_elaka_aanko()  # Feature 7 Nowrin gate er opare porer elaka
    bhitore_sajao = True
    dol_bondho = camera_dhoron in (1, 2) and pichone_baki <= 0  # chalok jatri camera hole camera
    rickshaw_aanko()  # Feature 1 Emon rickshaw ar Feature 3 pakha
    dol_bondho = False
    bhasa_aanko()  # Feature 4 Shuvo chalok er kotha
    bhitore_sajao = False
    if not GOBHIRATA_CHALU:
        painter_shesh()  # dur theke kache aanka
    brishti_aanko()

    hud_aanko()
    glutSwapBuffers()


def soja_gl_koro():  # Depth test chalu thakle painter er list
    global bindu, rong_dao, aanka_shuru, aanka_shesh, mat_dhoro, mat_chharo, sorao, ghorao, boro_koro
    bindu, rong_dao = glVertex3f, glColor3f
    aanka_shuru, aanka_shesh = glBegin, glEnd
    mat_dhoro, mat_chharo = mat_dhoro_gune, mat_chharo_gune
    sorao, ghorao, boro_koro = sorao_gune, ghorao_gune, boro_koro_gune


DIN_KAL = ["SOKAL", "BIKEL", "RAAT"]
DIN_RONG = [None, (1.06, 0.86, 0.66), (0.50, 0.55, 0.74)]  # raat 55 percent ujjol
AKASH_RONG = [((0.90, 0.88, 0.80), (0.78, 0.85, 0.92), (0.50, 0.70, 0.92)),  # nich, majh, upor
              ((0.98, 0.76, 0.50), (0.95, 0.64, 0.42), (0.55, 0.52, 0.70)),
              ((0.22, 0.26, 0.42), (0.12, 0.17, 0.36), (0.05, 0.09, 0.24))]  # raat gaar nil akash kalo na


raat_zor = None  # N chaple hate din raat


def kal():  # 0 sokal, 1 bikel, 2 raat
    if raat_zor is not None:
        return 2 if raat_zor else 0
    return (din - 1) % 3


def din_raat_bodlao():  # N din tarpor raat
    global raat_zor
    raat_zor = not raat()
    khobor_dao("RAAT  (N chaple din)" if raat_zor else "DIN  (N chaple raat)", 1.8)


def raat():
    return kal() == 2


def rong_tint(r, g, b):  # bikel raat e shob rong ke ei gun diye gun
    t = DIN_RONG_EKHON[0]
    glColor3f(min(1.0, r * t[0]), min(1.0, g * t[1]), min(1.0, b * t[2]))


def alo_rong(r0, r1):  # batti headlight khub ujjol holud sada
    return r0 >= 0.99 and r1 >= 0.9


TINT_ON = False  # ei frame e rong e tint lagche kina
RONG_EKHON = rong_dao  # ekhonkar rong dao box er jonno


DIN_RONG_EKHON = [(1.0, 1.0, 1.0)]

brishti = False
BRISHTI_FOTA = [(random.uniform(-340, 340), random.uniform(-60, 760), random.uniform(0, 420))
                for _ in range(420)]


def brishti_bodlao():
    global brishti, chalok_kotha
    brishti = not brishti
    khobor_dao("BRISHTI SHURU! Rasta pichchhil, aste chalan" if brishti else "BRISHTI THAMLO", 2.5)
    if brishti and obostha == "khela" and chalok_kotha is None:
        chalok_kotha = ("BRISHTI-TE O TESLA CHOLE,", "MAMA!", 2.6)


def brishti_aanko():
    if not brishti:
        return
    t = time.time()
    dx, dy = samner_dik(camera_dik)
    hel = min(1.0, max(0.0, gari_goti) / 400.0) * 10.0  # gotir sathe tirchha
    n = 160 if HALKA else len(BRISHTI_FOTA)
    glBegin(GL_QUADS)
    glColor3f(0.78, 0.82, 0.90) if not raat() else glColor3f(0.55, 0.60, 0.72)
    for i in range(n):
        fx, fy, fz = BRISHTI_FOTA[i]
        z = (fz - t * 900.0) % 420.0 - 10.0
        x = cam_x + dx * fy + dy * fx
        y = cam_y + dy * fy - dx * fx
        lm = 16.0
        glVertex3f(x - 0.45, y, z); glVertex3f(x + 0.45, y, z)
        glVertex3f(x + 0.45, y - hel, z + lm); glVertex3f(x - 0.45, y - hel, z + lm)
    glColor3f(0.85, 0.88, 0.95) if not raat() else glColor3f(0.60, 0.64, 0.75)  # rastay chhita protita frame e notun
    r = random.Random(int(t * 12))
    for i in range(30 if HALKA else 70):
        sx = gari_x + r.uniform(-260, 260)
        sy = gari_y + r.uniform(-60, 420)
        glVertex3f(sx - 2.5, sy - 1, 3.2); glVertex3f(sx + 2.5, sy - 1, 3.2)
        glVertex3f(sx + 2.5, sy + 1, 3.2); glVertex3f(sx - 2.5, sy + 1, 3.2)
    glEnd()


def tint_chalu(chalu):  # 3D aankar somoy tint, HUD aankar somoy na
    global rong_dao, TINT_ON, RONG_EKHON
    if not GOBHIRATA_CHALU:
        return
    TINT_ON = chalu and (kal() != 0 or brishti)
    d = DIN_RONG[kal()] or (1.0, 1.0, 1.0)
    if brishti:
        d = (d[0] * 0.78, d[1] * 0.80, d[2] * 0.86)  # brishti dhusor nilche, bhija rasta gaar
    DIN_RONG_EKHON[0] = d
    rong_dao = rong_tint if TINT_ON else glColor3f
    RONG_EKHON = rong_dao


LOC_STACK = []


def mat_dhoro_gune():  # koto gobhire glPushMatrix achi gune rakhi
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
        r = math.radians(kon) if az > 0 else -math.radians(kon)  # z ok er chardike ghora shobcheye beshi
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
        glEnable(GL_DEPTH_TEST)  # buX Lab Plan niyom 5
        soja_gl_koro()

    glutDisplayFunc(show_screen)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)
    glutIdleFunc(idle)

    glutMainLoop()


if __name__ == "__main__":
    main()
