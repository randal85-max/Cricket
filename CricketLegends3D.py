#!/usr/bin/env python3
"""Cricket Legends 3D - a 3D cricket game.

Developed by CA Randal Rodrigues

Run:      pip install panda3d
          python CricketLegends3D.py
Check:    python CricketLegends3D.py --selftest results

All team line-ups use fictional player names.  Not affiliated with or endorsed by
any game publisher, cricket board or governing body.

This single file holds the game's modules one after another; each section below
is loaded as its own module by the small loader at the bottom.
"""
import sys
import types

_SOURCES = {}


# ============================== module: data ==============================
_SOURCES['data'] = (r'''"""Teams, players, stadiums and conditions. All player names are fictional."""
import random
import zlib

CREDIT = "Developed by CA Randal Rodrigues"
TITLE = "Cricket Legends 3D"
VERSION = "1.0"

ROLES = ["BAT", "WK", "AR", "BOWL"]
BOWL_STYLES = ["-", "RF", "RFM", "LF", "LFM", "OB", "LB", "SLA", "CW"]
STYLE_NAMES = {"-": "Does not bowl", "RF": "Right-arm fast", "RFM": "Right-arm fast-medium",
               "LF": "Left-arm fast", "LFM": "Left-arm fast-medium", "OB": "Off break",
               "LB": "Leg break", "SLA": "Slow left-arm", "CW": "Left-arm wrist spin"}
PACE = ("RF", "RFM", "LF", "LFM")

# name, role, batting hand, bowling style, bat, bowl, field
_SQUADS = {
 "India": ("IND", (0.10, 0.32, 0.85), (1.0, 0.55, 0.1), [
  "Arjun Malhotra,BAT,R,-,88,20,80", "Rohan Deshpande,BAT,L,-,84,25,75", "Vivaan Kohar,BAT,R,OB,93,35,90",
  "Ishan Bhatt,BAT,R,-,83,15,82", "Karan Pillai,WK,L,-,82,10,88", "Hardeep Sethi,AR,R,RFM,78,76,86",
  "Ravi Jadhav,AR,L,SLA,74,83,96", "Kuldeep Varma,BOWL,L,CW,35,86,72", "Mohit Sharan,BOWL,R,RFM,28,85,70",
  "Jasraj Bumra,BOWL,R,RF,22,95,74", "Siraj Qureshi,BOWL,R,RF,18,84,76"]),
 "Australia": ("AUS", (1.0, 0.80, 0.05), (0.05, 0.35, 0.2), [
  "Travis Hadley,BAT,L,OB,87,40,80", "Mitch Marshall,AR,R,RFM,83,70,78", "Steven Smithson,BAT,R,LB,91,35,90",
  "Marcus Laban,BAT,R,OB,84,40,84", "Josh Inglewood,WK,R,-,79,10,87", "Glenn Maxton,AR,R,OB,85,70,93",
  "Cameron Greer,AR,R,RFM,78,76,88", "Pat Cummerford,BOWL,R,RF,45,92,82", "Mitchell Stark,BOWL,L,LF,35,90,72",
  "Adam Zamparo,BOWL,R,LB,20,85,70", "Josh Hazelton,BOWL,R,RFM,18,89,74"]),
 "England": ("ENG", (0.04, 0.12, 0.40), (0.85, 0.1, 0.15), [
  "Phil Salter,WK,R,-,82,10,82", "Ben Duckford,BAT,L,-,84,10,76", "Joe Rutter,BAT,R,OB,91,45,86",
  "Harry Brooke,BAT,R,RFM,88,30,85", "Jos Butler,WK,R,-,88,10,86", "Liam Livingsley,AR,R,LB,80,68,84",
  "Sam Curren,AR,L,LFM,72,78,82", "Jofra Archibald,BOWL,R,RF,38,89,80", "Adil Rashford,BOWL,R,LB,35,85,68",
  "Mark Woodley,BOWL,R,RF,25,86,70", "Reece Topping,BOWL,R,LFM,15,79,62"]),
 "Pakistan": ("PAK", (0.02, 0.42, 0.18), (0.75, 0.95, 0.4), [
  "Fakhar Zaidi,BAT,L,-,82,20,76", "Saim Ayaz,BAT,L,OB,79,45,80", "Babar Azeem,BAT,R,OB,92,25,82",
  "Mohammad Rizwi,WK,R,-,85,10,88", "Salman Agha Khan,AR,R,OB,78,66,78", "Iftikhar Ahsan,AR,R,OB,75,62,72",
  "Shadab Karim,AR,R,LB,68,80,90", "Shaheen Afzal,BOWL,L,LF,32,91,72", "Naseem Shahid,BOWL,R,RF,30,87,74",
  "Haris Rauf Ali,BOWL,R,RF,15,85,70", "Abrar Hameed,BOWL,R,LB,12,81,58"]),
 "South Africa": ("RSA", (0.0, 0.40, 0.25), (1.0, 0.75, 0.1), [
  "Quinton de Klerk,WK,L,-,86,10,86", "Temba Bavuna,BAT,R,-,79,20,84", "Rassie van Doorn,BAT,R,LB,84,30,86",
  "Aiden Markham,BAT,R,OB,84,60,90", "Heinrich Klassens,WK,R,-,90,10,80", "David Millar,BAT,L,-,86,15,88",
  "Marco Jansson,AR,R,LFM,70,83,78", "Keshav Maharaj-Naidoo,BOWL,R,SLA,42,85,76", "Kagiso Rabado,BOWL,L,RF,35,92,78",
  "Anrich Nortman,BOWL,R,RF,20,86,68", "Lungi Ngidane,BOWL,R,RFM,15,82,66"]),
 "New Zealand": ("NZL", (0.07, 0.07, 0.08), (0.85, 0.85, 0.9), [
  "Devon Conroy,WK,L,-,85,10,88", "Finn Allard,BAT,R,-,79,10,80", "Kane Wilmott,BAT,R,OB,91,30,84",
  "Rachin Ravel,AR,L,SLA,83,68,84", "Daryl Mitchum,AR,R,RFM,84,62,86", "Tom Lathom,WK,L,-,80,10,86",
  "Glenn Philip,AR,R,OB,80,58,97", "Mitchell Santer,BOWL,L,SLA,62,86,90", "Matt Henley,BOWL,R,RFM,30,86,76",
  "Lockie Ferguson-Hay,BOWL,R,RF,18,84,72", "Trent Boulton,BOWL,R,LFM,22,89,86"]),
 "Sri Lanka": ("SL", (0.03, 0.15, 0.55), (1.0, 0.75, 0.0), [
  "Pathum Nissanga,BAT,R,-,83,10,82", "Avishka Fernandez,BAT,R,-,77,10,76", "Kusal Mendes,WK,R,-,83,10,85",
  "Sadeera Samarawick,WK,R,-,77,10,82", "Charith Asalanke,BAT,L,OB,81,50,80", "Dhananjaya Silwa,AR,R,OB,77,68,82",
  "Dasun Shanaga,AR,R,RFM,72,62,80", "Wanindu Hasaran,AR,R,LB,66,87,86", "Maheesh Theekshan,BOWL,R,OB,30,83,68",
  "Matheesha Pathiran,BOWL,R,RF,12,83,66", "Dilshan Madushan,BOWL,R,LFM,14,79,68"]),
 "West Indies": ("WI", (0.42, 0.03, 0.14), (1.0, 0.82, 0.2), [
  "Brandon Kingsley,BAT,R,-,80,20,82", "Kyle Mayfield,AR,L,RFM,78,62,82", "Shai Hopewell,WK,R,-,86,10,86",
  "Nicholas Pooran-Lee,WK,L,-,85,10,84", "Shimron Hetfield,BAT,L,-,81,10,84", "Rovman Powers,BAT,R,RFM,80,45,84",
  "Andre Russo,AR,R,RF,83,79,80", "Jason Holden,AR,R,RFM,66,80,84", "Akeal Hossain,BOWL,L,SLA,40,81,80",
  "Alzarri Joseph-Baptiste,BOWL,R,RF,25,84,74", "Gudakesh Moti-Lall,BOWL,L,SLA,22,80,70"]),
 "Bangladesh": ("BAN", (0.0, 0.34, 0.24), (0.90, 0.12, 0.18), [
  "Tanzid Hasan Rumi,BAT,L,-,75,10,76", "Litton Das Gupta,WK,R,-,80,10,86", "Najmul Shanto,BAT,L,OB,80,35,80",
  "Towhid Hridoy,BAT,R,-,78,20,82", "Shakib Al Karim,AR,L,SLA,80,83,76", "Mushfiq Rahman,WK,R,-,81,10,82",
  "Mahmud Ullah Riaz,AR,R,OB,77,58,76", "Mehidy Miraz,AR,R,OB,70,80,82", "Taskin Ahmad,BOWL,L,RF,22,83,70",
  "Mustafiz Rahim,BOWL,L,LFM,14,85,66", "Shoriful Islam,BOWL,L,LFM,16,80,70"]),
 "Afghanistan": ("AFG", (0.02, 0.25, 0.75), (0.85, 0.08, 0.12), [
  "Rahmanullah Gurbazi,WK,R,-,83,10,80", "Ibrahim Zadrani,BAT,R,-,81,10,78", "Sediq Atalay,BAT,L,-,74,10,76",
  "Rahmat Shahzad,BAT,R,LB,77,30,74", "Hashmat Shaheed,BAT,L,OB,75,30,74", "Azmat Omarzai,AR,R,RFM,78,77,80",
  "Mohammad Nabeel,AR,R,OB,75,80,78", "Rashid Khattak,AR,R,LB,62,94,84", "Mujeeb Rehmani,BOWL,R,OB,20,83,66",
  "Naveen Ul Haque Mir,BOWL,R,RFM,14,81,70", "Fazal Faruqi,BOWL,R,LFM,8,83,62"]),
}

TEAM_NAMES = list(_SQUADS.keys())


def make_player(name, role, hand, style, bat, bowl, field):
    p = {"name": name, "role": role, "hand": hand, "style": style,
         "bat": int(bat), "bowl": int(bowl), "field": int(field)}
    p["stats"] = make_stats(p)
    return p


def make_stats(p):
    """Fictional but consistent career record derived from ratings."""
    r = random.Random(zlib.crc32(p["name"].encode("utf-8")))
    m = r.randint(18, 160)
    bat, bowl = p["bat"], p["bowl"]
    avg = max(5.0, (bat - 30) * 0.72 + r.uniform(-4, 4))
    innings = max(1, int(m * (0.9 if bat > 60 else 0.45)))
    runs = int(avg * innings * 0.86)
    sr = round(62 + bat * 0.55 + r.uniform(-8, 12), 1)
    wk = int(m * max(0, bowl - 45) / 32) if p["style"] != "-" else 0
    econ = round(8.6 - bowl * 0.038 + r.uniform(-0.3, 0.3), 2) if p["style"] != "-" else 0.0
    return {"matches": m, "runs": runs, "avg": round(avg, 1), "sr": sr, "wickets": wk, "econ": econ}


def builtin_team(name):
    code, c1, c2, rows = _SQUADS[name]
    players = [make_player(*row.split(",")) for row in rows]
    return {"name": name, "code": code, "color": list(c1), "trim": list(c2), "players": players}


def all_builtin():
    return [builtin_team(n) for n in TEAM_NAMES]


def team_ratings(team):
    ps = team["players"]
    bat = sum(sorted((p["bat"] for p in ps), reverse=True)[:7]) / 7.0
    bowl = sum(sorted((p["bowl"] for p in ps if p["style"] != "-"), reverse=True)[:5]) / 5.0
    field = sum(p["field"] for p in ps) / len(ps)
    return round(bat), round(bowl), round(field)


def ensure_bowlers(team):
    """A side needs at least six bowling options to complete any format."""
    have = [p for p in team["players"] if p["style"] != "-"]
    if len(have) >= 6:
        return team
    rest = sorted((p for p in team["players"] if p["style"] == "-" and p["role"] != "WK"),
                  key=lambda p: -p["bowl"])
    rest += [p for p in team["players"] if p["style"] == "-" and p["role"] == "WK"]
    for p in rest[:6 - len(have)]:
        p["style"] = "OB"
    return team


# name, city, boundary radius (m), default pitch, stand colour, backdrop
STADIUMS = [
    {"name": "Harbour Lights Stadium", "city": "Mumbai", "radius": 64, "pitch": "Flat",
     "stand": (0.10, 0.25, 0.60), "backdrop": "city"},
    {"name": "Southern Cross Ground", "city": "Melbourne", "radius": 76, "pitch": "Bouncy",
     "stand": (0.55, 0.10, 0.10), "backdrop": "city"},
    {"name": "Thames Meadow", "city": "London", "radius": 68, "pitch": "Green",
     "stand": (0.10, 0.38, 0.22), "backdrop": "trees"},
    {"name": "Desert Rose Arena", "city": "Dubai", "radius": 70, "pitch": "Dusty",
     "stand": (0.60, 0.42, 0.18), "backdrop": "dunes"},
    {"name": "Table View Oval", "city": "Cape Town", "radius": 69, "pitch": "Bouncy",
     "stand": (0.30, 0.30, 0.35), "backdrop": "mountains"},
    {"name": "Eden Gate Park", "city": "Kolkata", "radius": 66, "pitch": "Dusty",
     "stand": (0.35, 0.12, 0.45), "backdrop": "city"},
]

PITCHES = {
    "Flat":   {"pace": 1.00, "bounce": 0.50, "swing": 0.8, "seam": 0.5, "spin": 0.7,  "color": (0.76, 0.65, 0.42)},
    "Green":  {"pace": 1.03, "bounce": 0.53, "swing": 1.2, "seam": 1.5, "spin": 0.6,  "color": (0.58, 0.62, 0.34)},
    "Dusty":  {"pace": 0.95, "bounce": 0.45, "swing": 0.8, "seam": 0.6, "spin": 1.55, "color": (0.72, 0.52, 0.32)},
    "Bouncy": {"pace": 1.04, "bounce": 0.60, "swing": 1.0, "seam": 1.0, "spin": 0.9,  "color": (0.80, 0.70, 0.50)},
    "Damp":   {"pace": 0.93, "bounce": 0.40, "swing": 1.1, "seam": 1.3, "spin": 1.2,  "color": (0.52, 0.42, 0.26)},
}

WEATHERS = {
    "Clear":      {"swing": 1.0, "window": 1.0,  "wind": (0.0, 0.0), "rain": False, "roll": 1.0},
    "Overcast":   {"swing": 1.4, "window": 0.97, "wind": (0.0, 0.0), "rain": False, "roll": 1.0},
    "Humid":      {"swing": 1.25, "window": 1.0, "wind": (0.0, 0.0), "rain": False, "roll": 1.0},
    "Windy":      {"swing": 1.15, "window": 1.0, "wind": (3.5, 1.5), "rain": False, "roll": 1.0},
    "Light Rain": {"swing": 1.2, "window": 0.9,  "wind": (0.5, 0.0), "rain": True,  "roll": 1.3},
}

DIFFICULTIES = {
    # window: human timing half-window (s); ai_sigma: AI timing scatter; ai_acc: AI bowling scatter
    "Easy":   {"window": 0.135, "ai_sigma": 0.086, "ai_acc": 1.7,  "ai_field": 0.80, "marker": 9.0},
    "Medium": {"window": 0.100, "ai_sigma": 0.068, "ai_acc": 1.15, "ai_field": 0.90, "marker": 0.45},
    "Hard":   {"window": 0.076, "ai_sigma": 0.056, "ai_acc": 0.85, "ai_field": 0.96, "marker": 0.20},
    "Legend": {"window": 0.058, "ai_sigma": 0.047, "ai_acc": 0.65, "ai_field": 1.00, "marker": 0.0},
}

OVER_CHOICES = [2, 5, 10, 20, 50]
''', 22)


