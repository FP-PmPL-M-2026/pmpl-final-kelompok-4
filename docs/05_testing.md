# Test Cases - C.H.I.P.E.R.A

The **Req.** column refers to `02_requirements.md`. The **Actual** and **Result** columns are filled in after the tests are run.

| Result | Meaning |
|--------|------|
| V Pass | Actual matches Expected |
| X Fail | Actual differs from Expected |
| Pending | Not yet run |

## R1 - Password Strength Checker

| ID | Req. | Input | Expected | Actual | Result |
|----|------|-------|----------|--------|--------|
| T01 | FR-1.1 | Menu `1`, press Enter without typing | `[ERROR] Password cannot be empty.`, continues to the navigation menu | `[ERROR] Password cannot be empty.`, returned to navigation | V Pass |
| T02 | FR-1.2 & FR-1.3 | `Abcdef1!` | Length 8, Score 0, Weak, Breached | Password length : 8, Score: 0 / 6, Strength: Weak, Breach Status: Breached | V Pass |
| T03 | FR-1.4 | Enter `12345678` and `QxWyr*Z7` | Strength: Weak, Strength, Strong | Strength: Weak, Strength:Strong | V Pass |
| T04 | FR-1.5 | Enter `00000000` | Status: Breached | Status: Breached | V Pass |

## R2 - Password Input Modifier

| ID | Req. | Input | Expected | Actual | Result |
|----|------|-------|----------|--------|--------|
| T05 | FR-2.1 | Old password empty, press Enter | `[ERROR] Password cannot be empty.`, goes straight to the navigation menu | `[ERROR] Password cannot be empty.` returned to navigation | V Pass |
| T06 | FR-2.2 & FR-2.3 | Old password: `12345678`, new password: `QxWyr*Z7` | The analysis (Score, strength, breach) differs between the old and new passwords. The new password is stronger | `Result: Password strength improved.` | V Pass |
| T07 | FR-2.4 | Valid password change | Displays Previous/New Score, Score Difference, Previous/New Strength, Previous/New Breach, and Result | Previous Score: 0 / 6, New Score: 5 / 6, Score Difference: 5, Previous Strength: Weak, New Strength: Strong, Previous Breach: Breached, New Breach: Not Found | Pending |

## R3 - Password Recommendations

| ID | Req. | Input | Expected | Actual | Result |
|----|------|-------|----------|--------|--------|
| T08 | FR-3.1 | `Vouivre` | Shows a recommendation from the `Strengthened Password` | `Strengthened Password: -4ZiV0ACK-Ajyh^8VitA` | V Pass |
| T09 | FR-3.2 | `Genericpassword123` | Breach warning | `This password was found in known data breaches. Stop using it and replace it immediately.` | V Pass |
| T10 | FR-3.3 | `SayaAkanLawan!` | Gives recommendations to strengthen the password | `Recommendations: Increase password length (aim for at least 15 characters), Add numbers` | V Pass |

## R4 - Secure Password Generator

| ID | Req. | Input | Expected | Actual | Result |
|----|------|-------|----------|--------|--------|
| T11 | FR-4.1 | `generate_password(12, ["lowercase"])` | 12 characters, all lowercase letters | `Generated Password: iyipubagwhec` | V Pass |
| T12 | FR-4.2 | Length `2` with 4 character types | `[ERROR] Invalid configuration...`, continues to the navigation menu | `[ERROR] Invalid configuration: password length must be at least 4 because you selected 4 character categories.` | V Pass |
| T13 | FR-4.3 | `generate_password(12, ["uppercase", "lowercase", "numbers", symbols])` | The generated password contains uppercase letters, lowercase letters, numbers, and symbols | `Generated Password: ?lh~DT{4aT3$` | V Pass |
| T14 | FR-4.4 | Option `2` (Show/Hide) once, then once more | First shows `*` as many times as the password length, second shows the password again | First: `************`, second: `5B*L3s-Cg?0k` | V Pass |
| T15 | FR-4.5 | Option `1` (Generate Again) with the specification `(8, ["uppercase", "symbols"])` | A new password, with the same length and character types, different from the previous one | Initial password: `VL[D=Y-!`, new password `^G(YIDWK` | V Pass |

## Non-Functional Requirements

| ID | Req. | Input | Expected | Actual | Result |
|----|------|-------|----------|--------|--------|
| T16 | NFR-1 | Type a password in menu 1, 2, and 3 | Characters are shown as `*` and no password is saved to disk | `********` | V Pass |
| T17 | NFR-3 | `strength_checker("SiapaNamanyaDimanaRumahnya")` | The password is checked in < 5 seconds | The check took < 5 seconds | V Pass |
| T18 | NFR-4 | Turn off the internet, run menu 1 | Local analysis still runs, Breach Status `Unknown`, no crash | `Breach Status: Unknown` | V Pass |
| T19 | NFR-4 | Ctrl+C in menu 1, 2, or 3 | Exits cleanly without a traceback. Likely to fail: no `KeyboardInterrupt` handling | A `Traceback` still appears | X Fail |
| T20 | NFR-8 | Analyze the same password twice `password_modifier("AkuJohnEndmin")` | Score, Strength, and Breach Status are identical | `Previous Score: 3 / 6, New Score: 3 / 6, Score Difference: 0, Previous Strength: Medium, New Strength: Medium, Previous Breach: Not Found, New Breach: Not Found, Result: Password strength remains unchanged.` | V Pass |

## Main and Navigation

| ID | Req. | Input | Expected | Actual | Result |
|----|------|-------|----------|--------|--------|
| T21 | NFR-5 | Main menu: `0` | `Thank you for using C.H.I.P.E.R.A!`, program stops | `Select Menu: 0 > Thank you for using C.H.I.P.E.R.A!` | V Pass |
| T22 | NFR-5 | Choose a number outside the range 0-4 in the main menu | Error | `Select Menu: 5 > [ERROR] Invalid menu selection.` returned to the main menu | V Pass |