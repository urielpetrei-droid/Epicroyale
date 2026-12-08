import pygame
import random
import math
import time
import array
pygame.init()
try:
    pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
    SND = True
except:
    SND = False
def mk(f, d=0.12, v=0.4, t="c"):
    if not SND:
        return None
    try:
        r = 22050
        n = int(r * d)
        b = array.array('h', [0] * n)
        for i in range(n):
            x = i / r
            if t == "c":
                vv = 1 if math.sin(2 * math.pi * f * x) > 0 else -1
            elif t == "s":
                vv = 2 * ((f * x) % 1) - 1
            else:
                vv = math.sin(2 * math.pi * f * x)
            b[i] = int(vv * 32767 * v * (1 - i / n * 0.7))
        return pygame.mixer.Sound(buffer=b.tobytes())
    except:
        return None
SO = {}
if SND:
    SO["dis"] = mk(900, 0.08, 0.3, "c")
    SO["esc"] = mk(300, 0.15, 0.5, "s")
    SO["rif"] = mk(1200, 0.06, 0.3, "c")
    SO["gol"] = mk(200, 0.1, 0.5, "s")
    SO["gra"] = mk(120, 0.4, 0.6, "s")
    SO["aga"] = mk(600, 0.1, 0.4, "c")
    SO["cur"] = mk(500, 0.2, 0.4, "c")
    SO["kill"] = mk(800, 0.15, 0.4, "c")
    SO["zon"] = mk(400, 0.3, 0.4, "s")
    SO["pod"] = mk(1500, 0.4, 0.5, "s")
    SO["pue"] = mk(250, 0.12, 0.4, "c")
def sn(n):
    if n in SO and SO[n] is not None:
        try:
            SO[n].play()
        except:
            pass
pantalla = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
ANCHO, ALTO = pantalla.get_size()
reloj = pygame.time.Clock()
F = pygame.font.SysFont("Arial", 13, True)
F2 = pygame.font.SysFont("Arial", 17, True)
FG = pygame.font.SysFont("Arial", 22, True)
FT = pygame.font.SysFont("Arial", 48, True)
FR = pygame.font.SysFont("Arial", 60, True)
FK = pygame.font.SysFont("Arial", 18, True)
def C(s, col, x, y, r, w=0):
    pygame.draw.circle(s, col, (int(x), int(y)), int(r), int(w))
VERDE = (115, 180, 90)
VERDE2 = (100, 165, 80)
VERDE3 = (130, 195, 105)
CREMA = (246, 228, 184)
PIEL = (238, 208, 158)
NEGRO = (25, 25, 25)
BLANCO = (255, 255, 255)
ROJO = (225, 50, 50)
AMAR = (255, 210, 40)
AZUL = (80, 160, 255)
GRIS = (170, 170, 170)
NAR = (255, 140, 0)
AGUA = (70, 140, 220)
AGUA2 = (90, 170, 255)
MARRON = (150, 100, 50)
MARRON2 = (185, 135, 70)
MUNDO = 3000
CENTRO = 1500
CW = 340
CH = 280
CHW = 170
CHH = 140
PW = 70
PH = 35
MAPAS = {
    "CLASICO": {"c": [(600, 600), (2100, 700), (1100, 2000), (2300, 2100), (1500, 1300), (800, 1600), (2200, 1500)], "l": [(650, 2300, 300), (2500, 650, 340), (2500, 2500, 280)]},
    "CIUDAD": {"c": [(1200, 1200), (1650, 1200), (1200, 1650), (1650, 1650), (950, 1450), (1900, 1450), (1450, 950)], "l": [(2600, 2600, 350)]},
    "ISLAS": {"c": [(400, 400), (2600, 400), (400, 2600), (2600, 2600), (1500, 400), (400, 1500), (2600, 1500)], "l": [(1500, 1500, 500), (800, 1500, 280), (2200, 1500, 280), (1500, 800, 280), (1500, 2200, 280)]},
    "DESIERTO": {"c": [(500, 500), (2500, 500), (500, 2500), (2500, 2500), (1500, 800), (800, 2200), (2200, 1800)], "l": []}
}
mapa_actual = "CLASICO"
CASAS_POS = MAPAS[mapa_actual]["c"]
LAGOS = MAPAS[mapa_actual]["l"]
estado = "menu"
cant_bots = 7
gametag = "JUGADOR"
edit = False
ult_t = 0
ult_c = ""
joy_x = 110
joy_y = 500
joy_r = 75
jdx = 0
jdy = 0
jact = False
jvis = False
jfig = -1
ffig = -1
bfx = 700
bfy = 500
bfr = 70
bcx = 570
bcy = 500
bcr = 42
bagx = 700
bagy = 280
bpox = 635
bpoy = 180
bsx = 400
bsy = 500
shot_sx = 0
shot_sy = 0
shot_dx = 0
shot_dy = 0
manual_aim = False
shot_arrastrando = False
jx = CENTRO
jy = CENTRO
vida = 100
esc = 0
kills = 0
vel = 4.6
inm = 0
arma = "PUÑOS"
def INVJ_nuevo():
    return {"PISTOLA": 0, "ESCOPETA": 0, "RIFLE": 0, "BALA_AMARILLA": 0, "CART_ROJO": 0, "BALA_AZUL": 0, "VENDA": 2, "CURA": 0, "GRANADA": 2}
INVJ = INVJ_nuevo()
moch = 0
casco = 0
casco_v = 0
tiene_poder = True
onda = 0
ox = 0
oy = 0
orad = 0
textos = []
exps = []
grans = []
disp1 = []
disp2 = []
casas = []
arbs = []
arbust = []
rocas = []
cajas = []
barr = []
loots = []
enems = []
cd = 0
atk = 0
ang = -1.57
disp = False
lock = None
cx = CENTRO
cy = CENTRO
crad = 1700
cobj = 1700
timer = 0
tz = 0
spawn_t = 0
ult_lleno = 0
avx = 0
avy = 200
avt = 0
tiempo_global = 0
NOMB = ["xX_ElPro_Xx", "LaReinaDelLoot", "Ghost_Argentino", "ElFantasma99", "Capitan_Presion", "Sr_Tactico", "Ninja_Silencioso", "ElCazador", "LaSombra_OP", "Rey_Del_Headshot", "Demonio_Rojo", "LaBestia", "Pro_SinMiedo", "ElEstratega", "ViudaNegra", "ElDestructor", "Mata_Pro", "LaLeyendaViva", "Titan_Arg", "ElImparable", "Sniper_Fantasma", "LaFuria_Roja", "Don_Camper_Pro", "ElIngeniero", "Reina_Tactica", "ElDepredador", "Shadow_Killer", "LaTormenta", "ElMaestro", "Killer_Silencioso"]
SKINS = [(255, 120, 120), (120, 180, 255), (140, 255, 140), (220, 140, 255), (255, 180, 80), (255, 255, 140), (140, 255, 220), (255, 140, 200)]
SKINS_HUMANAS = [
    {"piel": (238, 208, 158), "remera": (220, 50, 50), "pantalon": (30, 30, 80), "gorra": (255, 210, 40), "tipo_gorra": "gorra", "accesorio": "lentes"},
    {"piel": (180, 130, 90), "remera": (40, 120, 220), "pantalon": (20, 20, 20), "gorra": (0, 0, 0), "tipo_gorra": "capucha", "accesorio": "mascara"},
    {"piel": (255, 220, 190), "remera": (50, 200, 80), "pantalon": (100, 70, 30), "gorra": (255, 255, 255), "tipo_gorra": "casco", "accesorio": "nada"},
    {"piel": (210, 170, 130), "remera": (150, 50, 200), "pantalon": (60, 60, 60), "gorra": (255, 100, 180), "tipo_gorra": "vincha", "accesorio": "lentes"},
    {"piel": (190, 140, 100), "remera": (255, 150, 0), "pantalon": (40, 80, 40), "gorra": (30, 30, 30), "tipo_gorra": "gorra", "accesorio": "auriculares"},
    {"piel": (240, 200, 160), "remera": (20, 20, 20), "pantalon": (120, 120, 120), "gorra": (200, 0, 0), "tipo_gorra": "bandana", "accesorio": "mascara"},
    {"piel": (200, 160, 120), "remera": (0, 180, 180), "pantalon": (80, 40, 100), "gorra": (255, 210, 40), "tipo_gorra": "gorra", "accesorio": "lentes"},
    {"piel": (170, 120, 80), "remera": (255, 255, 255), "pantalon": (0, 0, 0), "gorra": (0, 150, 0), "tipo_gorra": "capucha", "accesorio": "nada"},
    {"piel": (230, 190, 150), "remera": (255, 80, 80), "pantalon": (30, 60, 120), "gorra": (80, 80, 80), "tipo_gorra": "casco", "accesorio": "auriculares"},
    {"piel": (210, 180, 140), "remera": (100, 100, 255), "pantalon": (50, 50, 50), "gorra": (255, 255, 0), "tipo_gorra": "vincha", "accesorio": "lentes"},
]
TECLAS = [["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"], ["A", "S", "D", "F", "G", "H", "J", "K", "L"], ["Z", "X", "C", "V", "B", "N", "M", "0", "1", "2"], ["3", "4", "5", "6", "7", "8", "9", "_", "-"]]
ARMAS = {"PUÑOS": (15, 14), "PISTOLA": (22, 26), "ESCOPETA": (32, 42), "RIFLE": (42, 12), "GRANADA": (70, 40)}
DBOT = {"PUÑOS": 10, "PISTOLA": 14, "ESCOPETA": 20, "RIFLE": 32}
CDBOT = {"PISTOLA": 30, "ESCOPETA": 40, "RIFLE": 18, "PUÑOS": 35}
def skin_para_bot(nombre):
    h = 0
    for ch in nombre:
        h = (h * 31 + ord(ch)) % 100000
    return SKINS_HUMANAS[h % len(SKINS_HUMANAS)]
def asegurar_INVJ():
    global INVJ
    if not isinstance(INVJ, dict):
        INVJ = INVJ_nuevo()
    for k in ["PISTOLA", "ESCOPETA", "RIFLE", "BALA_AMARILLA", "CART_ROJO", "BALA_AZUL", "VENDA", "CURA", "GRANADA"]:
        if k not in INVJ:
            INVJ[k] = 0
def cap():
    return 10 + moch * 10
def usado():
    asegurar_INVJ()
    return INVJ["BALA_AMARILLA"] // 10 + INVJ["CART_ROJO"] // 4 + INVJ["BALA_AZUL"] // 10 + INVJ["VENDA"] + INVJ["CURA"] + INVJ["GRANADA"]
def dist(a, b, c, d):
    return math.hypot(a - c, b - d)
def clamp(x, y):
    return max(20, min(MUNDO - 20, x)), max(20, min(MUNDO - 20, y))
def en_agua(x, y):
    for hx, hy in CASAS_POS:
        if hx - CHW - 40 < x < hx + CHW + 40 and hy - CHH - 40 < y < hy + CHH + 40:
            return False
    for lx, ly, lr in LAGOS:
        if math.hypot(x - lx, y - ly) < lr:
            return True
    return False
def dentro_exp(x, y, m=90):
    for hx, hy in CASAS_POS:
        if hx - CHW - m < x < hx + CHW + m and hy - CHH - m < y < hy + CHH + m:
            return True
    return False
def punto():
    while True:
        x = random.randint(80, MUNDO - 80)
        y = random.randint(80, MUNDO - 80)
        if not dentro_exp(x, y, 70) and not en_agua(x, y):
            return x, y
def choca(px, py, rx, ry, rw, rh, r=14):
    cx = max(rx, min(px, rx + rw))
    cy = max(ry, min(py, ry + rh))
    d = dist(px, py, cx, cy)
    if d < r and d > 0:
        return cx + (px - cx) / d * r, cy + (py - cy) / d * r
    if d == 0:
        return px, py - r
    return px, py
def col_casa(nx, ny, ca):
    x = ca["x"]
    y = ca["y"]
    nx, ny = choca(nx, ny, x - CHW, y - CHH, CW, 12)
    nx, ny = choca(nx, ny, x - CHW, y - CHH, 12, CH)
    nx, ny = choca(nx, ny, x + CHW - 12, y - CHH, 12, CH)
    if not ca["ab"]:
        nx, ny = choca(nx, ny, x - CHW, y + CHH - 12, CW, 12)
    else:
        nx, ny = choca(nx, ny, x - CHW, y + CHH - 12, CHW - PH, 12)
        nx, ny = choca(nx, ny, x + PH, y + CHH - 12, CHW - PH, 12)
    return nx, ny
