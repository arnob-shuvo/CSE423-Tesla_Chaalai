# Tesla Chaalai - sound effect version (alada launcher)
# Jomа deya game file (CSE423_Sec08_Group9_Tesla_Chaalai.py) ekdom hubuhu thake, ekhane kono line bodlano hoy na.
# Ei file shudhu oi file-ta import kore, protiti frame-e game-er obostha dekhe pygame diye shobdo bajay.
# Chalano: ei file ar CSE423_Sec08_Group9_Tesla_Chaalai.py ek-i folder-e rakhun (ba repo-te SUBMITTED_GAME folder thakle
# shekhan thekei nibe), tarpor
#     python Tesla_Chaalai_Sound.py
# pygame na thakle:  pip install pygame   (na thakleo game cholbe, shudhu shobdo hobe na)
# Effect gula ei file-er code diye toiri. Manusher kotha (demo video v17-er voice) ashe voice folder-er mp3 theke:
# ei folder-e "voice" thakle oita, na hole repo-r Web_Version/voice.

import os, sys, math, random, array, time, importlib.util

GAME_FILE = "CSE423_Sec08_Group9_Tesla_Chaalai.py"
here = os.path.dirname(os.path.abspath(__file__))
VOICE_JAYGA = [os.path.join(here, "voice"), os.path.join(here, os.pardir, "Web_Version", "voice")]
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
    pygame.mixer.set_num_channels(20)
    pygame.mixer.set_reserved(2)  # 0 = voice, 1 = rastar pasher "Mama, jaben?"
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


def plug_s():  # charger lagano: dhop + jhilik (web version ar demo video-r moto)
    return [0.6 * (0.5 * math.sin(2 * math.pi * 90 * t) * math.exp(-t * 18)
                   + (0.28 * rng.gauss(0, 1) * math.exp(-t * 9) * (1 if rng.random() < .35 else .15) if t < .35 else 0.0)
                   + 0.12 * sq(math.sin(2 * math.pi * (120 + 600 * t) * t)) * math.exp(-t * 6)) for t in somoy(.5)]


def unplug_s():
    return [0.6 * (0.35 * rng.gauss(0, 1) * math.exp(-t * 60)
                   + 0.18 * math.sin(2 * math.pi * (900 - 1800 * t) * t) * math.exp(-t * 8)) for t in somoy(.35)]


def charge_loop():  # 100 Hz bidyut-er gungun + majhe majhe potpot
    out = [.042 * sq(math.sin(2 * math.pi * 100 * t)) + .05 * math.sin(2 * math.pi * 200 * t)
           + .03 * math.sin(2 * math.pi * 300 * t) for t in somoy(2.0)]
    for _ in range(26):
        o = rng.randrange(0, len(out) - 450); g = .1 + .25 * rng.random()
        for j in range(450):
            out[o + j] += g * rng.gauss(0, 1) * math.exp(-j / 60)
    return [0.6 * x for x in out]


if SHOBDO_CHALU:
    EK = dict(horn=toiri(horn_s()), coin=toiri(coin_s()), crash=toiri(crash_s()), pop=toiri(pop_s()),
              bell=toiri(bell_s()), chime=toiri(sur([523, 659, 784, 1047], .12, .6, 0.2, kom=5)),
              win=toiri(sur([523, 659, 784, 659, 784, 1047], .2, .7, 0.22)),
              lose=toiri(sur([392, 349, 311, 262], .35, .8, 0.22, chouko=True, kom=3)),
              zap=toiri(zap_s()), whoosh=toiri(whoosh_s()), plug=toiri(plug_s()), unplug=toiri(unplug_s()))
    MOTOR = [toiri(motor_loop(f)) for f in (80, 150, 230)]  # dhire, majhari, jore
    LOOP = dict(rain=toiri(brishti_loop()), police=toiri(police_loop()), amb=toiri(amb_loop()),
                charge=toiri(charge_loop()))
    motor_ch = [s.play(loops=-1) for s in MOTOR]
    loop_ch = {k: s.play(loops=-1) for k, s in LOOP.items()}
    for c in motor_ch + list(loop_ch.values()):
        if c: c.set_volume(0.0)


