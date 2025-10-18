# 🏗️ Project Structure: Slot Machine CLI

This document explains the folder and file structure of the **Slot Machine CLI** project.
It helps you understand how the codebase is organized, what each file does, and how different modules interact to create the final terminal game.

---

## 📂 Root Directory

| File/Folder          | Description                                                          |
| -------------------- | -------------------------------------------------------------------- |
| `.gitignore`       | Specifies files and folders that should be ignored by Git.           |
| `LICENSE`          | MIT License for open-source distribution.                            |
| `main.py`          | Entry point of the program, runs the main CLI application.          |
| `README.md`        | Full project documentation, including setup and gameplay details.    |
| `requirements.txt` | Python dependencies (mainly `rich`).                               |
| `docs/`            | Documentation folder; contains project structure and internal notes. |
| `src/`             | Source code for all logic, UI, and configuration.                    |

---

## 📂 docs Directory

| File             | Responsibility                                          |
| ---------------- | ------------------------------------------------------- |
| `STRUCTURE.md` | Current document describing the overall code structure. |

---

## 📂 src Directory

| File                  | Responsibility                                                                          |
| --------------------- | --------------------------------------------------------------------------------------- |
| `cli.py`            | Main controller; handles game loop, user input, and result display.                     |
| `config.py`         | Configuration file defining constants, payout rates, and symbol lists.                  |
| `game_logic.py`     | Core slot machine logic, spinning reels, generating random results, and checking wins. |
| `input_handlers.py` | Handles user input (bets, decisions) with validation and error checks.                  |
| `__init__.py`       | Marks `src` as a Python package.                                                      |

---

## 📂 src/ui Directory

| File            | Responsibility                                                                        |
| --------------- | ------------------------------------------------------------------------------------- |
| `display.py`  | Handles simple text-based UI (basic print layout, fallback interface).                |
| `fancy_ui.py` | Uses **Rich** library for colored text, animations, and enhanced visual effects. |
| `__init__.py` | Marks `src/ui` as a Python subpackage.                                              |

---

## 🧩 Design Philosophy

The project follows **modular and layered design**, with each component focused on a single responsibility:

* **Logic Layer:** Handles spins, randomness, and result calculation (`game_logic.py`).
* **Control Layer:** Manages user flow, round tracking, and interaction (`cli.py`).
* **Presentation Layer:** Displays UI through either text or `rich` visual elements (`ui/` folder).
* **Configuration Layer:** Keeps constants, symbols, and payout multipliers in one place (`config.py`).

This makes the project easier to maintain, expand, or migrate, for example, switching from CLI to GUI in the future.

---

## 🧠 Extension Ideas

* Add **sound effects** or **ASCII animations** for spins.
* Expand payout logic to support **diagonal** or **bonus** combinations.
* Add a **persistent balance system** that saves user progress to a file.
* Introduce **themed slot skins** (e.g., fruits, gems, emojis).

---

*Last updated: Oct 2025*