# ============================== module: sim ==============================
_SOURCES['sim'] = (r'''"""Cricket simulation core: physics, batting, bowling, fielding, rules and AI.

No graphics code lives here, so the same engine drives the 3D game, the instant
simulation of other matches and the automated tests.

Coordinates are metres in the striker's frame: +x is the off side, +y points from
the striker towards the bowler, +z is up.  Left-handers are mirrored on screen.
"""
import math
import random

from data import PITCHES, WEATHERS, DIFFICULTIES, PACE

G = 9.81
STRIKER_Y = -10.06          # striker's stumps
BOWLER_Y = 10.06            # non-striker's stumps
CREASE = 1.22
CONTACT_Y = STRIKER_Y + 1.0
STUMP_HALF = 0.115
STUMP_H = 0.72
BALL_R = 0.036
RELEASE_Y = 8.6
STANCE_X = -0.38            # batter's body; leg side of the stumps
SWING_LEAD = 0.14           # seconds between pressing a shot and bat meeting ball
RUN_LEN = 17.68
DRAG = 0.0046
CIRCLE_R = 27.4

PACE_TYPES = ["Stock Ball", "Outswinger", "Inswinger", "Off Cutter", "Yorker", "Bouncer", "Slower Ball"]
OFF_TYPES = ["Stock Spin", "Flighted", "Arm Ball", "Top Spinner", "Doosra"]
LEG_TYPES = ["Stock Spin", "Flighted", "Googly", "Top Spinner", "Flipper"]


def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


def delivery_types(style):
    if style in PACE:
        return PACE_TYPES
    return LEG_TYPES if style in ("LB", "CW") else OFF_TYPES


def base_speed(player, dtype):
    s = player["style"]
    r = player["bowl"]
    if s in ("RF", "LF"):
        v = 134 + (r - 70) * 0.55
    elif s in ("RFM", "LFM"):
        v = 126 + (r - 70) * 0.45
    else:
        v = 86 + (r - 70) * 0.15
    if dtype == "Slower Ball":
        v *= 0.80
    elif dtype == "Flighted":
        v *= 0.90
    elif dtype == "Flipper":
        v *= 1.10
    elif dtype == "Bouncer":
        v *= 0.98
    return v


class Conditions:
    def __init__(self, pitch="Flat", weather="Clear", night=False, radius=68, difficulty="Medium"):
        self.pitch_name = pitch
        self.weather_name = weather
        self.pitch = PITCHES[pitch]
        self.weather = WEATHERS[weather]
        self.night = night
        self.radius = radius
        self.difficulty = difficulty
        self.diff = DIFFICULTIES[difficulty]


# --------------------------------------------------------------------------- delivery

class Delivery:
    """Analytic two-segment ball path: release -> bounce -> batter."""

    def __init__(self, bowler, dtype, tx, length, cond, speed_kmh=None, rng=None, no_ball=False,
                 mirror=1, over_wicket=True):
        rng = rng or random
        self.dtype = dtype
        self.no_ball = no_ball
        self.style = bowler["style"]
        pitch, weather = cond.pitch, cond.weather
        kmh = speed_kmh if speed_kmh else base_speed(bowler, dtype) + rng.uniform(-2.5, 2.5)
        self.kmh = kmh
        v = kmh / 3.6 * pitch["pace"]
        skill = bowler["bowl"] / 80.0
        left = self.style in ("LF", "LFM", "SLA", "CW")
        self.x0 = (0.55 if left else -0.45) * mirror
        self.y0 = RELEASE_Y
        self.z0 = 2.18 if self.style in PACE else 2.0
        if dtype == "Bouncer":
            length = max(length, 8.6)
        elif dtype == "Yorker":
            length = min(length, 2.2)
        self.length = length
        self.tx = tx
        ty = STRIKER_Y + length
        self.ty = ty

        swing = 0.0          # sideways acceleration in the air
        dev = 0.0            # sideways speed gained off the pitch
        sw = pitch["swing"] * weather["swing"] * skill
        if self.style in PACE:
            if dtype == "Outswinger":
                swing = 3.4 * sw
            elif dtype == "Inswinger":
                swing = -3.4 * sw
            elif dtype == "Off Cutter":
                dev = -1.5 * pitch["seam"] * skill * mirror
            elif dtype == "Stock Ball":
                swing = rng.uniform(-0.8, 0.8) * sw
                dev = rng.uniform(-0.55, 0.55) * pitch["seam"]
            elif dtype == "Slower Ball":
                dev = rng.uniform(-0.5, 0.5)
        else:
            turn = 1.25 * pitch["spin"] * skill
            sign = {"OB": -1, "SLA": 1, "LB": 1, "CW": -1}.get(self.style, -1) * mirror
            if dtype in ("Stock Spin", "Flighted"):
                dev = sign * turn * (1.15 if dtype == "Flighted" else 1.0)
                swing = -sign * 0.45
            elif dtype in ("Doosra", "Googly"):
                dev = -sign * turn * 0.85
            elif dtype == "Arm Ball":
                swing = -sign * 2.0 * weather["swing"]
            else:                       # top spinner / flipper
                dev = sign * turn * 0.12
        self.swing = swing
        self.dev = dev

        # aim the released ball so that it lands on (tx, ty)
        dist_y = self.y0 - ty
        tb = dist_y / v
        self.tb = tb
        self.vx = (tx - self.x0 - 0.5 * swing * tb * tb) / tb
        self.vy = -v
        self.vz = (BALL_R - self.z0 + 0.5 * G * tb * tb) / tb
        vz_in = self.vz - G * tb
        e = pitch["bounce"]
        if dtype == "Bouncer":
            e *= 1.22
        elif dtype == "Top Spinner":
            e *= 1.16
        elif dtype == "Flipper":
            e *= 0.72
        self.bx, self.by = tx, ty
        self.vx2 = self.vx + swing * tb + dev
        self.vy2 = self.vy * 0.87
        self.vz2 = max(0.4, -vz_in * e)
        self.t_contact = self.time_at_y(CONTACT_Y)
        self.t_stumps = self.time_at_y(STRIKER_Y)

    def time_at_y(self, y):
        if y >= self.by:
            return (self.y0 - y) / -self.vy
        return self.tb + (self.by - y) / -self.vy2

    def pos(self, t):
        if t <= self.tb:
            return (self.x0 + self.vx * t + 0.5 * self.swing * t * t,
                    self.y0 + self.vy * t,
                    self.z0 + self.vz * t - 0.5 * G * t * t)
        u = t - self.tb
        z = BALL_R + self.vz2 * u - 0.5 * G * u * u
        return (self.bx + self.vx2 * u, self.by + self.vy2 * u, max(BALL_R, z))

    def length_class(self):
        d = self.length
        if d < 2.4:
            return "yorker" if d >= 0.6 else "full toss"
        if d < 4.6:
            return "full"
        if d < 7.4:
            return "good"
        if d < 9.0:
            return "short"
        return "bouncer"

    def hits_stumps(self):
        x, _, z = self.pos(self.t_stumps)
        return abs(x) <= STUMP_HALF + BALL_R and z <= STUMP_H + BALL_R

    def wide(self):
        x, _, z = self.pos(self.t_contact)
        return x > 1.05 or x < -0.95 or z > 2.05


# ---------------------------------------------------------------------------- batting

class ShotInput:
    def __init__(self, kind="leave", aim=None, foot=None, aggressive=False, press=0.0, offset=0.0):
        self.kind = kind            # leave, defend, ground, loft, sweep, reverse
        self.aim = aim              # degrees: 0 straight, +90 square off, -90 square leg
        self.foot = foot            # front, back or None (automatic)
        self.aggressive = aggressive
        self.press = press          # seconds after release
        self.offset = offset        # batter's movement across the crease


class Contact:
    def __init__(self, result, shot="", timing="", vel=None, quality=0.0, pos=None, offered=True):
        self.result = result        # middle, good, mistimed, edge, miss, leave
        self.shot = shot
        self.timing = timing
        self.vel = vel
        self.quality = quality
        self.pos = pos
        self.offered = offered
        self.advanced = False


def auto_foot(d):
    z = d.pos(d.t_contact)[2]
    lc = d.length_class()
    if lc in ("yorker", "full", "full toss"):
        return "front"
    if lc in ("short", "bouncer"):
        return "back"
    return "front" if z < 0.75 else "back"


def shot_name(kind, aim, foot, z):
    if kind == "defend":
        return "Front-foot Defence" if foot == "front" else "Back-foot Defence"
    if kind == "reverse":
        return "Reverse Sweep"
    if kind == "sweep":
        return "Paddle Sweep" if aim < -125 else "Sweep Shot"
    if -12 <= aim <= 12:
        n = "Straight Drive"
    elif 12 < aim <= 35:
        n = "Off Drive"
    elif 35 < aim <= 70:
        n = "Cover Drive" if foot == "front" else "Back-foot Punch"
    elif 70 < aim <= 115:
        n = "Cut Shot" if (foot == "back" or z > 0.7) else "Square Drive"
    elif aim > 115:
        n = "Late Cut"
    elif -35 <= aim < -12:
        n = "On Drive"
    elif -115 <= aim < -35:
        n = "Pull Shot" if (foot == "back" or z > 0.8) else "Flick off the Pads"
    else:
        n = "Hook Shot" if z > 1.15 else "Leg Glance"
    if kind == "loft":
        n = "Lofted " + n
    return n


def timing_label(err, w):
    a = abs(err)
    if a <= 0.4 * w:
        return "PERFECT"
    if a <= w:
        return "GOOD"
    if a <= 1.9 * w:
        return "EARLY" if err < 0 else "LATE"
    return "TOO EARLY" if err < 0 else "TOO LATE"


def resolve_shot(d, batter, shot, cond, rng, window=None):
    """Turn a swing into a contact result using timing, direction, position and pace."""
    bx, _, bz = d.pos(d.t_contact)
    if shot.kind == "leave":
        return Contact("leave", "Leave", "", offered=False)
    foot = shot.foot or auto_foot(d)
    aim = shot.aim
    if aim is None:
        aim = 40.0 if bx > 0.12 else (-45.0 if bx < -0.12 else 0.0)
    if shot.kind == "sweep":
        aim = clamp(aim, -150, -60) if aim < 0 else -90.0
    elif shot.kind == "reverse":
        aim = clamp(aim, 70, 150) if aim > 0 else 110.0
    name = shot_name(shot.kind, aim, foot, bz)

    base = window if window is not None else cond.diff["window"]
    speed = d.kmh / 3.6
    w = base * cond.weather["window"] * (1.0 + (batter["bat"] - 65) / 220.0)
    w *= clamp((34.0 / max(20.0, speed)) ** 0.45, 0.82, 1.25)
    movement = min(0.26, abs(d.dev) * (0.085 if d.style in PACE else 0.14) + abs(d.swing) * 0.016)
    if shot.kind == "defend":
        w *= 1.6
    if shot.aggressive:
        w *= 0.82
    if shot.kind == "loft":
        w *= 0.92
    err = (shot.press + SWING_LEAD) - d.t_contact
    label = timing_label(err, w)

    body = STANCE_X + shot.offset
    dx = bx - (body + 0.42)       # >0 ball further outside off than ideal
    step = shot.aggressive and foot == "front" and d.style not in PACE and shot.kind in ("ground", "loft")

    reach_off = 1.08 if shot.kind != "defend" else 0.8
    if abs(err) > 1.9 * w or dx > reach_off or dx < -0.62 or bz > 2.15:
        c = Contact("miss", name, label if abs(err) > w else "MISSED")
        c.advanced = step
        return c

    # timing quality, then penalties for the wrong stroke to the ball
    if abs(err) <= 0.4 * w:
        q = 1.0
    elif abs(err) <= w:
        q = 0.93 - 0.30 * (abs(err) - 0.4 * w) / (0.6 * w)
    else:
        q = 0.55 - 0.45 * (abs(err) - w) / (0.9 * w)
    lc = d.length_class()
    pen = 0.0
    want = auto_foot(d)
    if foot != want:
        pen += 0.20 if lc != "good" else 0.07
    if aim > 25 and dx < -0.28:
        pen += 0.22          # reaching across for an off-side shot to a leg-side ball
    if aim < -25 and dx > 0.30:
        pen += 0.20          # dragging a wide ball to leg
    horizontal = abs(aim) > 70 and shot.kind in ("ground", "loft")
    if horizontal and lc in ("yorker", "full") and bz < 0.45:
        pen += 0.28
    if abs(aim) <= 40 and lc in ("short", "bouncer") and shot.kind in ("ground", "loft"):
        pen += 0.20
    if shot.kind in ("sweep", "reverse"):
        if d.style in PACE:
            pen += 0.34
        if bz > 0.95:
            pen += 0.25
        if shot.kind == "reverse":
            pen += 0.08
    if lc == "yorker" and shot.kind != "defend":
        pen += 0.16
    if bz > 1.6:
        pen += 0.15
    if step:
        pen += 0.03
    if shot.kind == "defend":
        movement *= 0.6
    pen += movement * rng.uniform(0.2, 1.5)
    q += (batter["bat"] - 70) / 260.0 - pen * (1.0 - batter["bat"] / 260.0) + rng.gauss(0, 0.045)
    q = clamp(q, 0.0, 1.0)

    pos = (bx, CONTACT_Y, clamp(bz, 0.08, 2.1))
    if q < 0.43:
        if rng.random() < (0.30 if d.hits_stumps() else 0.55):
            # thick or thin edge behind the wicket
            outside = dx > -0.1
            ang = math.radians(rng.uniform(146, 177) if outside else rng.uniform(-179, -150))
            spd = speed * rng.uniform(0.42, 0.75)
            elev = math.radians(rng.uniform(-1, 15))
            vel = (spd * math.cos(elev) * math.sin(ang), spd * math.cos(elev) * math.cos(ang),
                   spd * math.sin(elev))
            c = Contact("edge", name, label, vel, q, pos)
        else:
            c = Contact("miss", name, label)
        c.advanced = step
        return c

    drift = clamp(err / w, -1.8, 1.8) * 15.0        # early goes to leg, late to off
    ang = aim + drift + rng.gauss(0, 3 + 10 * (1 - q))
    power = 0.80 + batter["bat"] / 390.0
    if shot.kind == "defend":
        spd = rng.uniform(2.5, 6.5) if q > 0.5 else rng.uniform(4.0, 9.0)
        elev = rng.uniform(-12, -3) if q > 0.42 else rng.uniform(2, 16)
        ang = ang * 0.7
    elif shot.kind == "loft":
        spd = (10.0 + 25.5 * q) * power
        elev = rng.uniform(27, 37) if q > 0.62 else rng.uniform(38, 58)
    else:
        spd = (7.0 + 23.0 * q) * power
        elev = rng.uniform(-3.5, 2.5) if q > 0.58 else rng.uniform(-5, 17)
    if shot.kind in ("sweep", "reverse"):
        spd *= 0.86
    if shot.aggressive and shot.kind != "defend":
        spd *= 1.10
        if shot.kind == "ground":
            elev += rng.uniform(0, 3)
    if name.startswith(("Late", "Lofted Late", "Leg Glance", "Lofted Leg", "Paddle")):
        spd = spd * 0.6 + speed * 0.28
    ar, er = math.radians(ang), math.radians(elev)
    vel = (spd * math.cos(er) * math.sin(ar), spd * math.cos(er) * math.cos(ar), spd * math.sin(er))
    res = "middle" if q >= 0.82 else "good" if q >= 0.52 else "mistimed"
    c = Contact(res, name, label, vel, q, pos)
    c.advanced = step
    return c


# ---------------------------------------------------------------------------- fielding

# angle (deg), distance from the striker's end pitch centre
FIELDS = {
    "Attacking": [("Slip", 160, 14), ("Gully", 122, 17), ("Point", 92, 25), ("Cover", 56, 24),
                  ("Mid Off", 20, 27), ("Mid On", -22, 27), ("Mid Wicket", -62, 25),
                  ("Square Leg", -95, 25), ("Third Man", 142, 55)],
    "Balanced":  [("Slip", 160, 14), ("Point", 90, 27), ("Cover", 55, 26), ("Mid Off", 18, 27),
                  ("Mid On", -20, 27), ("Deep Mid Wicket", -55, 56), ("Square Leg", -92, 26),
                  ("Fine Leg", -148, 55), ("Deep Cover", 66, 57)],
    "Defensive": [("Third Man", 138, 58), ("Deep Point", 98, 59), ("Deep Cover", 58, 60),
                  ("Long Off", 18, 62), ("Long On", -18, 62), ("Deep Mid Wicket", -55, 60),
                  ("Deep Square", -96, 58), ("Cover", 42, 23), ("Mid Wicket", -45, 23)],
}
PRACTICE_NONE = []


class Fielder:
    def __init__(self, name, x, y, speed, skill, role, player_index, react):
        self.name = name
        self.x, self.y = x, y
        self.home = (x, y)
        self.speed = speed
        self.skill = skill
        self.role = role            # field, keeper, bowler
        self.index = player_index
        self.react = react
        self.tx, self.ty = x, y
        self.anim = "idle"
        self.face = 0.0


def build_fielders(team, bowler_index, field_name, powerplay, spin):
    players = team["players"]
    keeper = next((i for i, p in enumerate(players) if p["role"] == "WK" and i != bowler_index), None)
    if keeper is None:
        keeper = max((i for i in range(len(players)) if i != bowler_index),
                     key=lambda i: players[i]["field"])
    others = [i for i in range(len(players)) if i not in (keeper, bowler_index)]
    spec = [list(s) for s in FIELDS[field_name]]
    # fielding restrictions: two outside the circle in the powerplay, five otherwise
    limit = 2 if powerplay else 5
    outside = 0
    for s in spec:
        a = math.radians(s[1])
        x, y = math.sin(a) * s[2], STRIKER_Y + math.cos(a) * s[2]
        if math.hypot(x, y) > CIRCLE_R:
            outside += 1
            if outside > limit:
                s[2] = 22.0
                s[0] = s[0].replace("Deep ", "").replace("Long ", "Mid ")
                while math.hypot(math.sin(a) * s[2], STRIKER_Y + math.cos(a) * s[2]) > CIRCLE_R - 0.5:
                    s[2] -= 1.0
    out = []
    keep_y = STRIKER_Y - (1.6 if spin else 9.5)
    k = players[keeper]
    out.append(Fielder("Keeper", 0.45, keep_y, 5.4, k["field"], "keeper", keeper, 0.20))
    b = players[bowler_index]
    out.append(Fielder("Bowler", -0.8, BOWLER_Y - 2.5, 5.6, b["field"], "bowler", bowler_index, 0.45))
    for (nm, ang, dist), i in zip(spec, others):
        a = math.radians(ang)
        p = players[i]
        out.append(Fielder(nm, math.sin(a) * dist, STRIKER_Y + math.cos(a) * dist,
                           5.0 + p["field"] / 60.0, p["field"], "field", i, 0.45))
    return out


class Outcome:
    """Everything the scorebook needs to know about one delivery."""

    def __init__(self):
        self.runs_bat = 0
        self.runs_extra = 0
        self.extra = None           # wide, noball, bye, legbye
        self.boundary = 0
        self.wicket = None          # bowled, lbw, caught, run out, stumped
        self.fielder = None         # player index in the bowling side
        self.out_striker = True
        self.crossed = False
        self.ran = 0
        self.shot = ""
        self.timing = ""
        self.contact = ""
        self.note = ""
        self.direction = None       # landing point, for the wagon wheel


class LiveBall:
    """The ball after it reaches the batter: flight, fielding, running, wickets."""

    def __init__(self, d, c, fielders, batter, partner, cond, rng, free_hit=False,
                 fielding_skill=1.0, auto_run=True, manual_field=False, nets=False):
        self.d, self.c, self.fielders = d, c, fielders
        self.batter, self.partner = batter, partner
        self.cond, self.rng = cond, rng
        self.free_hit = free_hit
        self.fielding_skill = fielding_skill
        self.auto_run = auto_run
        self.manual_field = manual_field
        self.nets = nets
        self.t = 0.0
        self.done = False
        self.events = []            # consumed by the presentation layer
        self.o = Outcome()
        self.o.shot, self.o.timing, self.o.contact = c.shot, c.timing, c.result
        if d.no_ball:
            self.o.extra = "noball"
        self.holder = None
        self.throwing = None        # [t_left, total, from, to, end]
        self.bounced = False
        self.was_hit = c.vel is not None
        self.target = None          # (fielder, time)
        self.running = 0            # 0 idle, 1 forward, -1 turning back
        self.progress = 0.0         # of the current run
        self.completed = 0
        self.run_time = RUN_LEN / (5.9 + (batter["bat"] % 17) / 20.0)
        self.run_cool = 0.45
        self.extra_call = False
        self.hold_timer = 0.0
        self.drops = 0
        self.manual_move = (0.0, 0.0)
        self.pure_manual = False
        self.manual_throw = None
        self.x, self.y, self.z = d.pos(d.t_contact)
        self.vx = self.vy = self.vz = 0.0
        if self.was_hit:
            self.x, self.y, self.z = c.pos
            self.vx, self.vy, self.vz = c.vel
            self.events.append(("bat", c.quality))
            self._plan()
        else:
            self._no_contact()

    # -- the ball beat the bat ---------------------------------------------------
    def _no_contact(self):
        d, c, o, rng = self.d, self.c, self.o, self.rng
        legal_kill = not (d.no_ball or self.free_hit)
        x, _, z = d.pos(d.t_contact)
        body = STANCE_X
        on_body = (body - 0.22 <= x <= body + 0.27 and z < 1.75) or (body <= x <= 0.07 and z < 0.62
                                                                and rng.random() < 0.6)
        if on_body:
            self.events.append(("pad", 0))
            pitched_leg = d.bx < -(STUMP_HALF + 0.02) and d.length > 1.0
            in_line = abs(x) <= STUMP_HALF + 0.05 or not c.offered
            if d.hits_stumps() and not pitched_leg and in_line and z < 0.95 and legal_kill:
                self.events.append(("appeal", 0))
                if rng.random() < 0.88:
                    self._finish_wicket("lbw")
                    return
                o.note = "Appeal turned down"
            elif z < 0.9 and abs(x) < 0.3:
                self.events.append(("appeal", 0))
                o.note = "Not out - " + ("pitched outside leg" if pitched_leg else "missing or outside the line")
            if c.offered and not d.no_ball and rng.random() < 0.28:
                o.extra = "legbye"
                o.runs_extra = 1
                o.ran = 1
                o.crossed = True
            self._end()
            return
        if d.hits_stumps():
            self.events.append(("stumps", x))
            if legal_kill:
                self._finish_wicket("bowled")
            else:
                o.note = "Bowled - but it does not count"
                self._end()
            return
        keeper = self.fielders[0] if self.fielders and self.fielders[0].role == "keeper" else None
        wide = d.wide() and not c.offered or (d.wide() and c.result == "miss")
        if wide and not d.no_ball:
            o.extra = "wide"
        if c.advanced and keeper and not d.wide() and not (d.no_ball or self.free_hit):
            if rng.random() < 0.55 * (0.5 + keeper.skill / 200.0):
                self.events.append(("stumps", 0.0))
                o.fielder = keeper.index
                self._finish_wicket("stumped")
                return
        # does the keeper take it cleanly?
        miss_p = 0.012 + max(0.0, abs(x) - 0.55) * 0.09
        if keeper and not self.nets and rng.random() < miss_p:
            four = rng.random() < 0.18
            runs = 4 if four else rng.choice([1, 1, 1, 2])
            o.runs_extra = runs
            if not four:
                o.ran = runs
                o.crossed = runs % 2 == 1
            else:
                o.boundary = 4
            if o.extra is None:
                o.extra = "bye"
            self.events.append(("byes", runs))
        else:
            self.events.append(("keeper", 0))
        self._end()

    def _finish_wicket(self, how):
        self.o.wicket = how
        self.events.append(("wicket", how))
        self._end()

    def _end(self):
        o = self.o
        if o.extra == "wide":
            o.runs_extra += 1
        elif o.extra == "noball":
            o.runs_extra += 1
        self.done = True

    # -- flight ------------------------------------------------------------------
    def _step_ball(self, st, dt):
        """Advance a ball state [x,y,z,vx,vy,vz,bounced] by dt."""
        x, y, z, vx, vy, vz, bounced = st
        wx, wy = self.cond.weather["wind"]
        if z > BALL_R + 0.004 or vz > 0.05:
            sp = math.sqrt(vx * vx + vy * vy + vz * vz)
            k = DRAG * sp
            air = 0.03 if z > 3 else 0.0
            vx += (-k * vx + wx * air) * dt
            vy += (-k * vy + wy * air) * dt
            vz += (-G - k * vz) * dt
            x += vx * dt
            y += vy * dt
            z += vz * dt
            if z <= BALL_R and vz < 0:
                z = BALL_R
                bounced = True
                if -vz > 1.4:
                    vz = -vz * 0.42
                    vx *= 0.80
                    vy *= 0.80
                else:
                    vz = 0.0
        else:
            z, vz = BALL_R, 0.0
            bounced = True
            sp = math.hypot(vx, vy)
            if sp > 0.01:
                dec = (2.3 + 0.055 * sp) * self.cond.weather["roll"]
                ns = max(0.0, sp - dec * dt)
                vx *= ns / sp
                vy *= ns / sp
                x += vx * dt
                y += vy * dt
            else:
                vx = vy = 0.0
        return [x, y, z, vx, vy, vz, bounced]

    def predict(self, dt=0.05, horizon=9.0):
        st = [self.x, self.y, self.z, self.vx, self.vy, self.vz, self.bounced]
        out = []
        t = 0.0
        R = self.cond.radius
        while t < horizon:
            st = self._step_ball(st, dt)
            t += dt
            out.append((t, st[0], st[1], st[2], st[6]))
            if math.hypot(st[0], st[1]) >= R:
                break
            if st[6] and abs(st[3]) < 0.05 and abs(st[4]) < 0.05 and st[2] <= BALL_R + 0.01:
                break
        return out

    def _plan(self):
        """Pick the fielder who can reach the ball first."""
        path = self.predict()
        best, bt, bp = None, 1e9, None
        for f in self.fielders:
            for (t, x, y, z, b) in path:
                if t >= bt:
                    break
                if z > 2.5:
                    continue
                need = math.hypot(x - f.x, y - f.y) - 1.1
                if need <= f.speed * max(0.0, t - f.react):
                    best, bt, bp = f, t, (x, y)
                    break
        if best is None and self.fielders:
            x, y = path[-1][1], path[-1][2]
            R = self.cond.radius - 0.8
            r = math.hypot(x, y)
            if r > R:
                x, y = x * R / r, y * R / r
            def eta(f):
                return max(path[-1][0], f.react + max(0.0, math.hypot(x - f.x, y - f.y) - 1.1) / f.speed)
            best = min(self.fielders, key=eta)
            bt = eta(best)
            bp = (x, y)
        if best:
            self.target = (best, self.t + bt)
            best.tx, best.ty = bp
            # a second man backs up
            rest = [f for f in self.fielders if f is not best and f.role == "field"]
            if rest:
                end = path[-1]
                m = min(rest, key=lambda f: math.hypot(end[1] - f.x, end[2] - f.y))
                m.tx, m.ty = end[1], end[2]
            for f in self.fielders:
                if f.role == "keeper" and f is not best:
                    f.tx, f.ty = 0.3, STRIKER_Y - 0.6
                elif f.role == "bowler" and f is not best:
                    f.tx, f.ty = -0.5, BOWLER_Y + 0.6

    # -- running between wickets ---------------------------------------------
    def return_estimate(self):
        """Seconds until the fielding side could break a wicket."""
        if self.throwing:
            return self.throwing[0]
        if self.holder:
            f = self.holder
            d = min(math.hypot(f.x, f.y - STRIKER_Y), math.hypot(f.x, f.y - BOWLER_Y))
            return 0.3 + d / 27.0
        if not self.target:
            return 9.0
        f, when = self.target
        d = min(math.hypot(f.tx, f.ty - STRIKER_Y), math.hypot(f.tx, f.ty - BOWLER_Y))
        return max(0.0, when - self.t) + 0.45 + d / 27.0

    def call_run(self):
        if self.done or not self.was_hit:
            return
        if self.running == 0:
            self.running = 1
            self.progress = 0.0
        else:
            self.extra_call = True

    def turn_back(self):
        if self.running == 1 and self.progress < 0.55:
            self.running = -1
            self.extra_call = False

    def _step_running(self, dt):
        if self.running == 0:
            self.run_cool -= dt
            if self.auto_run and self.run_cool <= 0 and not self.throwing and self.holder is None:
                margin = -0.28 if self.completed == 0 else 0.15
                if self.return_estimate() > self.run_time + margin:
                    self.running = 1
                    self.progress = 0.0
            return
        self.progress += self.running * dt / self.run_time
        if self.running == 1 and self.progress >= 1.0:
            self.completed += 1
            self.events.append(("run", self.completed))
            self.progress = 0.0
            self.running = 0
            self.run_cool = 0.22
            if self.extra_call:
                self.extra_call = False
                self.running = 1
        elif self.running == -1 and self.progress <= 0.0:
            self.progress = 0.0
            self.running = 0
            self.run_cool = 99.0

    def runner_positions(self):
        """y coordinates of (striker, non-striker) while running."""
        a, b = STRIKER_Y + CREASE - 0.3, BOWLER_Y - CREASE + 0.3
        p = clamp(self.progress, 0, 1)
        s, n = (a, b) if self.completed % 2 == 0 else (b, a)
        s2 = s + (n - s) * p
        n2 = n + (s - n) * p
        return s2, n2

    # -- main step ---------------------------------------------------------------
    def step(self, dt):
        if self.done:
            return
        self.t += dt
        self._step_running(dt)
        self._step_fielders(dt)
        if self.throwing:
            self._step_throw(dt)
        elif self.holder is None:
            self._step_loose(dt)
        else:
            self._step_held(dt)
        if not self.done and self.t > (3.0 if self.nets else 25.0):
            self._close()

    def _step_fielders(self, dt):
        for f in self.fielders:
            manual = self.manual_field and self.target and f is self.target[0] and self.holder is None \
                and not self.throwing
            if manual:
                mx, my = self.manual_move
                m = math.hypot(mx, my)
                if m > 0.1:
                    f.x += mx / m * f.speed * dt
                    f.y += my / m * f.speed * dt
                    f.anim = "run"
                    f.face = math.atan2(mx, my)
                    continue
                if self.t < 1.0 or self.pure_manual:
                    continue
            if f is self.holder:
                f.anim = "hold"
                continue
            if self.t < f.react:
                continue
            dx, dy = f.tx - f.x, f.ty - f.y
            d = math.hypot(dx, dy)
            sp = f.speed * (0.7 if manual else 1.0)
            if d > 0.25:
                stp = min(d, sp * dt)
                f.x += dx / d * stp
                f.y += dy / d * stp
                f.anim = "run"
                f.face = math.atan2(dx, dy)
            elif f.anim == "run":
                f.anim = "idle"

    def _step_loose(self, dt):
        n = max(1, int(dt / 0.012))
        was_bounced = self.bounced
        for _ in range(n):
            st = self._step_ball([self.x, self.y, self.z, self.vx, self.vy, self.vz, self.bounced], dt / n)
            self.x, self.y, self.z, self.vx, self.vy, self.vz, self.bounced = st
            if self.nets and (abs(self.x) > 4.6 or self.y > 13.5 or self.y < -15.5 or self.z > 4.2):
                self.x = max(-4.6, min(4.6, self.x))
                self.y = max(-15.5, min(13.5, self.y))
                self.z = min(4.2, self.z)
                if self.o.direction is None:
                    self.o.direction = (self.x, self.y)
                    self.events.append(("net", 0))
                self.vx = self.vy = 0.0
                self.vz = min(0.0, self.vz)
                if self.bounced or self.t > 2.2:
                    self._close()
                    return
            R = self.cond.radius
            if math.hypot(self.x, self.y) >= R:
                six = not self.bounced
                self.o.boundary = 6 if six else 4
                self.events.append(("boundary", self.o.boundary))
                self.o.direction = (self.x, self.y)
                self._close()
                return
        if self.bounced and not was_bounced:
            self.events.append(("bounce", 0))
        if self.target and self.t > self.target[1]:
            chaser = self.target[0]              # keep after a ball that ran on
            chaser.tx, chaser.ty = self.x, self.y
        cands = [self.target[0]] if self.target else []
        cands += [f for f in self.fielders if f not in cands]
        for f in cands:
            if self.t < f.react * 0.6:
                continue
            dist = math.hypot(self.x - f.x, self.y - f.y)
            if dist > 1.55 or self.z > 2.6:
                continue
            speed = math.sqrt(self.vx ** 2 + self.vy ** 2 + self.vz ** 2)
            if not self.bounced and self.was_hit:
                if self._try_catch(f, dist, speed):
                    return
            else:
                if speed > 17 and self.rng.random() > 0.55 + f.skill / 230.0:
                    self.vx *= 0.45
                    self.vy *= 0.45
                    self.events.append(("misfield", 0))
                    f.react = self.t + 0.45
                    self._plan()
                    return
                self._collect(f)
                return

    def _try_catch(self, f, dist, speed):
        reaction = clamp((self.t - 0.25) / 1.1, 0.0, 1.0)     # sharp chances are harder
        p = 0.60 + f.skill / 260.0 + reaction * 0.18 - max(0.0, speed - 20) * 0.010 \
            - max(0.0, dist - 0.8) * 0.16 - (0.08 if self.z < 0.35 else 0.0)
        if f.role == "keeper":
            p += 0.10
        p *= self.fielding_skill
        if self.manual_field:
            p += 0.08
        if self.rng.random() < clamp(p, 0.08, 0.97):
            self.o.direction = (self.x, self.y)
            self.holder = f
            f.anim = "catch"
            if self.d.no_ball or self.free_hit:
                self.o.note = "Caught off a %s - not out" % ("no-ball" if self.d.no_ball else "free hit")
                self.bounced = True
                self.hold_timer = 0.0
                return True
            self.o.fielder = f.index
            self.running = 0
            self.completed = 0
            self.events.append(("catch", f.index))
            self.o.ran = 0
            self.o.wicket = "caught"
            self.events.append(("wicket", "caught"))
            self.vx = self.vy = self.vz = 0.0
            self._end()
            return True
        if self.drops == 0:
            self.events.append(("drop", f.index))
            self.o.note = "Dropped by %s!" % f.name
        self.drops += 1
        self.vx *= 0.3
        self.vy *= 0.3
        self.vz = 1.0
        self.bounced = False
        f.react = self.t + 0.55
        self.fielding_skill *= 0.5
        self._plan()
        return True

    def _collect(self, f):
        self.holder = f
        self.hold_timer = 0.0
        f.anim = "pickup"
        self.vx = self.vy = self.vz = 0.0
        if self.o.direction is None:
            self.o.direction = (self.x, self.y)
        self.events.append(("field", f.index))

    def _step_held(self, dt):
        f = self.holder
        self.x, self.y, self.z = f.x, f.y, 1.2
        self.hold_timer += dt
        if self.hold_timer < 0.55:
            return
        end = "striker"
        if self.running != 0:                       # a batter is headed to each end: take the nearer
            if math.hypot(f.x, f.y - BOWLER_Y) < math.hypot(f.x, f.y - STRIKER_Y):
                end = "bowler"
        if self.manual_field and self.manual_throw is None and self.hold_timer < 2.2 and f.role == "field":
            return
        if self.manual_throw:
            end = self.manual_throw
        ty = STRIKER_Y if end == "striker" else BOWLER_Y
        dist = math.hypot(f.x, f.y - ty)
        if dist < 2.0:
            self._wicket_attempt(end, direct=True)
            return
        total = 0.12 + dist / (23.0 + f.skill / 14.0)
        self.throwing = [total, total, (f.x, f.y, 1.7), (0.0, ty, 0.6), end]
        f.anim = "throw"
        f.face = math.atan2(-f.x, ty - f.y)
        self.holder = None
        self.events.append(("throw", f.index))

    def _step_throw(self, dt):
        th = self.throwing
        th[0] -= dt
        k = clamp(1 - th[0] / th[1], 0, 1)
        a, b = th[2], th[3]
        arc = math.sin(math.pi * k) * min(5.0, th[1] * 2.6)
        self.x = a[0] + (b[0] - a[0]) * k
        self.y = a[1] + (b[1] - a[1]) * k
        self.z = a[2] + (b[2] - a[2]) * k + arc
        if th[0] <= 0:
            self.throwing = None
            self._wicket_attempt(th[4], direct=False)

    def _wicket_attempt(self, end, direct):
        """The ball has reached an end: run out if a batter is short of ground."""
        if self.running != 0:
            left = (1 - self.progress) if self.running == 1 else self.progress
            metres = left * (RUN_LEN - 1.6)
            if metres > 0.45:
                p = 0.92 if metres > 1.6 else 0.62
                if direct:
                    p *= 0.9
                if self.rng.random() < p * (0.55 + 0.45 * self.fielding_skill) and not self.nets:
                    # which batter was running to this end?
                    toward = self.completed % 2          # 0: striker moving to bowler's end
                    if self.running == -1:
                        toward ^= 1
                    striker_heads_bowler = toward == 0
                    self.o.out_striker = (end == "bowler") == striker_heads_bowler
                    keep = self.holder or (self.fielders[0] if self.fielders else None)
                    self.o.fielder = keep.index if keep else None
                    self.o.wicket = "run out"
                    self.events.append(("stumps_run", end))
                    self.events.append(("wicket", "run out"))
                    self._close()
                    return
                self.o.note = self.o.note or "Close call!"
        if self.running != 0:
            # let the batters finish; the ball stays at this end
            self.holder = self._receiver(end)
            self.hold_timer = -max(0.0, (1 - self.progress) * self.run_time)
            self.x, self.y = 0.0, STRIKER_Y if end == "striker" else BOWLER_Y
            self.progress_end()
        self._close()

    def progress_end(self):
        if self.running == 1:
            self.completed += 1
        self.running = 0
        self.progress = 0.0

    def _receiver(self, end):
        role = "keeper" if end == "striker" else "bowler"
        return next((f for f in self.fielders if f.role == role), None)

    def _close(self):
        o = self.o
        if o.boundary:
            if self.was_hit:
                o.runs_bat = o.boundary
            o.ran = 0
            o.crossed = False
        else:
            o.ran = self.completed
            o.runs_bat = self.completed
            crossed = self.completed % 2 == 1
            if o.wicket == "run out" and self.running != 0 and self.progress > 0.5:
                crossed = not crossed
            o.crossed = crossed
        if o.direction is None:
            o.direction = (self.x, self.y)
        self.running = 0
        self._end()

    def run_to_completion(self, dt=1.0 / 30):
        guard = 0
        while not self.done and guard < 2000:
            self.step(dt)
            guard += 1
        return self.o


# ------------------------------------------------------------------------------ match

class Innings:
    def __init__(self, bat_team, bowl_team, bat_i, bowl_i, overs, target=None, max_wickets=10):
        self.team, self.opp = bat_team, bowl_team
        self.bat_i, self.bowl_i = bat_i, bowl_i
        self.overs = overs
        self.target = target
        self.max_wickets = max_wickets
        self.runs = 0
        self.wickets = 0
        self.balls = 0
        self.extras = {"wide": 0, "noball": 0, "bye": 0, "legbye": 0}
        self.bat = [{"runs": 0, "balls": 0, "4": 0, "6": 0, "out": None, "in": False} for _ in bat_team["players"]]
        self.bowl = [{"balls": 0, "runs": 0, "wickets": 0, "maidens": 0, "wides": 0, "noballs": 0}
                     for _ in bowl_team["players"]]
        self.striker, self.non_striker, self.next_in = 0, 1, 2
        self.bat[0]["in"] = self.bat[1]["in"] = True
        self.bowler = None
        self.last_bowler = None
        self.this_over = []
        self.over_conceded = 0
        self.fow = []
        self.free_hit = False
        self.wagon = []
        self.over_runs = []
        self.partnership = [0, 0]

    @property
    def quota(self):
        return int(math.ceil(self.overs / 5.0))

    def overs_text(self):
        return "%d.%d" % (self.balls // 6, self.balls % 6)

    def run_rate(self):
        return self.runs * 6.0 / self.balls if self.balls else 0.0

    def required_rate(self):
        left = self.overs * 6 - self.balls
        if self.target is None or left <= 0:
            return 0.0
        return max(0, self.target - self.runs) * 6.0 / left

    def powerplay(self):
        pp = {2: 1, 5: 2, 10: 3, 20: 6, 50: 10}.get(self.overs, max(1, self.overs // 4))
        return self.balls < pp * 6

    def complete(self):
        return (self.wickets >= self.max_wickets or self.balls >= self.overs * 6
                or (self.target is not None and self.runs >= self.target))

    def available_bowlers(self):
        ps = self.opp["players"]
        cands = [i for i, p in enumerate(ps) if p["style"] != "-"
                 and self.bowl[i]["balls"] < self.quota * 6 and i != self.last_bowler]
        if not cands:
            cands = [i for i, p in enumerate(ps) if i != self.last_bowler
                     and self.bowl[i]["balls"] < self.quota * 6 and p["role"] != "WK"]
        if not cands:
            cands = [i for i in range(len(ps)) if i != self.last_bowler]
        return cands

    def pick_bowler(self, rng):
        ps = self.opp["players"]
        over = self.balls // 6
        def score(i):
            p = ps[i]
            s = p["bowl"] + rng.uniform(-7, 7)
            pace = p["style"] in PACE
            if self.powerplay() and pace:
                s += 8
            if over >= self.overs * 0.8:
                s += 10 if pace else -4
            if not self.powerplay() and over < self.overs * 0.8 and not pace:
                s += 7
            s -= self.bowl[i]["balls"] / 6.0 * (20.0 / max(2, self.overs))
            return s
        return max(self.available_bowlers(), key=score)

    def apply(self, o):
        """Record a delivery according to the laws of the game."""
        b = self.bat[self.striker]
        bw = self.bowl[self.bowler]
        legal = o.extra not in ("wide", "noball")
        total = o.runs_bat + o.runs_extra
        self.runs += total
        self.partnership[0] += total
        if o.extra != "wide":
            b["balls"] += 1
            self.partnership[1] += 1
        if o.extra in (None, "noball"):
            b["runs"] += o.runs_bat
            if o.boundary == 4 and o.runs_bat == 4:
                b["4"] += 1
            if o.boundary == 6:
                b["6"] += 1
            if o.runs_bat and o.direction:
                self.wagon.append((self.striker, o.direction, o.runs_bat))
        if o.extra == "noball":
            self.extras["noball"] += 1
            self.extras["bye"] += max(0, o.runs_extra - 1)
            bw["noballs"] += 1
        elif o.extra:
            self.extras[o.extra] += o.runs_extra
        conceded = o.runs_bat
        if o.extra in ("wide", "noball"):
            conceded += o.runs_extra if o.extra == "wide" else 1
        if o.extra == "wide":
            bw["wides"] += 1
        bw["runs"] += conceded
        self.over_conceded += conceded
        if legal:
            self.balls += 1
            bw["balls"] += 1

        tag = str(total)
        if o.extra == "wide":
            tag = ("%d" % total if total > 1 else "") + "wd"
        elif o.extra == "noball":
            tag = ("%d" % total if total > 1 else "") + "nb"
        elif o.extra == "bye":
            tag = "%db" % total
        elif o.extra == "legbye":
            tag = "%dlb" % total
        elif total == 0:
            tag = "."
        if o.wicket:
            tag = "W" if total == 0 else "W+%d" % total
        self.this_over.append(tag)

        self.free_hit = o.extra == "noball" or (self.free_hit and o.extra == "wide")

        striker, non = self.striker, self.non_striker
        if o.crossed:
            striker, non = non, striker
        if o.wicket:
            out_idx = self.striker if (o.wicket != "run out" or o.out_striker) else self.non_striker
            names = self.opp["players"]
            bn = names[self.bowler]["name"]
            fn = names[o.fielder]["name"] if o.fielder is not None else ""
            how = {"bowled": "b " + bn, "lbw": "lbw b " + bn,
                   "caught": ("c & b " + bn) if o.fielder == self.bowler else "c %s b %s" % (fn, bn),
                   "stumped": "st %s b %s" % (fn, bn), "run out": "run out (%s)" % fn}[o.wicket]
            self.bat[out_idx]["out"] = how
            self.bat[out_idx]["in"] = False
            self.wickets += 1
            if o.wicket != "run out":
                bw["wickets"] += 1
            self.fow.append((self.runs, self.wickets, self.team["players"][out_idx]["name"], self.overs_text()))
            self.partnership = [0, 0]
            if self.wickets < self.max_wickets and self.next_in < len(self.team["players"]):
                new = self.next_in
                self.next_in += 1
                self.bat[new]["in"] = True
                if o.wicket != "run out":
                    striker, non = new, self.non_striker     # new batter takes strike
                else:
                    if striker == out_idx:
                        striker = new
                    else:
                        non = new
        self.striker, self.non_striker = striker, non

        if legal and self.balls % 6 == 0:
            if self.over_conceded == 0:
                bw["maidens"] += 1
            self.over_runs.append(self.over_conceded)
            self.over_conceded = 0
            self.striker, self.non_striker = self.non_striker, self.striker
            self.last_bowler = self.bowler
            self.bowler = None
            self.this_over = []


class Match:
    def __init__(self, team_a, team_b, overs, cond, rng=None, knockout=False, super_over=False):
        self.teams = [team_a, team_b]
        self.overs = overs
        self.cond = cond
        self.rng = rng or random.Random()
        self.knockout = knockout
        self.super_over = super_over
        self.innings = []
        self.result = None
        self.winner = None          # 0, 1 or None for a tie
        self.toss_winner = 0
        self.decision = "bat"

    def toss(self, call, caller=0):
        coin = self.rng.choice(["Heads", "Tails"])
        self.toss_winner = caller if coin == call else 1 - caller
        return coin

    def start(self, bat_first):
        self.innings = [Innings(self.teams[bat_first], self.teams[1 - bat_first], bat_first, 1 - bat_first,
                                self.overs, max_wickets=2 if self.super_over else 10)]

    @property
    def inn(self):
        return self.innings[-1]

    def advance(self):
        """Call after every ball. Returns 'ball', 'innings' or 'match'."""
        if not self.inn.complete():
            return "ball"
        if len(self.innings) == 1:
            first = self.inn
            self.innings.append(Innings(first.opp, first.team, first.bowl_i, first.bat_i, self.overs,
                                        target=first.runs + 1, max_wickets=first.max_wickets))
            return "innings"
        self._decide()
        return "match"

    def _decide(self):
        a, b = self.innings
        if b.runs >= b.target:
            self.winner = b.bat_i
            left = b.max_wickets - b.wickets
            self.result = "%s won by %d wicket%s" % (b.team["name"], left, "" if left == 1 else "s")
        elif b.runs < a.runs:
            self.winner = a.bat_i
            m = a.runs - b.runs
            self.result = "%s won by %d run%s" % (a.team["name"], m, "" if m == 1 else "s")
        else:
            self.winner = None
            self.result = "Match tied"

    def player_of_match(self):
        score = {}
        for inn in self.innings:
            for i, s in enumerate(inn.bat):
                k = (inn.bat_i, i)
                score[k] = score.get(k, 0) + s["runs"] + s["6"] * 2 + s["4"]
            for i, s in enumerate(inn.bowl):
                k = (inn.bowl_i, i)
                if s["balls"]:
                    score[k] = score.get(k, 0) + s["wickets"] * 24 + max(0, s["balls"] * 1.2 - s["runs"]) * 0.8
        if self.winner is not None:
            for k in score:
                if k[0] == self.winner:
                    score[k] *= 1.3
        t, i = max(score, key=score.get)
        return self.teams[t]["players"][i]["name"]


# --------------------------------------------------------------------------------- AI

def ai_delivery_plan(bowler, inn, cond, rng):
    """Choose a delivery type and intended pitching point."""
    style = bowler["style"]
    death = inn is not None and inn.balls >= inn.overs * 6 * 0.8
    if style in PACE:
        weights = [38, 17, 14, 9, 7, 8, 7]
        if death:
            weights = [20, 10, 8, 8, 24, 9, 21]
        dtype = rng.choices(PACE_TYPES, weights)[0]
        length = rng.uniform(4.6, 7.6)
    else:
        types = delivery_types(style)
        dtype = rng.choices(types, [45, 20, 14, 11, 10])[0]
        length = rng.uniform(3.6, 6.4)
    tx = rng.uniform(-0.12, 0.34)
    if dtype == "Yorker":
        length, tx = rng.uniform(1.0, 2.0), rng.uniform(-0.1, 0.2)
    elif dtype == "Bouncer":
        length, tx = rng.uniform(8.8, 10.2), rng.uniform(-0.25, 0.15)
    elif dtype == "Outswinger":
        tx = rng.uniform(-0.12, 0.12)
    elif dtype == "Inswinger":
        tx = rng.uniform(0.15, 0.45)
    elif style not in PACE:
        sign = {"OB": -1, "SLA": 1, "LB": 1, "CW": -1}.get(style, -1)
        if dtype in ("Doosra", "Googly"):
            sign = -sign
        tx = rng.uniform(0.0, 0.2) - sign * 0.22
    return dtype, tx, length


def execute_delivery(bowler, dtype, tx, length, cond, rng, error=1.0, mirror=1, no_ball=None):
    """Apply human or AI inaccuracy to an intended delivery."""
    wild = (100 - bowler["bowl"]) / 100.0
    sx = (0.055 + 0.16 * wild) * error
    sl = (0.30 + 0.95 * wild) * error
    tx2 = tx * 1.0 + rng.gauss(0, sx)
    ln = clamp(length + rng.gauss(0, sl), 0.4, 11.0)
    if rng.random() < 0.012 * error:
        tx2 += rng.choice([-1, 1]) * rng.uniform(0.6, 1.1)        # loses the line
    if no_ball is None:
        no_ball = rng.random() < (0.008 if bowler["style"] in PACE else 0.002)
    return Delivery(bowler, dtype, tx2, ln, cond, rng=rng, no_ball=no_ball, mirror=mirror)


def ai_aggression(inn, free_hit=False):
    """0 (block) to 1 (slog) from the match situation."""
    if inn is None:
        return 0.55
    overs = inn.overs
    a = {2: 0.86, 5: 0.74, 10: 0.62, 20: 0.47, 50: 0.36}.get(overs, 0.5)
    progress = inn.balls / float(overs * 6)
    a += 0.22 * max(0.0, progress - 0.65) / 0.35
    if inn.target is not None:
        rr = inn.required_rate()
        par = 5.5 if overs >= 40 else 8.5 if overs >= 15 else 10.0
        a += clamp((rr - par) * 0.055, -0.18, 0.35)
    if inn.wickets >= 7:
        a -= 0.14
    if inn.bat[inn.striker]["balls"] < 6:
        a -= 0.08
    if free_hit:
        a += 0.4
    return clamp(a, 0.08, 1.0)


def ai_shot(d, batter, cond, rng, aggression, fielders=None, sigma=None):
    """The computer batter reads the ball, picks a gap and tries to time it."""
    bx, _, bz = d.pos(d.t_contact)
    tail = batter["bat"] < 55
    aggr = clamp(aggression + (batter["bat"] - 72) / 250.0, 0.05, 1.0)
    if (bx > 0.6 or bx < -0.65) and rng.random() < 0.72 - aggr * 0.4:
        return ShotInput("leave")
    if bx > 0.3 and not d.hits_stumps() and aggr < 0.4 and rng.random() < 0.35:
        return ShotInput("leave")
    lc = d.length_class()
    threat = d.hits_stumps() or lc == "yorker"
    r = rng.random()
    if r > aggr + 0.34 and threat:
        kind = "defend"
    elif r > aggr + 0.55:
        kind = "defend"
    elif rng.random() < max(0.0, aggr - 0.34) * 0.72 and not (lc == "yorker"):
        kind = "loft"
    else:
        kind = "ground"
    if kind == "ground" and d.style not in PACE and lc in ("full", "good") and rng.random() < 0.09:
        kind = "reverse" if rng.random() < 0.15 else "sweep"

    if lc in ("short", "bouncer"):
        options = [95, -75, -110, -140] if bx < 0.3 else [95, 125, -75]
    elif lc in ("yorker", "full", "full toss"):
        options = [0, 22, -22, 50] if bx > -0.15 else [-22, -55, 0]
    else:
        options = [0, 25, 55, 92, -25] if bx > 0.0 else [-25, -60, -100, 0, -145]
    if bx > 0.4:
        options = [50, 75, 95, 125]
    if fielders and rng.random() < 0.7:
        def crowd(a):
            ar = math.radians(a)
            px, py = math.sin(ar) * 40, STRIKER_Y + math.cos(ar) * 40
            return sum(1.0 / (1.0 + ((f.x - px) ** 2 + (f.y - py) ** 2) / 120.0)
                       for f in fielders if f.role == "field") + rng.random() * 0.25
        aim = min(options, key=crowd)
    else:
        aim = rng.choice(options)
    foot = auto_foot(d)
    if rng.random() < (0.18 if tail else 0.06):
        foot = "back" if foot == "front" else "front"
    sg = sigma if sigma is not None else cond.diff["ai_sigma"]
    sg *= 1.0 + (75 - batter["bat"]) / 70.0
    sg *= clamp(0.55 + 0.85 * aggr, 0.72, 1.12)          # careful batters middle it more
    sg = max(0.018, sg * (1.0 + max(0.0, aggr - 0.6) * 0.35))
    press = d.t_contact - SWING_LEAD + rng.gauss(0, sg)
    aggressive = aggr > 0.62 and kind != "defend" and rng.random() < aggr - 0.35
    return ShotInput(kind, aim, foot, aggressive, press)


def choose_field(inn, rng):
    a = ai_aggression(inn)
    if inn.powerplay():
        return "Attacking" if inn.wickets < 2 and inn.overs >= 10 else "Balanced"
    if inn.overs >= 40 and inn.wickets < 3 and inn.balls < inn.overs * 4:
        return "Balanced"
    return "Defensive" if a > 0.55 else "Balanced"


def simulate_ball(match):
    """Play one delivery with computer control on both sides."""
    inn, cond, rng = match.inn, match.cond, match.rng
    if inn.bowler is None:
        inn.bowler = inn.pick_bowler(rng)
    bowler = inn.opp["players"][inn.bowler]
    batter = inn.team["players"][inn.striker]
    mirror = 1 if batter["hand"] == "R" else -1
    fielders = build_fielders(inn.opp, inn.bowler, choose_field(inn, rng), inn.powerplay(),
                              bowler["style"] not in PACE)
    dtype, tx, length = ai_delivery_plan(bowler, inn, cond, rng)
    d = execute_delivery(bowler, dtype, tx, length, cond, rng, error=cond.diff["ai_acc"], mirror=mirror)
    shot = ai_shot(d, batter, cond, rng, ai_aggression(inn, inn.free_hit), fielders)
    c = resolve_shot(d, batter, shot, cond, rng, window=0.092)
    live = LiveBall(d, c, fielders, batter, inn.team["players"][inn.non_striker], cond, rng,
                    free_hit=inn.free_hit, fielding_skill=cond.diff["ai_field"])
    o = live.run_to_completion()
    inn.apply(o)
    return o


def simulate_match(match, bat_first=None):
    if not match.innings:
        match.start(match.rng.randint(0, 1) if bat_first is None else bat_first)
    while True:
        simulate_ball(match)
        if match.advance() == "match":
            return match
''', 191)


