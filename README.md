#  PassGuard Password Strength Checker

## Project Overview

This project is a beginner-friendly password strength checker developed using Python.

The program evaluates password strength by checking its length and identifying important character requirements.

## Features

- Uses `getpass` to hide password input while typing.
- Checks whether the password contains at least 10 characters.
- Detects numeric characters.
- Checks for uppercase letters.
- Detects special characters.
- Calculates a password strength score.
- Classifies passwords as weak, medium or strong.
- Provides feedback when password requirements are missing.

## Password Strength Rules

| Requirement | Score |
|---|---:|
| Contains a number | +1 |
| Contains an uppercase letter | +1 |
| Contains a special character | +1 |

A minimum password length of 10 characters is mandatory.

## Technologies Used

- Python 3
- getpass module
- VS Code

## How to Run

1. Install Python 3.
2. Clone this repository.
3. Open the project in VS Code.
4. Run:

```bash
python PassGuard.py
```

5. Enter a sample password when prompted.

## What I Learned

Through this project, I practised Python conditionals, loops, string methods, Boolean variables, password input handling and basic security validation.

## Ethical and Security Note

This project is for educational purposes only. Use sample passwords when testing. Never enter, collect or store other people's real passwords.

This tool demonstrates basic password-strength checks and is not a complete password security auditing solution.
## New Updates

- Warns about common passwords, keyboard sequences, repeated characters and years.
- Each warning takes away 1 point from the score.
- Estimates password entropy.
- Tested with pytest. Run: python -m pytest -v
## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3933)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3933
