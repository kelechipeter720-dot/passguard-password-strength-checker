# PassGuard — Password Strength & Breach Checker

PassGuard is a Python-based password security tool that evaluates password strength, identifies predictable password patterns, estimates entropy, and checks whether a password has appeared in known data breaches.

## Features

### Password Strength Analysis
- Hides password input using Python's `getpass` module.
- Enforces a minimum password length of 10 characters.
- Checks for numbers, uppercase letters, and special characters.
- Calculates a password strength score.
- Provides suggestions for improving password security.

### Password Pattern Detection
- Detects common passwords and words.
- Identifies keyboard and number sequences such as `qwerty` and `1234`.
- Detects repeated characters.
- Identifies year patterns in passwords.
- Reduces the strength score when risky patterns are detected.

### Password Entropy
- Estimates password entropy in bits.
- Uses password length and character pool size to estimate unpredictability.

### Data Breach Checking
- Integrates with the Have I Been Pwned (HIBP) Pwned Passwords API.
- Checks whether a password appears in the known compromised-password database.
- Uses the k-anonymity model for privacy.
- Sends only the first five characters of the password's SHA-1 hash to the API.
- Compares the remaining hash locally.
- Displays the number of times a matching password appears in the dataset.
- Handles network errors and request timeouts gracefully.

## Technologies Used

- Python 3
- hashlib
- requests
- getpass
- pathlib
- math
- pytest

## Installation

1. Install Python 3.
2. Clone this repository:

```bash
git clone https://github.com/kelechipeter720-dot/passguard-password-strength-checker.git
```

3. Open the project folder:

```bash
cd passguard-password-strength-checker
```

4. Install the required packages:

```bash
pip install requests pytest
```

## How to Run

```bash
python PassGuard.py
```

Enter a sample password when prompted to see its strength analysis and breach-checking result.

## Running Tests

Run the automated tests with:

```bash
python -m pytest -v
```

## Project Structure

```text
PassGuard/
├── PassGuard.py
├── test_passguard.py
├── common.txt
├── screenshots/
│   ├── breach-detected.png
│   ├── no-breach-detected.png
│   └── pytest-results.png
└── README.md
```

## Screenshots

### Breach Detection
![Breach Detection]<img width="1376" height="702" alt="Screenshot 2026-12-24 204812" src="https://github.com/user-attachments/assets/00ee4470-c86d-4421-8d07-6c0a55a7c0e9" />
<img width="809" height="421" alt="Screenshot 2026-12-24 205042" src="https://github.com/user-attachments/assets/0dee89ae-a614-4542-9921-3412db42a426" />




### No Breach Detected<img width="1066" height="415" alt="Screenshot 2026-12-24 205147" src="https://github.com/user-attachments/assets/a4fc16ac-5f8a-430a-8386-5081897e1082" />

![No Breach Detected](screenshots/no-breach-detected.png)![Uploading Screenshot 2026-12-24 204812.png…]()


### Automated Test Results
![Pytest Results](screenshots/pytest-results.png)

## Privacy and Security Note

PassGuard is an educational cybersecurity project. It does not store passwords.

The HIBP integration uses k-anonymity: only the first five characters of the SHA-1 hash are sent to the API. The remaining hash comparison happens locally.

Use sample passwords when testing. Never use someone else's real password without permission.

## What I Learned

Through this project, I practised Python programming, password security, entropy estimation, pattern detection, API integration, exception handling, privacy-preserving techniques, and automated testing.

## Internship

This project was developed as part of my remote cybersecurity internship at [SkillMe](https://www.skill-me.in/).