# ---- voice: ek shomoy ek jon kotha bole, porer line opekkha kore; kotha-r shomoy baki shobdo 55% ----
CHALOK_VOICE = {"MAMA, STUDENT HOILE": "r_student", "ABAR MICHIL, MAMA!": "r_michil",
                "AI CAMERA CHOLCHE TATE KI,": "r_aicamera", "BRISHTI-TE O TESLA CHOLE,": "r_brishti",
                "TORE MAIRA AMI GHUMAMU,": "r_ghumamu", "AMI TANTESI,": "r_tantesi"}
BHASA_VOICE = {"EKTU LAGSE, TATE KI HOISE?": "driver_lagse"}
KHOBOR_VOICE = [("Lal batti bhangso", "police_lalbatti"), ("chor chor bhab", "fota_chehara"),
                ("Ja ache bair kor", "fota_bairkor"), ("Ordhek raikha gelam", "fota_ordhek"),
                ("Dhur mia", "fota_dhur")]


# ---- demo video v17-er notun voice line: jatri-r kotha, bhara deoya, "Mama, jaben?", charge ----
JATRI_VOICE = ["khal", "chak", "chh", "off"]  # JATRI_DHORON-er shiriyal onujayi
UTHA_VOICE = ["j_khalamma", "j_chakuri", "j_chhatro", "j_officer"]
DAAK_VOICE = ["mama_jaben_f", "mama_jaben_m2", "mama_jaben_m", "mama_jaben_m2"]


def khobor_voice(g, lekha):
    """khobor_dao-r lekha theke voice-er nam; thik oi taka-r clip na thakle taka chara clip."""
    if "Namar jayga periye gelen" in lekha:
        return ["j_bharanai"]
    for i, d in enumerate(g.JATRI_DHORON):
        if lekha == '%s: "%s"' % (d[0], d[4]):
            return [UTHA_VOICE[i]]
        for kemon, k in (("ok", 5), ("bad", 6)):
            aage, pore = d[k].split("%d")
            if lekha.startswith(aage):
                baki = lekha[len(aage):]
                n = len(baki) - len(baki.lstrip("0123456789"))
                if n and baki[n:].startswith(pore):
                    m = "pay_%s_%s" % (JATRI_VOICE[i], kemon)
                    return ["%s_%s" % (m, baki[:n]), m]
    return []


VOICE, VOICE_JOR, VOICE_OPEKKHA = {}, 0.92, 10.0
if SHOBDO_CHALU:
    for jayga in VOICE_JAYGA:
        if os.path.isdir(jayga):
            for f in sorted(os.listdir(jayga)):
                if f.endswith(".mp3"):
                    try:
                        VOICE[f[:-4]] = pygame.mixer.Sound(os.path.join(jayga, f))
                    except Exception as e:
                        print("Voice pawa jayni:", f, e)
            break
    if not VOICE:
        print("voice folder pawa jayni, shudhu effect bajbe")
voice_line = []  # opekkhay thaka line: [nam, kokhon theke, kotokkhon porjonto, kete dhukbe]
shesh_pad = [None]
seen_bhasa = set()


def voice_bolo(nam, deri=0.0, dhoron=None):
    if nam not in VOICE:
        return
    ekhon = time.monotonic()
    if dhoron == "quiet" and (voice_line or pygame.mixer.Channel(0).get_busy()):
        pygame.mixer.Channel(1).play(VOICE[nam]); pygame.mixer.Channel(1).set_volume(VOICE_JOR * 0.6)
        return
    if dhoron == "cut":
        voice_line.clear()
    if all(q[0] != nam for q in voice_line):
        voice_line.append([nam, ekhon + deri, ekhon + deri + VOICE_OPEKKHA, dhoron == "cut"])
    voice_chalao()


def voice_chalao():
    ekhon = time.monotonic()
    voice_line[:] = [q for q in voice_line if q[2] >= ekhon]
    ch = pygame.mixer.Channel(0)
    if voice_line and voice_line[0][1] <= ekhon and (voice_line[0][3] or not ch.get_busy()):
        ch.play(VOICE[voice_line.pop(0)[0]]); ch.set_volume(VOICE_JOR)