def colis(nx, ny):
    for ca in casas:
        nx, ny = col_casa(nx, ny, ca)
    for tx, ty, _ in arbs:
        d = dist(nx, ny, tx, ty)
        if 0 < d < 22:
            nx = tx + (nx - tx) / d * 22
            ny = ty + (ny - ty) / d * 22
    for rx, ry in rocas:
        d = dist(nx, ny, rx, ry)
        if 0 < d < 20:
            nx = rx + (nx - rx) / d * 20
            ny = ry + (ny - ry) / d * 20
    for c in cajas:
        d = dist(nx, ny, c["x"], c["y"])
        if 0 < d < 26:
            nx = c["x"] + (nx - c["x"]) / d * 26
            ny = c["y"] + (ny - c["y"]) / d * 26
    for b in barr:
        d = dist(nx, ny, b["x"], b["y"])
        if 0 < d < 26:
            nx = b["x"] + (nx - b["x"]) / d * 26
            ny = b["y"] + (ny - b["y"]) / d * 26
    return nx, ny
def dentro_casa(px, py, ca):
    return ca["x"] - CHW < px < ca["x"] + CHW and ca["y"] - CHH < py < ca["y"] + CHH
def en_arb(px, py):
    for bx, by, _ in arbust:
        if dist(px, py, bx, by) < 24:
            return True
    return False
def bala_pared(bx, by):
    for ca in casas:
        x = ca["x"]
        y = ca["y"]
        if x - CHW < bx < x + CHW and y - CHH < by < y - CHH + 12:
            return True
        if x - CHW < bx < x - CHW + 12 and y - CHH < by < y + CHH:
            return True
        if x + CHW - 12 < bx < x + CHW and y - CHH < by < y + CHH:
            return True
        if y + CHH - 12 < by < y + CHH:
            if not ca["ab"]:
                if x - CHW < bx < x + CHW:
                    return True
            elif x - CHW < bx < x - PH or x + PH < bx < x + CHW:
                return True
    for tx, ty, _ in arbs:
        if dist(bx, by, tx, ty) < 16:
            return True
    for rx, ry in rocas:
        if dist(bx, by, rx, ry) < 14:
            return True
    return False
def dano_jug(d):
    global vida, esc, casco, casco_v
    if inm > 0:
        return
    if casco > 0:
        casco_v -= d
        if casco_v <= 0:
            casco = 0
            casco_v = 0
            textos.append({"x": jx, "y": jy - 50, "texto": "¡CASCO ROTO!", "color": ROJO, "vida": 60})
        d = int(d * 0.5)
    if esc > 0:
        esc = max(0, esc - d)
    else:
        vida -= d
def dano_bot(e, d):
    if e.get("inm", 0) > 0:
        return
    if e.get("casco", 0) > 0:
        e["casco_v"] -= d
        if e["casco_v"] <= 0:
            e["casco"] = 0
            e["casco_v"] = 0
        d = int(d * 0.5)
    e["vida"] -= d
def explotar_g(gx2, gy2, quien="jug"):
    global kills
    sn("gra")
    exps.append({"x": gx2, "y": gy2, "radio": 0, "vida": 30})
    textos.append({"x": gx2, "y": gy2 - 30, "texto": "¡GRANADA!", "color": NAR, "vida": 50})
    for e in enems[:]:
        if dist(gx2, gy2, e["x"], e["y"]) < 130:
            dano_bot(e, 70)
            e["anim"] = 10
            e["ult"] = quien
            if e["vida"] <= 0:
                enems.remove(e)
                if quien == "jug":
                    kills += 1
    if dist(gx2, gy2, jx, jy) < 130 and inm <= 0:
        dano_jug(35)
        textos.append({"x": jx, "y": jy - 60, "texto": "¡TU GRANADA! -35", "color": ROJO, "vida": 60})
    for c in cajas[:]:
        if dist(gx2, gy2, c["x"], c["y"]) < 130:
            romper(c)
            cajas.remove(c)
    for b in barr[:]:
        if dist(gx2, gy2, b["x"], b["y"]) < 130:
            explotar_b(b)
            barr.remove(b)
def explotar_b(b):
    sn("gra")
    exps.append({"x": b["x"], "y": b["y"], "radio": 0, "vida": 25})
    for e in enems[:]:
        if dist(b["x"], b["y"], e["x"], e["y"]) < 110:
            dano_bot(e, 60)
            if e["vida"] <= 0:
                enems.remove(e)
    if dist(b["x"], b["y"], jx, jy) < 110:
        dano_jug(30)
def romper(c):
    t = random.choice(["BALA_AMARILLA", "CART_ROJO", "BALA_AZUL", "VENDA", "CURA", "PISTOLA", "ESCOPETA", "RIFLE", "GRANADA", "GRANADA", "CASCO", "MOCHILA_1"])
    nx = c["x"] + random.randint(-15, 15)
    ny = c["y"] + random.randint(-15, 15)
    loots.append({"x": nx, "y": ny, "tipo": t})
    textos.append({"x": c["x"], "y": c["y"] - 20, "texto": "CAJA -> " + t, "color": AMAR, "vida": 60})
def aplicar_mapa(n):
    global CASAS_POS, LAGOS, mapa_actual
    mapa_actual = n
    CASAS_POS = MAPAS[n]["c"]
    LAGOS = MAPAS[n]["l"]
def iniciar():
    global jx, jy, vida, esc, kills, arma, INVJ, moch, casco, casco_v, cd, atk, textos, exps, grans, disp, lock, casas, arbs, arbust, rocas, cajas, barr, loots, enems, disp1, disp2, cx, cy, crad, cobj, timer, tz, ang, jdx, jdy, jact, jvis, jfig, ffig, tiene_poder, onda, orad, spawn_t, avx, avy, avt, inm, manual_aim, shot_arrastrando, shot_dx, shot_dy
    jx, jy = CENTRO, CENTRO
    vida = 100
    esc = 0
    kills = 0
    arma = "PUÑOS"
    INVJ = INVJ_nuevo()
    moch = 0
    casco = 0
    casco_v = 0
    tiene_poder = True
    onda = 0
    orad = 0
    spawn_t = 0
    inm = 0
    cd = 0
    atk = 0
    ang = -1.57
    textos = []
    exps = []
    grans = []
    disp = False
    lock = None
    manual_aim = False
    shot_arrastrando = False
    shot_dx = 0
    shot_dy = 0
    jdx = 0
    jdy = 0
    jact = False
    jvis = False
    jfig = -1
    ffig = -1
    avx = 0
    avy = random.randint(300, MUNDO - 300)
    avt = 0
    random.seed(random.randint(1, 9999))
    casas = [{"x": x, "y": y, "ab": False, "ven": [False, False], "vp": 30} for x, y in CASAS_POS]
    arbs = []
    for _ in range(140):
        x, y = punto()
        arbs.append((x, y, random.choice([0, 1, 2])))
    arbust = []
    for _ in range(110):
        x, y = punto()
        arbust.append((x, y, random.choice([0, 1])))
    rocas = [punto() for _ in range(35)]
    cajas = [{"x": x, "y": y, "vida": 40} for x, y in [punto() for _ in range(38)]]
    barr = [{"x": x, "y": y, "vida": 25} for x, y in [punto() for _ in range(18)]]
    loots = []
    for ca in casas:
        loots.append({"x": ca["x"] - 100, "y": ca["y"] - 60, "tipo": random.choice(["PISTOLA", "ESCOPETA"])})
        loots.append({"x": ca["x"] + 100, "y": ca["y"] - 60, "tipo": "GRANADA"})
        loots.append({"x": ca["x"] - 100, "y": ca["y"] + 60, "tipo": "BALA_AMARILLA"})
        loots.append({"x": ca["x"] + 100, "y": ca["y"] + 60, "tipo": "VENDA"})
    enems = []
    noms = random.sample(NOMB, cant_bots)
    for i in range(cant_bots):
        a = random.uniform(0, 6.28)
        d = random.randint(500, 800)
        bx = max(100, min(MUNDO - 100, CENTRO + math.cos(a) * d))
        by = max(100, min(MUNDO - 100, CENTRO + math.sin(a) * d))
        while dentro_exp(bx, by, 40) or en_agua(bx, by):
            bx = random.randint(100, MUNDO - 100)
            by = random.randint(100, MUNDO - 100)
        nom_bot = noms[i]
        skin_bot = skin_para_bot(nom_bot)
        estilo_bot = random.choice(["AGRESIVO", "TACTICO", "CAMPER", "FLANQUEADOR"])
        enems.append({"x": bx, "y": by, "vida": 100, "cd": 0, "anim": 0, "tx": bx, "ty": by, "tiene": 1, "arma_b": random.choice(["PISTOLA", "ESCOPETA", "RIFLE"]), "balas": 90, "obj": "jug", "ret": 0, "nombre": nom_bot, "skin": random.choice(SKINS), "skin_custom": skin_bot, "estilo": estilo_bot, "vendas": 3, "curas": 2, "at": 0, "ux": bx, "uy": by, "gran": 3, "ult": None, "cur": 0, "cur_t": "", "casco": 0, "casco_v": 0, "moch": 0, "inm": 30, "mem_x": bx, "mem_y": by, "mem_t": 0, "estado_bot": "LOOT", "estado_t": 0, "flanco": 1 if random.random() < 0.5 else -1, "agresividad": random.uniform(0.7, 1.0), "punteria": random.uniform(0.85, 1.0), "miedo": random.uniform(0.1, 0.4), "kills_bot": 0, "ult_disparo_t": 0, "peek_t": 0, "retro_t": 0})
    disp1 = []
    disp2 = []
    cx, cy = CENTRO, CENTRO
    crad, cobj = 1700, 1700
    timer, tz = 0, 0
def saltar():
    global jx, jy, inm, estado
    jx = max(50, min(MUNDO - 50, avx + random.randint(-80, 80)))
    jy = max(50, min(MUNDO - 50, avy + random.randint(-80, 80)))
    inm = 30
    sn("sal")
    textos.append({"x": jx, "y": jy - 50, "texto": "¡CAISTE!", "color": AMAR, "vida": 60})
    estado = "juego"
def auto():
    global ang, lock
    if manual_aim:
        return
    if enems:
        c = min(enems, key=lambda e: dist(jx, jy, e["x"], e["y"]))
        if dist(jx, jy, c["x"], c["y"]) < 450:
            ang = math.atan2(c["y"] - jy, c["x"] - jx)
            lock = c
            return
    lock = None
def intentar_atacar():
    global cd
    auto()
    if cd > 0:
        return False
    if arma == "PUÑOS":
        golpe()
        return True
    else:
        disparar()
        return True
def golpe():
    global atk, cd, kills
    atk = 12
    auto()
    sn("gol")
    cd = ARMAS["PUÑOS"][1]
    for ca in casas:
        if dist(jx, jy, ca["x"], ca["y"]) < 220:
            if jy > ca["y"] and abs(jx - ca["x"]) < 70 and not ca["ab"]:
                ca["vp"] -= 20
                sn("pue")
                textos.append({"x": jx, "y": jy - 50, "texto": "¡PUM PUERTA!", "color": AMAR, "vida": 40})
                if ca["vp"] <= 0:
                    ca["ab"] = True
                    textos.append({"x": jx, "y": jy - 60, "texto": "PUERTA ABIERTA", "color": BLANCO, "vida": 80})
                return
            for i in range(2):
                vx = ca["x"] - 110 if i == 0 else ca["x"] + 80
                if dist(jx, jy, vx, ca["y"] - CHH) < 70 and not ca["ven"][i]:
                    ca["ven"][i] = True
                    textos.append({"x": jx, "y": jy - 50, "texto": "¡VENTANA ROTA!", "color": AMAR, "vida": 40})
                    return
    for c in cajas[:]:
        if dist(jx, jy, c["x"], c["y"]) < 85:
            c["vida"] -= 20
            if c["vida"] <= 0:
                romper(c)
                cajas.remove(c)
            return
    for b in barr[:]:
        if dist(jx, jy, b["x"], b["y"]) < 85:
            b["vida"] -= 20
            if b["vida"] <= 0:
                explotar_b(b)
                barr.remove(b)
            return
    for e in enems[:]:
        d_e = dist(jx, jy, e["x"], e["y"])
        if d_e < 135:
            ab = math.atan2(e["y"] - jy, e["x"] - jx)
            diff = abs((ab - ang + 3.14) % (2 * 3.14) - 3.14)
            if diff < 2.2 or d_e < 60 or manual_aim:
                dano_bot(e, 15)
                e["anim"] = 12
                e["ult"] = "jug"
                e["x"] += math.cos(ang) * 26
                e["y"] += math.sin(ang) * 26
                e["x"], e["y"] = clamp(e["x"], e["y"])
                textos.append({"x": jx, "y": jy - 40, "texto": "¡PUM! -15", "color": AMAR, "vida": 40})
                if e["vida"] <= 0:
                    enems.remove(e)
                    kills += 1
                    sn("kill")
                return
    textos.append({"x": jx, "y": jy - 40, "texto": "¡WHIFF!", "color": GRIS, "vida": 30})
