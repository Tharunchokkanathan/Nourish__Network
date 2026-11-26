# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in Nourish Network (such as authentication bypass, SQL injection, credential exposure, or XSS), please report it responsibly:

1. **Do not open a public GitHub issue** for security vulnerabilities.
2. Contact the maintainers directly via the repository's private security advisory or email the project team (`nourishnetwork.official@gmail.com`).
3. Include:
   - Description of the vulnerability and potential impact
   - Steps to reproduce or proof-of-concept
   - Any suggested remediation if known

We aim to acknowledge reports within 48 hours and release a fix as quickly as possible.

## Security Practices in This Repo

- Passwords are hashed using `bcryptjs` (10 salt rounds).
- Session authentication relies on signed JSON Web Tokens (`JWT`).
- Environment secrets are excluded via `.gitignore` and documented safely in `.env.example`.
- File uploads via `multer` enforce MIME-type and 5 MB size limits.
