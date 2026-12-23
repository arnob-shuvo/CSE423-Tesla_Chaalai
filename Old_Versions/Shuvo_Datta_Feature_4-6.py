# CSE423 Lab Project (Fall 2026) - Tesla Chaalai, Section 08, Group 9
# Shuvo Datta (21101241) - Feature 4, 5, 6
#
# Ei file-e shudhu amar ongsho (Feature 4-6)-er code, puro khelar file theke hubohu tule ana.
# Shob feature ek sathe CSE423_Tesla_Chaalai.py file-e chole (ekta single .py submission);
# ei file eka chalano jabe na, karon common helper (box, manush_aanko, painter ...) main file-e.
#
#   Feature 4: Moving Traffic and Wrong-Way Rickshaws (bus/truck/pickup-e dhakka = Game Over,
#              choto gari-ke dhakka dile oi gari bhenge pore thake)
#   Feature 5: Traffic Signal, Police Chase, Battery Wire Cut (police dhorle tar kete dey,
#              pedal mere cholte hoy); Gulshan-e char rastar matha
#   Feature 6: Pedestrian Collision (ahoto pothchari), Crowd Chase, Mohammadpur-e Fota Jahangir,
#              jatri tule bhara aay (Baper Rasta-r moto)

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
        # gramer chora rasta (divider nei), Baper Rasta-r moto dui dikei gari: bam dike (-85)
        # amar dike-r lane, dan dike (+85) odik theke asha lane. Majhe majhe kono rickshaw
        # amar lane diyei ulta ase.
        if r < 0.45:
            d = (random.choice(["rickshaw", "rickshaw", "van", "cng", "bike", "car", "pickup"]), 85 + random.uniform(-12, 12),
                 -random.uniform(90, 160))
        elif r < 0.45 + ulta_bhag * 0.3:
            d = ("rickshaw", -85, -random.uniform(80, 120))
        else:
            d = (random.choice(["rickshaw", "rickshaw", "van", "cng", "bike"]), -85 + random.uniform(-10, 10),
                 random.uniform(60, 110))
    else:
        n_lane = max(2, int(round((HALF - DIVIDER) / LANE_CHORA)))
        majh = [DIVIDER + (HALF - DIVIDER) * (i + 0.5) / n_lane for i in range(n_lane)]
        bam_lane = tuple(-m for m in majh)               # amar dike-r lane gula
        dan_lane = tuple(majh)                           # odik theke asha lane (divider-er opare)
        if r < ulta_bhag * 0.55:
            # ulta dike asha battery rickshaw (auto) - Mirpur theke beshi
            d = ("auto" if level >= 4 or random.random() < 0.5 else "rickshaw",
                 random.choice(bam_lane) + random.uniform(-10, 10), -random.uniform(80, 130))
        elif r < ulta_bhag * 0.55 + 0.20:
            d = (random.choice(["car", "bus", "cng", "truck", "bike", "pickup"]), random.choice(dan_lane), -random.uniform(180, 260))
        else:
            d = (random.choice(["car", "car", "cng", "bus", "rickshaw", "truck", "bike", "pickup"]), random.choice(bam_lane),
                 random.uniform(90, 200))
    dhoron, lane, goti = d
    if dhoron in ("rickshaw", "auto") and goti > 0:
        goti = min(goti, 110.0)
    if samne:
        y = gari_y + random.uniform(1300, 1900)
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
    return 3 + level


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
    for t in traffic:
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
    traffic[:] = [t for t in traffic if gari_y - 480 < t["y"] < gari_y + 2100
                  and (t["y"] < GATE_Y + 100 or t["y"] - gari_y < DEKHA)
                  and not t.get("bad")]
    while len(traffic) < n:
        t = traffic_notun()
        if t["y"] > GATE_Y - 60:
            break
        traffic.append(t)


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
    mat_dhoro()
    sorao(x, y, 0)
    ghorao(kon, 0, 0, 1)
    if t.get("bhanga"):
        ghorao(t["bh_kon"], 0, 0, 1)
        ghorao(t["bh_hel"], 0, 1, 0)
    chora, lomba = TRAFFIC_MAP[t["dhoron"]]
    if y - gari_y > 750:
        # dure: shudhu ekta rongin box (kom GL command, dhir PC-teo taratari)
        uchu = {"bus": 80, "truck": 80, "car": 34, "cng": 46, "bike": 40, "auto": 80, "pickup": 50}.get(t["dhoron"], 60)
        box(0, 0, uchu / 2, chora, lomba, uchu, rong)
        mat_chharo()
        bostu_y = None
        return
    # matite chhaya
    quad_aanko(-chora / 2 + 3, -lomba / 2, chora / 2 + 8, lomba / 2, 1.7,
               rong_gun(GRAM_MATI if level == 1 else PITCH_RONG, 0.6))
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
        if dekha_jay(t["y"], 1900, 350) and not majhe_pore(traffic_x(t), t["y"], 40):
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
    global signal_ager_y, police, police_ghori, police_pora, kapuni_baki, police_ferot
    if signal_level != level:
        signal_shuru()
    for s in signals:
        s[1] += dt
    # lal batti-te stop line paar korle police
    for s in signals:
        if signal_ager_y < s[0] <= gari_y:
            if signal_rong(s) == 2 and not ure_ache() and not auto_chalano:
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
            police_ghori = random.uniform(*POLICE_BIRATI)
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
        goti = max(abs(gari_goti) + POLICE_BESHI, 260.0) if dy > 60 else abs(gari_goti)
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
JONOTA_GOTI = 150.0          # ~25 km/h; tar beshi gotite chalale palano jay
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
    global jonota, jonota_somoy, lifespan, taka, kapuni_baki, khoti, jonota_dhora, gari_goti
    if pothchari_level != level or not pothchari:
        pothchari_shuru()
    for p in pothchari:
        if p["pora"] > 0:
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
            p["dhakka"] = True
            p["chhitke"] = (1 if px >= gari_x else -1) * (rastar_adh() + 14)
            khoti += 1000
            kapuni_baki = 0.5
            khobor_dao("Pothchari ahoto hoye rastar dhare pore ache!", 2.0)
            jatri_kosto()
            if obostha == "khela":
                jonota_shuru(px, p["y"])
                khobor_dao("Jonota khepe geche! Palan!", 2.5)
    # rasta paar hoye gele ba pichone pore gele notun
    adh = rastar_adh() + 30
    pothchari[:] = [p for p in pothchari if abs(p["off"]) <= adh and p["y"] > gari_y - 450]
    while len(pothchari) < 2 + level // 2:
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


