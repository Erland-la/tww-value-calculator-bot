# Kamikadze Values Bot

Discord bot (`discord.py`) for checking item trade values, demand tiers, market stability trends, and serial number multipliers in **The Wild West** (Roblox).

> Value Charts made by **erland.la**

---

## Features

- **Slash Command (`/item`)** with live autocomplete for item names.
- **Optional Serial Number Calculator** (`serial` parameter) for items that support serial numbers:
  - **Special & Collector Serials:** `#1`, single digits (`#2`–`#9`), double digits (`#10`–`#99`), meme/special numbers (`#69`, `#420`, `#666`, `#777`), and palindromes.
  - **Sub-4-Digit Bonus (`< 1000`):** Higher value multiplier compared to 4-digit serials around `1000`.
  - **High Serial Thresholds:** Serials above each weapon's threshold fall back to base market value.
- **Demand & Stability Indicators:** Displays demand level, price trend arrows, and a liquidity warning for very low demand items.

---

## Project Structure

```text
kamikadze-values-bot/
├── main.py           # Bot logic, item database, and serial calculator
├── requirements.txt  # Python dependencies
└── README.md         # Documentation


```

## Setup & Installation

1. **Clone the repository:**
git clone [https://github.com/Erland-la/tww-value-calculator-bot.git](https://github.com/Erland-la/tww-value-calculator-bot.git)

2. **Install dependencies:**
cd tww-value-calculator-bot=
pip install -r requirements.txt

3. **Create a .env file in the root directory:**
Create a .env file in the root directory (do not commit your .env to Git or discord / other platforms ):
DISCORD_TOKEN=your_discord_bot_token_here

4. **Run the bot:**
python main.py
