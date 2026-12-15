# PROJECT REQUIREMENT LIST

## 1. Functional Requirements

### R1 – Password Strength Checker
- **FR-1.1:** The program can accept password input from the user.
- **FR-1.2:** The program can check password complexity based on length and character variety (uppercase letters, lowercase letters, numbers, and symbols).
- **FR-1.3:** The program can detect common or easily guessable password patterns.
- **FR-1.4:** The program can determine and display the password strength level.
- **FR-1.5:** The program can check password breach status through an external API.

### R2 – Password Input Modifier
- **FR-2.1:** The program allows users to modify their password manually.
- **FR-2.2:** The program can re-check the password after it is modified.
- **FR-2.3:** The program can compare the password strength score before and after the change.
- **FR-2.4:** The program can display the differences in the check results.

### R3 – Password Recommendations
- **FR-3.1:** The program can provide password recommendations based on the input.
- **FR-3.2:** The program can issue a warning if the password is indicated to have been breached.
- **FR-3.3:** The program can provide suggestions to improve password strength.

### R4 – Generate Secure Password
- **FR-4.1:** The program can generate passwords randomly.
- **FR-4.2:** The program allows users to specify the password length.
- **FR-4.3:** The program allows users to choose the character types used (uppercase letters, lowercase letters, numbers, and symbols).
- **FR-4.4:** The program can display the generated password.
- **FR-4.5:** The program can immediately regenerate a different password with the same specifications.

## 2. Non-Functional Requirements

- **NFR-1 (Security):** Passwords must be processed securely and not stored without user consent.
- **NFR-2 (Security):** Plaintext passwords must not be sent directly to the breach-checking API.
- **NFR-3 (Performance):** The password checking process must complete within a reasonable time.
- **NFR-4 (Reliability):** The program must be able to handle invalid inputs and API connection failures without crashing.
- **NFR-5 (Usability):** The program must have a simple and easy-to-understand CLI interface.
- **NFR-6 (Compatibility):** The program can be run via the terminal on the targeted operating systems.
- **NFR-7 (Maintainability):** Each feature should have separate functions or modules so the code is easy to extend and maintain.
- **NFR-8 (Accuracy):** Check results and recommendations must be consistent based on predefined criteria.
```[cite: 1]