def disparar():
    global cd, atk, arma, INVJ
    asegurar_INVJ()
    atk = 10
    auto()
    if arma not in ARMAS:
        arma = "PUÑOS"
    if arma == "GRANADA":
        if INVJ["GRANADA"] <= 0:
            textos.append({"x": jx, "y": jy - 50, "texto": "SIN GRANADAS", "color": ROJO, "vida": 40})
            cd = 15
            return
        INVJ["GRANADA"] -= 1
        grans.append({"x": jx + math.cos(ang) * 120, "y": jy + math.sin(ang) * 120, "t": 90, "quien": "jug"})
        cd = 40
        sn("gra")
        return
    if arma == "ESCOPETA":
        if INVJ["CART_ROJO"] <= 0:
            textos.append({"x": jx, "y": jy - 50, "texto": "SIN CARTUCHOS", "color": ROJO, "vida": 40})
            cd = 15
            return
        INVJ["CART_ROJO"] -= 1
        sn("esc")
        for i in range(3):
            a2 = ang + (i - 1) * 0.18
            disp1.append({"x": jx, "y": jy, "dx": math.cos(a2) * 11, "dy": math.sin(a2) * 11, "vida": 35, "dmg": 10})
        cd = 42
        return
    if arma == "PISTOLA":
        if INVJ["BALA_AMARILLA"] <= 0:
            textos.append({"x": jx, "y": jy - 50, "texto": "SIN BALAS AMARILLAS", "color": ROJO, "vida": 40})
            cd = 15
            return
        INVJ["BALA_AMARILLA"] -= 1
        sn("dis")
        dmg, cd2 = ARMAS["PISTOLA"]
        disp1.append({"x": jx, "y": jy, "dx": math.cos(ang) * 12, "dy": math.sin(ang) * 12, "vida": 45, "dmg": dmg})
        cd = cd2
        return
    if arma == "RIFLE":
        if INVJ["BALA_AZUL"] <= 0:
            textos.append({"x": jx, "y": jy - 50, "texto": "SIN BALAS AZULES", "color": ROJO, "vida": 40})
            cd = 15
            return
        INVJ["BALA_AZUL"] -= 1
        sn("rif")
        dmg, cd2 = ARMAS["RIFLE"]
        disp1.append({"x": jx, "y": jy, "dx": math.cos(ang) * 12, "dy": math.sin(ang) * 12, "vida": 45, "dmg": dmg})
        cd = cd2
        return
    golpe()
def curar():
    global vida, INVJ
    asegurar_INVJ()
    if INVJ["VENDA"] > 0 and vida < 100:
        INVJ["VENDA"] -= 1
        vida = min(100, vida + 25)
        sn("cur")
    elif INVJ["CURA"] > 0:
        INVJ["CURA"] -= 1
        vida = min(100, vida + 60)
        sn("cur")
def cerca_item():
    for l in loots:
        if dist(jx, jy, l["x"], l["y"]) < 70:
            return True
    return False
def agarrar():
    global arma, casco, casco_v, moch, tiene_poder, ult_lleno, INVJ
    asegurar_INVJ()
    mejor = None
    md = 70
    for l in loots:
        dd = dist(jx, jy, l["x"], l["y"])
        if dd < md:
            md = dd
            mejor = l
    if not mejor:
        textos.append({"x": jx, "y": jy - 50, "texto": "NO HAY ITEM", "color": GRIS, "vida": 50})
        return
    t = mejor["tipo"]
    if t == "PODER_ONDA":
        tiene_poder = True
        loots.remove(mejor)
        sn("pod")
        textos.append({"x": jx, "y": jy - 50, "texto": "¡PODER ONDA!", "color": AMAR, "vida": 80})
        return
    if t.startswith("MOCHILA"):
        nv = int(t[-1])
        if nv > moch:
            moch = nv
            textos.append({"x": jx, "y": jy - 50, "texto": "¡MOCHILA " + str(nv) + "!", "color": AMAR, "vida": 80})
        else:
            textos.append({"x": jx, "y": jy - 50, "texto": "YA TENES MEJOR", "color": GRIS, "vida": 50})
        loots.remove(mejor)
        sn("aga")
        return
    if t == "CASCO":
        casco = 1
        casco_v = 50
        textos.append({"x": jx, "y": jy - 50, "texto": "¡CASCO!", "color": AZUL, "vida": 60})
        loots.remove(mejor)
        sn("aga")
        return
    if t in ["PISTOLA", "ESCOPETA", "RIFLE"]:
        INVJ[t] = 1
        arma = t
        textos.append({"x": jx, "y": jy - 50, "texto": "+ " + t, "color": AMAR, "vida": 50})
        loots.remove(mejor)
        sn("aga")
        return
    if usado() >= cap():
        if timer - ult_lleno > 120:
            ult_lleno = timer
            textos.append({"x": jx, "y": jy - 50, "texto": "¡MOCHILA LLENA!", "color": ROJO, "vida": 80})
        return
    if t == "BALA_AMARILLA":
        INVJ["BALA_AMARILLA"] += 20
    elif t == "CART_ROJO":
        INVJ["CART_ROJO"] += 8
    elif t == "BALA_AZUL":
        INVJ["BALA_AZUL"] += 20
    elif t == "VENDA":
        INVJ["VENDA"] += 1
    elif t == "CURA":
        INVJ["CURA"] += 1
    elif t == "GRANADA":
        INVJ["GRANADA"] += 1
    textos.append({"x": jx, "y": jy - 50, "texto": "+ " + t, "color": AMAR, "vida": 50})
    loots.remove(mejor)
    sn("aga")
def poder():
    global tiene_poder, onda, ox, oy, orad, kills
    if not tiene_poder:
        return
    tiene_poder = False
    onda = 30
    ox = jx
    oy = jy
    orad = 0
    sn("pod")
    textos.append({"x": jx, "y": jy - 70, "texto": "¡ONDA! -50", "color": AMAR, "vida": 80})
    for e in enems[:]:
        if dist(jx, jy, e["x"], e["y"]) < 280:
            e["vida"] -= 50
            e["anim"] = 12
            e["ult"] = "jug"
            textos.append({"x": e["x"], "y": e["y"] - 50, "texto": "-50 ONDA", "color": AMAR, "vida": 50})
            if e["vida"] <= 0:
                enems.remove(e)
                kills += 1
                sn("kill")