# ============================== module: modes ==============================
_SOURCES['modes'] = (r'''"""Persistence, tournaments and career mode."""
import json
import math
import os
import random

import data
import sim


def save_dir():
    d = os.environ.get("CRICKET_SAVE_DIR")
    if not d:
        root = os.environ.get("APPDATA") or os.path.expanduser("~")
        d = os.path.join(root, "CricketLegends3D")
    try:
        os.makedirs(d, exist_ok=True)
    except OSError:
        import tempfile
        d = os.path.join(tempfile.gettempdir(), "CricketLegends3D")
        os.makedirs(d, exist_ok=True)
    return d


def load_json(name, default):
    try:
        with open(os.path.join(save_dir(), name), "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def save_json(name, obj):
    path = os.path.join(save_dir(), name)
    try:
        with open(path + ".tmp", "w", encoding="utf-8") as fh:
            json.dump(obj, fh, indent=1)
        os.replace(path + ".tmp", path)
        return True
    except OSError:
        return False


def valid_team(t):
    try:
        assert isinstance(t["name"], str) and t["name"]
        assert len(t["players"]) == 11
        assert len(t["color"]) >= 3 and len(t["trim"]) >= 3
        for p in t["players"]:
            assert p["role"] in data.ROLES and p["style"] in data.BOWL_STYLES and p["hand"] in ("R", "L")
            for k in ("bat", "bowl", "field"):
                assert 1 <= p[k] <= 99
            assert "stats" in p and p["name"]
        return True
    except (KeyError, TypeError, AssertionError):
        return False


def load_teams():
    teams = data.all_builtin()
    for t in load_json("teams.json", []):
        if not valid_team(t):
            continue
        data.ensure_bowlers(t)
        for i, b in enumerate(teams):
            if b["name"] == t["name"]:
                teams[i] = t
                break
        else:
            teams.append(t)
    return teams


def store_team(team):
    saved = [t for t in load_json("teams.json", []) if valid_team(t) and t["name"] != team["name"]]
    for p in team["players"]:
        p["stats"] = data.make_stats(p)
    data.ensure_bowlers(team)
    saved.append(team)
    return save_json("teams.json", saved)


def new_custom_team(name, rng=None):
    rng = rng or random.Random()
    first = ["Aarav", "Ben", "Carlos", "Dev", "Ethan", "Faiz", "George", "Hari", "Ivan", "Jay", "Kiran",
             "Liam", "Manoj", "Neil", "Owen", "Pranav"]
    last = ["Shenoy", "Carter", "Dsouza", "Khan", "Brooks", "Menon", "Silva", "Walsh", "Nair", "Fernandes",
            "Reid", "Kamath", "Lobo", "Hughes", "Prabhu", "Pinto"]
    roles = ["BAT", "BAT", "BAT", "BAT", "WK", "AR", "AR", "BOWL", "BOWL", "BOWL", "BOWL"]
    styles = ["-", "-", "-", "OB", "-", "RFM", "SLA", "LB", "RFM", "RF", "LF"]
    players = []
    for i in range(11):
        bat = {"BAT": 78, "WK": 74, "AR": 70, "BOWL": 25}[roles[i]] + rng.randint(-6, 8)
        bowl = 78 + rng.randint(-6, 8) if styles[i] != "-" else 20
        if roles[i] == "BAT" and styles[i] != "-":
            bowl = 45
        players.append(data.make_player("%s %s" % (rng.choice(first), last[(i * 3 + rng.randint(0, 2)) % 16]),
                                        roles[i], "L" if rng.random() < 0.25 else "R", styles[i],
                                        bat, bowl, 70 + rng.randint(-8, 12)))
    return {"name": name, "code": name[:3].upper(), "color": [0.55, 0.05, 0.55], "trim": [1.0, 0.9, 0.3],
            "players": players}


# --------------------------------------------------------------------- quick results

def quick_result(a, b, overs, rng):
    """Ratings-based result for matches the user is not involved in."""
    abat, abowl, afield = data.team_ratings(a)
    bbat, bbowl, bfield = data.team_ratings(b)
    par = {2: 24, 5: 55, 10: 100, 20: 165, 50: 275}.get(overs, overs * 7)
    sd = par * 0.14

    def score(bat, bowl, field):
        return max(int(par * 0.4), int(rng.gauss(par + (bat - bowl) * par * 0.012 - (field - 80) * par * 0.003, sd)))

    s1 = score(abat, bbowl, bfield)
    s2 = score(bbat, abowl, afield)
    balls = overs * 6
    w1, w2 = rng.randint(3, 9), rng.randint(3, 9)
    b1 = b2 = balls
    if s2 == s1:
        s2 += rng.choice([-1, 1])
    if s2 > s1:                                     # chase ends once the target is passed
        over_by = s2 - s1 - 1
        b2 = max(overs * 3, balls - rng.randint(0, max(1, balls // 8)))
        s2 = s1 + 1 + min(over_by, rng.randint(0, 5))
    return {"winner": 0 if s1 > s2 else 1, "scores": [s1, s2], "wickets": [w1, w2], "balls": [b1, b2]}


# ------------------------------------------------------------------------ tournament

TOURNAMENTS = {
    "World Cup": {"overs": 50, "teams": 10, "groups": 2, "advance": 2},
    "T20 World Cup": {"overs": 20, "teams": 10, "groups": 2, "advance": 2},
    "Champions Trophy": {"overs": 50, "teams": 8, "groups": 2, "advance": 2},
    "Asia Cup": {"overs": 20, "teams": 5, "groups": 1, "advance": 4},
    "Knockout Cup": {"overs": 20, "teams": 8, "groups": 0, "advance": 0},
}
ASIA = ["India", "Pakistan", "Sri Lanka", "Bangladesh", "Afghanistan"]


def round_robin(names):
    return [(names[i], names[j]) for i in range(len(names)) for j in range(i + 1, len(names))]


class Tournament:
    def __init__(self, state):
        self.s = state

    @classmethod
    def create(cls, kind, user_team, team_names, overs, difficulty, rng=None):
        rng = rng or random.Random()
        info = TOURNAMENTS[kind]
        if kind == "Asia Cup":
            pool = [n for n in ASIA]
        else:
            pool = [n for n in team_names if n in data.TEAM_NAMES]
        if user_team not in pool:
            if len(pool) >= info["teams"]:
                pool[rng.randrange(len(pool))] = user_team
            else:
                pool.append(user_team)
        others = [n for n in pool if n != user_team]
        rng.shuffle(others)
        entrants = [user_team] + others[:info["teams"] - 1]
        rng.shuffle(entrants)
        st = {"kind": kind, "user": user_team, "overs": overs, "difficulty": difficulty,
              "teams": entrants, "groups": [], "fixtures": [], "stage": "", "champion": None,
              "seed": rng.randrange(1 << 30), "table": {}}
        t = cls(st)
        if info["groups"]:
            n = info["groups"]
            st["groups"] = [entrants[i::n] for i in range(n)]
            st["stage"] = "Group Stage"
            games = [round_robin(g) for g in st["groups"]]
            k = 0
            while any(k < len(g) for g in games):
                for gi, g in enumerate(games):
                    if k < len(g):
                        st["fixtures"].append(t._fixture(g[k][0], g[k][1], "Group " + "AB"[gi]))
                k += 1
        else:
            st["stage"] = "Quarter-final"
            for i in range(0, 8, 2):
                st["fixtures"].append(t._fixture(entrants[i], entrants[i + 1], "Quarter-final"))
        for n in entrants:
            st["table"][n] = {"p": 0, "w": 0, "l": 0, "t": 0, "pts": 0, "rf": 0, "bf": 0, "ra": 0, "ba": 0}
        return t

    def _fixture(self, a, b, stage):
        return {"a": a, "b": b, "stage": stage, "done": False, "winner": None, "text": ""}

    def next_fixture(self):
        return next((f for f in self.s["fixtures"] if not f["done"]), None)

    def user_alive(self):
        u = self.s["user"]
        return any(not f["done"] and u in (f["a"], f["b"]) for f in self.s["fixtures"])

    def nrr(self, name):
        r = self.s["table"][name]
        a = r["rf"] * 6.0 / r["bf"] if r["bf"] else 0.0
        b = r["ra"] * 6.0 / r["ba"] if r["ba"] else 0.0
        return a - b

    def standings(self, group):
        tb = self.s["table"]
        return sorted(group, key=lambda n: (-tb[n]["pts"], -self.nrr(n), -tb[n]["w"], n))

    def record(self, fx, winner_name, scores, wickets, balls, first=None):
        """scores/wickets/balls are ordered (team a, team b)."""
        fx["done"] = True
        fx["winner"] = winner_name
        fx["text"] = "%s %d/%d  v  %s %d/%d" % (fx["a"], scores[0], wickets[0], fx["b"], scores[1], wickets[1])
        if not fx["stage"].startswith("Group"):
            self._progress()
            return
        full = self.s["overs"] * 6
        for i, name in enumerate((fx["a"], fx["b"])):
            r = self.s["table"][name]
            j = 1 - i
            r["p"] += 1
            r["rf"] += scores[i]
            r["ra"] += scores[j]
            r["bf"] += full if wickets[i] >= 10 else balls[i]
            r["ba"] += full if wickets[j] >= 10 else balls[j]
            if winner_name is None:
                r["t"] += 1
                r["pts"] += 1
            elif winner_name == name:
                r["w"] += 1
                r["pts"] += 2
            else:
                r["l"] += 1
        self._progress()

    def _progress(self):
        st = self.s
        if any(not f["done"] for f in st["fixtures"]):
            return
        stage = st["stage"]
        if stage == "Group Stage":
            info = TOURNAMENTS[st["kind"]]
            tops = [self.standings(g)[:info["advance"]] for g in st["groups"]]
            if len(tops) == 2:
                pairs = [(tops[0][0], tops[1][1]), (tops[1][0], tops[0][1])]
            else:
                pairs = [(tops[0][0], tops[0][3]), (tops[0][1], tops[0][2])]
            st["stage"] = "Semi-final"
        elif stage in ("Quarter-final", "Semi-final"):
            done = [f for f in st["fixtures"] if f["stage"] == stage]
            win = [f["winner"] for f in done]
            pairs = [(win[i], win[i + 1]) for i in range(0, len(win), 2)]
            st["stage"] = "Semi-final" if stage == "Quarter-final" else "Final"
        else:
            st["champion"] = st["fixtures"][-1]["winner"]
            st["stage"] = "Complete"
            return
        for a, b in pairs:
            st["fixtures"].append(self._fixture(a, b, st["stage"]))

    def simulate_until_user(self, teams_by_name, rng=None):
        """Simulate other fixtures until the user's next match (or the end)."""
        rng = rng or random.Random(self.s["seed"] + sum(f["done"] for f in self.s["fixtures"]))
        u = self.s["user"]
        while True:
            fx = self.next_fixture()
            if fx is None or u in (fx["a"], fx["b"]):
                return fx
            r = quick_result(teams_by_name[fx["a"]], teams_by_name[fx["b"]], self.s["overs"], rng)
            self.record(fx, (fx["a"], fx["b"])[r["winner"]], r["scores"], r["wickets"], r["balls"])


# ---------------------------------------------------------------------------- career

LEVELS = [
    {"name": "Club Cricket", "overs": 5, "difficulty": "Easy", "need": 0},
    {"name": "State (Domestic)", "overs": 5, "difficulty": "Medium", "need": 120},
    {"name": "National A", "overs": 10, "difficulty": "Medium", "need": 350},
    {"name": "International", "overs": 20, "difficulty": "Hard", "need": 750},
]
CLUBS = ["Harbour Cricket Club", "Hill Road Gymkhana", "Coastal Colts", "Old Town CC", "Railway Sports Club"]
STATES = ["Konkan Kings", "Capital Chargers", "Deccan Hawks", "Bengal Tides", "Malabar Mariners"]
A_SIDES = ["National A", "Emerging Lions", "Board President XI"]

ACHIEVEMENTS = [
    ("first_run", "Off the Mark", "Score your first run"),
    ("fifty", "Half Century", "Score 50 in an innings"),
    ("century", "Centurion", "Score 100 in an innings"),
    ("first_wicket", "Breakthrough", "Take your first wicket"),
    ("three_for", "Strike Bowler", "Take 3 wickets in a match"),
    ("sixes", "Six Machine", "Hit 10 career sixes"),
    ("catches", "Safe Hands", "Take 5 career catches"),
    ("runs500", "Run Factory", "Score 500 career runs"),
    ("wickets25", "Wicket Hunter", "Take 25 career wickets"),
    ("potm", "Match Winner", "Win Player of the Match"),
    ("domestic", "Domestic Call-up", "Earn a state contract"),
    ("national_a", "Next in Line", "Selected for National A"),
    ("international", "Cap Presented", "Make your international debut"),
]


def new_career(name, role, hand, style, country):
    base = {"BAT": (62, 30, 55), "WK": (58, 15, 66), "AR": (55, 55, 58), "BOWL": (30, 62, 55)}[role]
    if role in ("AR", "BOWL") and style == "-":
        style = "RFM"
    return {"name": name, "role": role, "hand": hand, "style": style, "country": country,
            "bat": base[0], "bowl": base[1] if style != "-" else 15, "field": base[2],
            "level": 0, "points": 3, "xp": 0, "selection": 0, "achievements": [],
            "stats": {"matches": 0, "runs": 0, "balls": 0, "outs": 0, "high": 0, "fifties": 0, "hundreds": 0,
                      "fours": 0, "sixes": 0, "wickets": 0, "balls_bowled": 0, "conceded": 0, "catches": 0,
                      "potm": 0, "wins": 0},
            "log": []}


def career_player(c):
    return data.make_player(c["name"], c["role"], c["hand"], c["style"], c["bat"], c["bowl"], c["field"])


def career_teams(c, teams_by_name, rng):
    """Return (user_team, opponent, user_batting_index) for the next career match."""
    level = c["level"]
    if level == 3:
        mine = json.loads(json.dumps(teams_by_name[c["country"]]))
        opp = json.loads(json.dumps(teams_by_name[rng.choice([n for n in data.TEAM_NAMES if n != c["country"]])]))
    else:
        names = [CLUBS, STATES, A_SIDES][level]
        a, b = rng.sample(names, 2)
        drop = [20, 12, 6][level]
        sides = []
        for nm in (a, b):
            t = new_custom_team(nm, rng)
            t["color"] = [rng.random() * 0.8, rng.random() * 0.8, rng.random() * 0.8]
            for p in t["players"]:
                p["bat"] = max(10, p["bat"] - drop)
                p["bowl"] = max(10, p["bowl"] - drop)
                p["field"] = max(30, p["field"] - drop)
                p["stats"] = data.make_stats(p)
            sides.append(t)
        mine, opp = sides
    slot = {"BAT": 2, "WK": 4, "AR": 5, "BOWL": 8}[c["role"]]
    old = mine["players"][slot]
    me = career_player(c)
    me["is_user"] = True
    if me["role"] == "WK":
        for p in mine["players"]:
            if p["role"] == "WK":
                p["role"] = "BAT"
    elif old["role"] == "WK":
        mine["players"][3]["role"] = "WK"
    mine["players"][slot] = me
    if not any(p["role"] == "WK" for p in mine["players"]):
        mine["players"][0]["role"] = "WK"
    data.ensure_bowlers(mine)
    data.ensure_bowlers(opp)
    return mine, opp, slot


def career_apply(c, perf):
    """perf: runs, balls, out, fours, sixes, wickets, bowled, conceded, catches, won, potm."""
    s = c["stats"]
    s["matches"] += 1
    s["runs"] += perf["runs"]
    s["balls"] += perf["balls"]
    s["outs"] += 1 if perf["out"] else 0
    s["high"] = max(s["high"], perf["runs"])
    s["hundreds"] += 1 if perf["runs"] >= 100 else 0
    s["fifties"] += 1 if 50 <= perf["runs"] < 100 else 0
    s["fours"] += perf["fours"]
    s["sixes"] += perf["sixes"]
    s["wickets"] += perf["wickets"]
    s["balls_bowled"] += perf["bowled"]
    s["conceded"] += perf["conceded"]
    s["catches"] += perf["catches"]
    s["potm"] += 1 if perf["potm"] else 0
    s["wins"] += 1 if perf["won"] else 0

    score = perf["runs"] + perf["fours"] + perf["sixes"] * 2 + perf["wickets"] * 25 + perf["catches"] * 10
    if perf["bowled"] >= 6 and perf["conceded"] < perf["bowled"] * 1.2:
        score += 10
    if perf["won"]:
        score += 15
    if perf["potm"]:
        score += 25
    c["selection"] += score
    c["xp"] += score + 20
    gained = 0
    while c["xp"] >= 60:
        c["xp"] -= 60
        gained += 1
    c["points"] += gained

    news = []
    ach = c["achievements"]

    def unlock(key, cond):
        if cond and key not in ach:
            ach.append(key)
            news.append("Achievement: " + next(a[1] for a in ACHIEVEMENTS if a[0] == key))

    unlock("first_run", s["runs"] > 0)
    unlock("fifty", perf["runs"] >= 50)
    unlock("century", perf["runs"] >= 100)
    unlock("first_wicket", s["wickets"] > 0)
    unlock("three_for", perf["wickets"] >= 3)
    unlock("sixes", s["sixes"] >= 10)
    unlock("catches", s["catches"] >= 5)
    unlock("runs500", s["runs"] >= 500)
    unlock("wickets25", s["wickets"] >= 25)
    unlock("potm", perf["potm"])
    while c["level"] < 3 and c["selection"] >= LEVELS[c["level"] + 1]["need"]:
        c["level"] += 1
        news.append("SELECTED: " + LEVELS[c["level"]]["name"])
        unlock(["domestic", "national_a", "international"][c["level"] - 1], True)
    c["log"] = (c["log"] + ["%d runs (%d), %d wkts" % (perf["runs"], perf["balls"], perf["wickets"])])[-8:]
    if gained:
        news.append("+%d skill point%s" % (gained, "" if gained == 1 else "s"))
    return news


def spend_point(c, key):
    if c["points"] > 0 and c[key] < 99 and not (key == "bowl" and c["style"] == "-"):
        c[key] = min(99, c[key] + 2)
        c["points"] -= 1
        return True
    return False
''', 1612)


# ============================== module: audio ==============================
_SOURCES['audio'] = (r'''"""All sound effects are synthesised at first launch; no asset files needed."""
import math
import os
import random
import struct
import wave

from panda3d.core import Filename

from modes import save_dir

RATE = 22050


def _write(path, samples):
    peak = max(1e-6, max(abs(s) for s in samples))
    k = min(1.0, 0.95 / peak) * 32767
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(struct.pack("<%dh" % len(samples), *[int(s * k) for s in samples]))


def _noise(n, rng, smooth):
    out, v = [], 0.0
    for _ in range(n):
        v += (rng.uniform(-1, 1) - v) * smooth
        out.append(v)
    return out


def _knock(dur, freqs, decay, noise, rng):
    n = int(dur * RATE)
    out = []
    for i in range(n):
        t = i / RATE
        s = sum(a * math.sin(2 * math.pi * f * t) for f, a in freqs)
        s += noise * rng.uniform(-1, 1) * math.exp(-t * 300)
        out.append(s * math.exp(-t * decay))
    return out


def _crowd(dur, rng, swell):
    n = int(dur * RATE)
    a = _noise(n, rng, 0.22)
    b = _noise(n, rng, 0.05)
    out = []
    for i in range(n):
        t = i / RATE
        s = a[i] - b[i] * 0.8
        if swell:
            env = min(1.0, t / 0.25) * min(1.0, (dur - t) / (dur * 0.55))
            s *= env * (1.0 + 0.25 * math.sin(t * 11))
        else:
            s *= 0.75 + 0.15 * math.sin(2 * math.pi * t * 2 / dur) + 0.1 * math.sin(2 * math.pi * t * 5 / dur)
        out.append(s)
    if not swell:                                   # cross-fade so the loop is seamless
        f = RATE // 4
        for i in range(f):
            k = i / f
            out[i] = out[i] * k + out[n - f + i] * (1 - k)
        out = out[:n - f]
    return out


def _voice(dur, f0, f1, rng):
    """A shouted appeal: several detuned voices gliding in pitch."""
    n = int(dur * RATE)
    out = [0.0] * n
    for v in range(5):
        ph, det = 0.0, rng.uniform(0.9, 1.12)
        off = rng.uniform(0, 0.08)
        for i in range(n):
            t = i / RATE - off
            if t < 0:
                continue
            k = i / n
            f = (f0 + (f1 - f0) * k) * det * (1 + 0.02 * math.sin(t * 34))
            ph += f / RATE
            s = math.sin(2 * math.pi * ph) + 0.6 * math.sin(4 * math.pi * ph) + 0.45 * math.sin(6 * math.pi * ph)
            out[i] += s * min(1.0, t * 14) * min(1.0, (1 - k) * 3)
    return out


def generate(folder):
    rng = random.Random(7)
    os.makedirs(folder, exist_ok=True)
    recipes = {
        "bat": lambda: _knock(0.22, [(420, 1.0), (910, 0.6), (1750, 0.3)], 34, 1.6, rng),
        "soft": lambda: _knock(0.15, [(260, 1.0), (560, 0.4)], 45, 0.7, rng),
        "bounce": lambda: _knock(0.12, [(130, 1.0), (210, 0.4)], 48, 0.35, rng),
        "catch": lambda: _knock(0.10, [(190, 0.7)], 55, 1.4, rng),
        "stumps": lambda: [sum(x) for x in zip(
            _knock(0.5, [(690, 1.0), (1180, 0.7)], 16, 1.5, rng),
            [0.0] * 1500 + _knock(0.5, [(850, 0.7), (1500, 0.5)], 18, 1.0, rng)[:-1500])],
        "click": lambda: _knock(0.05, [(1200, 1.0)], 90, 0.0, rng),
        "crowd": lambda: _crowd(4.0, rng, False),
        "cheer": lambda: _crowd(2.8, rng, True),
        "appeal": lambda: _voice(0.75, 390, 250, rng),
        "ooh": lambda: _voice(0.8, 250, 190, rng),
    }
    paths = {}
    for name, fn in recipes.items():
        path = os.path.join(folder, name + ".wav")
        if not os.path.exists(path) or os.path.getsize(path) < 100:
            _write(path, fn())
        paths[name] = path
    return paths


class Sounds:
    def __init__(self, base, enabled=True):
        self.enabled = enabled
        self.sfx = {}
        try:
            paths = generate(os.path.join(save_dir(), "sounds"))
            for k, p in paths.items():
                self.sfx[k] = base.loader.loadSfx(Filename.fromOsSpecific(p))
            self.sfx["crowd"].setLoop(True)
        except Exception as exc:                    # sound is never worth a crash
            print("audio disabled:", exc)
            self.sfx = {}

    def play(self, name, volume=1.0):
        s = self.sfx.get(name)
        if s and self.enabled:
            s.setVolume(volume)
            s.play()

    def crowd(self, on, volume=0.22):
        s = self.sfx.get("crowd")
        if not s:
            return
        if on and self.enabled:
            s.setVolume(volume)
            if s.status() != s.PLAYING:
                s.play()
        else:
            s.stop()
''', 2042)


