# Traceability Matrix

| Requirement ID | Requirement | Priority | Test ID | Test Case | Expected Outcome | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R-01 | Cross-OS Stability | High | CO-01 | Verify hashes match across operating systems. For each test type and ID, holds the Python version constant and compares hashes across all available operating systems. Environments with failed runs are ignored. Fails if any Python version produces more than one unique hash across operating systems, reporting all mismatches with a short (8-char) hash. | The hash should not change over different OS | Pending |
| R-01 | Cross-OS Stability | High | T-2342 | Stability test for recursive data structures | this is a test | Pending |
| R-01 | Cross-OS Stability | High | T-91 | Function that runs the stability test on pickle | The hash should not change over different OS | Pending |
| R-02 | Cross-Version Stability | High | CP-01 | Verify hashes match across Python versions. For each test type and ID, holds the operating system constant and compares hashes across all available Python versions. Environments with failed runs are ignored. Fails if any operating system produces more than one unique hash across Python versions, reporting all mismatches with a short (8-char) hash. | The hash should not change over different python versions | Pending |

## Completeness Analysis

* **Requirements Covered:** 2 / 7 (0.29)
* **Total Test Methods / Parameterized Cases:** 4 tests (11)
* **Uncovered Requirements (No tests written for the requirement):** `R-03` `R-04` `R-05` `R-06` `R-07`
* **Unverified / Failing Requirements:** `R-01` (Pending), `R-02` (Pending)

| Req ID | Requirement | Tests | Cases | Status |
| :--- | :--- | :--- | :--- | :--- |
| R-01 | Cross-OS Stability | 3 | 10 | Pending |
| R-02 | Cross-Version Stability | 1 | 1 | Pending |
| R-03 | Floating-Point Accuracy | 0 | 0 | Uncovered |
| R-04 | Recursive Data Structures | 0 | 0 | Uncovered |
| R-05 | Other Sources of Variation | 0 | 0 | Uncovered |
| R-06 | Correctness | 0 | 0 | Uncovered |
| R-07 | OS Stability | 0 | 0 | Uncovered |
