# 🔢 Number to Words Converter

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-Free-green)
![Status](https://img.shields.io/badge/Status-Learning%20Project-orange)
![CLI](https://img.shields.io/badge/Interface-Command%20Line-lightgrey)
![Style](https://img.shields.io/badge/Code-Clean%20%26%20Readable-brightgreen)

A simple Python **command-line tool** that converts **integers into their English word representation**.

This version is written in a more professional style with:

- uppercase constants
- docstrings
- type hints
- cleaner function structure
- separate input handling
- improved readability

---

## 🔝 Table of Contents

- [✨ Features](#-features)
- [⭐ Demo Examples](#-demo-examples)
- [⚙️ How It Works](#️-how-it-works)
- [📦 Installation](#-installation)
- [📁 Project Structure](#-project-structure)
- [👨‍💻 Author](#-author)
- [📄 License](#-license)

---

## ✨ Features

- Convert **integers → English words**
- Supports **negative numbers**
- Handles **zero**
- Supports large values up to **Quadrillion**
- Interactive **CLI**
- Clean and beginner-friendly Python code
- No external libraries required

---

## ⭐ Demo Examples

### Example 1

```text
Enter a number: 8947
```

Output:

```text
8947 in words:
Eight Thousand Nine Hundred Forty Seven
```

### Example 2

```text
Enter a number: 0
```

Output:

```text
0 in words:
Zero
```

### Example 3

```text
Enter a number: -42
```

Output:

```text
-42 in words:
Minus Forty Two
```

---

## ⚙️ How It Works

The program uses these main functions:

### `convert_under_1000(num)`

Converts any number from **0 to 999** into English words.

Example:

```text
345 → Three Hundred Forty Five
```

### `number_to_words(num)`

Breaks the full number into groups of three digits and applies scale names such as:

- Thousand
- Million
- Billion
- Trillion
- Quadrillion

Example:

```text
120034 → One Hundred Twenty Thousand Thirty Four
```

### `get_integer_input(prompt)`

Keeps asking the user for input until a valid integer is entered.

### `main()`

Runs the full CLI program.

---

## 📦 Installation

Make sure **Python 3** is installed.

Clone the repository:

```bash
git clone https://github.com/Azease-SA/number-to-words-converter.git
```

Move into the project folder:

```bash
cd number-to-words-converter
```

Run the program:

```bash
python number_to_words.py
```

---

## 📁 Project Structure

```text
number-to-words-converter/
│
├── number_to_words.py
└── README.md
```

---

## 👨‍💻 Author

Developed by **Azease** as a Python learning project.

---

## 📄 License

This project is free to use and modify.