# ============================== module: gfx ==============================
_SOURCES['gfx'] = (r'''"""Procedural 3D graphics: meshes, lighting shader, stadium and animated players."""
import math
import random

from panda3d.core import (Geom, GeomNode, GeomTriangles, GeomVertexData, GeomVertexFormat,
                          GeomVertexWriter, LineSegs, NodePath, Point3, Shader, TextNode,
                          TransparencyAttrib, Vec3, Vec4, AntialiasAttrib)

import data

VERT = """#version 120
uniform mat4 p3d_ModelViewProjectionMatrix;
uniform mat4 p3d_ModelMatrix;
uniform vec4 p3d_ColorScale;
attribute vec4 p3d_Vertex;
attribute vec3 p3d_Normal;
attribute vec4 p3d_Color;
varying vec3 wpos;
varying vec3 wn;
varying vec4 col;
void main() {
    gl_Position = p3d_ModelViewProjectionMatrix * p3d_Vertex;
    wpos = (p3d_ModelMatrix * p3d_Vertex).xyz;
    wn = (p3d_ModelMatrix * vec4(p3d_Normal, 0.0)).xyz;
    col = p3d_Color * p3d_ColorScale;
}
"""
FRAG = """#version 120
uniform vec3 sunDir;
uniform vec3 sunColor;
uniform vec3 skyColor;
uniform vec3 groundColor;
uniform vec3 fogColor;
uniform float fogDensity;
uniform float grain;
uniform vec3 camPos;
varying vec3 wpos;
varying vec3 wn;
varying vec4 col;
float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void main() {
    vec3 n = normalize(wn);
    vec3 v = normalize(camPos - wpos);
    if (dot(n, v) < 0.0) n = -n;
    float d = max(dot(n, sunDir), 0.0);
    vec3 amb = mix(groundColor, skyColor, n.z * 0.5 + 0.5);
    vec3 base = col.rgb;
    float dist = length(camPos - wpos);
    if (grain > 0.0) {
        float g = hash(floor(wpos.xy * 14.0)) - 0.5;
        float patchy = sin(wpos.x * 0.9) * sin(wpos.y * 0.7);
        base *= 1.0 + grain * (g * 0.16 * clamp(1.0 - dist / 80.0, 0.0, 1.0) + patchy * 0.025);
    }
    vec3 h = normalize(sunDir + v);
    float spec = pow(max(dot(n, h), 0.0), 40.0) * 0.14 * (1.0 - grain);
    float rim = pow(1.0 - max(dot(n, v), 0.0), 3.0) * 0.12 * (1.0 - grain);
    vec3 c = base * (amb + sunColor * d) + sunColor * spec + skyColor * rim;
    float f = 1.0 - exp(-pow(dist * fogDensity, 2.0));
    gl_FragColor = vec4(mix(c, fogColor, clamp(f, 0.0, 1.0)), col.a);
}
"""


def lit_shader():
    return Shader.make(Shader.SL_GLSL, VERT, FRAG)


def apply_lighting(render, night, weather):
    render.setShader(lit_shader())
    overcast = weather in ("Overcast", "Light Rain")
    if night:
        sun, sc = Vec3(0.25, -0.35, 0.9), Vec3(0.62, 0.64, 0.70)
        sky, gnd, fog = Vec3(0.46, 0.49, 0.60), Vec3(0.28, 0.30, 0.30), Vec3(0.03, 0.05, 0.11)
    elif overcast:
        sun, sc = Vec3(0.35, -0.3, 0.85), Vec3(0.30, 0.31, 0.33)
        sky, gnd, fog = Vec3(0.74, 0.77, 0.82), Vec3(0.42, 0.42, 0.40), Vec3(0.62, 0.66, 0.70)
    else:
        sun, sc = Vec3(0.45, -0.55, 0.70), Vec3(0.78, 0.72, 0.60)
        sky, gnd, fog = Vec3(0.52, 0.58, 0.70), Vec3(0.34, 0.32, 0.26), Vec3(0.66, 0.78, 0.92)
    sun.normalize()
    render.setShaderInput("sunDir", sun)
    render.setShaderInput("sunColor", sc)
    render.setShaderInput("skyColor", sky)
    render.setShaderInput("groundColor", gnd)
    render.setShaderInput("fogColor", fog)
    render.setShaderInput("fogDensity", 0.0021 if weather == "Light Rain" else 0.0012)
    render.setShaderInput("grain", 0.0)
    render.setShaderInput("camPos", Vec3(0, -20, 4))
    render.setAntialias(AntialiasAttrib.MMultisample)
    return fog


# ------------------------------------------------------------------------- meshes

class Mesh:
    def __init__(self, name="mesh"):
        self.data = GeomVertexData(name, GeomVertexFormat.getV3n3c4(), Geom.UHStatic)
        self.v = GeomVertexWriter(self.data, "vertex")
        self.n = GeomVertexWriter(self.data, "normal")
        self.c = GeomVertexWriter(self.data, "color")
        self.tris = GeomTriangles(Geom.UHStatic)
        self.tris.setIndexType(Geom.NT_uint32)
        self.count = 0
        self.name = name

    def vert(self, p, n, c):
        self.v.addData3(p[0], p[1], p[2])
        self.n.addData3(n[0], n[1], n[2])
        self.c.addData4(c[0], c[1], c[2], c[3] if len(c) > 3 else 1.0)
        self.count += 1
        return self.count - 1

    def quad(self, a, b, c, d, col, n=None):
        if n is None:
            n = Vec3(*[b[i] - a[i] for i in range(3)]).cross(Vec3(*[d[i] - a[i] for i in range(3)]))
            n.normalize()
        i = [self.vert(p, n, col) for p in (a, b, c, d)]
        self.tris.addVertices(i[0], i[1], i[2])
        self.tris.addVertices(i[0], i[2], i[3])

    def box(self, cx, cy, cz, sx, sy, sz, col):
        x0, x1 = cx - sx / 2.0, cx + sx / 2.0
        y0, y1 = cy - sy / 2.0, cy + sy / 2.0
        z0, z1 = cz - sz / 2.0, cz + sz / 2.0
        p = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        for f, n in (((4, 5, 6, 7), (0, 0, 1)), ((3, 2, 1, 0), (0, 0, -1)), ((0, 1, 5, 4), (0, -1, 0)),
                     ((2, 3, 7, 6), (0, 1, 0)), ((1, 2, 6, 5), (1, 0, 0)), ((3, 0, 4, 7), (-1, 0, 0))):
            self.quad(p[f[0]], p[f[1]], p[f[2]], p[f[3]], col, n)

    def tube(self, a, b, r0, r1, col, sides=8, caps=True):
        a, b = Vec3(*a), Vec3(*b)
        d = b - a
        d.normalize()
        u = d.cross(Vec3(0, 0, 1) if abs(d.z) < 0.9 else Vec3(1, 0, 0))
        u.normalize()
        w = d.cross(u)
        ring = []
        for i in range(sides + 1):
            t = 2 * math.pi * i / sides
            nrm = u * math.cos(t) + w * math.sin(t)
            ring.append((self.vert(a + nrm * r0, nrm, col), self.vert(b + nrm * r1, nrm, col), nrm))
        for i in range(sides):
            p, q = ring[i], ring[i + 1]
            self.tris.addVertices(p[0], q[0], q[1])
            self.tris.addVertices(p[0], q[1], p[1])
        if caps:
            for end, r, nrm, k in ((a, r0, -d, 0), (b, r1, d, 1)):
                if r <= 0:
                    continue
                centre = self.vert(end, nrm, col)
                ids = [self.vert(end + ring[i][2] * r, nrm, col) for i in range(sides + 1)]
                for i in range(sides):
                    self.tris.addVertices(centre, ids[i], ids[i + 1])

    def ball(self, centre, rx, ry, rz, col, rings=8, sides=12, top=1.0):
        """Ellipsoid; top<1 gives a dome-capped shell (helmets, hair)."""
        grid = []
        for i in range(rings + 1):
            ph = -math.pi / 2 + math.pi * i / rings * top + (math.pi * (1 - top))
            row = []
            for j in range(sides + 1):
                th = 2 * math.pi * j / sides
                nx, ny, nz = math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th), math.sin(ph)
                row.append(self.vert((centre[0] + rx * nx, centre[1] + ry * ny, centre[2] + rz * nz),
                                     (nx, ny, nz), col))
            grid.append(row)
        for i in range(rings):
            for j in range(sides):
                self.tris.addVertices(grid[i][j], grid[i][j + 1], grid[i + 1][j + 1])
                self.tris.addVertices(grid[i][j], grid[i + 1][j + 1], grid[i + 1][j])

    def node(self, parent=None):
        geom = Geom(self.data)
        if self.count:
            geom.addPrimitive(self.tris)
        gn = GeomNode(self.name)
        gn.addGeom(geom)
        np = NodePath(gn)
        if parent is not None:
            np.reparentTo(parent)
        return np


def unlit(np):
    np.setShaderOff(1)
    np.setLightOff(1)
    return np


def text3d(parent, text, pos, height, color, h=0.0, align=TextNode.ACenter, font=None):
    tn = TextNode("t")
    tn.setText(text)
    tn.setAlign(align)
    tn.setTextColor(*color)
    if font:
        tn.setFont(font)
    np = unlit(parent.attachNewNode(tn))
    np.setScale(height)
    np.setPos(*pos)
    np.setH(h)
    np.setTwoSided(False)
    return np


# ------------------------------------------------------------------------ stadium

class Stadium:
    def __init__(self, render, info, cond, low=False):
        self.root = render.attachNewNode("stadium")
        self.info = info
        self.cond = cond
        self.R = cond.radius
        self.rng = random.Random(info["name"])
        self.low = low
        self._sky()
        self._ground()
        self._pitch()
        self._boundary()
        self._stands()
        self._towers()
        self._backdrop()
        self._scoreboard()
        self.stumps = [Stumps(self.root, -10.06), Stumps(self.root, 10.06)]
        self.rain = Rain(self.root) if cond.weather["rain"] else None
        self.nets = None

    def destroy(self):
        self.root.removeNode()

    def _sky(self):
        night, over = self.cond.night, self.cond.weather_name in ("Overcast", "Light Rain")
        if night:
            low, high = (0.07, 0.10, 0.20), (0.005, 0.01, 0.04)
        elif over:
            low, high = (0.68, 0.71, 0.75), (0.42, 0.46, 0.52)
        else:
            low, high = (0.72, 0.84, 0.96), (0.18, 0.40, 0.80)
        m = Mesh("sky")
        rings, sides, r = 10, 32, 420.0
        grid = []
        for i in range(rings + 1):
            ph = -0.08 + (math.pi / 2 + 0.08) * i / rings
            k = min(1.0, max(0.0, ph / 0.9))
            col = tuple(low[j] + (high[j] - low[j]) * k for j in range(3))
            grid.append([m.vert((r * math.cos(ph) * math.cos(2 * math.pi * j / sides),
                                 r * math.cos(ph) * math.sin(2 * math.pi * j / sides),
                                 r * math.sin(ph)), (0, 0, -1), col) for j in range(sides + 1)])
        for i in range(rings):
            for j in range(sides):
                m.tris.addVertices(grid[i][j], grid[i + 1][j + 1], grid[i][j + 1])
                m.tris.addVertices(grid[i][j], grid[i + 1][j], grid[i + 1][j + 1])
        if night:
            for _ in range(350):
                t, ph = self.rng.uniform(0, 6.283), self.rng.uniform(0.25, 1.5)
                p = (400 * math.cos(ph) * math.cos(t), 400 * math.cos(ph) * math.sin(t), 400 * math.sin(ph))
                m.box(p[0], p[1], p[2], 0.7, 0.7, 0.7, (0.9, 0.9, 1.0))
        else:
            for _ in range(6 if not over else 28):
                t, ph = self.rng.uniform(0, 6.283), self.rng.uniform(0.18, 0.55)
                c = (330 * math.cos(ph) * math.cos(t), 330 * math.cos(ph) * math.sin(t), 330 * math.sin(ph))
                shade = 0.97 if not over else 0.62
                for _ in range(5):
                    m.ball((c[0] + self.rng.uniform(-18, 18), c[1] + self.rng.uniform(-18, 18), c[2]),
                           self.rng.uniform(10, 20), self.rng.uniform(10, 20), self.rng.uniform(3, 6),
                           (shade, shade, shade + 0.02), rings=4, sides=8)
        sky = unlit(m.node(self.root))
        sky.setTwoSided(True)
        sky.setBin("background", 0)
        sky.setDepthWrite(False)

    def _ground(self):
        m = Mesh("ground")
        R = self.R + 9.0
        w = 5.0
        n = int(R / w) + 1
        for i in range(-n, n):
            xa, xb = max(-R, i * w), min(R, (i + 1) * w)
            if xa >= xb:
                continue
            shade = (0.17, 0.46, 0.13) if i % 2 == 0 else (0.21, 0.54, 0.16)
            steps = 4
            for k in range(steps):
                x0, x1 = xa + (xb - xa) * k / steps, xa + (xb - xa) * (k + 1) / steps
                h0, h1 = math.sqrt(max(0, R * R - x0 * x0)), math.sqrt(max(0, R * R - x1 * x1))
                m.quad((x0, -h0, 0), (x1, -h1, 0), (x1, h1, 0), (x0, h0, 0), shade, (0, 0, 1))
        for k in range(72):                                  # concrete apron
            a, b = 2 * math.pi * k / 72, 2 * math.pi * (k + 1) / 72
            r0, r1 = R - 0.3, R + 8.0
            m.quad((r0 * math.cos(a), r0 * math.sin(a), -0.01), (r1 * math.cos(a), r1 * math.sin(a), -0.01),
                   (r1 * math.cos(b), r1 * math.sin(b), -0.01), (r0 * math.cos(b), r0 * math.sin(b), -0.01),
                   (0.36, 0.36, 0.38), (0, 0, 1))
        g = m.node(self.root)
        g.setShaderInput("grain", 1.0)
        circle = Mesh("circle")
        for k in range(90):                                  # 30-yard circle
            a = 2 * math.pi * k / 90
            x, y = 27.4 * math.cos(a), 27.4 * math.sin(a)
            circle.box(x, y, 0.012, 0.22, 0.22, 0.02, (0.92, 0.92, 0.92))
        circle.node(self.root)

    def _pitch(self):
        m = Mesh("pitch")
        col = data.PITCHES[self.cond.pitch_name]["color"]
        if self.cond.weather["rain"]:
            col = tuple(c * 0.82 for c in col)
        m.quad((-1.52, -12.4, 0.006), (1.52, -12.4, 0.006), (1.52, 12.4, 0.006), (-1.52, 12.4, 0.006), col, (0, 0, 1))
        for k in range(130 if self.cond.pitch_name in ("Dusty", "Damp") else 45):
            x, y = self.rng.uniform(-1.3, 1.3), self.rng.choice([-1, 1]) * self.rng.uniform(1.5, 10.5)
            s = self.rng.uniform(0.05, 0.28)
            d = tuple(c * self.rng.uniform(0.82, 0.93) for c in col)
            m.quad((x - s, y, 0.0075), (x, y - s * 1.5, 0.0075), (x + s, y, 0.0075), (x, y + s * 1.5, 0.0075),
                   d, (0, 0, 1))
        white = (0.97, 0.97, 0.95)
        for end in (-1, 1):
            sy = 10.06 * end
            for y in (sy, sy - 1.22 * end):                  # bowling and popping creases
                w = 1.32 if y == sy else 1.83
                m.box(0, y, 0.010, w * 2, 0.05, 0.004, white)
            for x in (-1.32, 1.32):                          # return creases
                m.box(x, sy - 0.0 * end - 0.61 * end + 0.6 * end, 0.010, 0.05, 2.44, 0.004, white)
        g = m.node(self.root)
        g.setShaderInput("grain", 0.8)

    def _boundary(self):
        R = self.R
        m = Mesh("rope")
        n = 144
        for k in range(n):
            a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            m.tube((R * math.cos(a), R * math.sin(a), 0.12), (R * math.cos(b), R * math.sin(b), 0.12),
                   0.11, 0.11, (0.95, 0.95, 0.95) if k % 6 else (0.95, 0.4, 0.1), sides=5, caps=False)
        labels = ["CRICKET LEGENDS", data.CREDIT, "LEGENDS 3D", self.info["city"].upper(),
                  "PLAY BOLD", data.CREDIT]
        cols = [(0.05, 0.12, 0.45), (0.02, 0.02, 0.02), (0.6, 0.05, 0.1), (0.02, 0.35, 0.3),
                (0.45, 0.25, 0.02), (0.25, 0.05, 0.35)]
        r = R + 3.2
        n = 36
        for k in range(n):
            a, b = 2 * math.pi * k / n + 0.01, 2 * math.pi * (k + 1) / n - 0.01
            col = cols[k % len(cols)]
            m.quad((r * math.cos(a), r * math.sin(a), 0.05), (r * math.cos(b), r * math.sin(b), 0.05),
                   (r * math.cos(b), r * math.sin(b), 1.25), (r * math.cos(a), r * math.sin(a), 1.25), col)
            mid = (a + b) / 2
            rt = r * math.cos((b - a) / 2) - 0.08
            label = labels[k % len(labels)]
            width = rt * (b - a) * 0.92
            size = min(0.62, width / max(1.0, len(label) * 0.52))
            text3d(self.root, label, (rt * math.cos(mid), rt * math.sin(mid), 0.65 - size * 0.3), size,
                   (1, 1, 0.92, 1), h=math.degrees(mid) - 90)
        rope = m.node(self.root)
        rope.setTwoSided(True)
        screens = Mesh("sight")
        for end in (-1, 1):                                  # sight screens
            y = end * (R + 1.6)
            screens.box(0, y, 2.6, 11.0, 0.3, 4.6, (0.06, 0.06, 0.07) if self.cond.night or end else (0.95, 0.95, 0.95))
        screens.node(self.root)

    def _stands(self):
        R = self.R
        m = Mesh("stands")
        crowd = Mesh("crowd")
        rows = 7 if self.low else 14
        segs = 72
        base_r = R + 8.0
        depth = 20.0 / rows
        rise = 11.0 / rows
        seat = self.info["stand"]
        shirts = [(0.9, 0.2, 0.2), (0.2, 0.4, 0.9), (0.95, 0.85, 0.2), (0.95, 0.95, 0.95), (0.1, 0.6, 0.3),
                  (0.95, 0.5, 0.1), (0.15, 0.15, 0.2), seat, seat]
        glow = 0.72 if self.cond.night else 1.0
        for k in range(segs):
            a, b = 2 * math.pi * k / segs, 2 * math.pi * (k + 1) / segs
            ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
            gate = k % 9 == 0

            def pt(r, ang_c, ang_s, z):
                return (r * ang_c, r * ang_s, z)
            m.quad(pt(base_r, ca, sa, 0), pt(base_r, cb, sb, 0), pt(base_r, cb, sb, 1.6), pt(base_r, ca, sa, 1.6),
                   (0.75, 0.75, 0.77))
            for row in range(rows):
                r0 = base_r + row * depth
                r1 = r0 + depth
                z = 1.6 + row * rise
                shade = 0.8 if row % 2 else 0.95
                col = tuple(c * shade for c in seat)
                m.quad(pt(r0, ca, sa, z), pt(r1, ca, sa, z), pt(r1, cb, sb, z), pt(r0, cb, sb, z), col, (0, 0, 1))
                m.quad(pt(r1, ca, sa, z), pt(r1, cb, sb, z), pt(r1, cb, sb, z + rise), pt(r1, ca, sa, z + rise), col)
                if gate:
                    continue
                arc = r0 * (b - a)
                seats = max(3, int(arc / (1.6 if self.low else 0.75)))
                for s in range(seats):
                    if self.rng.random() < 0.1:
                        continue
                    t = a + (b - a) * (s + 0.5) / seats
                    rr = r0 + depth * 0.55
                    ux, uy = -math.sin(t), math.cos(t)
                    x, y = rr * math.cos(t), rr * math.sin(t)
                    c = tuple(v * glow * self.rng.uniform(0.75, 1.05) for v in self.rng.choice(shirts))
                    h = self.rng.uniform(0.5, 0.75)
                    crowd.quad((x - ux * 0.24, y - uy * 0.24, z + 0.05), (x + ux * 0.24, y + uy * 0.24, z + 0.05),
                               (x + ux * 0.2, y + uy * 0.2, z + h), (x - ux * 0.2, y - uy * 0.2, z + h), c,
                               (-math.cos(t) * 0.7, -math.sin(t) * 0.7, 0.7))
                    skin = self.rng.choice([(0.85, 0.62, 0.46), (0.62, 0.42, 0.28), (0.45, 0.30, 0.20)])
                    crowd.quad((x - ux * 0.11, y - uy * 0.11, z + h), (x + ux * 0.11, y + uy * 0.11, z + h),
                               (x + ux * 0.11, y + uy * 0.11, z + h + 0.24), (x - ux * 0.11, y - uy * 0.11, z + h + 0.24),
                               tuple(v * glow for v in skin), (-math.cos(t) * 0.7, -math.sin(t) * 0.7, 0.7))
            top_r, top_z = base_r + rows * depth, 1.6 + rows * rise
            m.quad(pt(top_r, ca, sa, 0), pt(top_r, cb, sb, 0), pt(top_r, cb, sb, top_z + 4.5), pt(top_r, ca, sa, top_z + 4.5),
                   (0.55, 0.56, 0.60))
            m.quad(pt(top_r - 8, ca, sa, top_z + 3.6), pt(top_r + 1.5, ca, sa, top_z + 4.8),
                   pt(top_r + 1.5, cb, sb, top_z + 4.8), pt(top_r - 8, cb, sb, top_z + 3.6),
                   (0.86, 0.87, 0.90) if k % 2 else (0.74, 0.76, 0.80))
            if k % 6 == 0:
                m.tube(pt(top_r, ca, sa, top_z), pt(top_r, ca, sa, top_z + 4.6), 0.2, 0.2, (0.5, 0.5, 0.55), sides=5)
        m.node(self.root).setTwoSided(True)
        crowd.node(self.root).setTwoSided(True)

    def _towers(self):
        m = Mesh("towers")
        lamps = Mesh("lamps")
        r = self.R + 33.0
        for ang in (45, 135, 225, 315):
            a = math.radians(ang)
            x, y = r * math.cos(a), r * math.sin(a)
            m.tube((x, y, 0), (x, y, 38), 0.9, 0.45, (0.62, 0.63, 0.68), sides=8)
            ux, uy = -math.sin(a), math.cos(a)
            lit = (1.0, 0.99, 0.90) if (self.cond.night or self.cond.weather["rain"]) else (0.60, 0.62, 0.66)
            for i in range(-4, 5):
                for j in range(4):
                    cx, cy, cz = x + ux * i * 0.9 - math.cos(a) * 0.7, y + uy * i * 0.9 - math.sin(a) * 0.7, 36 + j * 1.0
                    lamps.ball((cx, cy, cz), 0.34, 0.34, 0.34, lit, rings=4, sides=6)
            m.box(x, y, 37.5, 1.5, 1.5, 4.6, (0.3, 0.3, 0.34))
        m.node(self.root)
        unlit(lamps.node(self.root))

    def _backdrop(self):
        m = Mesh("backdrop")
        kind = self.info["backdrop"]
        dim = 0.35 if self.cond.night else 1.0
        base = self.R + 60
        for k in range(110):
            a = 2 * math.pi * k / 110 + self.rng.uniform(-0.02, 0.02)
            r = base + self.rng.uniform(0, 45)
            x, y = r * math.cos(a), r * math.sin(a)
            if kind == "city":
                h = self.rng.uniform(9, 38)
                g = self.rng.uniform(0.35, 0.65) * dim
                m.box(x, y, h / 2, self.rng.uniform(5, 11), self.rng.uniform(5, 11), h, (g, g, g * 1.08))
                if self.cond.night:
                    for _ in range(int(h / 3)):
                        m.box(x - math.cos(a) * 5.7, y - math.sin(a) * 5.7, self.rng.uniform(2, h - 1),
                              0.7, 0.7, 0.8, (1.0, 0.85, 0.45))
            elif kind == "trees":
                h = self.rng.uniform(8, 16)
                m.tube((x, y, 0), (x, y, h * 0.6), 0.6, 0.4, (0.3 * dim, 0.2 * dim, 0.1 * dim), sides=5)
                m.ball((x, y, h), 5.0, 5.0, self.rng.uniform(4, 7), (0.10 * dim, 0.36 * dim, 0.14 * dim), rings=5, sides=8)
            elif kind == "dunes":
                m.ball((x * 1.1, y * 1.1, -2), 24, 24, self.rng.uniform(8, 15), (0.80 * dim, 0.62 * dim, 0.36 * dim),
                       rings=5, sides=10)
            else:
                h = self.rng.uniform(25, 60)
                m.tube((x * 1.35, y * 1.35, 0), (x * 1.35, y * 1.35, h), 30, 0.0,
                       (0.28 * dim, 0.34 * dim, 0.38 * dim), sides=7, caps=False)
        m.node(self.root)

    def _scoreboard(self):
        a = math.radians(70)
        r = self.R + 26.0
        x, y = r * math.cos(a), r * math.sin(a)
        holder = self.root.attachNewNode("screen")
        holder.setPos(x, y, 17)
        holder.setH(math.degrees(a) - 90)
        m = Mesh("board")
        m.box(0, 0.4, 0, 19, 0.6, 9, (0.03, 0.03, 0.05))
        unlit(m.node(holder))
        self.big_text = text3d(holder, self.info["name"], (0, -0.05, 1.6), 1.35, (1, 0.9, 0.3, 1))
        text3d(holder, data.CREDIT, (0, -0.05, -3.6), 0.85, (0.6, 0.9, 1, 1))

    def set_screen(self, text):
        self.big_text.node().setText(text)

    def set_nets(self, on):
        if self.nets:
            self.nets.removeNode()
            self.nets = None
        if not on:
            return
        ls = LineSegs()
        ls.setColor(0.08, 0.10, 0.12, 0.75)
        ls.setThickness(1.0)
        xs, ys, h = 4.7, (-15.6, 13.6), 4.2
        for side in (-xs, xs):
            y = ys[0]
            while y <= ys[1]:
                ls.moveTo(side, y, 0)
                ls.drawTo(side, y, h)
                y += 0.45
            z = 0.0
            while z <= h:
                ls.moveTo(side, ys[0], z)
                ls.drawTo(side, ys[1], z)
                z += 0.45
        x = -xs
        while x <= xs:
            ls.moveTo(x, ys[0], 0)
            ls.drawTo(x, ys[0], h)
            ls.moveTo(x, ys[0], h)
            ls.drawTo(x, ys[1], h)
            x += 0.9
        self.nets = unlit(self.root.attachNewNode(ls.create()))
        self.nets.setTransparency(TransparencyAttrib.MAlpha)


class Stumps:
    def __init__(self, parent, y):
        self.root = parent.attachNewNode("stumps")
        self.root.setPos(0, y, 0)
        wood = (0.93, 0.80, 0.50)
        self.stumps, self.bails = [], []
        for x in (-0.095, 0.0, 0.095):
            m = Mesh("stump")
            m.tube((0, 0, 0), (0, 0, 0.71), 0.019, 0.019, wood)
            m.tube((0, 0, 0.42), (0, 0, 0.50), 0.021, 0.021, (0.1, 0.2, 0.7), caps=False)
            n = m.node(self.root)
            n.setX(x)
            self.stumps.append(n)
        for x in (-0.048, 0.048):
            m = Mesh("bail")
            m.tube((-0.048, 0, 0), (0.048, 0, 0), 0.012, 0.012, (0.95, 0.3, 0.2))
            n = m.node(self.root)
            n.setPos(x, 0, 0.724)
            self.bails.append(n)
        self.fly = None

    def reset(self):
        self.fly = None
        for n in self.stumps:
            n.setHpr(0, 0, 0)
        for n, x in zip(self.bails, (-0.048, 0.048)):
            n.setPos(x, 0, 0.724)
            n.setHpr(0, 0, 0)

    def shatter(self, direction, rng):
        self.fly = [[rng.uniform(-1.2, 1.2), direction * rng.uniform(1.5, 3.5), rng.uniform(1.8, 3.6),
                     rng.uniform(-700, 700)] for _ in self.bails]
        hit = rng.randrange(3)
        for i, n in enumerate(self.stumps):
            n.setHpr(0, -direction * (48 if i == hit else rng.uniform(4, 16)), rng.uniform(-10, 10))

    def update(self, dt):
        if not self.fly:
            return
        for n, f in zip(self.bails, self.fly):
            if n.getZ() <= 0.015 and f[2] < 0:
                continue
            f[2] -= 9.81 * dt
            n.setPos(n.getX() + f[0] * dt, n.getY() + f[1] * dt, max(0.015, n.getZ() + f[2] * dt))
            n.setH(n.getH() + f[3] * dt)
            n.setR(n.getR() + f[3] * 0.7 * dt)


class Rain:
    def __init__(self, parent):
        rng = random.Random(3)
        ls = LineSegs()
        ls.setColor(0.75, 0.80, 0.90, 0.45)
        ls.setThickness(1.0)
        for _ in range(700):
            x, y, z = rng.uniform(-18, 18), rng.uniform(-22, 18), rng.uniform(0, 12)
            ls.moveTo(x, y, z)
            ls.drawTo(x + 0.04, y, z + 0.45)
        self.node = parent.attachNewNode("rain")
        a = unlit(self.node.attachNewNode(ls.create()))
        a.setTransparency(TransparencyAttrib.MAlpha)
        b = a.copyTo(self.node)
        b.setZ(12)
        self.z = 0.0

    def update(self, dt):
        self.z = (self.z + 9.0 * dt) % 12.0
        self.node.setZ(-self.z)


# ------------------------------------------------------------------------ players

SKINS = [(0.87, 0.66, 0.50), (0.74, 0.52, 0.36), (0.60, 0.40, 0.26), (0.43, 0.28, 0.18)]
_cache = {}


def _limb(r0, r1, col):
    key = ("limb", r0, r1, col)
    if key not in _cache:
        m = Mesh("limb")
        m.tube((0, 0, 0), (0, 1, 0), r0, r1, col, sides=8)
        _cache[key] = m.node()
    return _cache[key]


def _blob(rx, ry, rz, col, top=1.0):
    key = ("blob", rx, ry, rz, col, top)
    if key not in _cache:
        m = Mesh("blob")
        m.ball((0, 0, 0), rx, ry, rz, col, rings=7, sides=10, top=top)
        _cache[key] = m.node()
    return _cache[key]


def V(*a):
    return Point3(*a)


def mix(a, b, k):
    return Point3(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k)


def smooth(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def _joint(a, b, l1, l2, bend):
    """Middle joint of a two-bone limb from a to b, bending towards `bend`."""
    d = Vec3(b - a)
    dist = max(0.02, d.length())
    d /= dist
    reach = min(dist, l1 + l2 - 0.001)
    x = (l1 * l1 - l2 * l2 + reach * reach) / (2 * reach)
    h = math.sqrt(max(0.0, l1 * l1 - x * x))
    side = Vec3(*bend)
    side -= d * side.dot(d)
    if side.length() < 1e-4:
        side = Vec3(0, 1, 0)
    side.normalize()
    return Point3(a + d * x + side * h), Point3(a + d * reach)


class Player:
    """Jointed figure posed by placing hands, feet and hips (simple inverse kinematics)."""

    def __init__(self, parent, shirt, trousers, skin=1, helmet=None, bat=False, pads=False, gloves=None,
                 cap=None):
        self.root = parent.attachNewNode("player")
        self.body = self.root.attachNewNode("body")
        skin_c = SKINS[skin % len(SKINS)]
        shirt, trousers = tuple(shirt[:3]), tuple(trousers[:3])
        shoe = (0.92, 0.92, 0.92)

        def seg(r0, r1, col):
            holder = self.body.attachNewNode("seg")
            _limb(r0, r1, col).copyTo(holder)
            return holder

        self.torso = seg(0.135, 0.19, shirt)
        self.torso.setSx(1.15)
        self.hips = self.body.attachNewNode("hips")
        _blob(0.17, 0.13, 0.13, trousers).copyTo(self.hips)
        self.chest = self.body.attachNewNode("chest")
        _blob(0.23, 0.14, 0.13, shirt).copyTo(self.chest)
        self.head = self.body.attachNewNode("head")
        _blob(0.105, 0.115, 0.13, skin_c).copyTo(self.head)
        for x in (-0.042, 0.042):
            eye = _blob(0.014, 0.012, 0.012, (0.05, 0.04, 0.04)).copyTo(self.head)
            eye.setPos(x, 0.107, 0.012)
        if helmet:
            h = _blob(0.138, 0.148, 0.142, tuple(helmet[:3]), top=0.62).copyTo(self.head)
            h.setZ(0.028)
            m = Mesh("grille")
            for z in (-0.02, -0.065, -0.11):
                m.tube((-0.11, 0.10, z), (0.0, 0.155, z), 0.007, 0.007, (0.7, 0.72, 0.75), sides=5)
                m.tube((0.0, 0.155, z), (0.11, 0.10, z), 0.007, 0.007, (0.7, 0.72, 0.75), sides=5)
            m.node(self.head)
        else:
            colour = tuple((cap or shirt)[:3])
            h = _blob(0.118, 0.128, 0.11, colour, top=0.55).copyTo(self.head)
            h.setZ(0.045)
            peak = _blob(0.075, 0.09, 0.012, colour).copyTo(self.head)
            peak.setPos(0, 0.13, 0.062)
        self.uarm = [seg(0.068, 0.052, shirt) for _ in range(2)]
        self.farm = [seg(0.050, 0.036, skin_c if not pads else shirt) for _ in range(2)]
        self.hand = []
        for _ in range(2):
            n = self.body.attachNewNode("hand")
            _blob(0.055, 0.055, 0.065, tuple(gloves[:3]) if gloves else skin_c).copyTo(n)
            self.hand.append(n)
        self.thigh = [seg(0.096, 0.068, trousers) for _ in range(2)]
        self.shin = [seg(0.070, 0.048, trousers) for _ in range(2)]
        self.pad = []
        if pads:
            for _ in range(2):
                n = self.body.attachNewNode("pad")
                m = Mesh("pad")
                m.tube((0, 0, 0), (0, 1, 0), 0.09, 0.082, (0.95, 0.95, 0.93), sides=8)
                m.node(n)
                self.pad.append(n)
        self.foot = []
        for _ in range(2):
            n = self.body.attachNewNode("foot")
            _blob(0.065, 0.14, 0.055, shoe).copyTo(n)
            self.foot.append(n)
        self.bat = None
        if bat:
            self.bat = self.body.attachNewNode("bat")
            m = Mesh("bat")
            m.tube((0, 0, 0), (0, 0.28, 0), 0.020, 0.020, (0.12, 0.12, 0.14))
            m.box(0, 0.58, 0, 0.108, 0.60, 0.04, (0.90, 0.76, 0.50))
            m.box(0, 0.50, 0.022, 0.085, 0.20, 0.004, (0.85, 0.12, 0.12))
            m.node(self.bat)
        shadow = Mesh("shadow")
        for i in range(14):
            a, b = 2 * math.pi * i / 14, 2 * math.pi * (i + 1) / 14
            ids = [shadow.vert((0, 0, 0.016), (0, 0, 1), (0, 0, 0, 0.42)),
                   shadow.vert((0.5 * math.cos(a), 0.4 * math.sin(a), 0.016), (0, 0, 1), (0, 0, 0, 0.0)),
                   shadow.vert((0.5 * math.cos(b), 0.4 * math.sin(b), 0.016), (0, 0, 1), (0, 0, 0, 0.0))]
            shadow.tris.addVertices(*ids)
        self.shadow = unlit(shadow.node(self.root))
        self.shadow.setTransparency(TransparencyAttrib.MAlpha)
        self.shadow.setDepthWrite(False)
        self.pose = None
        self.set_pose(pose_idle(0.0))

    def destroy(self):
        self.root.removeNode()

    def place(self, x, y, heading=None):
        self.root.setPos(x, y, 0)
        if heading is not None:
            self.root.setH(heading)

    def face(self, dx, dy):
        if abs(dx) + abs(dy) > 1e-5:
            self.root.setH(math.degrees(math.atan2(-dx, dy)))

    def set_pose(self, p):
        """p: hip, chest (points), feet and hands (left, right), optional bat (grip, direction)."""
        self.pose = p
        hip, chest = p["hip"], p["chest"]
        up = Vec3(chest - hip)
        up.normalize()
        twist = p.get("twist", 0.0)
        right = Vec3(math.cos(twist), math.sin(twist), 0)

        def stretch(node, a, b):
            d = b - a
            length = max(0.02, d.length())
            node.setPos(a)
            ref = Vec3(0, 1, 0) if abs(d[2]) > 0.95 * length else Vec3(0, 0, 1)
            node.lookAt(self.body, b, ref)
            node.setSy(length)

        stretch(self.torso, hip, chest)
        self.hips.setPos(hip)
        self.hips.setH(math.degrees(twist) * 0.6)
        self.chest.setPos(chest)
        self.chest.setH(math.degrees(twist))
        head = chest + up * 0.30 + Vec3(0, 0.02, 0)
        self.head.setPos(head)
        look = p.get("look")
        self.head.setH(look if look is not None else math.degrees(twist) * 0.5)
        for i, side in enumerate((-1, 1)):
            sh = chest + right * (0.215 * side) + up * 0.04
            elbow, hand = _joint(sh, p["hands"][i], 0.31, 0.29, (side * 0.8, -0.6, -0.4))
            stretch(self.uarm[i], sh, elbow)
            stretch(self.farm[i], elbow, hand)
            self.hand[i].setPos(hand)
            hp = hip + right * (0.11 * side)
            knee, ankle = _joint(hp, p["feet"][i] + Vec3(0, 0, 0.07), 0.45, 0.45, (side * 0.12, 1.0, 0.0))
            stretch(self.thigh[i], hp, knee)
            stretch(self.shin[i], knee, ankle)
            if self.pad:
                a = knee + Vec3(0, 0.03, 0.08)
                stretch(self.pad[i], a, ankle + Vec3(0, 0.035, -0.02))
            self.foot[i].setPos(ankle + Vec3(0, 0.05, -0.02))
        if self.bat and "bat" in p:
            grip, direction = p["bat"]
            d = Vec3(*direction)
            d.normalize()
            self.bat.setPos(grip)
            ref = Vec3(0, 1, 0) if abs(d.z) > 0.9 else Vec3(0, 0, 1)
            self.bat.lookAt(self.body, grip + d, ref)


# ------------------------------------------------------------------------- poses

def _base(hip_z=0.93, lean=0.0, feet=None, hands=None, chest_x=0.0, hip=None):
    hip = hip or V(0, 0, hip_z)
    chest = V(hip[0] + chest_x, hip[1] + math.sin(lean) * 0.5, hip[2] + math.cos(lean) * 0.5)
    return {"hip": hip, "chest": chest,
            "feet": feet or [V(-0.14, 0, 0), V(0.14, 0, 0)],
            "hands": hands or [V(-0.29, 0.02, hip[2] - 0.08), V(0.29, 0.02, hip[2] - 0.08)]}


def pose_idle(t):
    b = math.sin(t * 2.0) * 0.008
    return _base(0.93 + b, 0.04)


def pose_ready(t, low=0.0):
    z = 0.80 - 0.28 * low
    return _base(z, 0.45 + 0.2 * low, [V(-0.28, 0, 0), V(0.28, 0, 0)],
                 [V(-0.16, 0.40, z - 0.25 - 0.1 * low), V(0.16, 0.40, z - 0.25 - 0.1 * low)])


def pose_run(phase, speed=1.0):
    s, c = math.sin(phase), math.cos(phase)
    stride = 0.42 * speed
    z = 0.90 + abs(c) * 0.045
    feet = [V(-0.11, s * stride, max(0.0, c) * 0.28), V(0.11, -s * stride, max(0.0, -c) * 0.28)]
    hands = [V(-0.30, -s * 0.34 + 0.08, z + 0.12 - s * 0.08), V(0.30, s * 0.34 + 0.08, z + 0.12 + s * 0.08)]
    return _base(z, 0.22 * speed, feet, hands)


def pose_bowl(k, spin=False):
    """Delivery stride; k 0..1, ball released near k=0.6."""
    k = min(1.0, max(0.0, k))
    lean = -0.18 + 0.85 * smooth((k - 0.45) / 0.5)
    z = 0.93 + (0.0 if spin else 0.16 * math.sin(math.pi * min(1.0, k / 0.45)))
    hip = V(0, 0, z - 0.08 * smooth((k - 0.6) / 0.4))
    sh = V(0.22, math.sin(lean) * 0.5, hip[2] + math.cos(lean) * 0.5 + 0.04)
    # the bowling arm circles from hip, up and over the shoulder
    a = -2.3 + 4.9 * smooth((k - 0.1) / 0.8)
    bowl_hand = V(sh[0] + 0.05, sh[1] + math.sin(a) * 0.58, sh[2] + math.cos(a) * 0.58)
    lead = mix(V(-0.18, 0.38, sh[2] + 0.45), V(-0.30, -0.15, hip[2] - 0.05), smooth((k - 0.35) / 0.35))
    feet = [V(-0.12, 0.50 * smooth(k / 0.5), 0.30 * math.sin(math.pi * min(1.0, k / 0.5))),
            V(0.12, -0.38 + 0.85 * smooth((k - 0.62) / 0.38), 0.34 * math.sin(math.pi * smooth((k - 0.62) / 0.38)))]
    p = _base(hip=hip, lean=lean, feet=feet, hands=[lead, bowl_hand])
    p["twist"] = 0.5 - 1.0 * smooth((k - 0.35) / 0.4)
    return p


def _stance(t, lift):
    grip = mix(V(0.10, 0.27, 0.80), V(0.33, 0.06, 1.16), lift)
    d = mix(V(0.28, 0.10, -1.0), V(0.75, -0.30, 0.85), lift)
    p = _base(0.87 + math.sin(t * 3) * 0.004, 0.30, [V(-0.20, 0.0, 0), V(0.20, 0.0, 0)],
              [grip + Vec3(-0.03, 0, 0.0), grip + Vec3(0.03, 0, -0.07)])
    p["bat"] = (grip + Vec3(0, 0, 0.04), tuple(d))
    p["look"] = 68.0
    return p


def pose_stance(t=0.0, lift=0.0):
    return _stance(t, lift)


# shot family: contact grip, contact bat direction, follow grip, follow direction
SWINGS = {
    "drive": ((-0.26, 0.30, 0.84), (-0.06, 0.20, -1.0), (-0.30, 0.22, 1.55), (-0.55, -0.25, 0.75)),
    "defend": ((-0.20, 0.36, 0.86), (0.16, 0.10, -1.0), (-0.22, 0.36, 0.84), (0.18, 0.10, -1.0)),
    "cut": ((0.20, 0.36, 1.00), (0.25, 1.0, -0.20), (-0.15, 0.40, 0.90), (-0.80, 0.55, 0.10)),
    "pull": ((-0.12, 0.38, 1.20), (-0.35, 1.0, 0.05), (-0.20, -0.05, 1.40), (0.10, -1.0, 0.35)),
    "sweep": ((-0.34, 0.34, 0.48), (-0.40, 1.0, -0.20), (-0.12, -0.02, 1.00), (0.50, -0.80, 0.45)),
    "reverse": ((-0.22, 0.34, 0.50), (0.75, 0.70, -0.20), (0.22, 0.02, 1.00), (-0.40, -0.80, 0.50)),
    "glance": ((-0.20, 0.30, 0.82), (-0.35, 0.35, -1.0), (-0.12, 0.10, 0.95), (-0.80, -0.50, -0.30)),
}


def swing_family(shot):
    if "Defence" in shot:
        return "defend"
    if "Reverse" in shot:
        return "reverse"
    if "Sweep" in shot:
        return "sweep"
    if "Pull" in shot or "Hook" in shot:
        return "pull"
    if "Cut" in shot or "Square" in shot or "Punch" in shot:
        return "cut"
    if "Glance" in shot or "Flick" in shot:
        return "glance"
    return "drive"


def pose_swing(shot, foot, u, ball_z=0.6, lofted=False):
    """u: seconds since the button press; contact happens at u=0.14."""
    fam = swing_family(shot)
    cg, cd, fg, fd = SWINGS[fam]
    cg, fg = V(*cg), V(*fg)
    cd, fd = V(*cd), V(*fd)
    if fam in ("drive", "defend", "glance", "cut", "pull"):
        dz = min(0.55, max(-0.28, ball_z - (0.45 if fam in ("drive", "defend", "glance") else 0.9))) * 0.55
        cg = cg + Vec3(0, 0, dz)
    if lofted:
        fg = fg + Vec3(0.05, -0.05, 0.12)
    if u < 0.14:
        k = smooth(u / 0.14)
        grip = mix(V(0.33, 0.06, 1.16), cg, k)
        d = mix(V(0.75, -0.30, 0.85), cd, k)
        if fam == "drive":                      # swing comes down through the line
            d = mix(d, V(0.6, 0.1, -0.5), math.sin(math.pi * k) * 0.55)
        move = k
    else:
        k = smooth((u - 0.14) / 0.30)
        grip = mix(cg, fg, k)
        d = mix(cd, fd, k)
        if fam == "drive":
            d = mix(d, V(-0.8, 0.3, -0.1), math.sin(math.pi * k) * 0.8)
        move = 1.0
    hip_z, lean = 0.87, 0.30
    feet = [V(-0.20, 0.0, 0), V(0.20, 0.0, 0)]
    hx = 0.0
    if fam == "sweep" or fam == "reverse":
        hip_z = 0.87 - 0.36 * move
        feet = [V(-0.20 - 0.40 * move, 0.12 * move, 0), V(0.20 + 0.28 * move, -0.08 * move, 0)]
        lean = 0.45
    elif foot == "front":
        feet = [V(-0.20 - 0.38 * move, 0.16 * move, 0), V(0.20, 0.0, 0)]
        hip_z = 0.87 - 0.08 * move
        hx = -0.18 * move
    elif foot == "back":
        feet = [V(-0.20 + 0.14 * move, -0.04 * move, 0), V(0.20 + 0.24 * move, -0.10 * move, 0)]
        hip_z = 0.87 + 0.05 * move
        hx = 0.10 * move
    p = _base(hip=V(hx, 0, hip_z), lean=lean, feet=feet,
              hands=[grip + Vec3(-0.03, 0, 0.0), grip + Vec3(0.03, 0, -0.07)])
    p["bat"] = (grip + Vec3(0, 0, 0.03), tuple(d))
    p["look"] = 68.0 - 45.0 * smooth((u - 0.2) / 0.4)
    if fam in ("pull", "sweep") and u > 0.14:
        p["twist"] = -0.8 * smooth((u - 0.14) / 0.3)
    elif fam == "drive" and u > 0.14:
        p["twist"] = 0.45 * smooth((u - 0.14) / 0.3)
    return p


def pose_keeper(t, up=0.0):
    z = 0.55 + 0.3 * up
    p = _base(z, 0.55 - 0.3 * up, [V(-0.30, 0, 0), V(0.30, 0, 0)],
              [V(-0.08, 0.45, z - 0.05 + 0.4 * up), V(0.08, 0.45, z - 0.05 + 0.4 * up)])
    return p


def pose_pickup(k):
    s = math.sin(math.pi * min(1.0, max(0.0, k)))
    return _base(0.93 - 0.45 * s, 0.1 + 1.0 * s, [V(-0.18, 0.1, 0), V(0.18, -0.25 * s, 0)],
                 [V(-0.10, 0.45 * s, 0.85 - 0.7 * s), V(0.10, 0.45 * s, 0.85 - 0.7 * s)])


def pose_throw(k):
    k = min(1.0, max(0.0, k))
    if k < 0.4:
        h = mix(V(0.3, 0.1, 1.2), V(0.35, -0.45, 1.6), smooth(k / 0.4))
    else:
        h = mix(V(0.35, -0.45, 1.6), V(-0.05, 0.62, 0.95), smooth((k - 0.4) / 0.35))
    p = _base(0.88, -0.1 + 0.6 * smooth((k - 0.4) / 0.4), [V(-0.16, 0.45, 0), V(0.16, -0.35, 0)],
              [V(-0.25, 0.45 - 0.5 * smooth((k - 0.4) / 0.4), 1.25), h])
    p["twist"] = -0.6 + 1.0 * smooth((k - 0.35) / 0.4)
    return p


def pose_catch(k):
    k = smooth(k)
    return _base(0.93 + 0.08 * k, -0.05, [V(-0.2, 0, 0.06 * k), V(0.2, 0, 0)],
                 [V(-0.09, 0.30, 0.9 + 0.8 * k), V(0.09, 0.30, 0.9 + 0.8 * k)])


def pose_celebrate(t):
    j = abs(math.sin(t * 6.0))
    return _base(0.93 + 0.16 * j, -0.08, [V(-0.2, 0, 0.18 * j), V(0.2, 0, 0.1 * j)],
                 [V(-0.42, 0.05, 1.95 + 0.14 * j), V(0.42, 0.05, 1.95 + 0.14 * j)])


def pose_umpire(signal, t):
    p = _base(0.93, 0.02)
    k = smooth(t / 0.4)
    left, right = p["hands"]
    if signal == "out":
        right = mix(right, V(0.24, 0.20, 1.98), k)
    elif signal == "six":
        left, right = mix(left, V(-0.22, 0.02, 2.05), k), mix(right, V(0.22, 0.02, 2.05), k)
    elif signal == "four":
        right = mix(right, V(0.25 + 0.35 * math.sin(t * 9), 0.45, 1.25), k)
    elif signal == "wide":
        left, right = mix(left, V(-0.80, 0.0, 1.42), k), mix(right, V(0.80, 0.0, 1.42), k)
    elif signal == "noball":
        right = mix(right, V(0.80, 0.0, 1.42), k)
    elif signal in ("bye", "legbye"):
        right = mix(right, V(0.22, 0.02, 2.0), k)
    p["hands"] = [left, right]
    return p
''', 2186)


