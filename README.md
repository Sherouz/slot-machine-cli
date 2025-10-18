# 🎰 Slot Machine CLI – A Terminal Casino Experience 💎

**Slot Machine CLI** is a fully modular, terminal-based casino game written in **Python**, featuring a clean, structured architecture and enhanced visuals powered by the **rich** library.
Spin the reels, test your luck, and enjoy a fancy, dynamic command-line experience, all inside your terminal.

---

## 📑 Table of Contents

- [🎰 Slot Machine CLI – A Terminal Casino Experience 💎](#-slot-machine-cli--a-terminal-casino-experience-)
  - [📑 Table of Contents](#-table-of-contents)
  - [🎥 Demo Video](#-demo-video)
  - [💡 Educational Purpose](#-educational-purpose)
  - [✨ Key Features](#-key-features)
  - [🚀 Installation](#-installation)
  - [🎮 Gameplay Guide](#-gameplay-guide)
  - [📁 Modular Project Structure](#-modular-project-structure)
  - [🛠️ Technologies](#-technologies)
  - [🤝🏽 Contribution](#-contribution)
  - [📃 License](#-license)
  - [🙌🏽 Acknowledgments](#-acknowledgments)

---

## 🎥 Demo Video

Watch a demo session of **Slot Machine CLI** in action on YouTube:

[![Watch Slot Machine Demo](https://img.youtube.com/vi/S91y-YMOiVc/0.jpg)](https://youtu.be/S91y-YMOiVc)

Or click the link directly: [Watch on YouTube](https://youtu.be/S91y-YMOiVc)

---

## 💡 Educational Purpose

This project is designed for **Python learners** who want to strengthen their skills in:

* Modular design and **clean code architecture**.
* Practical use of **OOP** and function separation.
* Building **CLI interfaces** with color, animation, and interactivity.
* Managing user input, validation, and dynamic state updates.
* Experimenting with **terminal UI frameworks** (like `rich`) for enhanced UX.

It’s also a fun demonstration of how a seemingly simple game can be turned into a structured, maintainable software project.

---

## ✨ Key Features

### 🎮 Gameplay

* Classic **3x3 slot machine** mechanics.
* Multiple **symbols** (🍒 🍋 🍉 🔔 ⭐ 7️⃣ 💎) with unique payout multipliers.
* Dynamic **betting system**, balance increases/decreases based on results.
* Automatic **win detection** for horizontal, vertical, and diagonal matches.
* Displays total **payout** and detailed winning lines.

### 💻 Interface & User Experience

* Built-in **Fancy UI** powered by **rich**, with:
  - Colored messages
  - Table-based spinning animation
  - Highlighted winning symbols
* **Modular design:** Logic, UI, and input handling separated into clear files.

---

## 🚀 Installation

You need Python 3.9+ and the `rich` library to run the game.

```bash
# 1. Clone the repository (or download files)
git clone https://github.com/Sherouz/slot-machine-cli.git
cd slot-machine-cli
```

```bash
# 2. Install dependencies
pip install -r requirements.txt
```

```bash
# 3. Run the game
python main.py
```

---

## 🎮 Gameplay Guide

At the start, you have a **starting balance of $100**.
Each round:

1. Place your **bet** (must be ≤ your current balance).
2. Watch the **animated spin** reveal the result.
3. If you hit any winning lines, you get a payout based on the symbol multiplier.
4. Choose whether to **spin again** or **quit**.

Example:

```
Current balance: $100
Place your bet amount: 10
Spinning...

🍒 | 🍋 | 🍉
🍉 | 🍉 | 🍉
⭐ | 🔔 | 🍒

You won! 🤑
Row 2 (🍉) -> +$50
Total win: $50
```

When your balance reaches **0**, the game ends with a final message.

---

## 📁 Modular Project Structure

| File/Module                         | Responsibility & Description                                             |
| :---------------------------------- | :----------------------------------------------------------------------- |
| **`main.py`**                       | Entry point – runs the slot machine.                                     |
| **`src/cli.py`**                    | Game controller – orchestrates game loop and modules.                    |
| **`src/config.py`**                 | Holds configuration values (symbols, payouts, rows, columns, etc.).      |
| **`src/game_logic.py`**             | Core game logic – spins the grid and checks for wins.                    |
| **`src/input_handlers.py`**         | Handles and validates all user input.                                    |
| **`src/ui/display.py`**             | Simple fallback UI with plain terminal printing.                         | 
| **`src/ui/fancy_ui.py`**            | Fancy Rich-powered UI (animations, tables, colors).                      |
| **`docs/STRUCTURE.md`**             | Documentation of internal structure and architecture notes.              |

---

## 🛠️ Technologies

* **Python 3.10+**
* **Rich**, Terminal formatting, colors, and live animation.
* **OOP Design & Modular Architecture**

---

## 🤝🏽 Contribution

Bug fixes, code improvements, or UI feature ideas are welcome!

1. Fork this repo
2. Create a new branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'feat: improve animation timing'`)
4. Push your branch (`git push origin feature/YourFeature`)
5. Open a **Pull Request**

---

## 📃 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙌🏽 Acknowledgments

* **Python community** for endless tutorials and projects that inspired this.
* **Rich library** developers for making terminals beautiful again.
* **All learners** exploring creative CLI projects, may your code always compile 🎰

---

*Last updated: Oct 2025*

```

```
