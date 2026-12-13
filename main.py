import os
import re
import asyncio
import secrets
import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Baza przedmiotów
ITEMS_DATABASE = {
    "spitfire revolving sniper": {"name": "Spitfire Revolving Sniper", "category": "Weapons", "base_value_num": 3500000, "value_str": "3.5mln", "demand": "🟢+ VERY HIGH DEMAND", "stability": "↓↓ Unstable / Going down", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 300000}, # -1k serial = +300k value
    "paterson navy": {"name": "Paterson Navy", "category": "Weapons", "base_value_num": 1150000, "value_str": "1.15mln", "demand": "🟢+ VERY HIGH DEMAND", "stability": "↓↓ Unstable / Going down", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 30000}, # -1k serial = +30k value
    "lancaster pistol": {"name": "Lancaster Pistol", "category": "Weapons", "base_value_num": 110000, "value_str": "110k", "demand": "🟢 HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 15000}, # -1k serial = +10k-15k value
    "prototype pistol": {"name": "Prototype Pistol", "category": "Weapons", "base_value_num": 100000, "value_str": "100k", "demand": "🟢 HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 15000}, # -1k serial = +10k value
    "jezail musket": {"name": "Jezail Musket", "category": "Weapons", "base_value_num": 100000, "value_str": "100k", "demand": "🟡 MID DEMAND", "stability": "↓ Going down right now", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 10000}, # -1k serial = +10k value
    "jezail musket rosewood": {"name": "Jezail Musket (Rosewood)", "category": "Weapons", "base_value_num": 125000, "value_str": "100-150k", "demand": "🟡 MID DEMAND", "stability": "↓ Going down right now", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 10000}, # -1k serial = +10k value, serial 1400+ = base
    "jezail musket blackwood": {"name": "Jezail Musket (Blackwood)", "category": "Weapons", "base_value_num": 150000, "value_str": "120-180k", "demand": "🟡 MID DEMAND", "stability": "↓ Going down right now", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 10000}, # -1k serial = +10k value, serial 1400+ = base
    "jezail musket ivory": {"name": "Jezail Musket (Ivory)", "category": "Weapons", "base_value_num": 225000, "value_str": "200-250k", "demand": "🟢 HIGH DEMAND", "stability": "↓ Going down right now", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 10000}, # -1k serial = +10k value, serial 1400+ = base
    "admiral's axegonne": {"name": "Admiral's Axegonne", "category": "Weapons", "base_value_num": 105000, "value_str": "105k", "demand": "🟡 MID DEMAND", "stability": "↓ Going down right now", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 10000}, # -1k serial = +10k value
    "martini henry": {"name": "Martini Henry", "category": "Weapons", "base_value_num": 12000, "value_str": "12k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "cursed volcanic pistol": {"name": "Cursed Volcanic Pistol", "category": "Weapons", "base_value_num": 230000, "value_str": "230k", "demand": "🟢 HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "guycot chain carbine": {"name": "Guycot Chain Carbine", "category": "Weapons", "base_value_num": 40000, "value_str": "40k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 7000}, # -10k serial = +7k value, serial 65k+ = base
    "guycot chain pistol": {"name": "Guycot Chain Pistol", "category": "Weapons", "base_value_num": 30000, "value_str": "30k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 7000}, # -10k serial = +7k value, serial 65k+ = base
    "ceremonial dagger": {"name": "Ceremonial Dagger", "category": "Weapons / Melee", "base_value_num": 15000, "value_str": "15k", "demand": "🔴- VERY LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "extractor": {"name": "Extractor", "category": "Tools / Weapons", "base_value_num": 40000, "value_str": "40k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": False},
    "frozen axe": {"name": "Frozen Axe", "category": "Weapons / Melee", "base_value_num": 20000, "value_str": "20k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "frozen horn bow": {"name": "Frozen Horn Bow", "category": "Weapons", "base_value_num": 235000, "value_str": "235k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "frozen volcanic rifle": {"name": "Frozen Volcanic Rifle", "category": "Weapons", "base_value_num": 120000, "value_str": "120k", "demand": "🟢 HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": False},
    "model 3 lightning": {"name": "Model 3 Lightning", "category": "Weapons", "base_value_num": 25000, "value_str": "25k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": False},
    "rednose rifle": {"name": "Rednose Rifle", "category": "Weapons", "base_value_num": 20000, "value_str": "20k", "demand": "🔴- VERY LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "occult mule": {"name": "Occult Mule", "category": "Weapons", "base_value_num": 25000, "value_str": "25k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": False},
    "occult blade": {"name": "Occult Blade", "category": "Weapons / Melee", "base_value_num": 20000, "value_str": "20k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": False},
    "occult sawed-off": {"name": "Occult Sawed-off", "category": "Weapons", "base_value_num": 15000, "value_str": "15k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},

    # --- HALLOWEEN ---
    "spectral lemat": {"name": "Spectral LeMat", "category": "Weapons", "base_value_num": 20000, "value_str": "20k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "spectral lynx": {"name": "Spectral Lynx", "category": "Weapons", "base_value_num": 190000, "value_str": "190k", "demand": "🟢 HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": False},

    # --- KUKRIS (Wszystkie kolory mają seriale) ---
    "kukri copper": {"name": "Kukri Copper", "category": "Kukris", "base_value_num": 85000, "value_str": "85k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": True, "serial_drop_rate": 3000},
    "kukri birch": {"name": "Kukri Birch", "category": "Kukris", "base_value_num": 95000, "value_str": "95k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": True, "serial_drop_rate": 3000},
    "kukri red hawk": {"name": "Kukri Red Hawk", "category": "Kukris", "base_value_num": 95000, "value_str": "95k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 3000},
    "kukri rosewood": {"name": "Kukri Rosewood", "category": "Kukris", "base_value_num": 100000, "value_str": "100k", "demand": "🟢 HIGH DEMAND", "stability": "Stable / No trend", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 3000},
    "kukri brass": {"name": "Kukri Brass", "category": "Kukris", "base_value_num": 85000, "value_str": "85k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 3000},
    "kukri walnut": {"name": "Kukri Walnut", "category": "Kukris", "base_value_num": 90000, "value_str": "90k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": True, "serial_drop_rate": 3000},
    "kukri ivory": {"name": "Kukri Ivory", "category": "Kukris", "base_value_num": 100000, "value_str": "100k", "demand": "🟢+ VERY HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 3000},
    "kukri classic": {"name": "Kukri Classic", "category": "Kukris", "base_value_num": 95000, "value_str": "95k", "demand": "🟢 HIGH DEMAND", "stability": "Stable / No trend", "color": 0x2ecc71, "has_serial": True, "serial_drop_rate": 3000},

    # --- BLUNDERBUSS ---
    "blunderbuss ivory": {"name": "Blunderbuss Ivory (White)", "category": "Blunderbuss", "base_value_num": 70000, "value_str": "70k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "blunderbuss rosewood": {"name": "Blunderbuss Rosewood (Red)", "category": "Blunderbuss", "base_value_num": 50000, "value_str": "50k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "blunderbuss ebony": {"name": "Blunderbuss Ebony (Black)", "category": "Blunderbuss", "base_value_num": 60000, "value_str": "60k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "blunderbuss cedar": {"name": "Blunderbuss Cedar (Dark Brown)", "category": "Blunderbuss", "base_value_num": 40000, "value_str": "40k", "demand": "🔴- VERY LOW DEMAND", "stability": "↑ Rising right now", "color": 0xe74c3c, "has_serial": False},
    "blunderbuss maple": {"name": "Blunderbuss Maple (Light Brown)", "category": "Blunderbuss", "base_value_num": 30000, "value_str": "30k", "demand": "🔴- VERY LOW DEMAND", "stability": "↑ Rising right now", "color": 0xe74c3c, "has_serial": False},

    # --- MISC / PARTS / PELTS ---
    "ancient relic": {"name": "Ancient Relic", "category": "Misc / Relics", "base_value_num": 200000, "value_str": "200k", "demand": "🟡 MID DEMAND", "stability": "↑↑ Unstable, going up", "color": 0xf1c40f, "has_serial": False},
    "albino gator skin": {"name": "Albino Gator Skin", "category": "Pelts", "base_value_num": 1000, "value_str": "1k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "candy cane": {"name": "Candy Cane", "category": "Misc", "base_value_num": 1000, "value_str": "1k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "cursed lantern": {"name": "Cursed Lantern", "category": "Lanterns", "base_value_num": 25000, "value_str": "25k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "damaged gun barrel (blunderbuss)": {"name": "Damaged Gun Barrel (Blunderbuss)", "category": "Gun Parts", "base_value_num": 5000, "value_str": "5k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "damaged gun mechanism (blunderbuss)": {"name": "Damaged Gun Mechanism (Blunderbuss)", "category": "Gun Parts", "base_value_num": 35000, "value_str": "35k", "demand": "🟢 HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": False},
    "damaged gun body (blunderbuss)": {"name": "Damaged Gun Body (Blunderbuss)", "category": "Gun Parts", "base_value_num": 12000, "value_str": "12k", "demand": "🟡 MID DEMAND", "stability": "↓ Going down right now", "color": 0xf1c40f, "has_serial": False},
    "damaged gun barrel (martini henry)": {"name": "Damaged Gun Barrel (Martini Henry)", "category": "Gun Parts", "base_value_num": 5000, "value_str": "5k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "damaged gun mechanism (martini henry)": {"name": "Damaged Gun Mechanism (Martini Henry)", "category": "Gun Parts", "base_value_num": 5000, "value_str": "5k", "demand": "🔴 LOW DEMAND", "stability": "↓ Going down right now", "color": 0xe74c3c, "has_serial": False},
    "damaged gun body (martini henry)": {"name": "Damaged Gun Body (Martini Henry)", "category": "Gun Parts", "base_value_num": 10000, "value_str": "10k", "demand": "🟡 MID DEMAND", "stability": "↓ Going down right now", "color": 0xf1c40f, "has_serial": False},
    "flood lantern": {"name": "Flood Lantern", "category": "Lanterns", "base_value_num": 30000, "value_str": "30k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "occult lantern": {"name": "Occult Lantern", "category": "Lanterns", "base_value_num": 60000, "value_str": "60k", "demand": "🟢+ VERY HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "polar bear pelt": {"name": "Polar Bear Pelt", "category": "Pelts", "base_value_num": 1000, "value_str": "1k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "scorched pelt": {"name": "Scorched Pelt", "category": "Pelts", "base_value_num": 4000, "value_str": "4k", "demand": "🔴 LOW DEMAND", "stability": "↑↑ Unstable, going up", "color": 0xe74c3c, "has_serial": False},
    "membership token": {"name": "Membership Token", "category": "Misc", "base_value_num": 30000, "value_str": "30k", "demand": "🟢+ VERY HIGH DEMAND", "stability": "↑ Rising right now", "color": 0x2ecc71, "has_serial": False},
    "santa's lantern": {"name": "Santa's Lantern", "category": "Lanterns", "base_value_num": 35000, "value_str": "35k", "demand": "🔴 LOW DEMAND", "stability": "↑ Rising right now", "color": 0xe74c3c, "has_serial": False},
    "skinwalker bone": {"name": "Skinwalker Bone", "category": "Monster Parts", "base_value_num": 5000, "value_str": "5k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "skinwalker jaw": {"name": "Skinwalker Jaw", "category": "Monster Parts", "base_value_num": 5000, "value_str": "5k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "skinwalker skull": {"name": "Skinwalker Skull", "category": "Monster Parts", "base_value_num": 5000, "value_str": "5k", "demand": "🔴 LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "wendigo ribs": {"name": "Wendigo Ribs", "category": "Monster Parts", "base_value_num": 10000, "value_str": "10k", "demand": "🟡 MID DEMAND", "stability": "↑ Rising right now", "color": 0xf1c40f, "has_serial": False},
    "snake venom": {"name": "Snake Venom", "category": "Misc / Rare", "base_value_num": 3000000, "value_str": "3mil", "demand": "🔴- VERY LOW DEMAND", "stability": "↑↑ Unstable, going up", "color": 0xe74c3c, "has_serial": False},
    "skeleton horse body": {"name": "Skeleton Horse Body", "category": "Skeleton Horse Parts", "base_value_num": 1000000, "value_str": "1mil", "demand": "🟢 HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "skeleton horse leg": {"name": "Skeleton Horse Leg", "category": "Skeleton Horse Parts", "base_value_num": 4000000, "value_str": "4mil", "demand": "🟢 HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "skeleton horse shoulder": {"name": "Skeleton Horse Shoulder", "category": "Skeleton Horse Parts", "base_value_num": 1000000, "value_str": "1mil", "demand": "🟢 HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "skeleton horse skull": {"name": "Skeleton Horse Skull", "category": "Skeleton Horse Parts", "base_value_num": 1500000, "value_str": "1.5mln", "demand": "🟢 HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "skeleton horse thigh": {"name": "Skeleton Horse Thigh", "category": "Skeleton Horse Parts", "base_value_num": 1500000, "value_str": "1.5mil", "demand": "🟢 HIGH DEMAND", "stability": "↑↑↑ Going up long-term (1 year+)", "color": 0x2ecc71, "has_serial": False},
    "zombie bear pelt": {"name": "Zombie Bear Pelt", "category": "Pelts", "base_value_num": 300, "value_str": "300", "demand": "🔴- VERY LOW DEMAND", "stability": "Stable / No trend", "color": 0xe74c3c, "has_serial": False},
    "all instruments": {"name": "All Instruments (Each)", "category": "Instruments", "base_value_num": 10000, "value_str": "10k", "demand": "🟡 MID DEMAND", "stability": "Stable / No trend", "color": 0xf1c40f, "has_serial": False}
}

class TradeBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()
        print("Zsynchronizowano komendy Slash z Discordem!")

client = TradeBot()

@client.event
async def on_ready():
    print(f"Zalogowano jako: {client.user} (ID: {client.user.id})")

# Funkcja pomocnicza do formatowania liczby zysku/wartości na czytelny string (np. 1500000 -> 1.5mln / 150k)
def format_currency(amount: int) -> str:
    if amount >= 1000000:
        return f"{amount / 1000000:.2f}".rstrip("0").rstrip(".") + "mln"
    if amount >= 1000:
        return f"{amount / 1000:.1f}".rstrip("0").rstrip(".") + "k"
    return str(amount)

# Funkcja sprawdzająca czy liczba jest palindromem (np. 1221, 4554)
def is_palindrome(num: int) -> bool:
    s = str(num)
    return s == s[::-1] and len(s) > 1

# Progi wysokich seriali i wartość za każde 1000 numerów różnicy.
SERIAL_RULES = {
    "spitfire revolving sniper": {"threshold": 8000, "per_1k": 300000},
    "paterson navy": {"threshold": 25000, "per_1k": 30000},
    "lancaster pistol": {"threshold": 80000, "per_1k": 800},
    "prototype pistol": {"threshold": 80000, "per_1k": 800},
    "jezail musket": {"threshold": 12000, "per_1k": 10000},
    "jezail musket rosewood": {"threshold": 1400, "per_1k": 10000},
    "jezail musket blackwood": {"threshold": 1400, "per_1k": 10000},
    "jezail musket ivory": {"threshold": 1400, "per_1k": 10000},
    "admiral's axegonne": {"threshold": 10000, "per_1k": 10000},
    "guycot chain carbine": {"threshold": 65000, "per_1k": 700},
    "guycot chain pistol": {"threshold": 65000, "per_1k": 700},
}
for _kukri_key in ITEMS_DATABASE:
    if _kukri_key.startswith("kukri "):
        SERIAL_RULES[_kukri_key] = {"threshold": 50000, "per_1k": 3000}

# Mnożnik dla seriali 3-cyfrowych (<1000).
# Domyślnie 2.3x, a dla Lancaster / Prototype / Axegonne jest wyższy (3.5x).
SUB_1000_DEFAULT_MULT = 2.3
SUB_1000_SPECIAL_MULT = {
    "lancaster pistol": 3.5,
    "prototype pistol": 3.5,
    "admiral's axegonne": 3.5,
}


def calculate_serial_value(item_key: str, data: dict, serial: int):
    base_val = data["base_value_num"]
    if serial < 1:
        raise ValueError("Serial number must be at least 1.")
    if not data.get("has_serial", False):
        return base_val, "🔴 This item does not use serial-based valuation.", 0

    # 1) Wartość z zakresu serialu (próg + per_1k).
    range_bonus = 0
    rules = SERIAL_RULES.get(item_key)
    if rules and serial < rules["threshold"]:
        threshold = rules["threshold"]
        per_1k = rules["per_1k"]
        serial_bucket = (serial // 1000) * 1000
        steps_below_base = max(0, (threshold - serial_bucket) // 1000)
        range_bonus = steps_below_base * per_1k

        # Seriale 3-cyfrowe (<1000): domyślnie 2.3x wartości po progu,
        # a dla Lancaster / Prototype / Axegonne 3.5x.
        if serial < 1000:
            sub_1000_mult = SUB_1000_SPECIAL_MULT.get(item_key, SUB_1000_DEFAULT_MULT)
            range_bonus = int((base_val + range_bonus) * sub_1000_mult) - base_val

    # 2) Specjalne numery - każdy dodaje swoją premię na wierzch.
    special_bonus = 0
    special_parts = []

    if serial == 1:
        special_bonus += base_val * 100
        special_parts.append("🟢 **#1 Serial:** +10,000% base (Collectors Auction Only)")
    elif 2 <= serial <= 9:
        special_bonus += int(base_val * 25)
        special_parts.append(f"🟢 **Single Digit (#{serial}):** +2,500% base")
    elif 10 <= serial <= 99:
        special_bonus += int(base_val * 17.2)
        special_parts.append(f"🟢 **Top Double Digit (#{serial}):** +1,720% base")

    if serial in (100, 500) or (serial >= 1000 and serial % 500 == 0):
        special_bonus += int(base_val * 0.30)
        special_parts.append(f"🟢 **Clean Milestone (#{serial:,}):** +30% base")
    if serial in (69, 420):
        special_bonus += int(base_val * 1.5)
        special_parts.append(f"🟢 **Meme Serial (#{serial}):** +150% base")
    if serial in (666, 777):
        special_bonus += int(base_val * 1.0)
        special_parts.append(f"🟢 **Collector Serial (#{serial}):** +100% base")
    if is_palindrome(serial):
        special_bonus += int(base_val * 0.35)
        special_parts.append(f"🟡 **Palindrome (#{serial:,}):** +35% base")

    total_extra = range_bonus + special_bonus
    final_value = base_val + total_extra

    desc_parts = []
    if range_bonus > 0:
        desc_parts.append(f"🟢 **Serial range (#{serial:,}):** +{format_currency(range_bonus)}")
    desc_parts.extend(special_parts)

    if not desc_parts:
        if rules and serial >= rules["threshold"]:
            return base_val, f"🔴 **High/Standard Serial (#{serial:,}):** base market value (threshold: #{rules['threshold']:,}+)", 0
        return base_val, "🔴 **Standard Serial:** base market value", 0

    return final_value, "\n".join(desc_parts), total_extra


async def item_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    current_lower = current.lower()
    choices = []
    for key, data in ITEMS_DATABASE.items():
        if current_lower in key or current_lower in data["name"].lower():
            choices.append(app_commands.Choice(name=data["name"], value=key))
        if len(choices) >= 25:
            break
    return choices

@client.tree.command(name="item", description="Check trade value, demand, stability & serial valuation.")
@app_commands.describe(
    item_name="Start typing the item name...",
    serial="Optional: Enter serial number (e.g. 1, 69, 1221, 55000)"
)
@app_commands.autocomplete(item_name=item_autocomplete)
async def item_command(interaction: discord.Interaction, item_name: str, serial: int = None):
    key = item_name.lower().strip()

    matched_data = ITEMS_DATABASE.get(key)
    if not matched_data:
        for k, v in ITEMS_DATABASE.items():
            if key in k:
                matched_data = v
                break

    if matched_data:
        # Obliczanie wartości z serialem lub bez
        if serial is not None:
            if serial < 1:
                await interaction.response.send_message("Serial number must be at least 1.", ephemeral=True)
                return
            final_val_num, serial_desc, extra_value = calculate_serial_value(key, matched_data, serial)
            value_display = (
                f"~~{matched_data['value_str']}~~ ➔ **{format_currency(final_val_num)}**"
                f"\n**Serial premium:** +{format_currency(extra_value)}"
            )
        else:
            value_display = f"**{matched_data['value_str']}** (Base)"
            serial_desc = "*(Nie podano numeru seryjnego / wpisz `/item` z argumentem serial)*"

        embed = discord.Embed(
            title=f"📊 {matched_data['name']}" + (f" [#{serial}]" if serial else ""),
            description=f"**Category:** `{matched_data['category']}`",
            color=matched_data["color"]
        )
        embed.add_field(name="💰 Trade Value", value=value_display, inline=False)

        if serial is not None:
            embed.add_field(name="🔢 Serial Number Valuation", value=serial_desc, inline=False)
            if matched_data.get("has_serial", False):
                multiplier = final_val_num / matched_data["base_value_num"]
                embed.add_field(name="📊 Serial Multiplier", value=f"**{multiplier:.2f}x** base value", inline=True)

        embed.add_field(name="📈 Demand", value=matched_data["demand"], inline=True)
        embed.add_field(name="⚖️ Stability / Trend", value=matched_data["stability"], inline=True)

        if "VERY LOW DEMAND" in matched_data["demand"]:
            embed.add_field(
                name="⚠️ Liquidity Warning",
                value="This item has very low demand and may be hard to trade.",
                inline=False
            )

        embed.set_footer(text="Value Charts made by erland.la • Updated: 6.08.2026")
        await interaction.response.send_message(embed=embed)
    else:
        embed_err = discord.Embed(
            title="❌ Item Not Found",
            description=f"Could not find **`{item_name}`** in the database. Use the autocomplete list while typing `/item`.",
            color=0xe74c3c
        )
        await interaction.response.send_message(embed=embed_err, ephemeral=True)

# =====================================================================
#  RULETKA (europejska, 0-36)
# =====================================================================
ROULETTE_REDS = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}

# klucz: (nazwa, wypłata X:1) - przy wygranej zysk = stawka * X
ROULETTE_BETS = {
    "red": ("🔴 Red", 1),
    "black": ("⚫ Black", 1),
    "even": ("Even", 1),
    "odd": ("Odd", 1),
    "low": ("1-18 (Low)", 1),
    "high": ("19-36 (High)", 1),
    "dozen1": ("1st Dozen (1-12)", 2),
    "dozen2": ("2nd Dozen (13-24)", 2),
    "dozen3": ("3rd Dozen (25-36)", 2),
    "col1": ("Column 1 (1, 4, 7... 34)", 2),
    "col2": ("Column 2 (2, 5, 8... 35)", 2),
    "col3": ("Column 3 (3, 6, 9... 36)", 2),
    "green": ("🟢 Green (0)", 35),
    "number": ("Single number", 35),
}


def roulette_color(spin: int):
    """Zwraca (emoji, nazwa koloru) dla wylosowanego numeru."""
    if spin == 0:
        return "🟢", "green"
    if spin in ROULETTE_REDS:
        return "🔴", "red"
    return "⚫", "black"


def roulette_bet_wins(bet: str, spin: int, number: int = None) -> bool:
    if bet == "number":
        return spin == number
    if bet == "green":
        return spin == 0
    if spin == 0:  # zero przegrywa wszystkie zakłady poza zielonym / pojedynczym numerem
        return False
    if bet == "red":
        return spin in ROULETTE_REDS
    if bet == "black":
        return spin not in ROULETTE_REDS
    if bet == "even":
        return spin % 2 == 0
    if bet == "odd":
        return spin % 2 == 1
    if bet == "low":
        return 1 <= spin <= 18
    if bet == "high":
        return 19 <= spin <= 36
    if bet == "dozen1":
        return 1 <= spin <= 12
    if bet == "dozen2":
        return 13 <= spin <= 24
    if bet == "dozen3":
        return 25 <= spin <= 36
    if bet == "col1":
        return spin % 3 == 1
    if bet == "col2":
        return spin % 3 == 2
    if bet == "col3":
        return spin % 3 == 0
    return False


def parse_amount(text: str):
    """'50k' -> 50000, '1.5mln' -> 1500000, '250000' -> 250000. Zwraca None gdy zły format."""
    cleaned = text.lower().replace(" ", "").replace("_", "")
    match = re.fullmatch(r"(\d{1,3}(?:,\d{3})+|\d+(?:[.,]\d+)?)(k|mln|mil|m)?", cleaned)
    if not match:
        return None
    num_str, suffix = match.groups()
    if re.fullmatch(r"\d{1,3}(?:,\d{3})+", num_str):
        num_str = num_str.replace(",", "")   # 100,000 -> 100000
    else:
        num_str = num_str.replace(",", ".")  # 1,5 -> 1.5
    multiplier = {None: 1, "k": 1_000, "m": 1_000_000, "mln": 1_000_000, "mil": 1_000_000}[suffix]
    amount = int(round(float(num_str) * multiplier))
    return amount if amount > 0 else None


def find_item(name: str):
    """Zwraca (klucz, dane) przedmiotu z bazy albo (None, None)."""
    key = name.lower().strip()
    if key in ITEMS_DATABASE:
        return key, ITEMS_DATABASE[key]
    for k, v in ITEMS_DATABASE.items():
        if key in k or key in v["name"].lower():
            return k, v
    return None, None


@client.tree.command(name="ruletka", description="Roulette - bet an item and/or cash on red, black, a number and more.")
@app_commands.describe(
    bet="What do you bet on?",
    item_name="Optional: item you put into the bet (its value becomes the stake)",
    serial="Optional: serial number of that item",
    cash="Optional: cash stake, e.g. 50k, 1.5mln, 250000",
    number="Only for the 'Single number' bet: pick 0-36",
)
@app_commands.choices(bet=[
    app_commands.Choice(name=f"{label} (pays {payout}:1)", value=key)
    for key, (label, payout) in ROULETTE_BETS.items()
])
@app_commands.autocomplete(item_name=item_autocomplete)
async def ruletka_command(
    interaction: discord.Interaction,
    bet: str,
    item_name: str = None,
    serial: int = None,
    cash: str = None,
    number: app_commands.Range[int, 0, 36] = None,
):
    # --- Walidacja ---
    if item_name is None and cash is None:
        await interaction.response.send_message(
            "Podaj stawkę: item (`item_name`) i/lub hajs (`cash`).", ephemeral=True
        )
        return
    if bet == "number" and number is None:
        await interaction.response.send_message(
            "Przy zakładzie **Single number** wybierz numer 0-36 w polu `number`.", ephemeral=True
        )
        return

    # --- Liczenie stawki ---
    stake = 0
    stake_lines = []

    if item_name is not None:
        item_key, item_data = find_item(item_name)
        if not item_data:
            await interaction.response.send_message(
                f"Nie znaleziono itemu **`{item_name}`**. Użyj podpowiedzi przy wpisywaniu.", ephemeral=True
            )
            return
        if serial is not None and serial < 1:
            await interaction.response.send_message("Serial number must be at least 1.", ephemeral=True)
            return
        if serial is not None:
            item_value, _, _ = calculate_serial_value(item_key, item_data, serial)
        else:
            item_value = item_data["base_value_num"]
        stake += item_value
        serial_txt = f" [#{serial:,}]" if serial is not None else ""
        stake_lines.append(f"📦 {item_data['name']}{serial_txt} - {format_currency(item_value)}")

    if cash is not None:
        cash_amount = parse_amount(cash)
        if cash_amount is None:
            await interaction.response.send_message(
                f"Zły format kwoty **`{cash}`**. Przykłady: `50k`, `1.5mln`, `250000`.", ephemeral=True
            )
            return
        stake += cash_amount
        stake_lines.append(f"💵 Cash - {format_currency(cash_amount)}")

    # --- Losowanie (z góry, animacja jest tylko pokazem) ---
    label, payout = ROULETTE_BETS[bet]
    bet_label = f"Number {number}" if bet == "number" else label
    spin = secrets.randbelow(37)
    won = roulette_bet_wins(bet, spin, number)
    spin_emoji, spin_color_name = roulette_color(spin)

    # --- Animacja kręcenia ---
    spin_embed = discord.Embed(
        title="🎡 Roulette",
        description=(
            f"**{interaction.user.display_name}** bets **{format_currency(stake)}** on **{bet_label}**\n\n"
            f"🌀 Spinning..."
        ),
        color=0xf1c40f,
    )
    await interaction.response.send_message(embed=spin_embed)

    for _ in range(3):
        await asyncio.sleep(0.8)
        fake = secrets.randbelow(37)
        fake_emoji, _ = roulette_color(fake)
        spin_embed.description = (
            f"**{interaction.user.display_name}** bets **{format_currency(stake)}** on **{bet_label}**\n\n"
            f"🌀 {fake_emoji} **{fake}**"
        )
        await interaction.edit_original_response(embed=spin_embed)
    await asyncio.sleep(0.8)

    # --- Wynik ---
    profit = stake * payout if won else 0
    result_embed = discord.Embed(
        title="🎡 Roulette",
        description=f"The ball landed on {spin_emoji} **{spin}** ({spin_color_name})",
        color=0x2ecc71 if won else 0xe74c3c,
    )
    result_embed.add_field(name="🎯 Your bet", value=f"{bet_label}\n*(pays {payout}:1)*", inline=True)
    result_embed.add_field(
        name="💰 Stake",
        value="\n".join(stake_lines) + f"\n**Total: {format_currency(stake)}**",
        inline=True,
    )
    if won:
        result_embed.add_field(
            name="✅ YOU WON",
            value=f"**Profit: +{format_currency(profit)}**\nTotal return: {format_currency(stake + profit)}",
            inline=False,
        )
    else:
        result_embed.add_field(
            name="❌ YOU LOST",
            value=f"**Lost: -{format_currency(stake)}**",
            inline=False,
        )
    result_embed.set_footer(text=f"{interaction.user.display_name} • European roulette (0-36)")
    await interaction.edit_original_response(embed=result_embed)


client.run(TOKEN)