# ============================== module: ui ==============================
_SOURCES['ui'] = (r'''"""Keyboard / mouse / gamepad menus and small HUD helpers."""
import os

from direct.gui.DirectGui import DirectFrame
from direct.gui.OnscreenText import OnscreenText
from panda3d.core import Filename, TextNode, TransparencyAttrib

GOLD = (1.0, 0.82, 0.25, 1)
WHITE = (0.96, 0.97, 1.0, 1)
GREY = (0.62, 0.66, 0.74, 1)
CYAN = (0.55, 0.88, 1.0, 1)
PANEL = (0.02, 0.04, 0.10, 0.84)


def load_fonts(loader):
    """Use a system font when present; fall back to the built-in one."""
    windir = os.environ.get("WINDIR", "C:\\Windows")
    found = {}
    for key, names in (("bold", ["segoeuib.ttf", "arialbd.ttf"]), ("body", ["segoeui.ttf", "arial.ttf"])):
        paths = [os.path.join(windir, "Fonts", n) for n in names]
        paths.append("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if key == "bold" else ""))
        for p in paths:
            if os.path.exists(p):
                try:
                    f = loader.loadFont(Filename.fromOsSpecific(p).getFullpath())
                    f.setPixelsPerUnit(64)
                    found[key] = f
                    break
                except (OSError, IOError):
                    continue
    return found.get("body"), found.get("bold")


def text(parent, s, pos, scale=0.05, color=WHITE, align=TextNode.ACenter, font=None, shadow=True,
         wordwrap=None):
    kw = dict(parent=parent, text=s, pos=pos, scale=scale, fg=color, align=align, mayChange=True)
    if font:
        kw["font"] = font
    if shadow:
        kw["shadow"] = (0, 0, 0, 0.7)
    if wordwrap:
        kw["wordwrap"] = wordwrap
    return OnscreenText(**kw)


def panel(parent, frame, color=PANEL, pos=(0, 0, 0)):
    f = DirectFrame(parent=parent, frameSize=frame, frameColor=color, pos=pos, state="disabled")
    f.setTransparency(TransparencyAttrib.MAlpha)
    return f


class Item:
    def __init__(self, label, action=None, choices=None, index=0, on_change=None, text_value=None,
                 info=False, key=None):
        self.label = label
        self.action = action
        self.choices = choices
        self.index = index if not choices else max(0, min(index, len(choices) - 1))
        self.on_change = on_change
        self.text_value = text_value          # None unless this is an editable name
        self.info = info
        self.key = key

    @property
    def value(self):
        if self.choices:
            return self.choices[self.index]
        return self.text_value

    def selectable(self):
        return not self.info


class Menu:
    ROWS = 11
    STEP = 0.096

    def __init__(self, app, title, items, subtitle="", back=None, body="", wide=False):
        self.app = app
        self.title = title
        self.items = items
        self.back = back
        self.top = 0
        self.editing = False
        self.sel = next((i for i, it in enumerate(items) if it.selectable()), 0)
        self.root = app.aspect2d.attachNewNode("menu")
        w = 1.34 if wide else 1.02
        self.w = w
        panel(self.root, (-w, w, -0.93, 0.95))
        panel(self.root, (-w, w, 0.946, 0.956), GOLD)
        text(self.root, title, (0, 0.82), 0.098, GOLD, font=app.bold)
        if subtitle:
            text(self.root, subtitle, (0, 0.73), 0.043, CYAN, font=app.font)
        self.body_lines = body.count("\n") + 1 if body else 0
        self.y0 = 0.62
        if body:
            mono = app.mono
            text(self.root, body, (-w + 0.08, 0.64), 0.040, WHITE, TextNode.ALeft, font=mono, shadow=False)
            self.y0 = 0.62 - self.body_lines * 0.045 - 0.05
        self.rows_fit = max(2, min(self.ROWS, int((self.y0 + 0.80) / self.STEP) + 1))
        self.widgets = self.root.attachNewNode("rows")
        text(self.root, "Up/Down select   Left/Right change   Enter confirm   Esc back", (0, -0.885), 0.033,
             GREY, font=app.font)
        self.draw()

    def draw(self):
        self.widgets.getChildren().detach()
        if self.sel < self.top:
            self.top = self.sel
        if self.sel >= self.top + self.rows_fit:
            self.top = self.sel - self.rows_fit + 1
        self.top = max(0, min(self.top, max(0, len(self.items) - self.rows_fit)))
        w = self.w
        font, bold = self.app.font, self.app.bold
        for row, it in enumerate(self.items[self.top:self.top + self.rows_fit]):
            i = row + self.top
            y = self.y0 - row * self.STEP
            chosen = i == self.sel and it.selectable()
            if chosen:
                panel(self.widgets, (-w + 0.04, w - 0.04, y - 0.026, y + 0.060), (0.10, 0.30, 0.75, 0.92))
            col = WHITE if it.selectable() else GREY
            if it.choices is None and it.text_value is None:
                text(self.widgets, it.label, (0, y), 0.048, GOLD if chosen else col, font=bold if chosen else font)
            else:
                text(self.widgets, it.label, (-w + 0.10, y), 0.046, col, TextNode.ALeft, font=font)
                val = str(it.value)
                if it.choices:
                    val = "<  %s  >" % val
                elif chosen and self.editing:
                    val += "_"
                text(self.widgets, val, (w - 0.10, y), 0.046, GOLD if chosen else CYAN, TextNode.ARight, font=bold)
        if self.top > 0:
            text(self.widgets, "^ more", (w - 0.14, self.y0 + 0.075), 0.032, GREY)
        if self.top + self.rows_fit < len(self.items):
            text(self.widgets, "more v", (w - 0.14, self.y0 - self.rows_fit * self.STEP + 0.03), 0.032, GREY)

    def destroy(self):
        self.root.removeNode()

    def move(self, step):
        if not any(i.selectable() for i in self.items):
            return
        self.editing = False
        while True:
            self.sel = (self.sel + step) % len(self.items)
            if self.items[self.sel].selectable():
                break
        self.app.sound.play("click", 0.3)
        self.draw()

    def change(self, step):
        it = self.items[self.sel]
        if it.choices:
            it.index = (it.index + step) % len(it.choices)
            self.app.sound.play("click", 0.3)
            if it.on_change:
                it.on_change(it)
            if self.app.menu is self:
                self.draw()

    def activate(self):
        it = self.items[self.sel]
        if it.text_value is not None:
            self.editing = not self.editing
            self.draw()
        elif it.action:
            self.app.sound.play("click", 0.6)
            it.action()
        elif it.choices:
            self.change(1)

    def key(self, ch):
        """Typed characters while editing a name."""
        if not self.editing:
            return
        it = self.items[self.sel]
        if ch in ("\b", "\x7f"):
            it.text_value = it.text_value[:-1]
        elif ch in ("\r", "\n", "\x1b"):
            return
        elif (ch.isalnum() or ch in " .'-") and len(it.text_value) < 24:
            it.text_value += ch
        if it.on_change:
            it.on_change(it)
        self.draw()

    def row_at(self, mx, my):
        """Item index under the mouse (aspect2d coordinates), or None."""
        if abs(mx) > self.w - 0.04:
            return None
        row = int((self.y0 + 0.06 - my) // self.STEP)
        if 0 <= row < self.rows_fit and self.top + row < len(self.items):
            i = self.top + row
            return i if self.items[i].selectable() else None
        return None

    def hover(self, mx, my):
        i = self.row_at(mx, my)
        if i is not None and i != self.sel and not self.editing:
            self.sel = i
            self.draw()

    def click(self, mx, my, back=False):
        i = self.row_at(mx, my)
        if i is None:
            return
        self.sel = i
        it = self.items[i]
        if it.choices:
            # left of the value's middle (or a right click) steps backwards
            tn = TextNode("measure")
            if self.app.bold:
                tn.setFont(self.app.bold)
            middle = self.w - 0.10 - tn.calcWidth("<  %s  >" % it.value) * 0.046 / 2
            self.change(-1 if back or 0 < mx < middle else 1)
        elif not back:
            self.activate()

    def get(self, key):
        return next(i for i in self.items if i.key == key)
''', 3169)


# ============================== module: menus ==============================
_SOURCES['menus'] = (r'''"""Front-end screens: quick match, custom match, tournament, career, practice, team editor."""
import copy
import random

import data
import modes
import sim
from ui import Item, Menu

DIFF_LIST = list(data.DIFFICULTIES)
STADIUM_NAMES = ["%s, %s" % (s["name"], s["city"]) for s in data.STADIUMS]
FORMATS = [("2 Overs", 2), ("5 Overs", 5), ("T10", 10), ("T20", 20), ("One Day (50)", 50)]


class Menus:
    """Mixed into the application class."""

    def show(self, title, items, **kw):
        sel_key = None
        if self.menu:
            if self.menu.title == title:
                sel_key = (self.menu.sel, self.menu.top)
            self.menu.destroy()
            self.menu = None
        self.menu = Menu(self, title, items, **kw)
        if sel_key and sel_key[0] < len(items):
            self.menu.sel, self.menu.top = sel_key
            self.menu.draw()

    def close_menu(self):
        if self.menu:
            self.menu.destroy()
            self.menu = None

    def main_menu(self):
        self.enter_frontend()
        items = [Item("Quick Match", self.quick_menu), Item("International Tournament", self.tournament_menu),
                 Item("Career Mode", self.career_menu), Item("Practice", self.practice_menu),
                 Item("Custom Match", self.custom_menu), Item("Teams & Players", self.teams_menu),
                 Item("Controls", lambda: self.controls_menu(self.main_menu)),
                 Item("Settings", self.settings_menu), Item("Exit Game", self.quit_game)]
        self.show(data.TITLE, items, subtitle=data.CREDIT)

    def names(self):
        return [t["name"] for t in self.teams]

    def team(self, name):
        return copy.deepcopy(next(t for t in self.teams if t["name"] == name))

    def rating_text(self, name):
        bat, bowl, field = data.team_ratings(next(t for t in self.teams if t["name"] == name))
        return "BAT %d  BOWL %d  FIELD %d" % (bat, bowl, field)

    # -- quick and custom match -------------------------------------------------
    def quick_menu(self):
        self._match_setup("Quick Match", custom=False)

    def custom_menu(self):
        self._match_setup("Custom Match", custom=True)

    def _match_setup(self, title, custom):
        st = self.setup.setdefault(title, {"a": 0, "b": 1, "stad": 0, "fmt": 1 if custom else 3, "diff": 1,
                                           "time": 0, "pitch": 0, "weather": 0})
        names = self.names()

        def setter(key):
            def change(item):
                st[key] = item.index
                if key in ("a", "b"):
                    self._match_setup(title, custom)
            return change

        items = [Item("Your team", choices=names, index=st["a"], on_change=setter("a")),
                 Item(self.rating_text(names[st["a"]]), info=True),
                 Item("Opponent", choices=names, index=st["b"], on_change=setter("b")),
                 Item(self.rating_text(names[st["b"]]), info=True),
                 Item("Stadium", choices=STADIUM_NAMES, index=st["stad"], on_change=setter("stad"))]
        fmt = FORMATS
        items.append(Item("Overs" if custom else "Format", choices=[f[0] for f in fmt], index=st["fmt"],
                          on_change=setter("fmt")))
        items.append(Item("Difficulty", choices=DIFF_LIST, index=st["diff"], on_change=setter("diff")))
        if custom:
            items += [Item("Time of day", choices=["Day", "Night"], index=st["time"], on_change=setter("time")),
                      Item("Pitch", choices=list(data.PITCHES), index=st["pitch"], on_change=setter("pitch")),
                      Item("Weather", choices=list(data.WEATHERS), index=st["weather"],
                           on_change=setter("weather"))]

        def go():
            a, b = names[st["a"]], names[st["b"]]
            team_a, team_b = self.team(a), self.team(b)
            if a == b:
                team_b["name"] += " XI"
                team_b["color"], team_b["trim"] = team_b["trim"], team_b["color"]
            stad = data.STADIUMS[st["stad"]]
            if custom:
                pitch = list(data.PITCHES)[st["pitch"]]
                weather = list(data.WEATHERS)[st["weather"]]
                night = st["time"] == 1
            else:
                pitch = stad["pitch"]
                weather = random.choice(["Clear", "Clear", "Clear", "Overcast", "Humid", "Windy"])
                night = random.random() < 0.4
            cond = sim.Conditions(pitch, weather, night, stad["radius"], DIFF_LIST[st["diff"]])
            self.toss_menu(team_a, team_b, fmt[st["fmt"]][1], cond, stad, {"type": "single"})

        items.append(Item("PROCEED TO TOSS", go))
        self.show(title, items, back=self.main_menu, subtitle=data.CREDIT)

    def toss_menu(self, team_a, team_b, overs, cond, stadium, meta):
        match = sim.Match(team_a, team_b, overs, cond, random.Random(), knockout=meta.get("knockout", False))
        body = "%s  v  %s\n%s, %s   %d overs\nPitch: %s   Weather: %s   %s" % (
            team_a["name"], team_b["name"], stadium["name"], stadium["city"], overs,
            cond.pitch_name, cond.weather_name, "Night" if cond.night else "Day")
        back = meta.get("back", self.main_menu)

        def call(side):
            coin = match.toss(side)
            if match.toss_winner == 0:
                self.show("Toss", [Item("Bat first", lambda: go(0, "bat")),
                                   Item("Bowl first", lambda: go(1, "bowl"))],
                          body=body, subtitle="The coin shows %s - you won the toss!" % coin)
            else:
                decide = "bat" if match.rng.random() < (0.3 if cond.pitch_name == "Green" else 0.55) else "bowl"
                first = 1 if decide == "bat" else 0
                self.show("Toss", [Item("Play", lambda: go(first, decide))], body=body,
                          subtitle="%s: %s won the toss and will %s first" % (coin, team_b["name"], decide))

        def go(first, decide):
            match.decision = decide
            match.start(first)
            self.start_match(match, stadium, meta)

        self.show("Toss", [Item("Call Heads", lambda: call("Heads")), Item("Call Tails", lambda: call("Tails"))],
                  body=body, back=back, subtitle="Your call")

    # -- tournament -------------------------------------------------------------
    def tournament_menu(self):
        saved = modes.load_json("tournament.json", None)
        items = []
        if saved and saved.get("stage") != "Complete":
            items.append(Item("Continue %s (%s)" % (saved["kind"], saved["user"]),
                              lambda: self.tournament_hub(modes.Tournament(saved))))
        for kind, info in modes.TOURNAMENTS.items():
            items.append(Item("New %s" % kind, lambda k=kind: self.tournament_setup(k)))
        self.show("International Tournament", items, back=self.main_menu)

    def tournament_setup(self, kind):
        info = modes.TOURNAMENTS[kind]
        names = modes.ASIA if kind == "Asia Cup" else self.names()
        labels = ["2 overs", "5 overs", "10 overs", "20 overs", "50 overs"]
        st = self.setup.setdefault("T" + kind, {"team": 0, "overs": data.OVER_CHOICES.index(5), "diff": 1})

        def setter(key):
            def change(item):
                st[key] = item.index
            return change

        def go():
            t = modes.Tournament.create(kind, names[st["team"]], self.names(), data.OVER_CHOICES[st["overs"]],
                                        DIFF_LIST[st["diff"]])
            modes.save_json("tournament.json", t.s)
            self.tournament_hub(t)

        self.show("New %s" % kind, [
            Item("Your team", choices=names, index=st["team"], on_change=setter("team")),
            Item("Overs per side", choices=labels, index=st["overs"], on_change=setter("overs")),
            Item("Difficulty", choices=DIFF_LIST, index=st["diff"], on_change=setter("diff")),
            Item("Official length is %d overs" % info["overs"], info=True),
            Item("START TOURNAMENT", go)], back=self.tournament_menu)

    def tournament_hub(self, t):
        self.enter_frontend()
        by_name = {x["name"]: x for x in self.teams}
        if any(n not in by_name for n in t.s["teams"]):
            self.show("Tournament", [Item("A saved team no longer exists - back", self.tournament_menu)])
            return
        fx = t.simulate_until_user(by_name)
        modes.save_json("tournament.json", t.s)
        s = t.s
        lines = []
        for gi, group in enumerate(s["groups"]):
            lines.append("GROUP %s               P  W  L  T  Pts    NRR" % "AB"[gi])
            for n in t.standings(group):
                r = s["table"][n]
                lines.append("%-1s%-19s %2d %2d %2d %2d  %3d  %+6.2f" % (
                    ">" if n == s["user"] else " ", n[:19], r["p"], r["w"], r["l"], r["t"], r["pts"], t.nrr(n)))
        ko = [f for f in s["fixtures"] if not f["stage"].startswith("Group")]
        for f in ko[-4:]:
            lines.append("%-13s %s v %s%s" % (f["stage"], f["a"], f["b"],
                                              ("  - " + f["winner"]) if f["done"] else ""))
        items = []
        if s["stage"] == "Complete":
            sub = "CHAMPIONS: %s%s" % (s["champion"], "  - that's you!" if s["champion"] == s["user"] else "")
        elif fx:
            sub = "%s: %s v %s  (%d overs, %s)" % (fx["stage"], fx["a"], fx["b"], s["overs"], s["difficulty"])
            items.append(Item("Play this match", lambda: self.tournament_play(t, fx)))
            items.append(Item("Simulate this match", lambda: self.tournament_sim(t, fx)))
        else:
            sub = "Your team has been knocked out"
            items.append(Item("Finish the tournament", lambda: self.tournament_finish(t)))
        items.append(Item("Save & return to menu", self.main_menu))
        self.show(s["kind"], items, subtitle=sub, body="\n".join(lines), wide=True, back=self.main_menu)

    def tournament_sim(self, t, fx):
        by_name = {x["name"]: x for x in self.teams}
        r = modes.quick_result(by_name[fx["a"]], by_name[fx["b"]], t.s["overs"], random.Random())
        t.record(fx, (fx["a"], fx["b"])[r["winner"]], r["scores"], r["wickets"], r["balls"])
        self.tournament_hub(t)

    def tournament_finish(self, t):
        by_name = {x["name"]: x for x in self.teams}
        rng = random.Random()
        while t.next_fixture():
            fx = t.next_fixture()
            r = modes.quick_result(by_name[fx["a"]], by_name[fx["b"]], t.s["overs"], rng)
            t.record(fx, (fx["a"], fx["b"])[r["winner"]], r["scores"], r["wickets"], r["balls"])
        self.tournament_hub(t)

    def tournament_play(self, t, fx):
        user = t.s["user"]
        opp = fx["b"] if fx["a"] == user else fx["a"]
        stad = random.choice(data.STADIUMS)
        cond = sim.Conditions(stad["pitch"], random.choice(["Clear", "Clear", "Overcast", "Humid"]),
                              random.random() < 0.5, stad["radius"], t.s["difficulty"])
        meta = {"type": "tournament", "tournament": t, "fixture": fx,
                "knockout": not fx["stage"].startswith("Group"), "back": lambda: self.tournament_hub(t)}
        self.toss_menu(self.team(user), self.team(opp), t.s["overs"], cond, stad, meta)

    # -- career -----------------------------------------------------------------
    def career_menu(self):
        c = modes.load_json("career.json", None)
        if c:
            self.career_hub(c)
        else:
            self.career_create()

    def career_create(self):
        styles = ["RF", "RFM", "LF", "LFM", "OB", "LB", "SLA", "CW", "-"]
        st = self.setup.setdefault("career", {"name": "Rising Star", "role": 0, "hand": 0, "style": 1, "country": 0})

        def setter(key):
            def change(item):
                st[key] = item.text_value if item.text_value is not None else item.index
            return change

        def go():
            c = modes.new_career(st["name"].strip() or "Rising Star", data.ROLES[st["role"]], "RL"[st["hand"]],
                                 styles[st["style"]], data.TEAM_NAMES[st["country"]])
            modes.save_json("career.json", c)
            self.career_hub(c)

        self.show("Create Your Player", [
            Item("Name (Enter to type)", text_value=st["name"], on_change=setter("name")),
            Item("Role", choices=["Batter", "Wicketkeeper", "All-rounder", "Bowler"], index=st["role"],
                 on_change=setter("role")),
            Item("Bats", choices=["Right-handed", "Left-handed"], index=st["hand"], on_change=setter("hand")),
            Item("Bowling", choices=[data.STYLE_NAMES[x] for x in styles], index=st["style"],
                 on_change=setter("style")),
            Item("Country", choices=data.TEAM_NAMES, index=st["country"], on_change=setter("country")),
            Item("BEGIN CAREER", go)], back=self.main_menu)

    def career_hub(self, c):
        self.enter_frontend()
        lv = modes.LEVELS[c["level"]]
        s = c["stats"]
        avg = s["runs"] / s["outs"] if s["outs"] else float(s["runs"])
        sr = s["runs"] * 100.0 / s["balls"] if s["balls"] else 0.0
        econ = s["conceded"] * 6.0 / s["balls_bowled"] if s["balls_bowled"] else 0.0
        nxt = "Top level reached" if c["level"] == 3 else "%d / %d selection points for %s" % (
            c["selection"], modes.LEVELS[c["level"] + 1]["need"], modes.LEVELS[c["level"] + 1]["name"])
        body = ("Matches %-4d Runs %-5d High %-4d Avg %-6.1f SR %.1f\n"
                "50s %-3d 100s %-3d 4s %-4d 6s %-4d Catches %d\n"
                "Wickets %-4d Economy %-5.2f Wins %-4d Player of Match %d\n"
                "%s\nRecent: %s") % (s["matches"], s["runs"], s["high"], avg, sr, s["fifties"], s["hundreds"],
                                     s["fours"], s["sixes"], s["catches"], s["wickets"], econ, s["wins"],
                                     s["potm"], nxt, " | ".join(c["log"][-2:]) or "-")

        def upgrade(key):
            if modes.spend_point(c, key):
                modes.save_json("career.json", c)
            self.career_hub(c)

        items = [Item("PLAY NEXT MATCH  (%d overs)" % lv["overs"], lambda: self.career_play(c)),
                 Item("Train batting   %d" % c["bat"], lambda: upgrade("bat")),
                 Item("Train bowling   %d" % c["bowl"], lambda: upgrade("bowl")),
                 Item("Train fielding  %d" % c["field"], lambda: upgrade("field")),
                 Item("Achievements (%d/%d)" % (len(c["achievements"]), len(modes.ACHIEVEMENTS)),
                      lambda: self.achievements_menu(c)),
                 Item("Retire and start a new career", lambda: self.career_reset(c)),
                 Item("Return to menu", self.main_menu)]
        self.show("%s - %s" % (c["name"], lv["name"]), items, body=body, back=self.main_menu, wide=True,
                  subtitle="%d skill point(s) to spend" % c["points"])

    def career_reset(self, c):
        def yes():
            modes.save_json("career.json", None)
            self.career_create()
        self.show("Retire %s?" % c["name"], [Item("No, keep playing", lambda: self.career_hub(c)),
                                             Item("Yes, delete this career", yes)],
                  back=lambda: self.career_hub(c))

    def achievements_menu(self, c):
        lines = ["%s %-18s %s" % ("[x]" if k in c["achievements"] else "[ ]", n, d)
                 for k, n, d in modes.ACHIEVEMENTS]
        self.show("Achievements", [Item("Back", lambda: self.career_hub(c))], body="\n".join(lines), wide=True,
                  back=lambda: self.career_hub(c))

    def career_play(self, c):
        rng = random.Random()
        by_name = {x["name"]: x for x in self.teams}
        if c["country"] not in by_name:
            c["country"] = data.TEAM_NAMES[0]
        mine, opp, slot = modes.career_teams(c, by_name, rng)
        lv = modes.LEVELS[c["level"]]
        stad = rng.choice(data.STADIUMS)
        cond = sim.Conditions(stad["pitch"], rng.choice(["Clear", "Clear", "Overcast"]), rng.random() < 0.3,
                              stad["radius"], lv["difficulty"])
        match = sim.Match(mine, opp, lv["overs"], cond, rng)
        match.start(rng.randint(0, 1))
        self.start_match(match, stad, {"type": "career", "career": c, "slot": slot, "catches": 0})

    # -- practice ---------------------------------------------------------------
    def practice_menu(self):
        st = self.setup.setdefault("practice", {"bowler": 0, "diff": 1, "stad": 0})

        def setter(key):
            def change(item):
                st[key] = item.index
            return change

        def go(kind):
            self.start_practice(kind, st["bowler"], DIFF_LIST[st["diff"]], data.STADIUMS[st["stad"]])

        self.show("Practice", [
            Item("Batting Practice", lambda: go("bat")), Item("Bowling Practice", lambda: go("bowl")),
            Item("Fielding Practice", lambda: go("field")), Item("Target Hitting", lambda: go("target")),
            Item("Free Practice Nets", lambda: go("nets")),
            Item("Bowler to face", choices=["Mixed", "Fast", "Spin"], index=st["bowler"], on_change=setter("bowler")),
            Item("Difficulty", choices=DIFF_LIST, index=st["diff"], on_change=setter("diff")),
            Item("Ground", choices=STADIUM_NAMES, index=st["stad"], on_change=setter("stad"))],
            back=self.main_menu)

    # -- teams and players ------------------------------------------------------
    def teams_menu(self):
        items = [Item(n, lambda nm=n: self.team_edit(self.team(nm))) for n in self.names()]
        items.append(Item("+ Create a custom team", self.team_new))
        self.show("Teams & Players", items, back=self.main_menu)

    def team_new(self):
        st = {"name": "My Legends"}

        def change(item):
            st["name"] = item.text_value

        def go():
            name = st["name"].strip() or "My Legends"
            base, k = name, 2
            while name in self.names():
                name = "%s %d" % (base, k)
                k += 1
            t = modes.new_custom_team(name)
            modes.store_team(t)
            self.teams = modes.load_teams()
            self.team_edit(self.team(name))

        self.show("New Team", [Item("Team name (Enter to type)", text_value=st["name"], on_change=change),
                               Item("CREATE TEAM", go)], back=self.teams_menu)

    def team_edit(self, t):
        lines = ["#  %-24s %-4s %s %-4s BAT BWL FLD  Mat  Runs  Avg   Wkt" % ("Player", "Role", "H", "Bowl")]
        for i, p in enumerate(t["players"]):
            s = p["stats"]
            lines.append("%-2d %-24s %-4s %s %-4s %3d %3d %3d %4d %5d %5.1f %4d" % (
                i + 1, p["name"][:24], p["role"], p["hand"], p["style"], p["bat"], p["bowl"], p["field"],
                s["matches"], s["runs"], s["avg"], s["wickets"]))
        items = [Item("Edit %d. %s" % (i + 1, p["name"]), lambda k=i: self.player_edit(t, k))
                 for i, p in enumerate(t["players"])]
        items.append(Item("Done", self.teams_menu))
        self.show(t["name"], items, body="\n".join(lines), wide=True, back=self.teams_menu,
                  subtitle="Batting order is the order listed")

    def player_edit(self, t, k):
        p = t["players"][k]
        ratings = list(range(5, 100, 1))

        def change(item):
            if item.key == "name":
                p["name"] = item.text_value
            elif item.key == "role":
                p["role"] = item.value
            elif item.key == "hand":
                p["hand"] = item.value
            elif item.key == "style":
                p["style"] = data.BOWL_STYLES[item.index]
            else:
                p[item.key] = item.value

        def save():
            p["name"] = p["name"].strip() or "Player %d" % (k + 1)
            modes.store_team(t)
            self.teams = modes.load_teams()
            self.team_edit(self.team(t["name"]))

        def move(step):
            j = k + step
            if 0 <= j < 11:
                t["players"][k], t["players"][j] = t["players"][j], t["players"][k]
                save()

        items = [Item("Name (Enter to type)", text_value=p["name"], on_change=change, key="name"),
                 Item("Role", choices=data.ROLES, index=data.ROLES.index(p["role"]), on_change=change, key="role"),
                 Item("Bats", choices=["R", "L"], index=0 if p["hand"] == "R" else 1, on_change=change, key="hand"),
                 Item("Bowling", choices=[data.STYLE_NAMES[x] for x in data.BOWL_STYLES],
                      index=data.BOWL_STYLES.index(p["style"]), on_change=change, key="style")]
        for key, label in (("bat", "Batting rating"), ("bowl", "Bowling rating"), ("field", "Fielding rating")):
            items.append(Item(label, choices=ratings, index=max(0, p[key] - 5), on_change=change, key=key))
        items += [Item("Move up the order", lambda: move(-1)), Item("Move down the order", lambda: move(1)),
                  Item("SAVE PLAYER", save)]
        self.show("Edit Player", items, subtitle=t["name"], back=lambda: self.team_edit(self.team(t["name"])))

    # -- controls and settings ----------------------------------------------------
    def controls_menu(self, back):
        body = "\n".join([
            "BATTING            Keyboard / Mouse           Gamepad",
            "Aim direction      WASD or Arrows / Mouse     Left stick",
            "Ground shot        J or Left click            A",
            "Lofted shot        K or Right click           B",
            "Defend             L                          X",
            "Sweep / Reverse    I  /  O                    Y / LB",
            "Aggressive         hold Shift                 hold RB",
            "Front/Back foot    hold Q / E                 RT / LT",
            "Move in crease     Z / C (before release)     D-pad L/R",
            "Run / Turn back    R / F   (T = auto-run)     Y / X",
            "",
            "BOWLING",
            "Delivery type      1-7                        LB / RB",
            "Move target        WASD, Arrows or click      Left stick",
            "Bowl               Space, then Space again    A, A",
            "Field setting      G       Bowler: B          Y / X",
            "Manual fielding    M (WASD, J/K = throw)      Stick, X/Y",
            "",
            "Next ball Space/Enter   Scorecard Tab   Replay V   Pause Esc",
            "Sim over N     Fullscreen F11",
        ])
        self.show("Controls", [Item("Back", back)], body=body, wide=True, back=back)

    def settings_menu(self):
        s = self.settings

        def change(item):
            s[item.key] = item.index == 0
            modes.save_json("settings.json", s)
            self.apply_settings()

        items = [Item(label, choices=["On", "Off"], index=0 if s[k] else 1, on_change=change, key=k)
                 for k, label in (("sound", "Sound"), ("auto_run", "Auto running"),
                                  ("hints", "On-screen control hints"), ("high", "High detail crowd"),
                                  ("fullscreen", "Fullscreen"))]
        items.append(Item("Back", self.main_menu))
        self.show("Settings", items, back=self.main_menu)
''', 3393)