def chapa():  # voice cholle baki shobdo komano
    return 0.55 if pygame.mixer.Channel(0).get_busy() else 1.0


shesh = {}  # ager frame-er obostha
horn_chap = [False]


def bajao(nam, jor=1.0):
    c = EK[nam].play()
    if c: c.set_volume(jor * chapa())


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
                jatri=g.jatri is not None, masud=g.masud_gona, cs=g.charge_obostha)


def shobdo_update():
    e = obostha_nao()
    p = shesh.get("ager")
    khela = e["st"] == "khela"
    voice_chalao()
    kom = chapa()
    # motor: speed onujayi tin ta loop-er moddhe mishano
    v = e["v"] if khela else 0.0
    jor = min(1.0, v / 60.0)
    x = min(2.0, v / 200.0)
    mish = [max(0.0, 1 - abs(x - i)) for i in range(3)]
    for ch, m in zip(motor_ch, mish):
        dhire_bodlao(ch, 0.9 * jor * m * kom)
    dhire_bodlao(loop_ch["rain"], 0.8 * kom if (e["rain"] and e["st"] in ("khela", "thama")) else 0.0)
    dhire_bodlao(loop_ch["police"], kom if (e["police"] and khela) else 0.0)
    dhire_bodlao(loop_ch["amb"], kom if (e["amb"] and khela) else 0.0)
    dhire_bodlao(loop_ch["charge"], kom if (e["cs"] == "charge" and e["st"] in ("khela", "thama")) else 0.0)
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
        if e["cs"] == "lagano" and p["cs"] != "lagano": bajao("plug")
        if e["cs"] == "khola" and p["cs"] != "khola": bajao("unplug")
        # voice
        if e["cs"] == "charge" and p["cs"] != "charge": voice_bolo("r_charge")
        if e["ck"] and e["ck"] != p["ck"] and e["ck"] in CHALOK_VOICE: voice_bolo(CHALOK_VOICE[e["ck"]])
        if e["kb"] and e["kb"] != p["kb"]:
            for key, v in KHOBOR_VOICE:
                if key in e["kb"]: voice_bolo(v)
        if e["masud"] > p["masud"]: voice_bolo("masud1" if (e["masud"] - 1) % 2 == 0 else "masud2")
        if e["st"] == "khela_shesh" and p["st"] != "khela_shesh": voice_bolo("r_license", 1.2, "cut")
    pad = game.jatri_pad
    if khela and pad is not None and 0 < pad["y"] - game.gari_y < 900 and pad["y"] != shesh_pad[0]:
        shesh_pad[0] = pad["y"]  # "MAMA, JABEN?" sign-ta ekhon dekha jacche
        voice_bolo(DAAK_VOICE[pad["dhoron"]], 0.0, "quiet")
    ekhon = set()
    for b in game.bhasa_lekha:
        ekhon.add(id(b))
        if id(b) not in seen_bhasa and b["text"] in BHASA_VOICE: voice_bolo(BHASA_VOICE[b["text"]])
    seen_bhasa.clear(); seen_bhasa.update(ekhon)
    shesh["ager"] = e


if SHOBDO_CHALU:
    asol_idle = game.idle
    asol_horn = game.horn_bajao
    asol_khobor = game.khobor_dao

    def idle_shobdo_shoho():
        asol_idle()
        try:
            shobdo_update()
        except Exception as ex:  # shobdo-r bhul jeno game na thamay
            print("Sound error:", ex)

    def horn_shobdo_shoho(*a, **k):
        horn_chap[0] = True
        return asol_horn(*a, **k)

    def khobor_shobdo_shoho(lekha, *a, **k):
        try:
            for v in khobor_voice(game, lekha):
                if v in VOICE:
                    voice_bolo(v)
                    break
        except Exception as ex:
            print("Sound error:", ex)
        return asol_khobor(lekha, *a, **k)

    game.khobor_dao = khobor_shobdo_shoho
    game.idle = idle_shobdo_shoho  # main() glutIdleFunc(idle) e eta-i nibe
    game.horn_bajao = horn_shobdo_shoho

if __name__ == "__main__":
    game.main()
