# C.H.I.P.E.R.A — Password Security Toolkit

**C.H.I.P.E.R.A** is a Command Line Interface (CLI) application written in Python designed to analyze, modify, recommend, and generate secure passwords.

---

## 📋 Prerequisites & System Requirements

To run all program modules smoothly, ensure your environment meets the following specifications:

### 1. Python Version

* **Python 3.14 or newer** *(Required)*
  * **Reason:** The `strength_checker.py` and `password_modifier.py` modules utilize the `echo_char="*"` parameter in the built-in `getpass.getpass()` function to mask password input with asterisks (`*`). This feature was officially introduced in **Python 3.14**.

### 2. External Libraries / Extensions (Third-Party)

This program requires two external packages outside of the Python Standard Library:

* **`requests`**: Used by `strength_checker.py` to communicate with the *Have I Been Pwned (HIBP) Pwned Passwords API* to check if a password has been exposed in known data breaches.
* **`pyperclip`**: Used by `password_generator.py` to automatically copy newly generated passwords to the system clipboard.

*(Note: Other modules such as `hashlib`, `getpass`, `secrets`, and `string` are part of the Python Standard Library and do not require separate installation).*

### 3. Internet Connection

* An active internet connection is required for the data breach check feature (*Breach Status*) to connect to `api.pwnedpasswords.com`. If there is no internet connection, the program will still run locally, but the breach status will be displayed as `Unknown`.

---

## ⚙️ Installation

Follow these steps to set up the project and install the required dependencies:

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/repository-name.git
cd repository-name
```

### 2. Verify Your Python Version

Check the Python version installed on your machine:

```bash
python --version
# or on Windows:
py --version
```

Ensure the output shows `Python 3.14.x` or higher.

### 3. Install External Libraries

Run the following command in your terminal to install `requests` and `pyperclip`:

**On Windows:**

```bash
py -m pip install requests pyperclip
```

**On macOS / Linux:**

```bash
python3 -m pip install requests pyperclip
```

*(Optional)* If you prefer using a `requirements.txt` file, create one containing:

```text
requests
pyperclip
```

Then install via:

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

Ensure all five files (`main.py`, `strength_checker.py`, `password_modifier.py`, `password_recommendations.py`, and `password_generator.py`) are located in the **same directory (folder)**.

Launch the main application via terminal:

**Windows:**

```bash
py main.py
```

**macOS / Linux:**

```bash
python3 main.py
```

---

## 📂 Module Overview

| File Name | Primary Function |
| :--- | :--- |
| `main.py` | Main entry point and interactive menu navigation. |
| `strength_checker.py` | Evaluates password strength scores and checks for data breaches via API. |
| `password_modifier.py` | Compares password strength scores before and after manual modification. |
| `password_recommendations.py` | Provides actionable improvement tips and generates stronger alternatives. |
| `password_generator.py` | Generates cryptographically secure random passwords (`secrets`) with clipboard copy support. |