# BGRS Security Audit & Fuzzing Harness

Black-box and white-box security audit of a third-party C99 CLI prototype, paired with a Python boundary-payload generator, complementing my personal hardened implementation in [`Projet_BGRS`](https://github.com/tbattarel/Projet_BGRS).

## Overview

This repository documents a structured security review against **ANSSI** and **SEI CERT C** secure coding guidelines, demonstrating reproducible vulnerability triggers, root-cause analyses, and both minimal and production-grade remediations. *(The detailed report [`audit/AUDIT_BGRS.pdf`](audit/AUDIT_BGRS.pdf) is kept in its original French version.)*

## Key Features

- **Code & Build Hardening Review**: evaluation of compiler protections (`-Wall -Wextra -Werror`, `-fPIE`, `-fstack-protector-all`, `-Wconversion`, `AddressSanitizer`), modularity, and silent-failure patterns.
- **6 Documented Vulnerabilities ([`audit/AUDIT_BGRS.pdf`](audit/AUDIT_BGRS.pdf))**:
  1. Heap memory leak on `SIGINT` termination (**CERT `SIG30-C`**, `volatile sig_atomic_t` flag).
  2. Delimiter injection (`|`) causing silent record loss during serialization (`RFC 4180` / escaping).
  3. Primary-key ID collision on save-file reload.
  4. Volatile category whitelist coupled to in-memory list state.
  5. Local Denial of Service via infinite loop on `EOF` (`Ctrl+D` / `fgets == NULL`).
  6. Arbitrary file overwrite via symlink following on `fopen(..., "w")` (**CERT `FIO03-C`**, `lstat` / `open(O_EXCL)`).
- **Fuzzing Payload Generator (`generator.py`)**: configurable pseudo-random string generator (alphabetic, numeric, alphanumeric) used to stress-test input buffer limits.

> **Compliance Notice:** The third-party audited C source code and academic assignment PDF are excluded; the target prototype reference in [`audit/AUDIT_BGRS.pdf`](audit/AUDIT_BGRS.pdf) is anonymized.

## Structure

```text
bgrs-security-audit/
├── audit/
│   └── AUDIT_BGRS.pdf  # Compiled security audit report (French, ANSSI / CERT C)
├── generator.py        # Python boundary & fuzzing string generator
├── images/             # Functional & reproduction test screenshots
├── LICENSE
└── .gitignore
```

## Build & Run

### View the Audit Report

Open [`audit/AUDIT_BGRS.pdf`](audit/AUDIT_BGRS.pdf) directly on GitHub or locally with any PDF viewer.

### Run the Payload Generator

```bash
python3 generator.py
```

**Author:** Tao Battarel

## License

This project is licensed under the [MIT](LICENSE) License.
