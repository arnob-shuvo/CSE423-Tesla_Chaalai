# Tesla Chaalai - sound effect version (alada launcher)
# Jomа deya game file (CSE423_Sec08_Group9_Tesla_Chaalai.py) ekdom hubuhu thake, ekhane kono line bodlano hoy na.
# Ei file shudhu oi file-ta import kore, protiti frame-e game-er obostha dekhe pygame diye shobdo bajay.
# Chalano: ei file ar CSE423_Sec08_Group9_Tesla_Chaalai.py ek-i folder-e rakhun (ba repo-te SUBMITTED_GAME folder thakle
# shekhan thekei nibe), tarpor
#     python Tesla_Chaalai_Sound.py
# pygame na thakle:  pip install pygame   (na thakleo game cholbe, shudhu shobdo hobe na)
# Shob shobdo ei file-er code diye toiri, alada kono sound file lage na.

import os, sys, math, random, array, importlib.util

GAME_FILE = "CSE423_Sec08_Group9_Tesla_Chaalai.py"
here = os.path.dirname(os.path.abspath(__file__))
# game file ar lab-er OpenGL folder: ei folder-e, na hole repo-r SUBMITTED_GAME folder-e
for jayga in (here, os.path.join(here, os.pardir, "SUBMITTED_GAME")):
    if os.path.exists(os.path.join(jayga, GAME_FILE)):
        here = os.path.abspath(jayga); break
sys.path.insert(0, here)
spec = importlib.util.spec_from_file_location("tesla_chaalai", os.path.join(here, GAME_FILE))
game = importlib.util.module_from_spec(spec)
spec.loader.exec_module(game)

SR = 22050
try:
    os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
    import pygame
    pygame.mixer.pre_init(SR, -16, 1, 512)
    pygame.mixer.init()
    pygame.mixer.set_num_channels(16)
    SHOBDO_CHALU = True
except Exception as e:  # pygame nai ba sound card nai: game shobdo chara cholbe
    print("Sound bondho (pygame pawa jayni):", e)
    SHOBDO_CHALU = False

rng = random.Random(7)


def toiri(nmuna):  # float list (-1..1) theke pygame Sound
    a = array.array("h", (int(max(-1.0, min(1.0, x)) * 30000) for x in nmuna))
    return pygame.mixer.Sound(buffer=a.tobytes())


def somoy(d):
    return [i / SR for i in range(int(SR * d))]


def khaam(nm, a=0.005, r=0.05):  # attack/release envelope
    d = len(nm) / SR
    return [x * min(1.0, (i / SR) / a) * min(1.0, max(0.0, d - i / SR) / r) for i, x in enumerate(nm)]


def sq(x):
    return 1.0 if x >= 0 else -1.0


def horn_s():
    def h(d):
        return khaam([sq(math.sin(2 * math.pi * 420 * t)) * 0.22 + sq(math.sin(2 * math.pi * 530 * t)) * 0.18 for t in somoy(d)], .01, .02)
    return h(.18) + [0.0] * int(SR * .08) + h(.3)


def coin_s():
    return [(0.3 * math.sin(2 * math.pi * 1320 * t) + 0.18 * math.sin(2 * math.pi * 1980 * t)) * math.exp(-t * 6) for t in somoy(.7)]


def crash_s():
    return [0.45 * rng.gauss(0, 1) * math.exp(-t * 7) + 0.6 * math.sin(2 * math.pi * 70 * t) * math.exp(-t * 9) for t in somoy(.8)]


def pop_s():
    out, ph = [], 0.0
    for t in somoy(.12):
        ph += 2 * math.pi * (600 + 900 * t / .12) / SR
        out.append(0.25 * math.sin(ph) * math.exp(-t * 30))
    return out


def ghonta(f, d=0.9):
    return [(0.25 * math.sin(2 * math.pi * f * t) + 0.12 * math.sin(2 * math.pi * f * 1.5 * t)) * math.exp(-t * 4) for t in somoy(d)]


def bell_s():
    a = ghonta(1760); b = [0.0] * int(SR * .15) + ghonta(1760)[:int(SR * .75)]
    return [x + y for x, y in zip(a, b)]


def sur(notes, gap, d, gain, chouko=False, kom=3.5):
    out = [0.0] * int(SR * (gap * len(notes) + d))
    for i, f in enumerate(notes):
        o = int(SR * gap * i)
        for j, t in enumerate(somoy(d)):
            s = sq(math.sin(2 * math.pi * f * t)) * 0.5 if chouko else math.sin(2 * math.pi * f * t) + .3 * math.sin(4 * math.pi * f * t)
            out[o + j] += gain * s * math.exp(-t * kom)
    return out


def zap_s():
    return [0.3 * sq(math.sin(2 * math.pi * (80 + 40 * math.sin(2 * math.pi * 30 * t)) * t)) * rng.uniform(.5, 1) * math.exp(-t * 4) for t in somoy(.6)]


def whoosh_s():
    n = [rng.gauss(0, 1) for _ in range(int(SR * 1.5))]
    sm, acc = [], 0.0
    for x in n:
        acc = acc * 0.93 + x * 0.07
        sm.append(acc)
    return [0.9 * x * math.sin(math.pi * i / len(sm)) for i, x in enumerate(sm)]


def motor_loop(f):  # 1 second, purno sonkhok cycle jate loop-e jhaki na hoy
    return [0.10 * math.sin(2 * math.pi * f * t) + 0.05 * math.sin(4 * math.pi * f * t) + 0.02 * math.sin(6 * math.pi * f * t) for t in somoy(1.0)]