# ============================== module: app ==============================
_SOURCES['app'] = (r'''"""The 3D application: cameras, input, match flow, HUD, replays and practice."""
import math
import random
import sys

from direct.showbase.ShowBase import ShowBase
from panda3d.core import (ClockObject, InputDevice, LineSegs, ModifierButtons, Point2, Point3, TextNode,
                          TransparencyAttrib, Vec3, WindowProperties, loadPrcFileData)

import data
import gfx
import modes
import sim
from audio import Sounds
from menus import Menus
from ui import CYAN, GOLD, GREY, WHITE, Item, load_fonts, panel, text

COMMENTARY = {
    "6": ["That is MASSIVE - into the crowd!", "Clean as a whistle. Six!", "Out of the middle and gone!"],
    "4": ["Races away to the rope!", "Superb placement, four runs.", "No stopping that one!"],
    "bowled": ["Timber! The stumps are shattered!", "Through the gate - bowled him!"],
    "lbw": ["Trapped in front! Up goes the finger.", "Plumb! Had to go."],
    "caught": ["Taken! A fine catch.", "Straight to the fielder - gone!"],
    "run out": ["Direct and deadly - run out!", "A terrible mix-up, he's short!"],
    "stumped": ["Lightning work behind the stumps!"],
    "0": ["No run.", "Well bowled, nothing there.", "Solid, but no run.", "Dot ball."],
    "1": ["Just a single.", "Worked away for one."],
    "2": ["Good running, two more."],
    "3": ["Excellent running, three!"],
    "wide": ["Too wide - the umpire signals."], "noball": ["No ball! Free hit coming up."],
    "bye": ["Byes - that got away from the keeper."], "legbye": ["Off the pads, leg bye."],
}
BAT_KEYS = {"j": "ground", "k": "loft", "l": "defend", "i": "sweep", "o": "reverse"}
PAD_MAP = {"face_a": "pad_a", "face_b": "pad_b", "face_x": "pad_x", "face_y": "pad_y", "lshoulder": "pad_lb",
           "rshoulder": "shift", "start": "escape", "back": "v", "dpad_up": "arrow_up",
           "dpad_down": "arrow_down", "dpad_left": "arrow_left", "dpad_right": "arrow_right"}
TARGETS = [(32, 45, 25), (-28, 40, 25), (48, -5, 40), (-45, -18, 40), (6, 52, 60), (-2, 30, 15)]


class CricketApp(ShowBase, Menus):
    def __init__(self, offscreen=False, size=(1280, 720)):
        prc = ["window-title %s - %s" % (data.TITLE, data.CREDIT), "win-size %d %d" % size,
               "framebuffer-multisample 1", "multisamples 4", "sync-video true", "audio-library-name p3openal_audio",
               "notify-level warning", "default-directnotify-level warning", "textures-power-2 none",
               "model-cache-dir", "gl-coordinate-system default"]
        if offscreen:
            prc += ["window-type offscreen", "audio-library-name null", "framebuffer-multisample 0"]
        loadPrcFileData("", "\n".join(prc))
        ShowBase.__init__(self)
        if not self.win:
            raise RuntimeError("Could not open a 3D window. Please update your graphics driver.")
        self.disableMouse()
        self.settings = {"sound": True, "auto_run": True, "hints": True, "high": True, "fullscreen": False,
                         "manual_field": False}
        self.settings.update(modes.load_json("settings.json", {}))
        self.font, self.bold = load_fonts(self.loader)
        self.mono = self._mono_font()
        self.sound = Sounds(self, self.settings["sound"])
        self.teams = modes.load_teams()
        self.setup = {}
        self.menu = None
        self.stadium = None
        self.match = None
        self.meta = None
        self.practice = None
        self.state = "frontend"
        self.clock_t = 0.0
        self.held = set()
        self.pads = []
        self.world = self.render.attachNewNode("world")
        self.world.setTwoSided(True)
        self.actors = []
        self.hud = None
        self.overlay = None
        self.cam_pos = Point3(0, -40, 12)
        self.cam_look = Point3(0, 0, 1)
        self.fov = 40.0
        self.camLens.setNearFar(0.4, 1200.0)
        self.match_rng = random.Random()
        self._bind()
        self.apply_settings()
        self.taskMgr.add(self._tick, "tick")
        self.main_menu()

    def _mono_font(self):
        import os
        from panda3d.core import Filename
        windir = os.environ.get("WINDIR", "C:\\Windows")
        for p in (os.path.join(windir, "Fonts", "consola.ttf"), os.path.join(windir, "Fonts", "cour.ttf"),
                  "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"):
            if os.path.exists(p):
                try:
                    f = self.loader.loadFont(Filename.fromOsSpecific(p).getFullpath())
                    f.setPixelsPerUnit(48)
                    return f
                except (OSError, IOError):
                    pass
        return self.loader.loadFont("cmtt12.egg")

    # =============================================================== input
    def _bind(self):
        if self.mouseWatcherNode:
            self.mouseWatcherNode.setModifierButtons(ModifierButtons())
        if self.buttonThrowers:
            self.buttonThrowers[0].node().setModifierButtons(ModifierButtons())
        keys = list("abcdefghijklmnopqrstuvwxyz1234567") + [
            "arrow_up", "arrow_down", "arrow_left", "arrow_right", "space", "enter", "escape", "tab",
            "shift", "lshift", "rshift", "f11", "mouse1", "mouse3", "wheel_up", "wheel_down"]
        for k in keys:
            name = "shift" if k in ("lshift", "rshift") else k
            self.accept(k, self.on_key, [name])
            self.accept(k + "-up", self.on_key_up, [name])
        for k in ("arrow_up", "arrow_down", "arrow_left", "arrow_right"):
            self.accept(k + "-repeat", self.on_repeat, [k])
        if self.buttonThrowers:
            self.buttonThrowers[0].node().setKeystrokeEvent("keystroke")
        self.accept("keystroke", self.on_char)
        for dev in self.devices.getDevices(InputDevice.DeviceClass.gamepad):
            self.add_pad(dev)
        self.accept("connect-device", self.add_pad)
        self.accept("disconnect-device", self.remove_pad)
        for src, dst in PAD_MAP.items():
            self.accept("pad-" + src, self.on_key, [dst])
            self.accept("pad-" + src + "-up", self.on_key_up, [dst])

    def add_pad(self, device):
        if device.device_class == InputDevice.DeviceClass.gamepad and device not in self.pads:
            self.attachInputDevice(device, prefix="pad")
            self.pads.append(device)

    def remove_pad(self, device):
        if device in self.pads:
            self.detachInputDevice(device)
            self.pads.remove(device)

    def stick(self):
        for p in self.pads:
            x = p.findAxis(InputDevice.Axis.left_x).value
            y = p.findAxis(InputDevice.Axis.left_y).value
            if math.hypot(x, y) > 0.3:
                return x, y
        return 0.0, 0.0

    def trigger(self, axis):
        return any(p.findAxis(axis).value > 0.4 for p in self.pads)

    def direction_input(self):
        """(right, up) on screen from keys or the left stick."""
        h = self.held
        x = (1 if h & {"d", "arrow_right"} else 0) - (1 if h & {"a", "arrow_left"} else 0)
        y = (1 if h & {"w", "arrow_up"} else 0) - (1 if h & {"s", "arrow_down"} else 0)
        if not x and not y:
            x, y = self.stick()
        return x, y

    def mouse_pos(self):
        mw = self.mouseWatcherNode
        if mw and mw.hasMouse():
            m = mw.getMouse()
            return m.x * self.getAspectRatio(), m.y
        return None

    def on_char(self, ch):
        if self.menu:
            self.menu.key(ch)

    def on_repeat(self, k):
        if self.menu:
            self.on_key(k)

    def on_key_up(self, k):
        self.held.discard(k)

    def on_key(self, k):
        self.held.add(k)
        if k == "f11":
            self.settings["fullscreen"] = not self.settings["fullscreen"]
            modes.save_json("settings.json", self.settings)
            self.apply_settings()
            return
        if self.menu:
            self.menu_key(k)
        elif self.match:
            self.match_key(k)

    def menu_key(self, k):
        m = self.menu
        if m.editing:
            if k in ("enter", "escape", "mouse1", "pad_a", "pad_b"):
                m.editing = False
                m.draw()
            return
        if k in ("arrow_up", "w", "wheel_up"):
            m.move(-1)
        elif k in ("arrow_down", "s", "wheel_down"):
            m.move(1)
        elif k in ("arrow_left", "a", "pad_lb"):
            m.change(-10 if "shift" in self.held else -1)
        elif k in ("arrow_right", "d"):
            m.change(10 if "shift" in self.held else 1)
        elif k in ("enter", "space", "pad_a"):
            m.activate()
        elif k in ("escape", "pad_b"):
            if m.back:
                self.sound.play("click", 0.5)
                m.back()
        elif k in ("mouse1", "mouse3"):
            p = self.mouse_pos()
            if p:
                m.click(p[0], p[1], back=k == "mouse3")

    # =============================================================== scene
    def apply_settings(self):
        self.sound.enabled = self.settings["sound"]
        self.sound.crowd(self.settings["sound"])
        if self.win and hasattr(self.win, "requestProperties"):
            full = bool(self.settings["fullscreen"])
            cur = self.win.getProperties() if hasattr(self.win, "getProperties") else None
            if cur is not None and cur.getFullscreen() != full:
                wp = WindowProperties()
                wp.setFullscreen(full)
                if full:
                    wp.setSize(self.pipe.getDisplayWidth(), self.pipe.getDisplayHeight())
                else:
                    wp.setSize(1280, 720)
                self.win.requestProperties(wp)

    def load_stadium(self, info, cond):
        if self.stadium:
            self.stadium.destroy()
        fog = gfx.apply_lighting(self.render, cond.night, cond.weather_name)
        self.setBackgroundColor(fog[0], fog[1], fog[2], 1)
        self.stadium = gfx.Stadium(self.render, info, cond, low=not self.settings["high"])

    def clear_actors(self):
        for a in self.actors:
            a.destroy()
        self.actors = []
        self.world.getChildren().detach()
        self.world.setSx(1)
        if self.target_node:
            self.target_node.removeNode()
            self.target_node = None

    def enter_frontend(self):
        """Leave any match and show the menu backdrop."""
        self.match = None
        self.meta = None
        self.practice = None
        self.state = "frontend"
        self.destroy_hud()
        self.clear_actors()
        if not self.stadium or self.stadium.info is not data.STADIUMS[0]:
            self.load_stadium(data.STADIUMS[0], sim.Conditions("Flat", "Clear", True, data.STADIUMS[0]["radius"]))
        self.stadium.set_nets(False)
        for s in self.stadium.stumps:
            s.reset()
        self.stadium.set_screen(data.TITLE)
        self.sound.crowd(True, 0.14)

    def quit_game(self):
        modes.save_json("settings.json", self.settings)
        self.userExit()

    # =============================================================== match setup
    def start_match(self, match, stadium, meta):
        self.close_menu()
        self.match, self.meta = match, meta
        self.practice = None
        self.load_stadium(stadium, match.cond)
        self.stadium_info = stadium
        self.match_rng = match.rng
        self.build_hud()
        self.sound.crowd(True, 0.22)
        self.begin_innings()

    def make_kit(self, team, index, batting, keeper=False):
        p = team["players"][index]
        col = team["color"]
        dark = [c * 0.72 for c in col[:3]]
        skin = sum(map(ord, p["name"])) % 4
        if batting:
            return gfx.Player(self.world, col, dark, skin, helmet=col, bat=True, pads=True,
                              gloves=(0.95, 0.95, 0.95))
        if keeper:
            return gfx.Player(self.world, col, dark, skin, helmet=team["trim"], pads=True,
                              gloves=(0.95, 0.55, 0.1))
        return gfx.Player(self.world, col, dark, skin, cap=team["trim"])

    def build_actors(self):
        self.clear_actors()
        inn = self.match.inn
        self.bat_actors = {}
        self.field_actors = [self.make_kit(inn.opp, i, False, p["role"] == "WK")
                             for i, p in enumerate(inn.opp["players"])]
        self.keeper_index = None
        self.umpires = [gfx.Player(self.world, (0.93, 0.36, 0.56), (0.1, 0.1, 0.12), 2, cap=(0.95, 0.95, 0.95))
                        for _ in range(2)]
        self.umpires[0].place(0.5, sim.BOWLER_Y + 2.3, 180)
        self.umpires[1].place(-19.0, sim.STRIKER_Y + 1.2, -90)
        self.actors = self.field_actors + self.umpires
        from panda3d.core import NodePath
        m = gfx.Mesh("ball")
        white = self.match.overs <= 50
        m.ball((0, 0, 0), 0.075, 0.075, 0.075, (0.98, 0.98, 0.94) if white else (0.7, 0.05, 0.05))
        self.ball = m.node(self.world)
        sh = gfx.Mesh("bshadow")
        for i in range(12):
            a, b = math.tau * i / 12, math.tau * (i + 1) / 12
            ids = [sh.vert((0, 0, 0), (0, 0, 1), (0, 0, 0, 0.55)),
                   sh.vert((0.13 * math.cos(a), 0.13 * math.sin(a), 0), (0, 0, 1), (0, 0, 0, 0.15)),
                   sh.vert((0.13 * math.cos(b), 0.13 * math.sin(b), 0), (0, 0, 1), (0, 0, 0, 0.15))]
            sh.tris.addVertices(*ids)
        self.ball_shadow = gfx.unlit(sh.node(self.world))
        self.ball_shadow.setTransparency(TransparencyAttrib.MAlpha)
        mk = LineSegs()
        mk.setThickness(3)
        mk.setColor(1, 0.9, 0.15, 1)
        for r in (0.28, 0.12):
            for i in range(25):
                a = math.tau * i / 24
                (mk.moveTo if i == 0 else mk.drawTo)(r * math.cos(a), r * math.sin(a), 0.03)
        self.marker = gfx.unlit(self.world.attachNewNode(mk.create()))
        self.marker.hide()
        self.trail = self.world.attachNewNode("trail")
        self.trail_points = []
        del NodePath

    def batter_actor(self, i):
        if i not in self.bat_actors:
            a = self.make_kit(self.match.inn.team, i, True)
            self.bat_actors[i] = a
            self.actors.append(a)
        return self.bat_actors[i]

    def begin_innings(self):
        self.build_actors()
        self.field_setting = "Balanced"
        self.auto_sim_note = ""
        self.stadium.set_nets(False)
        self.next_ball()

    # =============================================================== who is human
    def human_bats(self, inn=None):
        inn = inn or self.match.inn
        t = self.meta["type"]
        if t == "practice":
            return self.practice["kind"] in ("bat", "target", "nets")
        if t == "career":
            return bool(inn.team["players"][inn.striker].get("is_user"))
        return inn.bat_i == 0

    def human_bowls(self, inn=None):
        inn = inn or self.match.inn
        t = self.meta["type"]
        if t == "practice":
            return self.practice["kind"] == "bowl"
        if t == "career":
            return inn.bowler is not None and bool(inn.opp["players"][inn.bowler].get("is_user"))
        return inn.bowl_i == 0

    def human_fields(self):
        t = self.meta["type"]
        if t == "practice":
            return self.practice["kind"] == "field"
        if t == "career":
            return False
        return self.match.inn.bowl_i == 0

    def assign_bowler(self):
        """Make sure someone is bowling. Returns False when the user must choose."""
        inn = self.match.inn
        if inn.bowler is not None:
            return True
        t = self.meta["type"]
        if t == "career":
            me = next((i for i, p in enumerate(inn.opp["players"]) if p.get("is_user")), None)
            if me is not None and inn.opp["players"][me]["style"] != "-":
                gap = max(2, inn.overs // max(1, inn.quota))
                if (inn.balls // 6) % gap == 1 % gap and me in inn.available_bowlers():
                    inn.bowler = me
                    return True
            pool = [i for i in inn.available_bowlers() if i != me] or inn.available_bowlers()
            pick = inn.pick_bowler(self.match_rng)
            inn.bowler = pick if pick in pool else self.match_rng.choice(pool)
            return True
        if t != "practice" and inn.bowl_i == 0:
            return False
        inn.bowler = inn.pick_bowler(self.match_rng)
        return True

    # =============================================================== ball cycle
    def fast_forward(self, scope):
        """Instantly simulate: 'user' (career), 'over' or 'innings'."""
        m = self.match
        inn = m.inn
        start_over = inn.balls // 6
        balls = 0
        while balls < 700:
            if inn.complete():
                break
            self.assign_bowler_auto()
            if scope == "user" and (self.human_bats() or self.human_bowls()):
                break
            o = sim.simulate_ball(m)
            self.count_catch(inn, o)
            balls += 1
            if scope == "over" and inn.balls // 6 != start_over:
                break
        if balls:
            self.auto_sim_note = "Simulated to %d/%d (%s overs)" % (inn.runs, inn.wickets, inn.overs_text())
        return balls

    def count_catch(self, inn, o):
        if self.meta["type"] == "career" and o.wicket == "caught" and o.fielder is not None \
                and inn.opp["players"][o.fielder].get("is_user"):
            self.meta["catches"] += 1

    def assign_bowler_auto(self):
        inn = self.match.inn
        if inn.bowler is None:
            if self.meta["type"] == "career":
                self.assign_bowler()
            else:
                inn.bowler = inn.pick_bowler(self.match_rng)

    def next_ball(self):
        m = self.match
        self.clear_overlay()
        if self.meta["type"] == "practice":
            self.practice_reset_if_needed()
        elif m.inn.complete():
            self.finish_innings()
            return
        if self.meta["type"] == "career":
            self.assign_bowler_auto()
            if not (self.human_bats() or self.human_bowls()):
                self.fast_forward("user")
                if m.inn.complete():
                    self.finish_innings()
                    return
        if not self.assign_bowler():
            self.choose_bowler()
            return
        self.prepare_ball()

    def prepare_ball(self):
        inn, m = self.match.inn, self.match
        rng = self.match_rng
        self.bowler = inn.opp["players"][inn.bowler]
        self.batter = inn.team["players"][inn.striker]
        self.mirror = 1 if self.batter["hand"] == "R" else -1
        self.world.setSx(self.mirror)
        spin = self.bowler["style"] not in data.PACE
        if not self.human_bowls():
            self.field_setting = sim.choose_field(inn, rng)
        kind = self.practice["kind"] if self.meta["type"] == "practice" else None
        if kind in ("nets", "bowl"):
            self.fielders = sim.build_fielders(inn.opp, inn.bowler, "Balanced", False, spin)[:2]
        else:
            self.fielders = sim.build_fielders(inn.opp, inn.bowler, self.field_setting, inn.powerplay(), spin)
        self.cur_human_bat = self.human_bats()
        self.cur_human_bowl = self.human_bowls()
        self.state = "ready"
        self.t_state = 0.0
        self.shot = None
        self.live = None
        self.delivery = None
        self.contact = None
        self.outcome = None
        self.offset = 0.0
        self.swing_t = None
        self.meter_locked = None
        self.record = []
        self.trail_points = []
        self.applied = False
        self.pending_events = []
        for s in self.stadium.stumps:
            s.reset()
        if self.cur_human_bowl:
            types = sim.delivery_types(self.bowler["style"])
            self.dtype_i = min(getattr(self, "dtype_i", 0), len(types) - 1)
            if not hasattr(self, "aim_point"):
                self.aim_point = [0.1, 6.0]
        else:
            self.plan = sim.ai_delivery_plan(self.bowler, inn, m.cond, rng)
            if kind and self.practice["kind"] != "bowl":
                self.plan = sim.ai_delivery_plan(self.bowler, None, m.cond, rng)
        self.pace = self.bowler["style"] in data.PACE
        self.run_time_bowl = 1.9 if self.pace else 1.15
        self.place_field()
        self.stadium.set_screen("%s %d/%d  (%s)" % (inn.team["code"], inn.runs, inn.wickets, inn.overs_text()))
        self.set_commentary("")
        self.ghost_keeper(self.cur_human_bat)
        ump = self.umpires[0].root
        if self.cur_human_bowl:
            ump.setTransparency(TransparencyAttrib.MAlpha)
            ump.setAlphaScale(0.35)
        else:
            ump.setAlphaScale(1.0)
            ump.clearTransparency()
        self.update_hud()
        self.snap_camera()

    def bowler_hand(self):
        return -1 if self.bowler["style"] in ("LF", "LFM", "SLA", "CW") else 1

    def place_field(self):
        inn = self.match.inn
        used = set()
        for f in self.fielders:
            a = self.field_actors[f.index]
            used.add(f.index)
            a.root.show()
            a.root.setSx(self.mirror if f.role != "bowler" else self.mirror * self.bowler_hand())
            a.place(f.x, f.y)
            a.face(0 - f.x, sim.STRIKER_Y - f.y)
            if f.role == "keeper":
                a.face(0, 1)
                a.set_pose(gfx.pose_keeper(0.0))
        for i, a in enumerate(self.field_actors):
            if i not in used:
                a.root.hide()
        for a in self.bat_actors.values():
            a.root.hide()
        for i, end in ((inn.striker, 0), (inn.non_striker, 1)):
            a = self.batter_actor(i)
            a.root.show()
            hand = 1 if inn.team["players"][i]["hand"] == "R" else -1
            if end == 0:
                a.root.setSx(1)
                a.place(sim.STANCE_X, sim.CONTACT_Y, -90)
                a.set_pose(gfx.pose_stance())
            else:
                a.root.setSx(self.mirror * hand)
                a.place(1.5, sim.BOWLER_Y - 1.0, 180)
                a.set_pose(gfx.pose_idle(0.0))
        self.run_up_from = (-0.9 * self.bowler_hand() * self.mirror, sim.BOWLER_Y + (13.0 if self.pace else 3.5))
        self.bowler_actor = self.field_actors[inn.bowler]
        self.place_bowler(0.0)
        self.ball.hide()
        self.ball_shadow.hide()

    def ghost_keeper(self, on):
        """See-through keeper while batting so the ball is never hidden."""
        for f in self.fielders:
            if f.role == "keeper":
                a = self.field_actors[f.index].root
                if on:
                    a.setTransparency(TransparencyAttrib.MAlpha)
                    a.setAlphaScale(0.45)
                else:
                    a.setAlphaScale(1.0)
                    a.clearTransparency()

    def place_bowler(self, t):
        """t: seconds since the run-up started (release at run_time_bowl)."""
        a = self.bowler_actor
        T = self.run_time_bowl
        sx, sy = self.run_up_from
        hand = self.bowler_hand() * self.mirror
        end_x = -0.45 * hand
        stride = 0.42
        if t <= 0:
            a.place(sx, sy, 180)
            a.set_pose(gfx.pose_idle(self.clock_t))
            return
        k_action = (t - (T - stride)) / (stride / 0.6)
        u = min(1.0, t / T)
        y = sy + (sim.RELEASE_Y + 0.2 - sy) * u
        x = sx + (end_x - sx) * min(1.0, u * 1.2)
        if t > T:
            y = sim.RELEASE_Y + 0.2 - min(2.2, (t - T) * 3.0)
            x = end_x - min(1.4, (t - T) * 1.2) * hand
        a.place(x, y, 180)
        if k_action < 0:
            a.set_pose(gfx.pose_run(t * (10.5 if self.pace else 8.0), 1.0 if self.pace else 0.55))
        elif k_action < 1.35:
            a.set_pose(gfx.pose_bowl(min(1.0, k_action), spin=not self.pace))
        else:
            a.set_pose(gfx.pose_run(t * 8.0, 0.35))

    # -- human bowling ----------------------------------------------------------
    def start_runup(self):
        self.state = "runup"
        self.t_state = 0.0
        self.set_overlay_text("")
        self.marker.hide() if not self.cur_human_bowl else None

    def release(self):
        inn, cond, rng = self.match.inn, self.match.cond, self.match_rng
        bowler = self.bowler
        if self.cur_human_bowl:
            types = sim.delivery_types(bowler["style"])
            dtype = types[self.dtype_i]
            v = self.meter_locked
            if v is None:
                err, nb = 2.6, False
                self.flash_text("Released without timing - loose ball", GREY)
            else:
                err = 0.25 + abs(v - 0.85) * 6.0
                nb = v > 0.945 and bowler["style"] in data.PACE
                self.flash_text("PERFECT RELEASE" if abs(v - 0.85) < 0.035 else
                                "Good release" if abs(v - 0.85) < 0.09 else
                                "OVERSTEPPED!" if nb else "Poor release",
                                GOLD if abs(v - 0.85) < 0.09 else GREY)
            tx, ln = self.aim_point
            self.delivery = sim.execute_delivery(bowler, dtype, tx, ln, cond, rng, error=err,
                                                 mirror=self.mirror, no_ball=nb)
        else:
            dtype, tx, ln = self.plan
            acc = cond.diff["ai_acc"]
            self.delivery = sim.execute_delivery(bowler, dtype, tx, ln, cond, rng, error=acc, mirror=self.mirror)
        d = self.delivery
        self.speed_note = "%d km/h  %s" % (round(d.kmh), d.dtype)
        if not self.cur_human_bat:
            aggr = sim.ai_aggression(inn, inn.free_hit)
            self.shot = sim.ai_shot(d, self.batter, cond, rng, aggr, self.fielders)
            if self.shot.kind != "leave":
                self.swing_t = self.shot.press
                self.contact_preview()
        elif self.shot is not None:
            self.shot.press -= self.t_state          # pressed during the run-up: far too early
            self.swing_t = self.shot.press
        self.state = "flight"
        self.t_state = 0.0
        self.ball.show()
        self.ball_shadow.show()

    def contact_preview(self):
        """Stroke name and footwork for the swing animation."""
        d, s = self.delivery, self.shot
        foot = s.foot or sim.auto_foot(d)
        aim = s.aim
        bx, _, bz = d.pos(d.t_contact)
        if aim is None:
            aim = 40.0 if bx > 0.12 else (-45.0 if bx < -0.12 else 0.0)
        if s.kind == "sweep":
            aim = sim.clamp(aim, -150, -60) if aim < 0 else -90.0
        if s.kind == "reverse":
            aim = 110.0
        self.swing_name = sim.shot_name(s.kind, aim, foot, bz)
        self.swing_foot = foot
        self.swing_z = bz

    def play_shot(self, kind):
        if self.shot is not None or self.state not in ("runup", "flight"):
            return
        x, y = self.direction_input()
        aim = None
        if abs(x) > 0.2 or abs(y) > 0.2:
            aim = math.degrees(math.atan2(x * self.mirror, y))
        elif self.mouse_aim is not None:
            aim = self.mouse_aim
        foot = None
        if "q" in self.held or self.trigger(InputDevice.Axis.right_trigger):
            foot = "front"
        elif "e" in self.held or self.trigger(InputDevice.Axis.left_trigger):
            foot = "back"
        # the key arrived during the frame now being drawn, so add half a frame
        press = self.t_state + 0.5 * min(0.05, ClockObject.getGlobalClock().getDt())
        self.shot = sim.ShotInput(kind, aim, foot, "shift" in self.held, press, self.offset)
        self.swing_t = press
        if self.state == "flight":
            self.contact_preview()
        else:
            self.swing_name = sim.shot_name(kind, aim if aim is not None else 0.0, foot or "front", 0.6)
            self.swing_foot, self.swing_z = foot or "front", 0.6

    def mouse_direction(self):
        p = self.mouse_pos()
        if not p:
            return None
        dx, dy = p[0], p[1] + 0.25
        if math.hypot(dx, dy) < 0.06:
            return None
        return math.degrees(math.atan2(dx * self.mirror, dy))

    # -- contact ------------------------------------------------------------------
    def resolve(self):
        inn, cond, rng, d = self.match.inn, self.match.cond, self.match_rng, self.delivery
        shot = self.shot or sim.ShotInput("leave", offset=self.offset)
        window = None if self.cur_human_bat else 0.092
        c = sim.resolve_shot(d, self.batter, shot, cond, rng, window=window)
        self.contact = c
        kind = self.practice["kind"] if self.meta["type"] == "practice" else None
        fielding = cond.diff["ai_field"]
        if self.human_fields():
            fielding = 0.95
        auto = self.settings["auto_run"] if self.cur_human_bat else True
        self.live = sim.LiveBall(d, c, self.fielders, self.batter, inn.team["players"][inn.non_striker], cond, rng,
                                 free_hit=inn.free_hit, fielding_skill=fielding, auto_run=auto,
                                 manual_field=self.human_fields() and self.settings["manual_field"],
                                 nets=kind in ("nets", "bowl"))
        if self.cur_human_bat and c.shot != "Leave":
            col = GOLD if c.timing in ("PERFECT", "GOOD") else GREY
            self.flash_text("%s  -  %s" % (c.shot, c.timing or ""), col)
        if self.live.done:
            self.start_pass()
        else:
            self.ghost_keeper(False)
            self.state = "live"
            lead = max(0.0, self.t_state - d.t_contact)
            self.t_state = 0.0
            if lead > 0:
                self.live.step(min(lead, 0.08))

    def start_pass(self):
        """Nothing was hit: let the ball travel on to the stumps, pads or keeper."""
        d, o = self.delivery, self.live.o
        keeper = next((f for f in self.fielders if f.role == "keeper"), None)
        names = [e[0] for e in self.live.events]
        if "stumps" in names and o.wicket == "stumped":
            end = d.time_at_y(keeper.y if keeper else sim.STRIKER_Y - 1.5)
        elif "stumps" in names:
            end = d.t_stumps
        elif "pad" in names:
            end = d.t_contact
        else:
            end = d.time_at_y(keeper.y + 0.3 if keeper else sim.STRIKER_Y - 8)
        self.pass_end = max(end, self.t_state)
        self.state = "pass"
        self.pending_events = list(self.live.events)

    # -- events -------------------------------------------------------------------
    def handle_event(self, name, arg):
        snd = self.sound
        if name == "bat":
            snd.play("bat" if arg > 0.55 else "soft", 1.0)
        elif name == "pad":
            snd.play("soft", 0.8)
        elif name == "stumps":
            self.stadium.stumps[0].shatter(-1, self.match_rng)
            snd.play("stumps", 1.0)
        elif name == "stumps_run":
            i = 0 if arg == "striker" else 1
            self.stadium.stumps[i].shatter(-1 if i == 0 else 1, self.match_rng)
            snd.play("stumps", 1.0)
        elif name == "appeal":
            snd.play("appeal", 0.8)
        elif name == "bounce":
            snd.play("bounce", 0.5)
        elif name in ("catch", "keeper", "field"):
            snd.play("catch", 0.7)
        elif name == "boundary":
            snd.play("cheer", 1.0 if arg == 6 else 0.7)
        elif name == "wicket":
            snd.play("cheer", 0.9)
        elif name == "drop":
            snd.play("ooh", 0.9)
            self.flash_text("DROPPED!", GOLD)

    # -- result -------------------------------------------------------------------
    def finish_ball(self):
        o = self.live.o
        self.outcome = o
        self.state = "result"
        self.t_state = 0.0
        if self.meta["type"] == "practice":
            self.practice_score(o)
            return
        inn = self.match.inn
        self.count_catch(inn, o)
        striker_name = self.batter["name"]
        inn.apply(o)
        self.applied = True
        self.show_outcome(o, striker_name)
        self.update_hud()

    def show_outcome(self, o, striker_name=""):
        banner, col, key, signal = "", WHITE, str(min(3, o.runs_bat)), None
        if o.wicket:
            banner, col, key, signal = "OUT!  " + o.wicket.upper(), (1, 0.35, 0.3, 1), o.wicket, "out"
        elif o.boundary == 6:
            banner, col, key, signal = "SIX!", GOLD, "6", "six"
        elif o.boundary == 4 and o.extra in (None, "noball"):
            banner, col, key, signal = "FOUR!", CYAN, "4", "four"
        elif o.extra:
            label = {"wide": "WIDE", "noball": "NO BALL", "bye": "BYES", "legbye": "LEG BYES"}[o.extra]
            banner, key, signal = label, o.extra, o.extra
        elif o.runs_bat:
            banner = "%d RUN%s" % (o.runs_bat, "" if o.runs_bat == 1 else "S")
        else:
            banner = "NO RUN"
        note = o.note
        line = self.match_rng.choice(COMMENTARY.get(key, ["."]))
        if o.wicket and striker_name and o.out_striker:
            line = "%s %s" % (striker_name, "has to go.  " + line)
        self.set_banner(banner, col)
        self.set_commentary((note + "  " if note else "") + line)
        self.signal = signal
        if o.wicket:
            self.stadium.set_screen("OUT!")
        elif o.boundary in (4, 6):
            self.stadium.set_screen("SIX!" if o.boundary == 6 else "FOUR!")

    def after_result(self):
        m = self.match
        self.set_banner("")
        if self.meta["type"] == "practice":
            self.next_ball()
            return
        status = m.advance()
        if status == "ball":
            if m.inn.bowler is None:
                self.state = "break"
                self.scorecard_overlay("End of over %d" % (m.inn.balls // 6), "Space / Enter / A to continue")
            else:
                self.next_ball()
        elif status == "innings":
            self.state = "innings_break"
            prev = m.innings[0]
            self.scorecard_overlay("Innings break - %s need %d to win" % (m.inn.team["name"], m.inn.target),
                                   "Space / Enter / A to start the chase", prev)
        else:
            self.end_match()

    def finish_innings(self):
        status = self.match.advance()
        if status == "innings":
            self.state = "innings_break"
            self.scorecard_overlay("Innings break - %s need %d to win" % (self.match.inn.team["name"],
                                                                           self.match.inn.target),
                                   "Space / Enter / A to start the chase", self.match.innings[0])
        else:
            self.end_match()

    def end_match(self):
        m = self.match
        meta = self.meta
        self.state = "over_match"
        if m.winner is None and not meta.get("skip_super") and (meta["type"] == "single" or meta.get("knockout")):
            self.scorecard_overlay("MATCH TIED!", "Space / Enter / A for a SUPER OVER")
            self.state = "tie"
            return
        lines = [m.result]
        if m.super_over:
            lines = ["Super Over: " + m.result]
        potm = m.player_of_match()
        lines.append("Player of the Match: " + potm)
        record = meta.get("main_match", m)
        if meta["type"] == "tournament":
            lines += self.record_tournament(record)
        elif meta["type"] == "career":
            lines += self.record_career(potm)
        self.sound.play("cheer", 1.0)
        self.scorecard_overlay("  |  ".join(lines[:2]), "Space / Enter / A to continue",
                               m.innings[-1], extra="   ".join(lines[2:]), both=True)

    def start_super_over(self):
        m = self.match
        first = m.innings[1].bat_i
        so = sim.Match(m.teams[0], m.teams[1], 1, m.cond, m.rng, knockout=m.knockout, super_over=True)
        so.start(first)
        self.meta.setdefault("main_match", m)
        self.match = so
        self.begin_innings()

    def record_tournament(self, record):
        meta = self.meta
        t, fx = meta["tournament"], meta["fixture"]
        user = t.s["user"]
        order = [0, 1] if fx["a"] == user else [1, 0]      # match team 0 is the user's side
        scores, wk, balls = [0, 0], [0, 0], [0, 0]
        for inn in record.innings:
            slot = order.index(inn.bat_i)
            scores[slot], wk[slot], balls[slot] = inn.runs, inn.wickets, inn.balls
        winner_i = self.match.winner
        winner = None if winner_i is None else (user if winner_i == 0 else (fx["b"] if fx["a"] == user else fx["a"]))
        if not fx["done"]:
            t.record(fx, winner, scores, wk, balls)
            modes.save_json("tournament.json", t.s)
        return ["Result saved to the tournament"]

    def record_career(self, potm):
        c, slot, m = self.meta["career"], self.meta["slot"], self.match
        mine = 0 if m.teams[0]["players"][slot].get("is_user") else 1
        perf = {"runs": 0, "balls": 0, "out": False, "fours": 0, "sixes": 0, "wickets": 0, "bowled": 0,
                "conceded": 0, "catches": self.meta.get("catches", 0), "won": m.winner == mine,
                "potm": potm == c["name"]}
        for inn in m.innings:
            if inn.bat_i == mine:
                b = inn.bat[slot]
                perf.update(runs=b["runs"], balls=b["balls"], out=bool(b["out"]), fours=b["4"], sixes=b["6"])
            else:
                b = inn.bowl[slot]
                perf.update(wickets=b["wickets"], bowled=b["balls"], conceded=b["runs"])
        news = modes.career_apply(c, perf)
        modes.save_json("career.json", c)
        head = "You: %d (%d), %d/%d" % (perf["runs"], perf["balls"], perf["wickets"], perf["conceded"])
        return [head] + news

    def leave_match(self):
        meta = self.meta
        self.close_menu()
        if meta["type"] == "tournament":
            self.tournament_hub(meta["tournament"])
        elif meta["type"] == "career":
            self.career_hub(meta["career"])
        elif meta["type"] == "practice":
            self.enter_frontend()
            self.practice_menu()
        else:
            self.main_menu()

    # =============================================================== overlays / menus in play
    def choose_bowler(self):
        self.state = "choose"
        inn = self.match.inn
        self.world.setSx(1)
        items = []
        for i in sorted(inn.available_bowlers(), key=lambda j: -inn.opp["players"][j]["bowl"]):
            p, f = inn.opp["players"][i], inn.bowl[i]

            def pick(k=i):
                self.close_menu()
                inn.bowler = k
                self.prepare_ball()

            items.append(Item("%s  (%s, %d)  %d.%d-%d-%d" % (p["name"], p["style"], p["bowl"], f["balls"] // 6,
                                                            f["balls"] % 6, f["runs"], f["wickets"]), pick))
        items.append(Item("Simulate this over", lambda: self.sim_scope("over")))
        items.append(Item("Quit match", self.leave_match))
        self.show("Choose your bowler", items,
                  subtitle="Over %d  -  %s %d/%d" % (inn.balls // 6 + 1, inn.team["name"], inn.runs, inn.wickets))

    def pause_menu(self):
        def resume():
            self.close_menu()

        def toggle(key):
            self.settings[key] = not self.settings[key]
            modes.save_json("settings.json", self.settings)
            self.apply_settings()
            if self.live and key == "auto_run":
                self.live.auto_run = self.settings[key]
            self.pause_menu()

        items = [Item("Resume", resume)]
        if self.meta["type"] != "practice":
            items += [Item("Simulate rest of over", lambda: self.sim_scope("over")),
                      Item("Simulate rest of innings", lambda: self.sim_scope("innings"))]
        onoff = lambda k: "On" if self.settings[k] else "Off"
        items += [Item("Auto running: %s" % onoff("auto_run"), lambda: toggle("auto_run")),
                  Item("Manual fielding: %s" % onoff("manual_field"), lambda: toggle("manual_field")),
                  Item("Sound: %s" % onoff("sound"), lambda: toggle("sound")),
                  Item("Controls", lambda: self.controls_menu(self.pause_menu)),
                  Item("Quit match", self.leave_match)]
        self.show("Paused", items, back=resume, subtitle=data.CREDIT)

    def sim_scope(self, scope):
        self.close_menu()
        if self.state == "replay":
            self.end_replay()
        if self.state in ("innings_break", "over_match", "tie", "break"):
            return
        if self.state in ("flight", "live", "pass", "runup"):
            self.state = "ready"
            self.live = None
        if self.state == "result":
            self.after_result()
            if self.state not in ("ready", "choose"):
                return
            self.close_menu()
        self.fast_forward(scope)
        if self.match.inn.complete():
            self.finish_innings()
        else:
            self.next_ball()

    def match_key(self, k):
        st = self.state
        confirm = k in ("space", "enter", "pad_a", "mouse1")
        if k == "escape":
            self.pause_menu()
            return
        if k == "tab":
            if self.overlay_open:
                self.clear_overlay()
            elif st in ("ready", "result"):
                self.scorecard_overlay("Scorecard", "Tab to close")
            return
        if k == "h":
            self.settings["hints"] = not self.settings["hints"]
            self.update_hud()
        if st == "break" and confirm:
            self.next_ball()
        elif st == "innings_break" and confirm:
            self.begin_innings()
        elif st == "tie" and confirm:
            self.start_super_over()
        elif st == "over_match" and confirm:
            self.leave_match()
        elif st == "replay":
            if confirm or k == "v":
                self.end_replay()
        elif st == "result":
            if k == "v":
                self.start_replay()
            elif confirm and self.t_state > 0.4:
                self.after_result()
        elif st == "ready":
            self.ready_key(k)
        elif st in ("runup", "flight"):
            if self.cur_human_bat:
                if k in BAT_KEYS:
                    self.play_shot(BAT_KEYS[k])
                elif k in ("mouse1", "mouse3"):
                    self.mouse_aim = self.mouse_direction()
                    self.play_shot("ground" if k == "mouse1" else "loft")
                    self.mouse_aim = None
                elif k == "space" or k == "pad_a":
                    self.play_shot("ground")
                elif k in ("pad_b", "pad_x", "pad_y", "pad_lb"):
                    self.play_shot({"pad_b": "loft", "pad_x": "defend", "pad_y": "sweep", "pad_lb": "reverse"}[k])
            elif self.cur_human_bowl and st == "runup" and confirm and self.meter_locked is None:
                self.meter_locked = self.meter_value()
        elif st == "live":
            if self.cur_human_bat:
                if k in ("r", "pad_y"):
                    self.live.call_run()
                elif k in ("f", "pad_x"):
                    self.live.turn_back()
                elif k == "t":
                    self.settings["auto_run"] = not self.settings["auto_run"]
                    self.live.auto_run = self.settings["auto_run"]
                    self.flash_text("Auto running " + ("on" if self.live.auto_run else "off"), CYAN)
            elif self.live.manual_field:
                if k in ("j", "pad_x"):
                    self.live.manual_throw = "striker"
                elif k in ("k", "pad_y"):
                    self.live.manual_throw = "bowler"

    mouse_aim = None
    _last_mouse = None
    _mouse_steps = 0
    target_node = None

    def ready_key(self, k):
        confirm = k in ("space", "enter", "pad_a")
        if k == "n" and self.meta["type"] != "practice":
            self.sim_scope("over")
            return
        if k == "m":
            self.settings["manual_field"] = not self.settings["manual_field"]
            self.flash_text("Manual fielding " + ("on" if self.settings["manual_field"] else "off"), CYAN)
        if self.cur_human_bat:
            if confirm or k == "mouse1":
                self.start_runup()
            elif k in ("z", "c", "arrow_left", "arrow_right") and self.overlay_open is False:
                if k in ("z", "c") or self.pads:
                    step = -0.1 if k in ("z", "arrow_left") else 0.1
                    self.offset = sim.clamp(self.offset + step * self.mirror, -0.35, 0.35)
                    a = self.batter_actor(self.match.inn.striker)
                    a.place(sim.STANCE_X + self.offset, sim.CONTACT_Y, -90)
        elif self.cur_human_bowl:
            types = sim.delivery_types(self.bowler["style"])
            if k in "1234567" and int(k) <= len(types):
                self.dtype_i = int(k) - 1
            elif k in ("pad_lb", "shift") and (k == "pad_lb" or self.pads):
                self.dtype_i = (self.dtype_i + (-1 if k == "pad_lb" else 1)) % len(types)
            elif k in ("g", "pad_y"):
                order = list(sim.FIELDS)
                self.field_setting = order[(order.index(self.field_setting) + 1) % len(order)]
                self.fielders = sim.build_fielders(self.match.inn.opp, self.match.inn.bowler, self.field_setting,
                                                   self.match.inn.powerplay(), not self.pace)
                self.place_field()
            elif k in ("b", "pad_x") and self.meta["type"] == "single" and self.match.inn.balls % 6 == 0 \
                    and not self.match.inn.this_over:
                self.match.inn.bowler = None
                self.choose_bowler()
                return
            elif k == "mouse1":
                p = self.ground_under_mouse()
                if p:
                    self.aim_point = [sim.clamp(p[0] * self.mirror, -0.8, 0.8),
                                      sim.clamp(p[1] - sim.STRIKER_Y, 0.8, 10.5)]
            elif confirm:
                self.meter_locked = None
                self.start_runup()
            self.update_hud()

    def ground_under_mouse(self):
        mw = self.mouseWatcherNode
        if not mw or not mw.hasMouse():
            return None
        near, far = Point3(), Point3()
        self.camLens.extrude(Point2(mw.getMouse()), near, far)
        a = self.render.getRelativePoint(self.cam, near)
        b = self.render.getRelativePoint(self.cam, far)
        if abs(b.z - a.z) < 1e-6:
            return None
        k = a.z / (a.z - b.z)
        return (a.x + (b.x - a.x) * k, a.y + (b.y - a.y) * k) if k > 0 else None

    def meter_value(self):
        return min(1.0, self.t_state / self.run_time_bowl)

    # =============================================================== per frame
    def _tick(self, task):
        dt = min(0.05, ClockObject.getGlobalClock().getDt())
        self.clock_t += dt
        if self.menu:
            p = self.mouse_pos()
            # only a mouse that moves takes the selection; a resting cursor must not
            if p:
                last = self._last_mouse
                # one jump is the system placing the pointer (Windows may centre it when the
                # window opens); a hand on the mouse moves it over several frames
                if last and math.hypot(p[0] - last[0], p[1] - last[1]) > 0.003:
                    self._mouse_steps += 1
                    if self._mouse_steps > 1:
                        self.menu.hover(*p)
                self._last_mouse = p
        if self.state == "frontend":
            a = self.clock_t * 0.035
            self.camera.setPos(62 * math.sin(a), -62 * math.cos(a), 19)
            self.camera.lookAt(0, 0, 2)
            self.camLens.setFov(58)
        if self.stadium:
            if self.stadium.rain:
                self.stadium.rain.update(dt)
            if not self.menu:
                for s in self.stadium.stumps:
                    s.update(dt)
        if self.match and self.stadium:
            if not self.menu:
                self.update_match(dt)
            self.update_camera(dt)
            self.render.setShaderInput("camPos", self.camera.getPos(self.render))
        elif self.stadium:
            self.render.setShaderInput("camPos", self.camera.getPos(self.render))
        return task.cont

    def update_match(self, dt):
        st = self.state
        self.t_state += dt
        if self.flash_left > 0:
            self.flash_left -= dt
            if self.flash_left <= 0:
                self.flash.setText("")
        if st == "replay":
            self.update_replay(dt)
            return
        if st in ("ready", "runup", "flight"):
            self.animate_waiting()
        if st == "ready":
            self.update_ready(dt)
        elif st == "runup":
            self.place_bowler(self.t_state)
            if self.t_state >= self.run_time_bowl:
                self.release()
        elif st == "flight":
            self.update_flight(dt)
        elif st == "pass":
            self.update_pass(dt)
        elif st == "live":
            self.update_live(dt)
        elif st == "result":
            self.update_result(dt)
        self.update_meter()
        if st in ("runup", "flight", "pass", "live") or (st == "result" and self.t_state < 1.0):
            self.record_frame()

    def animate_waiting(self):
        inn = self.match.inn
        a = self.batter_actor(inn.striker)
        if self.shot is not None and self.swing_t is not None and self.state == "flight" \
                and self.t_state >= self.swing_t:
            a.set_pose(gfx.pose_swing(self.swing_name, self.swing_foot, self.t_state - self.swing_t, self.swing_z,
                                      self.shot.kind == "loft"))
        else:
            lift = 0.0
            if self.state == "runup":
                lift = gfx.smooth((self.t_state - self.run_time_bowl * 0.6) / (self.run_time_bowl * 0.4))
            elif self.state == "flight":
                lift = 1.0
            a.set_pose(gfx.pose_stance(self.clock_t, lift))
        for f in self.fielders:
            if f.role == "keeper":
                self.field_actors[f.index].set_pose(gfx.pose_keeper(self.clock_t))
            elif f.role == "field" and self.state != "ready":
                self.field_actors[f.index].set_pose(gfx.pose_ready(self.clock_t))

    def update_ready(self, dt):
        self.place_bowler(0.0)
        inn = self.match.inn
        if self.overlay_open:
            self.t_state = 0.0
            return
        if self.cur_human_bowl:
            x, y = self.direction_input()
            if x or y:
                # screen-right is -x from behind the bowler
                self.aim_point[0] = sim.clamp(self.aim_point[0] - x * self.mirror * 0.7 * dt, -0.8, 0.8)
                self.aim_point[1] = sim.clamp(self.aim_point[1] - y * 3.5 * dt, 0.8, 10.5)
            self.marker.show()
            self.marker.setPos(self.aim_point[0], sim.STRIKER_Y + self.aim_point[1], 0)
            types = sim.delivery_types(self.bowler["style"])
            self.set_overlay_text("  ".join(("[%d %s]" if i == self.dtype_i else " %d %s ") % (i + 1, n)
                                            for i, n in enumerate(types)) +
                                  "\nLength: %s   Field: %s   -   Space to run in" % (
                                      self.length_word(self.aim_point[1]), self.field_setting))
        elif self.cur_human_bat:
            self.marker.hide()
            self.set_overlay_text("Press SPACE to face the ball" + ("   FREE HIT!" if inn.free_hit else ""))
            if self.t_state > 6.0:
                self.start_runup()
        else:
            self.marker.hide()
            self.set_overlay_text("Space: next ball    N: simulate over")
            if self.t_state > 1.2:
                self.start_runup()

    @staticmethod
    def length_word(d):
        return "Yorker" if d < 2.4 else "Full" if d < 4.6 else "Good" if d < 7.4 else "Short" if d < 9 else "Bouncer"

    def set_ball(self, x, y, z):
        self.ball.setPos(x, y, z)
        self.ball_shadow.setPos(x, y, 0.02)
        self.ball.show()
        self.ball_shadow.show()
        pts = self.trail_points
        if not pts or (Point3(x, y, z) - pts[-1]).length() > 0.05:
            pts.append(Point3(x, y, z))
            del pts[:-16]
        self.trail.getChildren().detach()
        if len(pts) > 2:
            ls = LineSegs()
            ls.setThickness(2.0)
            for i, p in enumerate(pts):
                ls.setColor(1.0, 0.85, 0.5, 0.65 * i / len(pts))
                (ls.moveTo if i == 0 else ls.drawTo)(p)
            n = gfx.unlit(self.trail.attachNewNode(ls.create()))
            n.setTransparency(TransparencyAttrib.MAlpha)

    def update_flight(self, dt):
        d = self.delivery
        t = self.t_state
        self.place_bowler(self.run_time_bowl + t)
        self.set_ball(*d.pos(min(t, d.t_contact + 0.06)))
        show = self.match.cond.diff["marker"]
        if self.meta["type"] == "practice" and self.practice["kind"] == "bowl":
            show = 9.0
        if t < show and d.length > 0.5:
            self.marker.show()
            self.marker.setPos(d.bx, d.by, 0)
        else:
            self.marker.hide()
        if t >= d.t_contact + 0.06:
            self.resolve()

    def animate_batters_followthrough(self):
        inn = self.match.inn
        if self.shot is not None and self.swing_t is not None and self.shot.kind != "leave" and self.applied is False:
            u = (self.delivery.t_contact - self.swing_t if self.delivery else 0) + self.t_state
            return inn, gfx.pose_swing(self.swing_name, self.swing_foot, max(0.14, u), self.swing_z,
                                       self.shot.kind == "loft")
        return inn, None

    def update_pass(self, dt):
        d = self.delivery
        t_ball = min(self.t_state, self.pass_end)
        self.place_bowler(self.run_time_bowl + self.t_state)
        self.set_ball(*d.pos(t_ball))
        inn, pose = self.animate_batters_followthrough()
        if pose:
            self.batter_actor(inn.striker).set_pose(pose)
        keeper = next((f for f in self.fielders if f.role == "keeper"), None)
        if keeper:
            k = self.field_actors[keeper.index]
            pos = d.pos(min(self.pass_end, d.time_at_y(keeper.y + 0.3)))
            frac = gfx.smooth((t_ball - d.t_contact) / max(0.05, self.pass_end - d.t_contact))
            k.place(keeper.x + (pos[0] - keeper.x) * frac, keeper.y)
            k.set_pose(gfx.pose_keeper(self.clock_t, gfx.smooth((pos[2] - 0.5) / 1.0) * frac))
        if self.t_state >= self.pass_end:
            for name, arg in self.pending_events:
                self.handle_event(name, arg)
            names = [e[0] for e in self.pending_events]
            self.pending_events = []
            if "stumps" in names or "pad" in names:
                self.ball.hide()
                self.ball_shadow.hide()
            elif keeper:
                self.set_ball(*d.pos(d.time_at_y(keeper.y + 0.3)))
            self.finish_ball()

    def update_live(self, dt):
        live = self.live
        if live.manual_field:
            x, y = self.direction_input()
            fwd = self.cam_look - self.cam_pos
            fx, fy = fwd.x, fwd.y
            n = math.hypot(fx, fy) or 1.0
            fx, fy = fx / n, fy / n
            wx = fy * x + fx * y
            wy = -fx * x + fy * y
            live.manual_move = (wx * self.mirror, wy)
        live.step(dt)
        events, live.events = live.events, []
        for name, arg in events:
            self.handle_event(name, arg)
        self.sync_live(dt)
        if self.meta["type"] == "practice" and self.practice["kind"] == "target":
            self.check_targets(live)
        if live.done:
            self.finish_ball()

    def sync_live(self, dt):
        live, inn = self.live, self.match.inn
        self.set_ball(live.x, live.y, live.z)
        self.marker.hide()
        for f in live.fielders:
            a = self.field_actors[f.index]
            a.place(f.x, f.y)
            anim = f.anim
            if anim == "run":
                a.root.setH(math.degrees(math.atan2(-math.sin(f.face), math.cos(f.face))))
                a.set_pose(gfx.pose_run(self.clock_t * 11 + f.index, 1.0))
            else:
                a.face(live.x - f.x, live.y - f.y)
                if anim == "catch":
                    a.set_pose(gfx.pose_catch(min(1.0, live.t * 3)))
                elif anim in ("pickup", "hold"):
                    a.set_pose(gfx.pose_pickup(min(1.0, live.hold_timer / 0.55)))
                elif anim == "throw":
                    k = 1.0
                    if live.throwing:
                        k = 0.3 + (live.throwing[1] - live.throwing[0]) * 2.2
                    a.set_pose(gfx.pose_throw(k))
                elif f.role == "keeper":
                    a.set_pose(gfx.pose_keeper(self.clock_t))
                else:
                    a.set_pose(gfx.pose_ready(self.clock_t))
        if live.t < 0.9 or live.running or live.completed:
            sy, ny = live.runner_positions()
        striker = self.batter_actor(inn.striker)
        non = self.batter_actor(inn.non_striker)
        if live.running or live.completed:
            going_up = sim.clamp(1.0 if (live.completed % 2 == 0) == (live.running >= 0) else -1.0, -1, 1)
            phase = live.t * 12
            for a, y, x, up in ((striker, sy, -0.7, going_up), (non, ny, 1.3, -going_up)):
                a.root.setSx(1)
                a.place(x, y, 0 if up > 0 else 180)
                a.set_pose(self.running_pose(phase) if live.running else self.running_pose(0, stand=True))
        else:
            _, pose = self.animate_batters_followthrough()
            if pose:
                striker.set_pose(pose)

    @staticmethod
    def running_pose(phase, stand=False):
        p = gfx.pose_idle(0.0) if stand else gfx.pose_run(phase, 1.0)
        hr = p["hands"][1]
        p["bat"] = (Point3(hr), (0.05, 0.75, -0.65))
        return p

    def update_result(self, dt):
        o = self.outcome
        live = self.live
        t = self.t_state
        if self.signal:
            ump = self.umpires[0]
            ump.set_pose(gfx.pose_umpire(self.signal, t))
        if o.wicket:
            for f in self.fielders:
                if f.role in ("bowler", "keeper") or f.index == o.fielder:
                    self.field_actors[f.index].set_pose(gfx.pose_celebrate(t + f.index * 0.3))
        wait = 3.6 if (o.wicket or o.boundary) else 2.2
        if self.meta["type"] != "practice" and self.cur_human_bowl and self.cur_human_bat:
            wait = 2.2
        if t > wait:
            for u in self.umpires:
                u.set_pose(gfx.pose_idle(0.0))
            self.after_result()

    # =============================================================== replay
    def record_frame(self):
        if len(self.record) > 900:
            return
        nodes = [a for a in self.actors if not a.root.isHidden()]
        self.record.append((
            [(a, a.root.getPos(), a.root.getH(), a.root.getSx(), a.pose) for a in nodes],
            self.ball.getPos(), self.ball.isHidden()))

    def start_replay(self):
        if len(self.record) < 10:
            return
        self.replay_frames = self.record
        self.replay_i = 0.0
        self.state = "replay"
        self.set_banner("REPLAY", CYAN)
        self.trail_points = []
        for s in self.stadium.stumps:
            s.reset()
        self.replay_broke = False
        self.draw_tracking()

    def draw_tracking(self):
        """Ball-tracking line from release through the bounce to the stumps."""
        d = self.delivery
        ls = LineSegs()
        ls.setThickness(4.0)
        hit = d.hits_stumps()
        n = 40
        for i in range(n + 1):
            t = d.t_stumps * i / n
            ls.setColor((1.0, 0.25, 0.2, 0.9) if t > d.t_contact else (0.2, 0.7, 1.0, 0.8))
            (ls.moveTo if i == 0 else ls.drawTo)(*d.pos(t))
        self.tracking = gfx.unlit(self.world.attachNewNode(ls.create()))
        self.tracking.setTransparency(TransparencyAttrib.MAlpha)
        self.set_commentary("Ball tracking: %s, %d km/h - %s" % (
            d.dtype, round(d.kmh), "would have hit the stumps" if hit else "missing the stumps"))

    def update_replay(self, dt):
        frames = self.replay_frames
        i = int(self.replay_i)
        if i >= len(frames):
            self.end_replay()
            return
        actors, ball, hidden = frames[i]
        for a, pos, h, sx, pose in actors:
            a.root.setSx(sx)
            a.root.setPos(pos)
            a.root.setH(h)
            a.set_pose(pose)
        self.ball.setPos(ball)
        self.ball_shadow.setPos(ball.x, ball.y, 0.02)
        self.ball.hide() if hidden else self.ball.show()
        o = self.outcome
        if o.wicket in ("bowled", "stumped", "run out") and not self.replay_broke and i > len(frames) * 0.75:
            self.stadium.stumps[0].shatter(-1, self.match_rng)
            self.replay_broke = True
        self.replay_i += dt * 60 * 0.45

    def end_replay(self):
        self.tracking.removeNode()
        self.set_banner("")
        self.state = "result"
        self.t_state = 1.2

    # =============================================================== camera
    def camera_goal(self):
        st = self.state
        m = getattr(self, "mirror", 1)
        kind = self.practice["kind"] if self.meta and self.meta["type"] == "practice" else None
        if st == "replay":
            i = min(len(self.replay_frames) - 1, int(self.replay_i))
            b = self.replay_frames[i][1]
            far = abs(b.y) > 16 or abs(b.x) > 8
            if not far:
                y = sim.clamp(b.y, -8.0, 3.0)
                return Point3(15.0, y, 2.8), Point3(0, y - 0.5, 0.8), 46.0
            return Point3(b.x * m * 0.5 + 14, b.y * 0.5 - 24, 9), Point3(b.x * m, b.y, max(0.5, b.z)), 36.0
        if kind == "field" and getattr(self, "fielders", None) and len(self.fielders) > 1:
            f = self.fielders[1]
            ax, ay = f.home[0], f.home[1] - sim.STRIKER_Y
            n = math.hypot(ax, ay) or 1.0
            ax, ay = ax / n, ay / n
            pos = Point3(f.home[0] + ax * 17, f.home[1] + ay * 17, 9.5)
            if st == "live":
                b = self.ball.getPos()
                look = Point3((b.x + f.x) / 2, (b.y + f.y) / 2, 0.5 + b.z * 0.4)
            else:
                look = Point3(f.x - ax * 8, f.y - ay * 8, 0.8)
            return pos, look, 52.0
        if st == "live" or (st == "result" and self.live and self.live.was_hit):
            b = self.ball.getPos()
            bx, by, bz = b.x * m, b.y, b.z
            if by < -16:
                pos = Point3(bx * 0.45, 24.0, 15.0)
            else:
                pos = Point3(bx * 0.35, -40.0 + max(0.0, by) * 0.25, 14.0 + math.hypot(bx, by) * 0.08)
            return pos, Point3(bx * 0.85, by * 0.85, 0.5 + bz * 0.5), 42.0
        if self.meta and self.cur_human_bowl:
            return Point3(2.6 * self.bowler_hand(), 31.0, 7.6), Point3(0.0, -3.0, 0.2), 27.0
        return Point3(0.0, -23.0, 5.3), Point3(0.0, -3.0, 0.5), 31.0

    def snap_camera(self):
        self.cam_pos, self.cam_look, self.fov = self.camera_goal()
        self.apply_camera()

    def update_camera(self, dt):
        if not hasattr(self, "cur_human_bowl") or self.state in ("choose",):
            return
        pos, look, fov = self.camera_goal()
        k = 1.0 - math.exp(-dt * (6.0 if self.state in ("live", "replay") else 4.0))
        self.cam_pos = self.cam_pos + (pos - self.cam_pos) * k
        self.cam_look = self.cam_look + (look - self.cam_look) * k
        self.fov += (fov - self.fov) * k
        self.apply_camera()

    def apply_camera(self):
        self.camera.setPos(self.cam_pos)
        self.camera.lookAt(self.cam_look)
        aspect = max(0.5, self.getAspectRatio())
        vfov = 2 * math.degrees(math.atan(math.tan(math.radians(self.fov / 2)) / (16.0 / 9.0)))
        hfov = 2 * math.degrees(math.atan(math.tan(math.radians(vfov / 2)) * aspect))
        self.camLens.setFov(hfov, vfov)

    # =============================================================== HUD
    overlay_open = False
    flash_left = 0.0

    def build_hud(self):
        self.destroy_hud()
        a2 = self.aspect2d
        self.hud = a2.attachNewNode("hud")
        tl = self.a2dTopLeft.attachNewNode("tl")
        tr = self.a2dTopRight.attachNewNode("tr")
        br = self.a2dBottomRight.attachNewNode("br")
        bl = self.a2dBottomLeft.attachNewNode("bl")
        self.corners = [tl, tr, br, bl]
        panel(tl, (0.02, 1.08, -0.38, -0.02))
        panel(tl, (0.02, 1.08, -0.032, -0.02), GOLD)
        self.score_big = text(tl, "", (0.07, -0.12), 0.075, GOLD, TextNode.ALeft, self.bold)
        self.score_sub = text(tl, "", (0.07, -0.18), 0.040, CYAN, TextNode.ALeft, self.font)
        self.score_lines = text(tl, "", (0.07, -0.245), 0.040, WHITE, TextNode.ALeft, self.font)
        panel(tr, (-0.86, -0.02, -0.19, -0.02))
        self.over_text = text(tr, "", (-0.83, -0.085), 0.042, WHITE, TextNode.ALeft, self.bold)
        self.info_text = text(tr, "", (-0.83, -0.15), 0.036, GREY, TextNode.ALeft, self.font)
        self.banner = text(self.hud, "", (0, 0.50), 0.16, GOLD, font=self.bold)
        self.flash = text(self.hud, "", (0, 0.34), 0.062, CYAN, font=self.bold)
        self.commentary = text(self.hud, "", (0, -0.72), 0.046, WHITE, font=self.font, wordwrap=42)
        self.prompt_back = panel(self.hud, (-0.86, 0.86, -0.052, 0.052), (0.02, 0.04, 0.10, 0.6), (0, 0, -0.832))
        self.prompt_back.hide()
        self.prompt = text(self.hud, "", (0, -0.82), 0.040, GOLD, font=self.bold)
        self.hints = text(bl, "", (0.05, 0.075), 0.034, GREY, TextNode.ALeft, self.font)
        self.credit = text(br, data.CREDIT, (-0.04, 0.035), 0.033, (1, 1, 1, 0.8), TextNode.ARight, self.font)
        self.radar = br.attachNewNode("radar")
        self.radar.setPos(-0.27, 0, 0.34)
        ls = LineSegs()
        ls.setThickness(1.5)
        for r, col in ((0.20, (1, 1, 1, 0.8)), (0.20 * 27.4 / 70.0, (1, 1, 1, 0.35))):
            ls.setColor(*col)
            for i in range(37):
                an = math.tau * i / 36
                (ls.moveTo if i == 0 else ls.drawTo)(r * math.cos(an), 0, r * math.sin(an))
        ls.setColor(0.9, 0.8, 0.5, 0.9)
        ls.setThickness(5)
        ls.moveTo(0, 0, -0.03)
        ls.drawTo(0, 0, 0.03)
        self.radar.attachNewNode(ls.create())
        self.radar_dots = self.radar.attachNewNode("dots")
        self.meter = self.hud.attachNewNode("meter")
        self.meter.setPos(0.0, 0, -0.60)
        panel(self.meter, (-0.42, 0.42, -0.022, 0.022))
        panel(self.meter, (0.8 * 0.80 - 0.40, 0.8 * 0.90 - 0.40, -0.018, 0.018), (0.1, 0.75, 0.3, 0.9))
        panel(self.meter, (0.8 * 0.945 - 0.40, 0.40, -0.018, 0.018), (0.85, 0.15, 0.15, 0.9))
        self.needle = panel(self.meter, (-0.006, 0.006, -0.035, 0.035), WHITE)
        self.meter.hide()

    def destroy_hud(self):
        self.clear_overlay()
        if self.hud:
            self.hud.removeNode()
            for c in self.corners:
                c.removeNode()
            self.hud = None

    def set_banner(self, s, color=GOLD):
        if self.hud:
            self.banner.setText(s)
            self.banner.setFg(color)

    def set_commentary(self, s):
        if self.hud:
            self.commentary.setText(s)

    def set_overlay_text(self, s):
        if self.hud and self.prompt.getText() != s:
            self.prompt.setText(s)
            self.prompt_back.show() if s else self.prompt_back.hide()

    def flash_text(self, s, color=CYAN):
        if self.hud:
            self.flash.setText(s)
            self.flash.setFg(color)
            self.flash_left = 2.2

    def update_meter(self):
        if not self.hud:
            return
        if self.cur_human_bowl and self.state == "runup":
            self.meter.show()
            v = self.meter_locked if self.meter_locked is not None else self.meter_value()
            self.needle.setX(0.8 * v - 0.40)
            self.set_overlay_text("Press SPACE in the green zone")
        else:
            self.meter.hide()
            if self.state not in ("ready",):
                self.set_overlay_text("")
        self.update_radar()

    def update_radar(self):
        self.radar_dots.getChildren().detach()
        if self.state == "choose" or not getattr(self, "fielders", None):
            return
        R = self.match.cond.radius
        m = self.mirror
        ls = LineSegs()
        ls.setThickness(7)
        ls.setColor(0.3, 0.75, 1, 1)
        flip = -1 if self.cur_human_bowl else 1

        def dot(x, y, size=0.005):
            px, pz = flip * x * m / R * 0.20, flip * y / R * 0.20
            ls.moveTo(px - size, 0, pz)
            ls.drawTo(px + size, 0, pz)

        for f in self.fielders:
            dot(f.x, f.y)
        if self.state in ("flight", "pass", "live"):
            ls.setColor(1, 0.3, 0.2, 1)
            b = self.ball.getPos()
            dot(b.x, b.y, 0.007)
        self.radar_dots.attachNewNode(ls.create())

    def update_hud(self):
        if not self.hud:
            return
        m, inn = self.match, self.match.inn
        if self.meta["type"] == "practice":
            self.practice_hud()
        else:
            self.score_big.setText("%s  %d/%d" % (inn.team["code"], inn.runs, inn.wickets))
            sub = "Overs %s/%d   CRR %.2f" % (inn.overs_text(), inn.overs, inn.run_rate())
            if inn.target:
                need = max(0, inn.target - inn.runs)
                left = inn.overs * 6 - inn.balls
                sub += "   Need %d off %d" % (need, left)
            elif inn.powerplay():
                sub += "   POWERPLAY"
            self.score_sub.setText(sub)
            lines = []
            for i, mark in ((inn.striker, "*"), (inn.non_striker, " ")):
                b = inn.bat[i]
                lines.append("%s %s  %d (%d)" % (mark, inn.team["players"][i]["name"], b["runs"], b["balls"]))
            if inn.bowler is not None:
                f = inn.bowl[inn.bowler]
                lines.append("%s  %d.%d-%d-%d" % (inn.opp["players"][inn.bowler]["name"], f["balls"] // 6,
                                                  f["balls"] % 6, f["runs"], f["wickets"]))
            self.score_lines.setText("\n".join(lines))
            self.over_text.setText("This over:  " + ("  ".join(inn.this_over[-9:]) or "-"))
        self.info_text.setText("%s  |  %s, %s" % (self.match.cond.pitch_name + " pitch", self.match.cond.weather_name,
                                                  "Night" if self.match.cond.night else "Day"))
        hint = ""
        if self.settings["hints"]:
            if self.human_bats():
                hint = ("WASD/Arrows aim | J ground  K loft  L defend  I sweep  O reverse\n"
                        "Shift attack | Q front  E back | Z/C crease | R run  F back | H hide")
            elif self.human_bowls():
                hint = ("1-7 delivery | WASD/click target | G field  B bowler\n"
                        "Space run in, Space again in green | M manual field | H hide")
        self.hints.setText(hint)

    def clear_overlay(self):
        if self.overlay:
            self.overlay.removeNode()
            self.overlay = None
        self.overlay_open = False

    def scorecard_overlay(self, title, prompt, inn=None, extra="", both=False):
        self.clear_overlay()
        self.flash.setText("")
        self.set_overlay_text("")
        m = self.match
        inn = inn or m.inn
        self.overlay = self.aspect2d.attachNewNode("card")
        self.overlay_open = True
        o = self.overlay
        panel(o, (-1.32, 1.32, -0.93, 0.95), (0.02, 0.04, 0.10, 0.94))
        text(o, title, (0, 0.84), 0.062, GOLD, font=self.bold, wordwrap=40)
        lines = ["%s  %d/%d  (%s overs)" % (inn.team["name"], inn.runs, inn.wickets, inn.overs_text()), ""]
        lines.append("%-24s %-34s %4s %4s %3s %3s" % ("BATTER", "", "R", "B", "4s", "6s"))
        for i, p in enumerate(inn.team["players"]):
            b = inn.bat[i]
            if b["balls"] or b["out"] or b["in"]:
                lines.append("%-24s %-34s %4d %4d %3d %3d" % (p["name"][:24], (b["out"] or "not out")[:34],
                                                           b["runs"], b["balls"], b["4"], b["6"]))
        e = inn.extras
        lines.append("Extras %d  (w %d, nb %d, b %d, lb %d)" % (sum(e.values()), e["wide"], e["noball"],
                                                                e["bye"], e["legbye"]))
        lines.append("")
        lines.append("%-24s %6s %4s %4s %4s %6s" % ("BOWLER", "O", "M", "R", "W", "ECON"))
        for i, p in enumerate(inn.opp["players"]):
            b = inn.bowl[i]
            if b["balls"] or b["runs"]:
                econ = b["runs"] * 6.0 / b["balls"] if b["balls"] else 0.0
                lines.append("%-24s %4d.%d %4d %4d %4d %6.2f" % (p["name"][:24], b["balls"] // 6, b["balls"] % 6,
                                                              b["maidens"], b["runs"], b["wickets"], econ))
        if both and len(m.innings) > 1:
            other = m.innings[0] if inn is m.innings[1] else m.innings[1]
            top = sorted(range(11), key=lambda i: -other.bat[i]["runs"])[:3]
            lines.append("")
            lines.append("%s %d/%d (%s):  %s" % (other.team["code"], other.runs, other.wickets, other.overs_text(),
                         ", ".join("%s %d" % (other.team["players"][i]["name"].split()[-1], other.bat[i]["runs"])
                                   for i in top)))
        step = min(0.047, 1.42 / max(1, len(lines)))
        for k, line in enumerate(lines):
            text(o, line, (-1.22, 0.70 - k * step), min(0.036, step * 0.8), WHITE, TextNode.ALeft, self.mono,
                 shadow=False)
        self.wagon_wheel(o, inn)
        if extra:
            text(o, extra, (0, -0.76), 0.038, CYAN, font=self.font, wordwrap=60)
        text(o, prompt + "      " + data.CREDIT, (0, -0.89), 0.036, GOLD, font=self.font)

    def wagon_wheel(self, parent, inn):
        node = parent.attachNewNode("wheel")
        node.setPos(0.98, 0, 0.05)
        R = self.match.cond.radius
        ls = LineSegs()
        ls.setThickness(1.5)
        ls.setColor(0.4, 0.8, 0.4, 1)
        for i in range(41):
            a = math.tau * i / 40
            (ls.moveTo if i == 0 else ls.drawTo)(0.27 * math.cos(a), 0, 0.27 * math.sin(a))
        ls.setThickness(2)
        for bi, (x, y), runs in inn.wagon:
            hand = 1 if inn.team["players"][bi]["hand"] == "R" else -1
            r = math.hypot(x, y)
            k = min(1.0, R / r) if r else 1.0
            ls.setColor((1, 0.82, 0.25, 1) if runs == 6 else (0.4, 0.8, 1, 1) if runs == 4 else (0.8, 0.8, 0.8, 0.7))
            ls.moveTo(0, 0, 0)
            ls.drawTo(x * k * hand / R * 0.27, 0, y * k / R * 0.27)
        node.attachNewNode(ls.create())
        text(node, "Wagon wheel", (0, -0.34), 0.034, GREY, font=self.font)

    # =============================================================== practice
    def start_practice(self, kind, bowler_pref, difficulty, stadium):
        self.close_menu()
        rng = random.Random()
        a, b = self.team(self.teams[0]["name"]), self.team(self.teams[1]["name"])
        cond = sim.Conditions(stadium["pitch"], "Clear", False, stadium["radius"], difficulty)
        match = sim.Match(a, b, 50, cond, rng)
        match.start(0)
        self.match = match
        self.meta = {"type": "practice"}
        self.practice = {"kind": kind, "bowler": bowler_pref, "balls": 0, "runs": 0, "outs": 0, "points": 0,
                         "catches": 0, "best": 0, "last": ""}
        self.stadium_info = stadium
        self.load_stadium(stadium, cond)
        self.match_rng = rng
        self.build_hud()
        self.build_actors()
        self.field_setting = "Balanced"
        self.stadium.set_nets(kind in ("nets", "bowl"))
        if kind == "target":
            self.build_targets()
        if kind == "field":
            self.next_fielding()
        else:
            self.next_ball()

    def build_targets(self):
        if self.target_node:
            self.target_node.removeNode()
        node = self.render.attachNewNode("targets")
        m = gfx.Mesh("targets")
        for i, (x, y, pts) in enumerate(TARGETS):
            for r, col in ((5.0, (0.95, 0.95, 0.95)), (3.4, (0.9, 0.15, 0.15)), (1.6, (1.0, 0.85, 0.1))):
                z = 0.02 + (5.0 - r) * 0.004
                for k in range(24):
                    a, b = math.tau * k / 24, math.tau * (k + 1) / 24
                    ids = [m.vert((x, y, z), (0, 0, 1), col),
                           m.vert((x + r * math.cos(a), y + r * math.sin(a), z), (0, 0, 1), col),
                           m.vert((x + r * math.cos(b), y + r * math.sin(b), z), (0, 0, 1), col)]
                    m.tris.addVertices(*ids)
            gfx.text3d(node, str(pts), (x, y, 2.2), 2.2, (1, 1, 0.3, 1)).setBillboardPointEye()
        m.node(node)
        self.target_node = node

    def check_targets(self, live):
        if live.o.extra == "wide" or not live.was_hit or getattr(self, "scored_ball", None) is live:
            return
        if live.z > 1.0:
            return
        for x, y, pts in TARGETS:
            if math.hypot(live.x * self.mirror - x, live.y - y) <= 5.0:
                self.scored_ball = live
                self.practice["points"] += pts
                self.flash_text("TARGET HIT  +%d" % pts, GOLD)
                self.sound.play("cheer", 0.6)
                return

    def practice_reset_if_needed(self):
        inn = self.match.inn
        pref = self.practice["bowler"]
        if inn.wickets >= 7 or inn.balls >= 270:
            self.match.start(0)
            self.build_actors()
            self.stadium.set_nets(self.practice["kind"] in ("nets", "bowl"))
            if self.practice["kind"] == "target":
                self.build_targets()
            inn = self.match.inn
        ps = inn.opp["players"]
        if self.practice["kind"] == "bowl":
            if inn.bowler is None:
                inn.bowler = getattr(self, "practice_bowler", None)
                if inn.bowler is None:
                    inn.bowler = max((i for i in range(11) if ps[i]["style"] != "-"), key=lambda i: ps[i]["bowl"])
            self.practice_bowler = inn.bowler
            return
        if inn.bowler is None:
            pool = [i for i in range(11) if ps[i]["style"] != "-" and
                    (pref == 0 or (ps[i]["style"] in data.PACE) == (pref == 1))]
            inn.bowler = self.match_rng.choice(pool or [i for i in range(11) if ps[i]["style"] != "-"])

    def practice_score(self, o):
        pr = self.practice
        pr["balls"] += 1
        pr["runs"] += o.runs_bat
        if o.wicket:
            pr["outs"] += 1
        if pr["kind"] == "field":
            if o.wicket == "caught":
                pr["catches"] += 1
                pr["points"] += 30
                pr["last"] = "Catch taken! +30"
            elif o.wicket == "run out":
                pr["points"] += 40
                pr["last"] = "Run out! +40"
            elif o.boundary:
                pr["last"] = "Boundary conceded"
            else:
                pts = max(2, 12 - o.runs_bat * 4)
                pr["points"] += pts
                pr["last"] = "Fielded, %d run(s) conceded  +%d" % (o.runs_bat, pts)
            self.set_banner("CATCH!" if o.wicket == "caught" else ("OUT!" if o.wicket else ""), GOLD)
            self.set_commentary(pr["last"])
            self.signal = None
        else:
            if pr["kind"] == "bowl":
                d = self.delivery
                pts = 0
                if o.wicket:
                    pts = 50
                elif o.extra is None:
                    pts = (15 if d.hits_stumps() else 0) + (10 if d.length_class() in ("good", "yorker") else 0)
                pr["points"] += pts
                pr["last"] = "+%d" % pts
            self.show_outcome(o, self.batter["name"])
        pr["best"] = max(pr["best"], pr["points"])
        inn = self.match.inn
        inn.apply(o)                       # keeps strike, extras and dismissals consistent
        self.applied = True
        self.update_hud()

    def practice_hud(self):
        pr = self.practice
        names = {"bat": "Batting Practice", "bowl": "Bowling Practice", "field": "Fielding Practice",
                 "target": "Target Hitting", "nets": "Free Practice Nets"}
        self.score_big.setText(names[pr["kind"]])
        self.score_sub.setText("Balls %d" % pr["balls"])
        if pr["kind"] == "field":
            lines = ["Points %d" % pr["points"], "Catches %d" % pr["catches"], "WASD move, J/K throw"]
        elif pr["kind"] == "bowl":
            lines = ["Points %d" % pr["points"], "Wickets %d" % pr["outs"], "Hit the stumps, find a length"]
        elif pr["kind"] == "target":
            lines = ["Points %d" % pr["points"], "Runs %d" % pr["runs"], "Aim for the coloured targets"]
        else:
            lines = ["Runs %d" % pr["runs"], "Dismissals %d" % pr["outs"],
                     "Strike rate %d" % (pr["runs"] * 100 // pr["balls"] if pr["balls"] else 0)]
        self.score_lines.setText("\n".join(lines))
        self.over_text.setText("Esc: pause / quit")

    def next_fielding(self):
        """Hit a ball towards the user's fielder."""
        rng = self.match_rng
        inn = self.match.inn
        if inn.wickets >= 7 or inn.balls >= 270:
            self.match.start(0)
            self.build_actors()
            inn = self.match.inn
        inn.bowler = 7
        self.bowler = inn.opp["players"][7]
        self.batter = inn.team["players"][inn.striker]
        self.mirror = 1
        self.world.setSx(1)
        self.pace = True
        self.run_time_bowl = 1.0
        all_f = sim.build_fielders(inn.opp, 7, "Balanced", False, False)
        you = all_f[5]
        you.name, you.role = "You", "field"
        ang = rng.uniform(-55, 55)
        dist = rng.uniform(28, 45)
        you.x = math.sin(math.radians(ang)) * dist
        you.y = sim.STRIKER_Y + math.cos(math.radians(ang)) * dist
        you.tx, you.ty = you.x, you.y
        you.home = (you.x, you.y)
        self.fielders = [all_f[0], you]
        self.cur_human_bat = self.cur_human_bowl = False
        self.place_field()
        high = rng.random() < 0.55
        speed = rng.uniform(19, 26) if high else rng.uniform(17, 27)
        elev = math.radians(rng.uniform(28, 46) if high else rng.uniform(-2, 8))
        a = math.radians(ang + rng.uniform(-13, 13))
        vel = (speed * math.cos(elev) * math.sin(a), speed * math.cos(elev) * math.cos(a), speed * math.sin(elev))
        d = sim.Delivery(self.bowler, "Stock Ball", 0.05, 5.0, self.match.cond, rng=rng)
        c = sim.Contact("good", "Drive", "", vel, 0.8, (0.0, sim.CONTACT_Y, 0.7))
        self.delivery = d
        self.pending_live = (d, c)
        self.shot = None
        self.live = None
        self.outcome = None
        self.record = []
        self.trail_points = []
        self.applied = False
        for s in self.stadium.stumps:
            s.reset()
        self.state = "ready"
        self.t_state = 0.0
        self.set_banner("")
        self.set_commentary("Get ready - move with WASD when the ball is hit")
        self.update_hud()
        self.snap_camera()

    def launch_fielding(self):
        d, c = self.pending_live
        inn = self.match.inn
        self.live = sim.LiveBall(d, c, self.fielders, self.batter, inn.team["players"][inn.non_striker],
                                 self.match.cond, self.match_rng, auto_run=True, manual_field=True,
                                 fielding_skill=1.0)
        self.live.pure_manual = True
        self.ball.show()
        self.ball_shadow.show()
        self.state = "live"
        self.t_state = 0.0
        self.set_commentary("Go!")


class Game(CricketApp):
    """Fielding practice has no bowler, so it overrides two steps of the ball cycle."""

    def next_ball(self):
        if self.practice and self.practice["kind"] == "field":
            self.next_fielding()
        else:
            CricketApp.next_ball(self)

    def update_ready(self, dt):
        if self.practice and self.practice["kind"] == "field":
            self.marker.hide()
            self.set_overlay_text("Ball coming in %d..." % max(1, int(2.5 - self.t_state)))
            if self.t_state > 1.6:
                self.launch_fielding()
            return
        CricketApp.update_ready(self, dt)

    def ready_key(self, k):
        if self.practice and self.practice["kind"] == "field":
            if k in ("space", "enter", "pad_a"):
                self.launch_fielding()
            return
        CricketApp.ready_key(self, k)
''', 3857)


