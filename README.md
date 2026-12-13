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
