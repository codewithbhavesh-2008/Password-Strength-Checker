# Password Strength Checker

| Section | Details |
| :--- | :--- |
| **Project** | Password Strength Checker (Python CLI) |
| **Purpose** | Evaluates password strength securely without showing, printing, or saving the password, rates it as **Weak**, **Medium**, or **Strong**, and lists specific advice for every missing rule. |
| **Script File** | `Password Strength Checker.py` |

## How the Score Works

| Check | Criteria | Points |
| :--- | :--- | :---: |
| **Common Password** | Not found in the built-in common password list (case-insensitive) | 1 |
| **Length** | 12 or more characters (`+2` pts); 8–11 characters (`+1` pt); under 8 (`0` pts) | 0–2 |
| **Uppercase Letters** | Contains at least one uppercase letter (`A-Z`) | 1 |
| **Lowercase Letters** | Contains at least one lowercase letter (`a-z`) | 1 |
| **Digits** | Contains at least one digit (`0-9`) | 1 |
| **Special Characters** | Contains at least one punctuation/symbol character (e.g., `!@#$%`) | 1 |
| **Repeated Characters** | Does not contain 3 or more identical characters in a row (e.g., `aaa`, `111`) | 1 |
| **Maximum Total** | **All 7 checks passed** | **8** |

## Rating Thresholds

| Rating | Score Condition | Description |
| :--- | :--- | :--- |
| **Weak** | Score `< 5` (or any common password) | Automatically assigned if the password is in the common list or misses several rules. |
| **Medium** | Score `5` or `6` | Meets several criteria (such as good length and mixed characters) but misses one or two rules. |
| **Strong** | Score `7` or `8` | At least 12 characters long, avoids common passwords and repeated character runs, and combines multiple character types. |

## Security & Privacy

| Requirement | Implementation |
| :--- | :--- |
| **Hidden Input** | Uses Python's built-in `getpass.getpass()` so typed characters do not appear on screen. |
| **No Output Logging** | The entered password is not printed back to the console. |
| **No File Storage** | The entered password is not written or saved to any file. |

## How to Run

| Step | Action | Command / Notes |
| :---: | :--- | :--- |
| **1** | Check Python 3 installation | `python3 --version` |
| **2** | Clone the repository | `git clone <your-repo-url>` then `cd <your-repo-folder>` |
| **3** | Run the script | `python3 "Password Strength Checker.py"` |
| **4** | Enter password | Screen stays blank while typing via `getpass`; type password and press **Enter**. |

## Test Results

| Test # | Password Tested | Length | Score | Rating | Specific Advice Output |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | `123456` | 6 | 2/8 | **Weak** | Avoid common passwords; make the password at least 12 characters long; add uppercase letter; add lowercase letter; add special character. |
| 2 | `password123` | 11 | 4/8 | **Weak** | Avoid common passwords; make the password at least 12 characters long; add uppercase letter; add special character. |
| 3 | `BlueSky2024` | 11 | 6/8 | **Medium** | Make the password at least 12 characters long; add special character. |
| 4 | `aaaaBBBB1111!` | 13 | 6/8 | **Medium** | Avoid repeating the same character 3 or more times in a row. |
| 5 | `Summer_Breeze_9` | 15 | 8/8 | **Strong** | None — meets all strength requirements. |
| 6 | `T7#mK9!vQ2$xLp4@` | 16 | 8/8 | **Strong** | None — meets all strength requirements. |
