# Traceability Matrix

| Requirement ID | Requirement | Priority | Test ID | Test Case | Expected Outcome | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R-01 | Cross-OS Stability | High | CO-01 | Verify hashes match across operating systems. For each test type and ID, holds the Python version constant and compares hashes across all available operating systems. Environments with failed runs are ignored. Fails if any Python version produces more than one unique hash across operating systems, reporting all mismatches with a short (8-char) hash. | The hash should not change over different OS | Fail |
| R-02 | Cross-Version Stability | High | CP-01 | Verify hashes match across Python versions. For each test type and ID, holds the operating system constant and compares hashes across all available Python versions. Environments with failed runs are ignored. Fails if any operating system produces more than one unique hash across Python versions, reporting all mismatches with a short (8-char) hash. | The hash should not change over different python versions | Fail |
| R-03 | OS Correctness | High | CC-01 | Method that checks the correctness of pickle on float objects | The unpickled hashed float object should be hash-identical to the originally hashed float object. | Pass |
| R-03 | OS Correctness | High | CC-02 | Method that checks the correctness of pickle on recursive data structures | The unpickled hashed recursive object should be hash-identical to the originally hashed float object. | Pass |
| R-03 | OS Correctness | High | CC-03 | Method that checks the correctness of pickle on set and dictionary objects | The unpickled hashed dict and set objects should be hash-identical to the originally hashed float object. | Fail |
| R-03 | OS Correctness | High | CC-04 | Method that checks the correctness of pickle on different types of string objects, such as empty strings, | The pickled hashed strings should be hash-identical to eachother. | Pass |
| R-04 | OS Stability | High | CS-01 | Method that checks the stability of pickle on float objects | Copies of a float object should be hash-identical after pickling and hashing both of them. | Pass |
| R-04 | OS Stability | High | CS-02 | Method that checks the stability of pickle on recursive data structures | Copies of a recursive object should be hash-identical after pickling and hashing them both. | Pass |
| R-04 | OS Stability | High | CS-03 | Method that checks the stability of pickle on set and dictionary objects | Copies of dict and set objects should be hash-identical after pickling and hashing them both. | Pass |

## Completeness Analysis

* **Requirements Covered:** 4 / 4 (1.0)
* **Total Test Methods / Parameterized Cases:** 9 tests (57)
* **Uncovered Requirements (No tests written for the requirement):** None
* **Unverified / Failing Requirements:** `R-01` (Fail), `R-02` (Fail), `R-03` (Fail)

| Req ID | Requirement | Tests | Cases | Status |
| :--- | :--- | :--- | :--- | :--- |
| R-01 | Cross-OS Stability | 1 | 1 | Fail |
| R-02 | Cross-Version Stability | 1 | 1 | Fail |
| R-03 | OS Correctness | 4 | 28 | Fail |
| R-04 | OS Stability | 3 | 27 | Pass |