# ============================== module: selftest ==============================
_SOURCES['selftest'] = (r'''"""Built-in check:  CricketLegends3D.exe --selftest <folder>

Simulates many complete matches, then drives the real 3D game with scripted key
presses, saving screenshots and a report.
"""
import os
import random
import sys
import time
import traceback

import data
import sim


def check_match(m):
    for inn in m.innings:
        bat = sum(b["runs"] for b in inn.bat)
        assert inn.runs == bat + sum(inn.extras.values()), "run total mismatch"
        assert inn.wickets == sum(1 for b in inn.bat if b["out"]), "wicket count mismatch"
        assert 0 <= inn.wickets <= inn.max_wickets, "too many wickets"
        assert 0 <= inn.balls <= inn.overs * 6, "too many balls"
        assert sum(b["balls"] for b in inn.bowl) == inn.balls, "bowler ball count mismatch"
        assert all(b["balls"] <= inn.quota * 6 for b in inn.bowl), "bowler over limit broken"
        assert inn.complete(), "innings not complete"
    a, b = m.innings
    assert b.target == a.runs + 1, "bad target"
    assert m.winner != b.bat_i or b.runs >= b.target, "bad chase result"
    assert m.winner != a.bat_i or a.runs > b.runs, "bad defence result"


def rules_test(count, log):
    teams = data.all_builtin()
    done = 0
    for overs, n in ((2, count), (5, count), (10, count // 2), (20, count // 3), (50, max(2, count // 10))):
        total = 0
        for k in range(n):
            rng = random.Random(k * 31 + overs)
            cond = sim.Conditions(rng.choice(list(data.PITCHES)), rng.choice(list(data.WEATHERS)),
                                  radius=rng.choice([64, 70, 76]), difficulty=rng.choice(list(data.DIFFICULTIES)))
            a, b = rng.sample(teams, 2)
            m = sim.simulate_match(sim.Match(a, b, overs, cond, rng))
            check_match(m)
            total += m.innings[0].runs
            done += 1
        log("PASS %d-over matches: %d, average first innings %.1f" % (overs, n, total / float(n)))
    return done


class Driver:
    def __init__(self, game, folder):
        from panda3d.core import ClockObject
        self.g = game
        self.folder = folder
        clock = ClockObject.getGlobalClock()
        clock.setMode(ClockObject.MNonRealTime)
        clock.setFrameRate(30)

    def step(self, frames=1, render=False):
        self.g.win.setActive(render)
        for _ in range(frames):
            self.g.taskMgr.step()

    def until(self, states, frames=1500):
        for _ in range(frames):
            if self.g.state in states:
                return True
            self.step()
        raise AssertionError("stuck in state %r waiting for %r" % (self.g.state, states))

    def key(self, k):
        self.g.messenger.send(k)
        self.g.messenger.send(k + "-up")

    def shot(self, name):
        from panda3d.core import Filename
        self.step(2, render=True)
        self.g.win.saveScreenshot(Filename.fromOsSpecific(os.path.join(os.path.abspath(self.folder), name + ".png")))


def ui_test(folder, log):
    import app
    # Windows drivers do not reliably offer hidden buffers, so use a normal window there
    g = app.Game(offscreen=not sys.platform.startswith("win"))
    g.settings.update(fullscreen=False)
    drv = Driver(g, folder)
    drv.step(20)
    drv.shot("01_main_menu")
    log("PASS 3D window opened: %s" % g.win.getGsg().getDriverRenderer())
    cond = sim.Conditions("Flat", "Clear", False, 68, "Easy")
    match = sim.Match(g.team("India"), g.team("Australia"), 2, cond, random.Random(5))
    match.start(0)
    g.start_match(match, data.STADIUMS[0], {"type": "single"})
    drv.shot("02_batting_view")
    hit = 0
    for ball in range(3):
        drv.until(("ready",))
        drv.key("space")
        drv.until(("flight",))
        t_press = g.delivery.t_contact - sim.SWING_LEAD
        while g.state == "flight" and g.t_state + 1.0 / 30 < t_press:
            drv.step()
        drv.key("j" if ball < 2 else "k")
        drv.until(("live", "pass", "result"))
        if g.contact and g.contact.vel:
            hit += 1
        drv.step(12)
        if ball == 1:
            drv.shot("03_ball_in_play")
        drv.until(("result",))
    drv.shot("04_result")
    log("PASS batted 3 balls with keyboard, %d hit" % hit)
    drv.key("v")
    drv.step(20)
    drv.shot("05_replay")
    drv.key("v")
    drv.key("escape")
    drv.step(3)
    assert g.menu and g.menu.title == "Paused", "pause menu missing"
    g.sim_scope("innings")
    drv.until(("innings_break",), 100)
    drv.shot("06_innings_break")
    drv.key("space")
    drv.step(5)
    assert g.match.inn.bowl_i == 0, "user should be bowling second"
    assert g.menu and g.menu.title == "Choose your bowler", "bowler selection missing"
    drv.key("enter")
    drv.until(("ready",))
    drv.step(5)
    drv.shot("07_bowling_view")
    drv.key("2")
    drv.key("space")
    drv.step(int(g.run_time_bowl * 30 * 0.85))
    drv.key("space")
    drv.until(("flight", "live", "pass", "result"))
    drv.step(6)
    drv.shot("08_delivery")
    drv.until(("result",))
    log("PASS bowled a delivery with the accuracy meter")
    g.sim_scope("innings")
    for _ in range(6):
        if g.state in ("over_match",):
            break
        if g.state == "tie":
            drv.key("space")
            g.sim_scope("innings")
        elif g.state == "innings_break":
            drv.key("space")
            g.sim_scope("innings")
        drv.step(3)
    assert g.state == "over_match", "match did not finish: " + g.state
    drv.shot("09_match_result")
    log("PASS full match finished: " + g.match.result)
    for kind, name in (("target", "10_target"), ("nets", "11_nets"), ("field", "12_fielding"), ("bowl", "13_bowl_nets")):
        g.start_practice(kind, 0, "Easy", data.STADIUMS[2])
        drv.until(("ready",))
        if kind == "field":
            drv.key("space")
            drv.step(15)
        else:
            drv.key("space")
            drv.step(5)
            if kind == "bowl":
                drv.step(int(g.run_time_bowl * 30 * 0.8) - 5)
                drv.key("space")
            drv.until(("flight", "live", "pass", "result"))
            if kind != "bowl":
                drv.step(8)
                drv.key("j")
        drv.shot(name)
        drv.until(("result",))
        log("PASS practice mode: " + kind)
    g.main_menu()
    drv.step(3)
    drv.key("escape")
    g.destroy()


def run(folder):
    os.makedirs(folder, exist_ok=True)
    os.environ["CRICKET_SAVE_DIR"] = os.path.abspath(os.path.join(folder, "save"))
    path = os.path.join(folder, "report.txt")
    fh = open(path, "w", encoding="utf-8")

    def log(msg):
        fh.write(msg + "\n")
        fh.flush()
        try:
            print(msg)
            sys.stdout.flush()
        except Exception:
            pass

    t0 = time.time()
    log("%s %s self-test - %s" % (data.TITLE, data.VERSION, data.CREDIT))
    code = 0
    try:
        n = rules_test(30, log)
        log("PASS %d complete matches obeyed the scoring rules" % n)
        ui_test(folder, log)
        log("ALL TESTS PASSED in %.0fs" % (time.time() - t0))
    except Exception:
        log("FAILED\n" + traceback.format_exc())
        code = 1
    fh.close()
    return code
''', 5817)