def brishti_loop():
    out, acc = [], 0.0
    for _ in range(SR * 2):
        acc = acc * 0.85 + rng.gauss(0, 1) * 0.15
        out.append(acc * 0.5)
    for _ in range(300):
        o = rng.randrange(0, len(out) - 300); g = rng.uniform(.05, .25)
        for j in range(300):
            out[o + j] += math.exp(-j / 40) * g * rng.gauss(0, 1)
    return out


def police_loop():  # 1.2 Hz-e oth-nama
    out, ph = [], 0.0
    for t in somoy(5.0):
        ph += 2 * math.pi * (700 + 300 * math.sin(2 * math.pi * 1.2 * t)) / SR
        out.append(0.12 * math.sin(ph))
    return out


def amb_loop():  # hi-lo
    out, ph = [], 0.0
    for t in somoy(1.25):
        ph += 2 * math.pi * (960 if (t * 1.6) % 1 < .5 else 770) / SR
        out.append(0.09 * sq(math.sin(ph)))
    return out


if SHOBDO_CHALU:
    EK = dict(horn=toiri(horn_s()), coin=toiri(coin_s()), crash=toiri(crash_s()), pop=toiri(pop_s()),
              bell=toiri(bell_s()), chime=toiri(sur([523, 659, 784, 1047], .12, .6, 0.2, kom=5)),
              win=toiri(sur([523, 659, 784, 659, 784, 1047], .2, .7, 0.22)),
              lose=toiri(sur([392, 349, 311, 262], .35, .8, 0.22, chouko=True, kom=3)),
              zap=toiri(zap_s()), whoosh=toiri(whoosh_s()))
    MOTOR = [toiri(motor_loop(f)) for f in (80, 150, 230)]  # dhire, majhari, jore
    LOOP = dict(rain=toiri(brishti_loop()), police=toiri(police_loop()), amb=toiri(amb_loop()))
    motor_ch = [s.play(loops=-1) for s in MOTOR]
    loop_ch = {k: s.play(loops=-1) for k, s in LOOP.items()}
    for c in motor_ch + list(loop_ch.values()):
        if c: c.set_volume(0.0)

shesh = {}  # ager frame-er obostha
horn_chap = [False]


def bajao(nam, jor=1.0):
    c = EK[nam].play()
    if c: c.set_volume(jor)


def dhire_bodlao(ch, lokkho):  # volume hothat na bodle mosrin bodlay
    if ch:
        ch.set_volume(ch.get_volume() + (lokkho - ch.get_volume()) * 0.15)


def obostha_nao():
    g = game
    ck = g.chalok_kotha
    a = g.ambulance
    return dict(L=g.level, v=abs(g.gari_goti), taka=g.taka, dh=g.dhakka, kh=g.khoti, rain=bool(g.brishti),
                ck=(ck[0] if ck else None), kb=(g.khobor if g.khobor_baki > 0 else ""), police=g.police is not None,
                amb=(a is not None and abs(a["y"] - g.gari_y) < 500), ura=g.ura_obostha, st=g.obostha,
                jatri=g.jatri is not None)


def shobdo_update():
    e = obostha_nao()
    p = shesh.get("ager")
    khela = e["st"] == "khela"
    # motor: speed onujayi tin ta loop-er moddhe mishano
    v = e["v"] if khela else 0.0
    jor = min(1.0, v / 60.0)
    x = min(2.0, v / 200.0)
    mish = [max(0.0, 1 - abs(x - i)) for i in range(3)]
    for ch, m in zip(motor_ch, mish):
        dhire_bodlao(ch, 0.9 * jor * m)
    dhire_bodlao(loop_ch["rain"], 0.8 if (e["rain"] and e["st"] in ("khela", "thama")) else 0.0)
    dhire_bodlao(loop_ch["police"], 1.0 if (e["police"] and khela) else 0.0)
    dhire_bodlao(loop_ch["amb"], 1.0 if (e["amb"] and khela) else 0.0)
    if horn_chap[0]:
        bajao("horn"); horn_chap[0] = False
    if p is not None:
        if e["taka"] > p["taka"]: bajao("coin")
        if e["dh"] > p["dh"] or e["kh"] > p["kh"]: bajao("crash")
        if e["ck"] and e["ck"] != p["ck"]: bajao("pop")
        if e["jatri"] and not p["jatri"]: bajao("bell")
        if e["L"] != p["L"]: bajao("chime")
        if e["st"] == "jitse" and p["st"] != "jitse": bajao("win")
        if e["st"] == "khela_shesh" and p["st"] != "khela_shesh": bajao("lose")
        if "shock" in e["kb"].lower() and "shock" not in p["kb"].lower(): bajao("zap")
        if e["ura"] == "uthche" and p["ura"] != "uthche": bajao("whoosh")
    shesh["ager"] = e


if SHOBDO_CHALU:
    asol_idle = game.idle
    asol_horn = game.horn_bajao

    def idle_shobdo_shoho():
        asol_idle()
        try:
            shobdo_update()
        except Exception as ex:  # shobdo-r bhul jeno game na thamay
            print("Sound error:", ex)

    def horn_shobdo_shoho(*a, **k):
        horn_chap[0] = True
        return asol_horn(*a, **k)

    game.idle = idle_shobdo_shoho  # main() glutIdleFunc(idle) e eta-i nibe
    game.horn_bajao = horn_shobdo_shoho

if __name__ == "__main__":
    game.main()