def bot_ve_enemigo(e, tx, ty):
    d = dist(e["x"], e["y"], tx, ty)
    if d > 600:
        return False
    pasos = int(d // 30)
    if pasos <= 0:
        return True
    for i in range(1, pasos):
        px = e["x"] + (tx - e["x"]) * i / pasos
        py = e["y"] + (ty - e["y"]) * i / pasos
        if bala_pared(px, py):
            return False
    return True
def bot_busca_cobertura(e, tx, ty):
    mejor = None
    mejor_d = 99999
    for ca in casas:
        d1 = dist(e["x"], e["y"], ca["x"], ca["y"])
        d2 = dist(tx, ty, ca["x"], ca["y"])
        if d1 < 300 and d2 > 120:
            score = d1 + d2
            if score < mejor_d:
                mejor_d = score
                mejor = (ca["x"], ca["y"])
    if mejor is not None:
        return mejor
    for rx, ry in rocas:
        d1 = dist(e["x"], e["y"], rx, ry)
        d2 = dist(tx, ty, rx, ry)
        if d1 < 180 and d2 > 100:
            return (rx, ry)
    return None
def bots():
    for e in enems:
        if e.get("inm", 0) > 0:
            e["inm"] -= 1
        if e["anim"] > 0:
            e["anim"] -= 1
        if "skin_custom" not in e:
            e["skin_custom"] = skin_para_bot(e["nombre"])
        if "estado_bot" not in e:
            e["estado_bot"] = "LOOT"
            e["estado_t"] = 0
            e["mem_x"] = e["x"]
            e["mem_y"] = e["y"]
            e["mem_t"] = 0
            e["flanco"] = 1 if random.random() < 0.5 else -1
            e["agresividad"] = random.uniform(0.7, 1.0)
            e["punteria"] = random.uniform(0.85, 1.0)
            e["estilo"] = random.choice(["AGRESIVO", "TACTICO", "CAMPER", "FLANQUEADOR"])
            e["peek_t"] = 0
            e["retro_t"] = 0
            e["kills_bot"] = 0
        e["estado_t"] = e.get("estado_t", 0) + 1
        e["mem_t"] = e.get("mem_t", 0) + 1
        e["peek_t"] = e.get("peek_t", 0) - 1
        e["retro_t"] = e.get("retro_t", 0) - 1
        fuera = dist(e["x"], e["y"], cx, cy) > crad
        if dist(e["x"], e["y"], e["ux"], e["uy"]) < 2:
            e["at"] += 1
        else:
            e["at"] = 0
        e["ux"], e["uy"] = e["x"], e["y"]
        if e["at"] > 90:
            e["tx"] = random.randint(0, MUNDO)
            e["ty"] = random.randint(0, MUNDO)
            e["at"] = 0
        ve_jug = bot_ve_enemigo(e, jx, jy)
        if ve_jug:
            e["mem_x"] = jx
            e["mem_y"] = jy
            e["mem_t"] = 0
            e["obj"] = "jug"
        d_jug = dist(e["x"], e["y"], jx, jy)
        d_mem = dist(e["x"], e["y"], e["mem_x"], e["mem_y"])
        enemigo_cercano = None
        d_cercano = 99999
        for otro in enems:
            if otro is not e:
                dd = dist(e["x"], e["y"], otro["x"], otro["y"])
                if dd < d_cercano and bot_ve_enemigo(e, otro["x"], otro["y"]):
                    d_cercano = dd
                    enemigo_cercano = otro
        if enemigo_cercano is not None and d_cercano < d_jug:
            tx, ty = enemigo_cercano["x"], enemigo_cercano["y"]
            objetivo = enemigo_cercano
            d_obj = d_cercano
            ve_obj = True
        elif ve_jug or e["mem_t"] < 180:
            tx, ty = e["mem_x"], e["mem_y"]
            objetivo = "jug"
            d_obj = d_mem if not ve_jug else d_jug
            ve_obj = ve_jug
        else:
            tx, ty = jx, jy
            objetivo = "jug"
            d_obj = d_jug
            ve_obj = False
        if e["vida"] < 70 and e["cur"] <= 0 and (e["curas"] > 0 or e["vendas"] > 0) and not ve_obj:
            if e["curas"] > 0:
                e["cur"] = 70
                e["cur_t"] = "CURA"
                e["curas"] -= 1
            else:
                e["cur"] = 90
                e["cur_t"] = "VENDA"
                e["vendas"] -= 1
        if e["cur"] > 0:
            e["cur"] -= 1
            if e["cur_t"] == "CURA":
                e["vida"] = min(100, e["vida"] + 0.9)
            else:
                e["vida"] = min(100, e["vida"] + 0.35)
            cob = bot_busca_cobertura(e, tx, ty)
            if cob is not None:
                dx = cob[0] - e["x"]
                dy = cob[1] - e["y"]
                dd = math.hypot(dx, dy) or 1
                e["x"], e["y"] = colis(e["x"] + dx / dd * 3.2, e["y"] + dy / dd * 3.2)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            else:
                dx = e["x"] - tx
                dy = e["y"] - ty
                dd = math.hypot(dx, dy) or 1
                e["x"], e["y"] = colis(e["x"] + dx / dd * 2.5, e["y"] + dy / dd * 2.5)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            if e["vida"] >= 95 or e["cur"] == 0:
                e["cur"] = 0
            continue
        if fuera:
            if e.get("inm", 0) <= 0:
                e["vida"] -= 0.05
            dx = cx - e["x"]
            dy = cy - e["y"]
            dd = math.hypot(dx, dy) or 1
            vb = 1.8 if en_agua(e["x"], e["y"]) else 3.6
            e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
            e["x"], e["y"] = clamp(e["x"], e["y"])
            continue
        if e["vida"] < 35 and ve_obj and e["retro_t"] <= 0:
            e["retro_t"] = 120
            e["estado_bot"] = "HUIR"
        if e["estado_bot"] == "HUIR" and e["retro_t"] > 0:
            cob = bot_busca_cobertura(e, tx, ty)
            if cob is not None:
                dx = cob[0] - e["x"]
                dy = cob[1] - e["y"]
                dd = math.hypot(dx, dy) or 1
                e["x"], e["y"] = colis(e["x"] + dx / dd * 3.6, e["y"] + dy / dd * 3.6)
                e["x"], e["y"] = clamp(e["x"], e["y"])
                if e["cur"] <= 0 and (e["curas"] > 0 or e["vendas"] > 0):
                    if e["curas"] > 0:
                        e["cur"] = 70
                        e["cur_t"] = "CURA"
                        e["curas"] -= 1
                    else:
                        e["cur"] = 90
                        e["cur_t"] = "VENDA"
                        e["vendas"] -= 1
                continue
            else:
                e["estado_bot"] = "PELEAR"
        nec = None
        if not e["tiene"]:
            nec = ["PISTOLA", "ESCOPETA", "RIFLE"]
        elif e["casco"] == 0:
            nec = ["CASCO"]
        elif e["moch"] < 2:
            nec = ["MOCHILA_1", "MOCHILA_2", "MOCHILA_3"]
        elif e["balas"] < 25:
            nec = ["BALA_AMARILLA", "CART_ROJO", "BALA_AZUL"]
        elif e["gran"] < 2:
            nec = ["GRANADA"]
        elif e["curas"] == 0 and e["vendas"] < 2:
            nec = ["CURA", "VENDA"]
        if nec is not None and d_obj > 250 and e["estado_t"] > 100:
            mej = None
            md = 400
            for l in loots:
                if l["tipo"] in nec:
                    dd = dist(e["x"], e["y"], l["x"], l["y"])
                    if dd < md:
                        md = dd
                        mej = l
            if mej is not None:
                e["tx"], e["ty"] = mej["x"], mej["y"]
                if dist(e["x"], e["y"], mej["x"], mej["y"]) < 32:
                    if mej["tipo"] in ["PISTOLA", "ESCOPETA", "RIFLE"]:
                        orden = {"RIFLE": 3, "ESCOPETA": 2, "PISTOLA": 1}
                        if orden.get(mej["tipo"], 0) >= orden.get(e["arma_b"], 0):
                            e["arma_b"] = mej["tipo"]
                        e["tiene"] = 1
                        e["balas"] += 40
                    elif mej["tipo"] in ["BALA_AMARILLA", "CART_ROJO", "BALA_AZUL"]:
                        e["balas"] += 30
                    elif mej["tipo"] == "VENDA":
                        e["vendas"] += 1
                    elif mej["tipo"] == "CURA":
                        e["curas"] += 1
                    elif mej["tipo"] == "GRANADA":
                        e["gran"] += 1
                    elif mej["tipo"] == "CASCO":
                        e["casco"] = 1
                        e["casco_v"] = 50
                    elif mej["tipo"].startswith("MOCHILA"):
                        e["moch"] = max(e["moch"], int(mej["tipo"][-1]))
                    if mej in loots:
                        loots.remove(mej)
                    e["estado_t"] = 0
                dd2 = dist(e["x"], e["y"], e["tx"], e["ty"])
                if dd2 > 5:
                    vb = 1.6 if en_agua(e["x"], e["y"]) else 3.4
                    e["x"], e["y"] = colis(e["x"] + (e["tx"] - e["x"]) / dd2 * vb, e["y"] + (e["ty"] - e["y"]) / dd2 * vb)
                    e["x"], e["y"] = clamp(e["x"], e["y"])
                continue
        if e["estilo"] == "CAMPER" and d_obj > 350 and e["estado_t"] < 200:
            cob = bot_busca_cobertura(e, tx, ty)
            if cob is not None:
                dx = cob[0] - e["x"]
                dy = cob[1] - e["y"]
                dd = math.hypot(dx, dy) or 1
                if dd > 10:
                    e["x"], e["y"] = colis(e["x"] + dx / dd * 2.5, e["y"] + dy / dd * 2.5)
                    e["x"], e["y"] = clamp(e["x"], e["y"])
                    continue
        if ve_obj and d_obj > 180:
            if e["estilo"] == "FLANQUEADOR":
                fx = tx + (ty - e["y"]) * 0.8 * e["flanco"]
                fy = ty - (tx - e["x"]) * 0.8 * e["flanco"]
                dx = fx - e["x"]
                dy = fy - e["y"]
                dd = math.hypot(dx, dy) or 1
                vb = 1.6 if en_agua(e["x"], e["y"]) else 3.4
                e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            else:
                dx = tx - e["x"]
                dy = ty - e["y"]
                dd = math.hypot(dx, dy) or 1
                vb = 1.6 if en_agua(e["x"], e["y"]) else 3.4
                e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            if random.random() < 0.01:
                e["flanco"] = -e["flanco"]
            continue
        if ve_obj and d_obj <= 180:
            dist_ideal = 120
            if e["arma_b"] == "ESCOPETA":
                dist_ideal = 70
            if e["arma_b"] == "RIFLE":
                dist_ideal = 150
            if e["arma_b"] == "PISTOLA":
                dist_ideal = 110
            if d_obj > dist_ideal + 30:
                dx = tx - e["x"]
                dy = ty - e["y"]
                dd = math.hypot(dx, dy) or 1
                vb = 1.6 if en_agua(e["x"], e["y"]) else 3.0
                e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            elif d_obj < dist_ideal - 40:
                dx = e["x"] - tx
                dy = e["y"] - ty
                dd = math.hypot(dx, dy) or 1
                vb = 1.6 if en_agua(e["x"], e["y"]) else 3.0
                e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            else:
                strafe = 1 if (timer + int(e["x"])) % 120 < 60 else -1
                a = math.atan2(ty - e["y"], tx - e["x"]) + 1.57 * strafe
                e["x"], e["y"] = colis(e["x"] + math.cos(a) * 2.4, e["y"] + math.sin(a) * 2.4)
                e["x"], e["y"] = clamp(e["x"], e["y"])
            e["cd"] -= 1
            if e["cd"] <= 0:
                if d_obj > 130 and e["gran"] > 0 and random.random() < 0.45:
                    pred_x = tx + (jx - e["mem_x"]) * 0.3 if objetivo == "jug" else tx
                    pred_y = ty + (jy - e["mem_y"]) * 0.3 if objetivo == "jug" else ty
                    grans.append({"x": pred_x, "y": pred_y, "t": 90, "quien": "bot"})
                    e["gran"] -= 1
                    e["cd"] = 45
                    e["anim"] = 10
                elif e["tiene"] and e["balas"] > 0:
                    if objetivo == "jug":
                        vx = jx - e["mem_x"]
                        vy = jy - e["mem_y"]
                        lead = d_obj / 12
                        ax = tx + vx * 0.08 * lead * e["punteria"]
                        ay = ty + vy * 0.08 * lead * e["punteria"]
                    else:
                        ax = tx
                        ay = ty
                    a2 = math.atan2(ay - e["y"], ax - e["x"])
                    a2 += random.uniform(-0.06, 0.06) * (1.0 - e["punteria"] + 0.2)
                    if not bala_pared(e["x"] + math.cos(a2) * 30, e["y"] + math.sin(a2) * 30):
                        if e["arma_b"] == "ESCOPETA":
                            for k in range(3):
                                a3 = a2 + (k - 1) * 0.14
                                disp2.append({"x": e["x"], "y": e["y"], "dx": math.cos(a3) * 9, "dy": math.sin(a3) * 9, "vida": 35, "dmg": 7, "obj": objetivo})
                        else:
                            if e["arma_b"] == "RIFLE":
                                for k in range(2):
                                    a3 = a2 + random.uniform(-0.03, 0.03)
                                    disp2.append({"x": e["x"], "y": e["y"], "dx": math.cos(a3) * 11, "dy": math.sin(a3) * 11, "vida": 45, "dmg": DBOT.get(e["arma_b"], 14), "obj": objetivo})
                            else:
                                disp2.append({"x": e["x"], "y": e["y"], "dx": math.cos(a2) * 10, "dy": math.sin(a2) * 10, "vida": 45, "dmg": DBOT.get(e["arma_b"], 14), "obj": objetivo})
                        e["balas"] -= 1
                        e["ult_disparo_t"] = timer
                    e["cd"] = int(CDBOT.get(e["arma_b"], 30) * 0.7)
                    e["anim"] = 10
                    if random.random() < 0.08:
                        e["peek_t"] = 20
                elif d_obj < 70:
                    if objetivo == "jug":
                        dano_jug(12)
                    else:
                        dano_bot(objetivo, 12)
                        objetivo["anim"] = 10
                        objetivo["ult"] = e
                    e["cd"] = 30
                    e["anim"] = 10
            continue
        if not ve_obj and d_obj > 10 and e["mem_t"] < 180:
            dx = e["mem_x"] - e["x"]
            dy = e["mem_y"] - e["y"]
            dd = math.hypot(dx, dy) or 1
            vb = 1.6 if en_agua(e["x"], e["y"]) else 3.2
            e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
            e["x"], e["y"] = clamp(e["x"], e["y"])
            continue
        if not ve_obj:
            if e["estado_t"] > 300:
                e["tx"] = cx + random.randint(-300, 300)
                e["ty"] = cy + random.randint(-300, 300)
                e["estado_t"] = 0
            dx = e["tx"] - e["x"]
            dy = e["ty"] - e["y"]
            dd = math.hypot(dx, dy) or 1
            if dd > 10:
                vb = 1.5 if en_agua(e["x"], e["y"]) else 3.0
                e["x"], e["y"] = colis(e["x"] + dx / dd * vb, e["y"] + dy / dd * vb)
                e["x"], e["y"] = clamp(e["x"], e["y"])
def layout():
    global ANCHO, ALTO, joy_r, bfr, bcr, bfx, bfy, bcx, bcy, bagx, bagy, bpox, bpoy, bsx, bsy, joy_x, joy_y
    w, h = pantalla.get_size()
    ANCHO = w
    ALTO = h
    if ANCHO > ALTO:
        joy_r = 65
        bfr = 60
        bcr = 36
        bfx, bfy = ANCHO - 80, ALTO - 110
        bcx, bcy = ANCHO - 190, ALTO - 115
        bagx, bagy = ANCHO - 80, ALTO - 230
        bpox, bpoy = ANCHO - 135, ALTO - 310
        bsx, bsy = ANCHO // 2, ALTO - 140
    else:
        joy_r = 75
        bfr = 70
        bcr = 42
        bfx, bfy = ANCHO - 100, ALTO - 150
        bcx, bcy = ANCHO - 230, ALTO - 155
        bagx, bagy = ANCHO - 100, ALTO - 280
        bpox, bpoy = ANCHO - 165, ALTO - 370
        bsx, bsy = ANCHO // 2, ALTO - 180
    if not jact and not jvis:
        if ANCHO > ALTO:
            joy_x, joy_y = 100, ALTO - 110
        else:
            joy_x, joy_y = 110, ALTO - 150
layout()
perd = False
gana = False
corr = True
def dib_item(s, sx, sy, t):
    pygame.draw.rect(s, (40, 40, 40), (sx - 20, sy - 20, 40, 40), border_radius=6)
    pygame.draw.rect(s, AMAR, (sx - 20, sy - 20, 40, 40), 2, border_radius=6)
    if t == "PISTOLA":
        pygame.draw.rect(s, NEGRO, (sx - 14, sy - 2, 22, 7), border_radius=2)
        pygame.draw.rect(s, NEGRO, (sx - 10, sy + 5, 6, 10))
    elif t == "ESCOPETA":
        pygame.draw.rect(s, NEGRO, (sx - 18, sy - 2, 32, 6), border_radius=2)
        pygame.draw.rect(s, MARRON, (sx - 12, sy + 4, 20, 5))
    elif t == "RIFLE":
        pygame.draw.rect(s, NEGRO, (sx - 18, sy - 1, 34, 5), border_radius=2)
        pygame.draw.rect(s, (80, 80, 80), (sx - 2, sy - 8, 8, 6))
    elif t == "BALA_AMARILLA":
        for i in range(3):
            pygame.draw.rect(s, AMAR, (sx - 10 + i * 8, sy - 10, 6, 20))
    elif t == "CART_ROJO":
        for i in range(2):
            pygame.draw.rect(s, ROJO, (sx - 10 + i * 10, sy - 10, 8, 20), border_radius=2)
    elif t == "BALA_AZUL":
        for i in range(3):
            pygame.draw.rect(s, AZUL, (sx - 10 + i * 8, sy - 10, 6, 20))
    elif t == "VENDA":
        pygame.draw.rect(s, BLANCO, (sx - 12, sy - 6, 24, 12))
    elif t == "GRANADA":
        C(s, (60, 100, 60), sx, sy, 13)
    elif t == "CURA":
        pygame.draw.rect(s, BLANCO, (sx - 11, sy - 11, 22, 22))
        pygame.draw.rect(s, ROJO, (sx - 3, sy - 11, 6, 22))
        pygame.draw.rect(s, ROJO, (sx - 11, sy - 3, 22, 6))
    elif t == "CASCO":
        C(s, AMAR, sx, sy, 15)
        C(s, (200, 160, 0), sx, sy, 15, 2)
        pygame.draw.arc(s, AZUL, (sx - 10, sy - 6, 20, 14), 3.14, 0, 3)
        pygame.draw.rect(s, AZUL, (sx - 10, sy + 1, 20, 5))
    elif t.startswith("MOCHILA"):
        nv = int(t[-1])
        cols = [(120, 120, 120), (80, 140, 80), (180, 140, 40), (200, 80, 80)]
        pygame.draw.rect(s, cols[nv], (sx - 12, sy - 12, 24, 24), border_radius=4)
    elif t == "PODER_ONDA":
        C(s, AMAR, sx, sy, 14)
        C(s, (255, 255, 200), sx, sy, 9)
def dib_jug(s, cx2, cy2, a, atq, arma2, moch2, cas2, casv, skin, inm2, skin_custom=None):
    if inm2 > 0 and (inm2 // 5) % 2 == 0:
        return
    dx = math.cos(a)
    dy = math.sin(a)
    pygame.draw.ellipse(s, (0, 0, 0, 40), (cx2 - 20, cy2 + 16, 40, 10))
    extra = 0
    if atq > 0 and arma2 == "PUÑOS":
        extra = (12 - atq) * 1.8
    if atq > 0 and arma2 == "PUÑOS":
        C(s, PIEL, cx2 + dx * (24 + extra), cy2 + dy * (24 + extra), 12)
        C(s, (200, 170, 120), cx2 + dx * (24 + extra), cy2 + dy * (24 + extra), 6)
        pygame.draw.line(s, AMAR, (cx2 + dx * 40 - 8, cy2 + dy * 40), (cx2 + dx * 40 + 8, cy2 + dy * 40), 3)
        pygame.draw.line(s, AMAR, (cx2 + dx * 40, cy2 + dy * 40 - 8), (cx2 + dx * 40, cy2 + dy * 40 + 8), 3)
    else:
        C(s, PIEL, cx2 - dx * 20 - dy * 10 + dx * extra, cy2 - dy * 20 + dx * 10 + dy * extra, 9)
        C(s, PIEL, cx2 - dx * 20 + dy * 10 + dx * extra, cy2 - dy * 20 - dx * 10 + dy * extra, 9)
    bx = cx2 + dx * 20
    by = cy2 + dy * 20
    if arma2 == "PISTOLA":
        pygame.draw.rect(s, NEGRO, (bx, by - 3, 20, 6), border_radius=2)
    elif arma2 == "ESCOPETA":
        pygame.draw.rect(s, NEGRO, (bx, by - 3, 28, 6), border_radius=2)
    elif arma2 == "RIFLE":
        pygame.draw.rect(s, NEGRO, (bx, by - 3, 28, 6), border_radius=2)
    elif arma2 == "GRANADA":
        C(s, (60, 100, 60), bx + 8, by, 9)
    if skin_custom is not None:
        C(s, skin_custom["piel"], cx2, cy2, 21)
        pygame.draw.rect(s, skin_custom["remera"], (cx2 - 14, cy2 - 10, 28, 20), border_radius=6)
        if skin_custom["tipo_gorra"] == "gorra":
            pygame.draw.rect(s, skin_custom["gorra"], (cx2 - 16, cy2 - 18, 32, 8), border_radius=3)
            pygame.draw.rect(s, skin_custom["gorra"], (cx2 + dx * 10 - 4, cy2 + dy * 10 - 12, 16, 4))
        elif skin_custom["tipo_gorra"] == "capucha":
            pygame.draw.rect(s, skin_custom["gorra"], (cx2 - 18, cy2 - 16, 36, 12), border_radius=6)
        elif skin_custom["tipo_gorra"] == "casco":
            pygame.draw.rect(s, skin_custom["gorra"], (cx2 - 16, cy2 - 16, 32, 10), border_radius=5)
        elif skin_custom["tipo_gorra"] == "vincha":
            pygame.draw.rect(s, skin_custom["gorra"], (cx2 - 16, cy2 - 12, 32, 5), border_radius=2)
        elif skin_custom["tipo_gorra"] == "bandana":
            pygame.draw.rect(s, skin_custom["gorra"], (cx2 - 16, cy2 - 10, 32, 6), border_radius=2)
        if skin_custom["accesorio"] == "lentes":
            pygame.draw.rect(s, NEGRO, (cx2 - 10, cy2 - 4, 8, 5), border_radius=2)
            pygame.draw.rect(s, NEGRO, (cx2 + 2, cy2 - 4, 8, 5), border_radius=2)
        elif skin_custom["accesorio"] == "mascara":
            pygame.draw.rect(s, (30, 30, 30), (cx2 - 12, cy2 + 2, 24, 8), border_radius=3)
        elif skin_custom["accesorio"] == "auriculares":
            C(s, NEGRO, cx2 - 18, cy2, 5)
            C(s, NEGRO, cx2 + 18, cy2, 5)
    else:
        C(s, skin, cx2, cy2, 21)
        pygame.draw.rect(s, (70, 110, 70), (cx2 - 14, cy2 - 10, 28, 20), border_radius=6)
    C(s, NEGRO, cx2 + dx * 5 - 6, cy2 + dy * 5 - 3, 2.5)
    C(s, NEGRO, cx2 + dx * 5 + 6, cy2 + dy * 5 - 3, 2.5)
    if cas2 > 0:
        pygame.draw.rect(s, AZUL, (cx2 - 18, cy2 - 14, 36, 8), border_radius=3)
    if moch2 > 0:
        pygame.draw.rect(s, (80, 140, 80), (cx2 - dx * 22 - 10, cy2 - dy * 22 - 10, 20, 20), border_radius=4)
    if inm2 > 0:
        C(s, AMAR, cx2, cy2, 28, 2)
def dib_casa(s, sx, sy, ca, adentro=False):
    pygame.draw.rect(s, (0, 0, 0, 50), (sx - CHW + 8, sy - CHH + 10, CW, CH))
    pygame.draw.rect(s, (210, 185, 145), (sx - CHW, sy - CHH, CW, CH))
    pygame.draw.rect(s, (165, 95, 55), (sx - CHW - 8, sy - CHH - 10, CW + 16, 18), border_radius=6)
    pygame.draw.rect(s, (210, 185, 145), (sx - CHW, sy - CHH, CW, CH))
    if adentro:
        pygame.draw.rect(s, (230, 210, 170), (sx - CHW + 14, sy - CHH + 14, CW - 28, CH - 28))
        pygame.draw.rect(s, (200, 170, 120), (sx - CHW + 40, sy - CHH + 40, 90, 60), border_radius=6)
        pygame.draw.rect(s, (120, 200, 120), (sx - CHW + 45, sy - CHH + 45, 80, 50), border_radius=4)
        pygame.draw.rect(s, (160, 110, 60), (sx + CHW - 120, sy - CHH + 40, 70, 45), border_radius=4)
        pygame.draw.rect(s, (90, 60, 30), (sx + CHW - 120, sy - CHH + 40, 70, 10))
        pygame.draw.rect(s, (200, 100, 100), (sx - CHW + 40, sy + CHH - 90, 110, 60), border_radius=6)
        pygame.draw.rect(s, BLANCO, (sx - CHW + 50, sy + CHH - 80, 90, 40), border_radius=4)
        C(s, (50, 180, 80), sx + 60, sy + 60, 18)
        C(s, (80, 200, 100), sx + 60, sy + 50, 10)
        pygame.draw.rect(s, (120, 80, 40), (sx + 55, sy + 75, 10, 20))
    else:
        pygame.draw.rect(s, (180, 140, 90), (sx - CHW + 18, sy - CHH + 18, CW - 36, CH - 36))
    if not ca["ven"][0]:
        pygame.draw.rect(s, (140, 200, 255), (sx - CHW + 30, sy - CHH + 30, 60, 40))
        pygame.draw.rect(s, BLANCO, (sx - CHW + 30, sy - CHH + 30, 60, 40), 2)
    else:
        pygame.draw.rect(s, NEGRO, (sx - CHW + 30, sy - CHH + 30, 60, 40))
        pygame.draw.line(s, AMAR, (sx - CHW + 30, sy - CHH + 30), (sx - CHW + 90, sy - CHH + 70), 3)
        pygame.draw.line(s, AMAR, (sx - CHW + 90, sy - CHH + 30), (sx - CHW + 30, sy - CHH + 70), 3)
    if not ca["ven"][1]:
        pygame.draw.rect(s, (140, 200, 255), (sx + CHW - 90, sy - CHH + 30, 60, 40))
        pygame.draw.rect(s, BLANCO, (sx + CHW - 90, sy - CHH + 30, 60, 40), 2)
    else:
        pygame.draw.rect(s, NEGRO, (sx + CHW - 90, sy - CHH + 30, 60, 40))
        pygame.draw.line(s, AMAR, (sx + CHW - 90, sy - CHH + 30), (sx + CHW - 30, sy - CHH + 70), 3)
        pygame.draw.line(s, AMAR, (sx + CHW - 30, sy - CHH + 30), (sx + CHW - 90, sy - CHH + 70), 3)
    if ca["ab"]:
        pygame.draw.rect(s, (60, 40, 20), (sx - PH, sy + CHH - 32, PW, 30))
        pygame.draw.polygon(s, AMAR, [(sx, sy + CHH + 10), (sx - 10, sy + CHH + 25), (sx + 10, sy + CHH + 25)])
        tt = F.render("SALIDA", True, AMAR)
        s.blit(tt, (sx - tt.get_width() // 2, sy + CHH + 28))
    else:
        pygame.draw.rect(s, (90, 60, 30), (sx - PH, sy + CHH - 32, PW, 30), border_radius=3)
        C(s, AMAR, sx + PH - 10, sy + CHH - 17, 3)
        if adentro:
            tt = F.render("PUERTA - PEGA PARA SALIR", True, AMAR)
            s.blit(tt, (sx - tt.get_width() // 2, sy + CHH - 50))
    if adentro:
        pygame.draw.rect(s, AMAR, (sx - CHW, sy - CHH, CW, CH), 4)
def dib_mini():
    mx0 = 8
    my0 = 8
    tam = 110
    esc = tam / MUNDO
    pygame.draw.rect(pantalla, NEGRO, (mx0 - 3, my0 - 3, tam + 6, tam + 22), border_radius=10)
    pygame.draw.rect(pantalla, (30, 60, 30), (mx0, my0, tam, tam), border_radius=8)
    for lx, ly, lr in LAGOS:
        C(pantalla, AGUA, mx0 + lx * esc, my0 + ly * esc, lr * esc)
    for ca in casas:
        pygame.draw.rect(pantalla, (180, 140, 90), (mx0 + ca["x"] * esc - 4, my0 + ca["y"] * esc - 3, 8, 6))
    C(pantalla, ROJO, mx0 + cx * esc, my0 + cy * esc, crad * esc, 2)
    for l in loots:
        C(pantalla, AMAR, mx0 + l["x"] * esc, my0 + l["y"] * esc, 2)
    for e in enems:
        C(pantalla, ROJO, mx0 + e["x"] * esc, my0 + e["y"] * esc, 3)
    px = mx0 + jx * esc
    py = my0 + jy * esc
    pygame.draw.polygon(pantalla, BLANCO, [(px, py - 6), (px - 4, py + 5), (px + 4, py + 5)])
def dib_teclado():
    by = ALTO - 192
    pygame.draw.rect(pantalla, (30, 30, 30), (0, by, ANCHO, 192))
    pygame.draw.rect(pantalla, AMAR, (0, by, ANCHO, 192), 2)
    t = FG.render("GAMETAG: " + gametag, True, BLANCO)
    pantalla.blit(t, (12, by + 4))
    for fi, fila in enumerate(TECLAS):
        y = by + 32 + fi * 32
        at = (ANCHO - 20) // len(fila)
        for i, te in enumerate(fila):
            x = 10 + i * at
            pygame.draw.rect(pantalla, (70, 70, 70), (x, y, at - 3, 28), border_radius=5)
            tt = FK.render(te, True, BLANCO)
            pantalla.blit(tt, (x + (at - 3 - tt.get_width()) // 2, y + 5))
    y = by + 32 + 4 * 32
    wb = (ANCHO - 30) // 3
    for i, (txt, col) in enumerate([("BORRAR", ROJO), ("OK", (50, 200, 80)), ("ESPACIO", (70, 70, 70))]):
        x = 10 + i * (wb + 5)
        pygame.draw.rect(pantalla, col, (x, y, wb, 30), border_radius=6)
        tt = FK.render(txt, True, BLANCO)
        pantalla.blit(tt, (x + (wb - tt.get_width()) // 2, y + 5))
def tocar_teclado(mx, my):
    global gametag, edit, ult_t, ult_c
    ahora = time.time()
    by = ALTO - 192
    if my < by + 32:
        return False
    for fi, fila in enumerate(TECLAS):
        y = by + 32 + fi * 32
        at = (ANCHO - 20) // len(fila)
        if y < my < y + 28:
            for i, te in enumerate(fila):
                x = 10 + i * at
                if x < mx < x + at - 3:
                    if te == ult_c and (ahora - ult_t) < 0.35:
                        return True
                    ult_t = ahora
                    ult_c = te
                    if len(gametag) < 14:
                        gametag += te
                    sn("aga")
                    return True
    y = by + 32 + 4 * 32
    wb = (ANCHO - 30) // 3
    if y < my < y + 30:
        if 10 < mx < 10 + wb:
            if (ahora - ult_t) < 0.35 and ult_c == "BORRAR":
                return True
            ult_t = ahora
            ult_c = "BORRAR"
            gametag = gametag[:-1]
            return True
        if 10 + wb + 5 < mx < 10 + 2 * wb + 5:
            edit = False
            return True
        if 10 + 2 * (wb + 5) < mx < 10 + 3 * wb + 10:
            if (ahora - ult_t) < 0.35 and ult_c == "_":
                return True
            ult_t = ahora
            ult_c = "_"
            if len(gametag) < 14:
                gametag += "_"
            return True
    return False
def dib_menu_rocas():
    pantalla.fill((110, 105, 95))
    for gx in range(0, ANCHO, 90):
        pygame.draw.line(pantalla, (90, 85, 75), (gx, 0), (gx, ALTO), 2)
    for gy in range(0, ALTO, 90):
        pygame.draw.line(pantalla, (90, 85, 75), (0, gy), (ANCHO, gy), 2)
    for i in range(12):
        x0 = random.Random(i * 7).randint(0, ANCHO)
        y0 = random.Random(i * 13).randint(0, ALTO)
        pygame.draw.line(pantalla, (60, 55, 45), (x0, y0), (x0 + random.Random(i).randint(20, 90), y0 + random.Random(i + 1).randint(10, 70)), 3)
def dib_pasto(camx, camy):
    x0 = int(camx // 120) * 120
    y0 = int(camy // 120) * 120
    for gx in range(x0 - 120, x0 + ANCHO + 240, 120):
        for gy in range(y0 - 120, y0 + ALTO + 240, 120):
            h = (gx * 7 + gy * 13) % 5
            sx = gx - camx
            sy = gy - camy
            if h == 0:
                C(pantalla, VERDE2, sx + 30, sy + 40, 18)
            elif h == 1:
                C(pantalla, VERDE3, sx + 80, sy + 70, 15)
            elif h == 2:
                pygame.draw.line(pantalla, VERDE2, (sx + 20, sy + 80), (sx + 20, sy + 60), 2)
                pygame.draw.line(pantalla, VERDE2, (sx + 28, sy + 80), (sx + 28, sy + 62), 2)
                pygame.draw.line(pantalla, VERDE2, (sx + 36, sy + 80), (sx + 36, sy + 60), 2)
            elif h == 3:
                pygame.draw.line(pantalla, VERDE3, (sx + 70, sy + 30), (sx + 70, sy + 15), 2)
                pygame.draw.line(pantalla, VERDE3, (sx + 78, sy + 30), (sx + 78, sy + 18), 2)
def dib_olas(sx, sy, lr):
    for i in range(3):
        off = (tiempo_global // 20 + i * 20) % 40
        pygame.draw.arc(pantalla, BLANCO, (sx - lr + 20 + i * 40, sy - lr // 2 + off, 60, 18), 0, 3.14, 2)
        pygame.draw.arc(pantalla, BLANCO, (sx - 40, sy + 20 - off + i * 25, 50, 14), 0, 3.14, 2)
while corr:
    pygame.event.pump()
    layout()
    tiempo_global += 1
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            corr = False
        if estado == "menu":
            if ev.type == pygame.FINGERDOWN:
                mx = int(ev.x * ANCHO)
                my = int(ev.y * ALTO)
                if ANCHO // 2 - 120 < mx < ANCHO // 2 + 120 and ALTO // 2 + 40 < my < ALTO // 2 + 110:
                    estado = "config"
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                mx, my = ev.pos
                if ANCHO // 2 - 120 < mx < ANCHO // 2 + 120 and ALTO // 2 + 40 < my < ALTO // 2 + 110:
                    estado = "config"
            continue
        if estado == "config":
            if ev.type == pygame.FINGERDOWN:
                mx = int(ev.x * ANCHO)
                my = int(ev.y * ALTO)
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                mx, my = ev.pos
            else:
                if ev.type == pygame.KEYDOWN and edit:
                    if ev.key == pygame.K_BACKSPACE:
                        gametag = gametag[:-1]
                    elif ev.key == pygame.K_RETURN:
                        edit = False
                continue
            if edit:
                if tocar_teclado(mx, my):
                    continue
                if ALTO - 192 > my:
                    edit = False
            if ANCHO // 2 - 150 < mx < ANCHO // 2 - 90 and ALTO // 2 - 60 < my < ALTO // 2 - 10:
                cant_bots = max(2, cant_bots - 1)
            elif ANCHO // 2 + 90 < mx < ANCHO // 2 + 150 and ALTO // 2 - 60 < my < ALTO // 2 - 10:
                cant_bots = min(20, cant_bots + 1)
            elif ANCHO // 2 - 180 < mx < ANCHO // 2 + 180 and ALTO // 2 + 20 < my < ALTO // 2 + 70:
                edit = True
            elif ANCHO // 2 - 180 < mx < ANCHO // 2 + 180 and ALTO // 2 + 110 < my < ALTO // 2 + 150:
                aplicar_mapa("CLASICO")
            elif ANCHO // 2 - 180 < mx < ANCHO // 2 + 180 and ALTO // 2 + 160 < my < ALTO // 2 + 200:
                aplicar_mapa("CIUDAD")
            elif ANCHO // 2 - 180 < mx < ANCHO // 2 + 180 and ALTO // 2 + 210 < my < ALTO // 2 + 250:
                aplicar_mapa("ISLAS")
            elif ANCHO // 2 - 180 < mx < ANCHO // 2 + 180 and ALTO // 2 + 260 < my < ALTO // 2 + 300:
                aplicar_mapa("DESIERTO")
            elif ANCHO // 2 - 120 < mx < ANCHO // 2 + 120 and ALTO // 2 + 330 < my < ALTO // 2 + 390:
                iniciar()
                perd = False
                gana = False
                estado = "avion"
            elif ANCHO // 2 - 120 < mx < ANCHO // 2 + 120 and ALTO // 2 + 400 < my < ALTO // 2 + 440:
                estado = "menu"
            continue
        if estado == "avion":
            if ev.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
                mx, my = ev.pos if ev.type == pygame.MOUSEBUTTONDOWN else (int(ev.x * ANCHO), int(ev.y * ALTO))
                if (mx - bsx) ** 2 + (my - bsy) ** 2 < 80 ** 2:
                    saltar()
            continue
        if estado == "fin":
            if ev.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
                mx, my = ev.pos if ev.type == pygame.MOUSEBUTTONDOWN else (int(ev.x * ANCHO), int(ev.y * ALTO))
                if ANCHO // 2 - 160 < mx < ANCHO // 2 + 160 and ALTO // 2 + 30 < my < ALTO // 2 + 90:
                    iniciar()
                    perd = False
                    gana = False
                    estado = "avion"
                if ANCHO // 2 - 160 < mx < ANCHO // 2 + 160 and ALTO // 2 + 110 < my < ALTO // 2 + 170:
                    estado = "menu"
            continue
        if estado == "juego":
            if ev.type == pygame.FINGERDOWN:
                mx = int(ev.x * ANCHO)
                my = int(ev.y * ALTO)
                if cerca_item() and (mx - bagx) ** 2 + (my - bagy) ** 2 < 50 ** 2:
                    agarrar()
                elif tiene_poder and (mx - bpox) ** 2 + (my - bpoy) ** 2 < 50 ** 2:
                    poder()
                elif ANCHO - 75 < mx < ANCHO - 10:
                    if 165 < my < 205:
                        arma = "PUÑOS"
                    elif 215 < my < 255 and INVJ["PISTOLA"]:
                        arma = "PISTOLA"
                    elif 265 < my < 305 and INVJ["ESCOPETA"]:
                        arma = "ESCOPETA"
                    elif 315 < my < 355 and INVJ["RIFLE"]:
                        arma = "RIFLE"
                    elif 365 < my < 405 and INVJ["GRANADA"] > 0:
                        arma = "GRANADA"
                elif (mx - bfx) ** 2 + (my - bfy) ** 2 < (bfr + 35) ** 2:
                    ffig = ev.finger_id
                    disp = True
                    shot_sx, shot_sy = mx, my
                    shot_dx, shot_dy = 0, 0
                    manual_aim = False
                    shot_arrastrando = False
                    intentar_atacar()
                elif (mx - bcx) ** 2 + (my - bcy) ** 2 < (bcr + 25) ** 2:
                    curar()
                elif mx < ANCHO - 220 and jfig == -1:
                    jfig = ev.finger_id
                    joy_x, joy_y = mx, my
                    jvis = True
                    jact = True
                    jdx = 0
                    jdy = 0
            if ev.type == pygame.FINGERMOTION:
                mx = int(ev.x * ANCHO)
                my = int(ev.y * ALTO)
                if ev.finger_id == jfig and jact:
                    dx = mx - joy_x
                    dy = my - joy_y
                    d = math.hypot(dx, dy)
                    if d > joy_r - 12:
                        dx = dx / d * (joy_r - 12)
                        dy = dy / d * (joy_r - 12)
                    jdx = dx / (joy_r - 12)
                    jdy = dy / (joy_r - 12)
                    if lock is None and not manual_aim and (abs(jdx) > 0.05 or abs(jdy) > 0.05):
                        ang = math.atan2(jdy, jdx)
                if ev.finger_id == ffig:
                    disp = True
                    dx = mx - shot_sx
                    dy = my - shot_sy
                    dd = math.hypot(dx, dy)
                    if dd > 25:
                        manual_aim = True
                        shot_arrastrando = True
                        shot_dx, shot_dy = dx, dy
                        lock = None
                        ang = math.atan2(dy, dx)
            if ev.type == pygame.FINGERUP:
                if ev.finger_id == jfig:
                    jfig = -1
                    jact = False
                    jdx = 0
                    jdy = 0
                    jvis = False
                if ev.finger_id == ffig:
                    ffig = -1
                    disp = False
                    manual_aim = False
                    shot_arrastrando = False
                    shot_dx, shot_dy = 0, 0
            if ev.type == pygame.MOUSEBUTTONDOWN:
                mx, my = ev.pos
                if cerca_item() and (mx - bagx) ** 2 + (my - bagy) ** 2 < 50 ** 2:
                    agarrar()
                elif tiene_poder and (mx - bpox) ** 2 + (my - bpoy) ** 2 < 50 ** 2:
                    poder()
                elif ANCHO - 75 < mx < ANCHO - 10:
                    if 165 < my < 205:
                        arma = "PUÑOS"
                    elif 215 < my < 255 and INVJ["PISTOLA"]:
                        arma = "PISTOLA"
                    elif 265 < my < 305 and INVJ["ESCOPETA"]:
                        arma = "ESCOPETA"
                    elif 315 < my < 355 and INVJ["RIFLE"]:
                        arma = "RIFLE"
                    elif 365 < my < 405 and INVJ["GRANADA"] > 0:
                        arma = "GRANADA"
                elif (mx - bfx) ** 2 + (my - bfy) ** 2 < (bfr + 35) ** 2:
                    disp = True
                    shot_sx, shot_sy = mx, my
                    manual_aim = False
                    shot_arrastrando = False
                    intentar_atacar()
                elif (mx - bcx) ** 2 + (my - bcy) ** 2 < (bcr + 20) ** 2:
                    curar()
                elif mx < ANCHO - 220 and jfig == -1 and ffig == -1:
                    joy_x, joy_y = mx, my
                    jvis = True
                    jact = True
                    jdx = 0
                    jdy = 0
            if ev.type == pygame.MOUSEBUTTONUP:
                if ffig == -1:
                    disp = False
                    manual_aim = False
                    shot_arrastrando = False
                if jfig == -1:
                    jact = False
                    jdx = 0
                    jdy = 0
                    jvis = False
            if ev.type == pygame.MOUSEMOTION and jact and jfig == -1:
                mx, my = ev.pos
                dx = mx - joy_x
                dy = my - joy_y
                d = math.hypot(dx, dy)
                if d > joy_r - 12:
                    dx = dx / d * (joy_r - 12)
                    dy = dy / d * (joy_r - 12)
                jdx = dx / (joy_r - 12)
                jdy = dy / (joy_r - 12)
                if lock is None and not manual_aim and (abs(jdx) > 0.05 or abs(jdy) > 0.05):
                    ang = math.atan2(jdy, jdx)
            if ev.type == pygame.MOUSEMOTION and disp and ffig == -1:
                mx, my = ev.pos
                dx = mx - shot_sx
                dy = my - shot_sy
                dd = math.hypot(dx, dy)
                if dd > 25:
                    manual_aim = True
                    shot_arrastrando = True
                    shot_dx, shot_dy = dx, dy
                    lock = None
                    ang = math.atan2(dy, dx)
    if estado == "menu":
        dib_menu_rocas()
        pygame.draw.rect(pantalla, NEGRO, (ANCHO // 2 - 310, ALTO // 2 - 210, 620, 110))
        t = FR.render("EPIC ROYALE", True, AMAR)
        pantalla.blit(t, (ANCHO // 2 - t.get_width() // 2, ALTO // 2 - 200))
        t2 = FG.render("Sobrevive - Lootea - Gana", True, BLANCO)
        pantalla.blit(t2, (ANCHO // 2 - t2.get_width() // 2, ALTO // 2 - 90))
        pygame.draw.rect(pantalla, AMAR, (ANCHO // 2 - 120, ALTO // 2 + 40, 240, 70), border_radius=12)
        t3 = FG.render("JUGAR", True, NEGRO)
        pantalla.blit(t3, (ANCHO // 2 - t3.get_width() // 2, ALTO // 2 + 60))
        t4 = F.render("GAMETAG: " + gametag + " | MAPA: " + mapa_actual, True, BLANCO)
        pantalla.blit(t4, (ANCHO // 2 - t4.get_width() // 2, ALTO // 2 + 140))
        pygame.display.flip()
        reloj.tick(60)
        continue
    if estado == "config":
        dib_menu_rocas()
        t = FG.render("CONFIGURAR - " + mapa_actual, True, BLANCO)
        pantalla.blit(t, (ANCHO // 2 - t.get_width() // 2, ALTO // 2 - 160))
        pygame.draw.rect(pantalla, BLANCO, (ANCHO // 2 - 180, ALTO // 2 + 20, 360, 50), border_radius=8)
        if edit:
            pygame.draw.rect(pantalla, AMAR, (ANCHO // 2 - 180, ALTO // 2 + 20, 360, 50), 3, border_radius=8)
        tg = FG.render("GAMETAG: " + gametag + (" |" if edit else ""), True, NEGRO)
        pantalla.blit(tg, (ANCHO // 2 - tg.get_width() // 2, ALTO // 2 + 30))
        tt = F.render("Toca nombre - Empezas con PODER ONDA", True, BLANCO)
        pantalla.blit(tt, (ANCHO // 2 - tt.get_width() // 2, ALTO // 2 + 80))
        t2 = FG.render("BOTS: " + str(cant_bots) + " / 20", True, AMAR)
        pantalla.blit(t2, (ANCHO // 2 - t2.get_width() // 2, ALTO // 2 - 50))
        pygame.draw.rect(pantalla, ROJO, (ANCHO // 2 - 150, ALTO // 2 - 60, 60, 50), border_radius=8)
        tm = FG.render("-", True, BLANCO)
        pantalla.blit(tm, (ANCHO // 2 - 135, ALTO // 2 - 50))
        pygame.draw.rect(pantalla, (50, 200, 80), (ANCHO // 2 + 90, ALTO // 2 - 60, 60, 50), border_radius=8)
        tp = FG.render("+", True, BLANCO)
        pantalla.blit(tp, (ANCHO // 2 + 112, ALTO // 2 - 50))
        for i, nm in enumerate(["CLASICO", "CIUDAD", "ISLAS", "DESIERTO"]):
            y = ALTO // 2 + 110 + i * 50
            col = AMAR if nm == mapa_actual else GRIS
            pygame.draw.rect(pantalla, col, (ANCHO // 2 - 180, y, 360, 40), border_radius=8)
            tt2 = F2.render(nm, True, NEGRO)
            pantalla.blit(tt2, (ANCHO // 2 - tt2.get_width() // 2, y + 10))
        pygame.draw.rect(pantalla, AMAR, (ANCHO // 2 - 120, ALTO // 2 + 330, 240, 60), border_radius=12)
        te = FG.render("EMPEZAR", True, NEGRO)
        pantalla.blit(te, (ANCHO // 2 - te.get_width() // 2, ALTO // 2 + 345))
        pygame.draw.rect(pantalla, GRIS, (ANCHO // 2 - 120, ALTO // 2 + 400, 240, 40), border_radius=8)
        tv = F.render("VOLVER", True, NEGRO)
        pantalla.blit(tv, (ANCHO // 2 - tv.get_width() // 2, ALTO // 2 + 408))
        if edit:
            dib_teclado()
        pygame.display.flip()
        reloj.tick(60)
        continue
    if estado == "avion":
        avt += 1
        avx += 5
        if avx > MUNDO + 100:
            saltar()
        pantalla.fill((100, 180, 255))
        camx = avx - ANCHO // 2
        camy = avy - ALTO // 2
        pygame.draw.rect(pantalla, VERDE, (-camx, -camy, MUNDO, MUNDO))
        dib_pasto(camx, camy)
        for lx, ly, lr in LAGOS:
            C(pantalla, AGUA, lx - camx, ly - camy, lr)
            dib_olas(lx - camx, ly - camy, lr)
        for ca in casas:
            sx = ca["x"] - camx
            sy = ca["y"] - camy
            if -300 < sx < ANCHO + 300 and -300 < sy < ALTO + 300:
                dib_casa(pantalla, sx, sy, ca, False)
        pygame.draw.polygon(pantalla, NEGRO, [(ANCHO // 2 - 60, ALTO // 2), (ANCHO // 2 + 60, ALTO // 2), (ANCHO // 2 + 20, ALTO // 2 - 20), (ANCHO // 2 - 20, ALTO // 2 - 20)])
        tav = FG.render("AVION - " + gametag + " - " + mapa_actual, True, NEGRO)
        pygame.draw.rect(pantalla, BLANCO, (ANCHO // 2 - tav.get_width() // 2 - 8, 30, tav.get_width() + 16, 36), border_radius=8)
        pantalla.blit(tav, (ANCHO // 2 - tav.get_width() // 2, 36))
        C(pantalla, AMAR, bsx, bsy, 75)
        ts = FG.render("SALTAR", True, NEGRO)
        pantalla.blit(ts, (bsx - ts.get_width() // 2, bsy - 12))
        dib_mini()
        pygame.display.flip()
        reloj.tick(60)
        continue
    if estado == "fin":
        pantalla.fill((20, 20, 20))
        tf = "¡#1 WINNER!" if gana else "PERDISTE"
        t = FT.render(tf, True, AMAR if gana else ROJO)
        pantalla.blit(t, (ANCHO // 2 - t.get_width() // 2, ALTO // 2 - 120))
        t2 = FG.render(gametag + " - Kills: " + str(kills) + " - " + mapa_actual, True, BLANCO)
        pantalla.blit(t2, (ANCHO // 2 - t2.get_width() // 2, ALTO // 2 - 40))
        pygame.draw.rect(pantalla, AMAR, (ANCHO // 2 - 160, ALTO // 2 + 30, 320, 60), border_radius=12)
        tj = FG.render("JUGAR OTRA VEZ", True, NEGRO)
        pantalla.blit(tj, (ANCHO // 2 - tj.get_width() // 2, ALTO // 2 + 45))
        pygame.draw.rect(pantalla, GRIS, (ANCHO // 2 - 160, ALTO // 2 + 110, 320, 60), border_radius=12)
        tm2 = FG.render("MENU", True, NEGRO)
        pantalla.blit(tm2, (ANCHO // 2 - tm2.get_width() // 2, ALTO // 2 + 125))
        pygame.display.flip()
        reloj.tick(60)
        continue
    if estado != "juego":
        pygame.display.flip()
        reloj.tick(60)
        continue
    if not perd and not gana:
        if inm > 0:
            inm -= 1
        if cd > 0:
            cd -= 1
        if atk > 0:
            atk -= 1
        if onda > 0:
            onda -= 1
            orad += 18
        else:
            orad = 0
        auto()
        if disp and cd <= 0:
            if arma == "PUÑOS":
                golpe()
            else:
                disparar()
        va = vel * 0.55 if en_agua(jx, jy) else vel
        nx = jx + jdx * va
        ny = jy + jdy * va
        nx, ny = colis(nx, ny)
        jx, jy = clamp(nx, ny)
        timer += 1
        tz += 1
        spawn_t += 1
        if spawn_t >= 600:
            spawn_t = 0
            if len(loots) < 80:
                for _ in range(2):
                    x, y = punto()
                    loots.append({"x": x, "y": y, "tipo": random.choice(["PISTOLA", "ESCOPETA", "RIFLE", "BALA_AMARILLA", "CART_ROJO", "BALA_AZUL", "VENDA", "CURA", "GRANADA", "CASCO", "MOCHILA_1", "PODER_ONDA"])})
        if len(loots) > 120:
            loots = loots[-120:]
        if tz >= 480:
            tz = 0
            if cobj > 200:
                cobj = max(200, cobj - 200)
                sn("zon")
                textos.append({"x": jx, "y": jy - 70, "texto": "¡ZONA SE ACHICA!", "color": ROJO, "vida": 80})
        if crad > cobj:
            crad = max(cobj, crad - 2.0)
        if dist(jx, jy, cx, cy) > crad and inm <= 0:
            vida -= 0.12
        bots()
        for g in grans[:]:
            g["t"] -= 1
            if g["t"] <= 0:
                explotar_g(g["x"], g["y"], g["quien"])
                grans.remove(g)
        for b in disp1[:]:
            b["x"] += b["dx"]
            b["y"] += b["dy"]
            b["vida"] -= 1
            if bala_pared(b["x"], b["y"]) or b["vida"] <= 0:
                disp1.remove(b)
                continue
            choco = False
            for c in cajas[:]:
                if dist(b["x"], b["y"], c["x"], c["y"]) < 26:
                    c["vida"] -= 25
                    if c["vida"] <= 0:
                        romper(c)
                        cajas.remove(c)
                    if b in disp1:
                        disp1.remove(b)
                    choco = True
                    break
            if choco:
                continue
            for ba in barr[:]:
                if dist(b["x"], b["y"], ba["x"], ba["y"]) < 26:
                    ba["vida"] -= 25
                    if ba["vida"] <= 0:
                        explotar_b(ba)
                        barr.remove(ba)
                    if b in disp1:
                        disp1.remove(b)
                    choco = True
                    break
            if choco:
                continue
            for e in enems[:]:
                if dist(b["x"], b["y"], e["x"], e["y"]) < 26:
                    dano_bot(e, b["dmg"])
                    e["anim"] = 8
                    e["ult"] = "jug"
                    if b in disp1:
                        disp1.remove(b)
                    if e["vida"] <= 0:
                        enems.remove(e)
                        kills += 1
                        sn("kill")
                    break
        for b in disp2[:]:
            b["x"] += b["dx"]
            b["y"] += b["dy"]
            b["vida"] -= 1
            if bala_pared(b["x"], b["y"]) or b["vida"] <= 0:
                disp2.remove(b)
                continue
            if b["obj"] == "jug":
                if dist(b["x"], b["y"], jx, jy) < 22:
                    dano_jug(b["dmg"])
                if b in disp2:
                    disp2.remove(b)
            else:
                o = b["obj"]
                if o in enems and dist(b["x"], b["y"], o["x"], o["y"]) < 22:
                    dano_bot(o, b["dmg"])
                    o["anim"] = 8
                    if b in disp2:
                        disp2.remove(b)
                    if o["vida"] <= 0:
                        enems.remove(o)
        enems = [e for e in enems if e["vida"] > 0]
        if vida <= 0:
            perd = True
            estado = "fin"
        if len(enems) == 0:
            gana = True
            estado = "fin"
        for ex in exps[:]:
            ex["radio"] += 6
            ex["vida"] -= 1
            if ex["vida"] <= 0:
                exps.remove(ex)
    for t in textos[:]:
        t["y"] -= 0.8
        t["vida"] -= 1
        if t["vida"] <= 0:
            textos.remove(t)
    camx = jx - ANCHO // 2
    camy = jy - ALTO // 2
    pantalla.fill(VERDE)
    dib_pasto(camx, camy)
    for lx, ly, lr in LAGOS:
        sx = lx - camx
        sy = ly - camy
        if -lr - 50 < sx < ANCHO + lr + 50 and -lr - 50 < sy < ALTO + lr + 50:
            C(pantalla, AGUA, sx, sy, lr)
            C(pantalla, AGUA2, sx, sy, lr - 30)
            dib_olas(sx, sy, lr)
    cdentro = None
    for ca in casas:
        if dentro_casa(jx, jy, ca):
            cdentro = ca
            break
    for ca in casas:
        sx = ca["x"] - camx
        sy = ca["y"] - camy
        if -300 < sx < ANCHO + 300 and -300 < sy < ALTO + 300:
            dib_casa(pantalla, sx, sy, ca, ca is cdentro)
    for bx, by, ti in arbust:
        sx = bx - camx
        sy = by - camy
        if -40 < sx < ANCHO + 40 and -40 < sy < ALTO + 40:
            C(pantalla, (60, 140, 60), sx, sy, 20)
    objs = []
    for tx, ty, ti in arbs:
        objs.append((ty, "a", tx, ty, ti))
    for rx, ry in rocas:
        objs.append((ry, "r", rx, ry, 0))
    for c in cajas:
        objs.append((c["y"], "c", c, 0, 0))
    for b in barr:
        objs.append((b["y"], "b", b, 0, 0))
    for e in enems:
        objs.append((e["y"], "e", e, 0, 0))
    objs.append((jy, "j", 0, 0, 0))
    objs.sort(key=lambda o: o[0])
    enarb = en_arb(jx, jy)
    if not manual_aim and lock is not None and lock in enems and dist(jx, jy, lock["x"], lock["y"]) < 450:
        oxl = lock["x"] - camx
        oyl = lock["y"] - camy
        pygame.draw.line(pantalla, ROJO, (ANCHO // 2, ALTO // 2), (oxl, oyl), 3)
        C(pantalla, ROJO, oxl, oyl, 30, 2)
    if manual_aim:
        ex = ANCHO // 2 + math.cos(ang) * 90
        ey = ALTO // 2 + math.sin(ang) * 90
        pygame.draw.line(pantalla, AMAR, (ANCHO // 2, ALTO // 2), (ex, ey), 4)
        C(pantalla, AMAR, ex, ey, 10, 2)
    for _, tp, ox2, oy2, ti in objs:
        if tp == "a":
            sx = ox2 - camx
            sy = oy2 - camy
            if -40 < sx < ANCHO + 40 and -40 < sy < ALTO + 40:
                if ti == 0:
                    C(pantalla, (45, 120, 45), sx, sy, 22)
                    C(pantalla, (60, 150, 60), sx, sy - 8, 14)
                elif ti == 1:
                    C(pantalla, (30, 100, 40), sx, sy, 22)
                    C(pantalla, (80, 170, 80), sx - 5, sy - 5, 14)
                else:
                    C(pantalla, (120, 140, 50), sx, sy, 22)
                    C(pantalla, (160, 180, 80), sx, sy - 6, 12)
        elif tp == "r":
            sx = ox2 - camx
            sy = oy2 - camy
            if -40 < sx < ANCHO + 40 and -40 < sy < ALTO + 40:
                C(pantalla, (150, 150, 150), sx, sy, 16)
        elif tp == "c":
            sx = ox2["x"] - camx
            sy = ox2["y"] - camy
            if -50 < sx < ANCHO + 50 and -50 < sy < ALTO + 50:
                pygame.draw.rect(pantalla, (150, 100, 50), (sx - 23, sy - 23, 46, 46), border_radius=3)
                pygame.draw.rect(pantalla, MARRON2, (sx - 20, sy - 20, 40, 40), border_radius=3)
                pygame.draw.line(pantalla, (90, 60, 30), (sx - 18, sy - 18), (sx + 18, sy + 18), 4)
                pygame.draw.line(pantalla, (90, 60, 30), (sx + 18, sy - 18), (sx - 18, sy + 18), 4)
        elif tp == "b":
            sx = ox2["x"] - camx
            sy = ox2["y"] - camy
            if -50 < sx < ANCHO + 50 and -50 < sy < ALTO + 50:
                pygame.draw.rect(pantalla, (160, 30, 30), (sx - 18, sy - 18, 36, 36), border_radius=6)
                pygame.draw.polygon(pantalla, AMAR, [(sx, sy - 12), (sx - 7, sy + 8), (sx + 7, sy + 8)])
                pygame.draw.polygon(pantalla, NAR, [(sx, sy - 6), (sx - 4, sy + 8), (sx + 4, sy + 8)])
        elif tp == "e":
            sx = ox2["x"] - camx
            sy = ox2["y"] - camy
            if -50 < sx < ANCHO + 50 and -50 < sy < ALTO + 50:
                if ox2["obj"] == "jug":
                    ab = math.atan2(jy - ox2["y"], jx - ox2["x"])
                elif ox2["obj"] in enems:
                    ab = math.atan2(ox2["obj"]["y"] - ox2["y"], ox2["obj"]["x"] - ox2["x"])
                else:
                    ab = math.atan2(ox2["ty"] - ox2["y"], ox2["tx"] - ox2["x"])
                dib_jug(pantalla, sx, sy, ab, ox2["anim"], ox2["arma_b"], ox2["moch"], ox2["casco"], ox2["casco_v"], ox2["skin"], ox2["inm"], ox2.get("skin_custom"))
                tn = F.render(ox2["nombre"], True, BLANCO)
                pantalla.blit(tn, (sx - tn.get_width() // 2, sy - 50))
                pygame.draw.rect(pantalla, ROJO, (sx - 20, sy - 36, 40, 5))
                pygame.draw.rect(pantalla, (50, 220, 80), (sx - 20, sy - 36, 40 * ox2["vida"] / 100, 5))
                if ox2.get("estilo"):
                    te2 = F.render(ox2["estilo"], True, AMAR)
                    pantalla.blit(te2, (sx - te2.get_width() // 2, sy - 62))
        elif tp == "j":
            dib_jug(pantalla, ANCHO // 2, ALTO // 2, ang, atk, arma, moch, casco, casco_v, CREMA, inm)
            if enarb and inm <= 0:
                C(pantalla, (60, 140, 60), ANCHO // 2, ALTO // 2, 28, 3)
            if inm > 0:
                tim = F.render("INMORTAL", True, AMAR)
                pantalla.blit(tim, (ANCHO // 2 - tim.get_width() // 2, ALTO // 2 - 60))
            if en_agua(jx, jy):
                tag = F.render("EN EL AGUA - MAS LENTO", True, AGUA)
                pantalla.blit(tag, (ANCHO // 2 - tag.get_width() // 2, ALTO // 2 + 60))
    for l in loots:
        sx = l["x"] - camx
        sy = l["y"] - camy
        if -40 < sx < ANCHO + 40 and -40 < sy < ALTO + 40:
            dib_item(pantalla, sx, sy, l["tipo"])
    if onda > 0:
        ox2 = ox - camx
        oy2 = oy - camy
        C(pantalla, AMAR, ox2, oy2, orad, 4)
        C(pantalla, (255, 255, 200), ox2, oy2, max(1, orad - 15), 2)
        for a in range(8):
            ar = a * 0.785 + random.random() * 0.3
            ex = ox2 + math.cos(ar) * orad
            ey = oy2 + math.sin(ar) * orad
            pygame.draw.line(pantalla, AMAR, (ox2, oy2), (ex, ey), 3)
    for g in grans:
        sx = g["x"] - camx
        sy = g["y"] - camy
        C(pantalla, (60, 100, 60), sx, sy, 12)
    for b in disp1:
        sx = b["x"] - camx
        sy = b["y"] - camy
        C(pantalla, AMAR, sx, sy, 4)
    for b in disp2:
        sx = b["x"] - camx
        sy = b["y"] - camy
        C(pantalla, ROJO, sx, sy, 4)
    for ex in exps:
        sx = ex["x"] - camx
        sy = ex["y"] - camy
        C(pantalla, (255, 150, 0), sx, sy, ex["radio"])
        C(pantalla, AMAR, sx, sy, ex["radio"] // 2)
    C(pantalla, ROJO, cx - camx, cy - camy, crad, 3)
    tz2 = F.render("ZONA EN " + str(max(0, (480 - tz) // 60)) + "s - " + str(int(crad)), True, BLANCO)
    pantalla.blit(tz2, (ANCHO // 2 - tz2.get_width() // 2, 48))
    if dist(jx, jy, cx, cy) > crad:
        tz3 = FG.render("¡FUERA DE ZONA!", True, ROJO)
        pantalla.blit(tz3, (ANCHO // 2 - tz3.get_width() // 2, 74))
    pygame.draw.rect(pantalla, ROJO, (-camx, -camy, MUNDO, MUNDO), 5)
    for t in textos:
        sx = t["x"] - camx
        sy = t["y"] - camy
        tt = F2.render(t["texto"], True, t["color"])
        pantalla.blit(tt, (sx - tt.get_width() // 2, sy))
    dib_mini()
    asegurar_INVJ()
    pygame.draw.rect(pantalla, NEGRO, (125, 8, 185, 96), border_radius=8)
    pygame.draw.rect(pantalla, ROJO, (129, 12, 110, 9))
    pygame.draw.rect(pantalla, (50, 220, 80), (129, 12, 110 * max(0, vida) / 100, 9))
    pantalla.blit(F.render(str(int(vida)) + " HP", True, BLANCO), (243, 10))
    pantalla.blit(F.render(gametag, True, AMAR), (129, 38))
    pantalla.blit(F.render(arma + " | Kills " + str(kills), True, BLANCO), (129, 54))
    pantalla.blit(F.render("CASCO " + str(int(casco_v)) + "/50" if casco else "SIN CASCO", True, AZUL if casco else GRIS), (129, 68))
    pantalla.blit(F.render("MOCHILA N" + str(moch) + " " + str(usado()) + "/" + str(cap()), True, AMAR), (129, 82))
    if tiene_poder:
        pantalla.blit(F.render("PODER ONDA LISTO!", True, AMAR), (129, 94))
    pygame.draw.rect(pantalla, NEGRO, (ANCHO // 2 - 95, 8, 190, 38), border_radius=10)
    tb = FG.render("VIVOS: " + str(len(enems) + 1) + " / " + str(cant_bots + 1), True, BLANCO)
    pantalla.blit(tb, (ANCHO // 2 - tb.get_width() // 2, 12))
    pygame.draw.rect(pantalla, (20, 20, 20), (ANCHO - 82, 145, 72, 380), border_radius=10)
    for i, (nom, ti, le) in enumerate([("PUÑOS", 1, "PUN"), ("PISTOLA", INVJ["PISTOLA"], "PIS"), ("ESCOPETA", INVJ["ESCOPETA"], "ESC"), ("RIFLE", INVJ["RIFLE"], "RIF"), ("GRANADA", INVJ["GRANADA"] > 0, "GR:" + str(INVJ["GRANADA"]))]):
        y = 175 + i * 50
        col = (60, 180, 60) if arma == nom else (80, 80, 80) if ti else (40, 40, 40)
        pygame.draw.rect(pantalla, col, (ANCHO - 72, y, 52, 42), border_radius=8)
        pantalla.blit(F.render(le, True, BLANCO if ti else GRIS), (ANCHO - 70, y + 12))
    pantalla.blit(F.render("Amar:" + str(INVJ["BALA_AMARILLA"]), True, AMAR), (ANCHO - 72, 425))
    pantalla.blit(F.render("Rojo:" + str(INVJ["CART_ROJO"]), True, ROJO), (ANCHO - 72, 445))
    pantalla.blit(F.render("Azul:" + str(INVJ["BALA_AZUL"]), True, AZUL), (ANCHO - 72, 465))
    pantalla.blit(F.render("Vendas:" + str(INVJ["VENDA"]), True, BLANCO), (ANCHO - 72, 485))
    pantalla.blit(F.render("Curas:" + str(INVJ["CURA"]), True, BLANCO), (ANCHO - 72, 505))
    if jvis:
        C(pantalla, NEGRO, joy_x, joy_y, joy_r, 3)
        C(pantalla, BLANCO, joy_x + int(jdx * (joy_r - 20)), joy_y + int(jdy * (joy_r - 20)), 34)
    if cerca_item():
        C(pantalla, (50, 200, 80), bagx, bagy, 42)
        ta = F.render("AGARRAR", True, BLANCO)
        pantalla.blit(ta, (bagx - ta.get_width() // 2, bagy - 7))
    if tiene_poder:
        C(pantalla, AMAR, bpox, bpoy, 42)
        tp2 = F.render("ONDA", True, NEGRO)
        pantalla.blit(tp2, (bpox - tp2.get_width() // 2, bpoy - 7))
    C(pantalla, BLANCO, bcx, bcy, bcr)
    pygame.draw.rect(pantalla, ROJO, (bcx - 5, bcy - 18, 10, 36))
    pygame.draw.rect(pantalla, ROJO, (bcx - 18, bcy - 5, 36, 10))
    C(pantalla, ROJO, bfx, bfy, bfr)
    if shot_arrastrando:
        pygame.draw.line(pantalla, AMAR, (bfx, bfy), (bfx + int(shot_dx * 1.2), bfy + int(shot_dy * 1.2)), 4)
        C(pantalla, AMAR, bfx + int(shot_dx * 1.2), bfy + int(shot_dy * 1.2), 12, 2)
    tf2 = FG.render("SHOT", True, BLANCO)
    pantalla.blit(tf2, (bfx - tf2.get_width() // 2, bfy - tf2.get_height() // 2))
    if manual_aim:
        tm = F.render("APUNTADO MANUAL", True, AMAR)
        pantalla.blit(tm, (bfx - tm.get_width() // 2, bfy - bfr - 25))
    else:
        tm = F.render("AUTO - ARRASTRA PARA APUNTAR", True, BLANCO)
        pantalla.blit(tm, (bfx - tm.get_width() // 2, bfy - bfr - 25))
    pygame.display.flip()
    reloj.tick(60)
pygame.quit()