# ============================== module: main ==============================
_SOURCES['main'] = (r'''"""Entry point."""
import os
import sys
import traceback

import app
import modes
import selftest


def show_error(message):
    try:
        with open(os.path.join(modes.save_dir(), "crash.log"), "w", encoding="utf-8") as fh:
            fh.write(message)
    except OSError:
        pass
    print(message)
    if sys.platform.startswith("win") and "--selftest" not in sys.argv:
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, message[-1500:], "Cricket Legends 3D - error", 0x10)
        except Exception:
            pass


def main():
    try:
        if "--selftest" in sys.argv:
            i = sys.argv.index("--selftest")
            folder = sys.argv[i + 1] if len(sys.argv) > i + 1 else "selftest_output"
            sys.exit(selftest.run(folder))
        app.Game().run()
    except SystemExit:
        raise
    except Exception:
        show_error(traceback.format_exc())
        sys.exit(1)


if __name__ == "__main__":
    main()
''', 6027)


def _load(order):
    for name in order:
        module = types.ModuleType(name)
        module.__file__ = __file__
        sys.modules[name] = module
        source, first_line = _SOURCES[name]
        exec(compile("\n" * first_line + source, __file__, "exec"), module.__dict__)
    return sys.modules["main"]


# make PyInstaller bundle what the sections import
if False:
    import base64, copy, ctypes, json, math, os, random, struct, tempfile, time, traceback, wave, zlib
    import direct.gui.DirectGui, direct.gui.OnscreenText, direct.showbase.ShowBase, panda3d.core

if __name__ == "__main__":
    _load(['data', 'sim', 'modes', 'audio', 'gfx', 'ui', 'menus', 'app', 'selftest', 'main']).main()
