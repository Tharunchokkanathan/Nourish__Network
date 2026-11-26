# Contributing to Nourish Network

Thank you for your interest in contributing to **Nourish Network**! Every contribution helps us reduce food waste and connect surplus meals with communities in need.

## How to Contribute

1. **Fork the repository** and create a new branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
   Use clear prefixes for branches:
   - `feature/` for new features
   - `fix/` for bug fixes
   - `docs/` for documentation updates

2. **Set up your local environment**:
   - Install dependencies with `npm install`
   - Copy `.env.example` to `.env` (leave `DATABASE_URL` empty to use local SQLite)
   - Run `npm run dev` to start the development server

3. **Follow Code Standards**:
   - Keep JavaScript functions modular and well-documented
   - Verify syntax before committing (`node --check server.js`)
   - Ensure no sensitive credentials or `.env` files are staged

4. **Submit a Pull Request**:
   - Fill out the PR template completely
   - Describe what changed, why, and how you tested it
   - Link any related issues

## Reporting Issues

- For bugs, use the **Bug Report** template under Issues.
- For new ideas, use the **Feature Request** template.