def pedestrian_aanko():
    if obostha == "shuru":
        return
    for p in pothchari:
        if not dekha_jay(p["y"], 1500, 300):
            continue
        x = pothchari_x(p)
        if p["pora"] > 0:
            # pore ache (shuye)
            mat_dhoro()
            sorao(x, p["y"], 3)
            ghorao(90, 1, 0, 0)
            sorao(-x, -p["y"], 0)
            manush_aanko(x, p["y"], 0, 0, p["jama"], p["lungi"])
            mat_chharo()
            continue
        kon = -90 if p["dik"] > 0 else 90
        if majhe_pore(x, p["y"], 20):
            continue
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
    if level != 5:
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


def chhintai_aanko():
    global bostu_y
    if chhintai is None or not dekha_jay(chhintai["y"], 1900, 400):
        return
    c = chhintai
    fota_bike_aanko(c)
    if c["dosha"] == "ghushi":
        # shongi neme rickshaw-er bam pashe dariye ghushi dey
        manush_aanko(gari_x - 40, gari_y + 6, -90, time.time() * 6, (0.85, 0.85, 0.80),
                     (0.20, 0.45, 0.30), True, False)
        bostu_y = c["y"]
        # Fota-r mather upore kotha (sada board, kalo lekha) - taka chaiche
        if c["somoy"] < 3.0:
            box_shuru()
            box(c["x"], c["y"] - 2, 100, 112, 1.5, 20, (0.97, 0.97, 0.95))
            box_shesh()
            aanka_shuru(GL_QUADS)
            lekha_3d("TAKA BAIR KOR!", c["x"], c["y"] - 3, 94, 1.2, (0.75, 0.05, 0.05))
            aanka_shesh()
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
    if level == 7 and U_SHURU - 150 < y < U_LOOP + 200:
        return False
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
