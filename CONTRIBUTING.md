# Contributing to SONAR SOUNDS

Thank you for your interest in contributing to SONAR SOUNDS!

SONAR SOUNDS is a free and open-source, local-first music platform. Our goal is to build useful music and audio tools while keeping the project accessible and community-driven.

Contributions of all kinds are welcome, including bug fixes, features, UI improvements, tests, and documentation.

## Getting Started

### 1. Fork the repository

Visit the [SONAR SOUNDS repository](https://github.com/8Ashwinee/SONAR-SOUNDS) and click **Fork**.

### 2. Clone your fork

Replace `YOUR-USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR-USERNAME/SONAR-SOUNDS.git
cd SONAR-SOUNDS
```

### 3. Set up the development environment

SONAR SOUNDS currently uses Python, PySide6, and Mutagen.

Create a virtual environment:

```powershell
py -m venv .venv
```

Install the project and development dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

### 4. Run the tests

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Please check that existing tests pass before submitting your changes.

## Making Contributions

### 1. Find an issue

Browse the [open issues](https://github.com/8Ashwinee/SONAR-SOUNDS/issues).

Look for issues labelled:

- `good first issue`
- `help wanted`

If you want to work on an issue, comment on it first so contributors can coordinate.

For larger changes, open an issue to discuss your idea before implementation.

### 2. Create a branch

For new features:

```bash
git checkout -b feature/your-feature-name
```

For bug fixes:

```bash
git checkout -b fix/your-bug-name
```

### 3. Make your changes

Please follow these guidelines:

- Write clean, readable, maintainable code.
- Follow the existing project structure and conventions.
- Keep changes focused.
- Avoid unnecessary dependencies.
- Add or update tests when appropriate.
- Preserve existing functionality.
- Do not commit virtual environments or temporary files.

### 4. Commit your changes

Use clear commit messages.

```bash
git add .
git commit -m "Describe your changes"
```

### 5. Push your branch

```bash
git push origin feature/your-feature-name
```

Replace the branch name with your actual branch.

### 6. Open a Pull Request

Open a Pull Request from your fork to the `main` branch of the original SONAR SOUNDS repository.

Include:

- A summary of your changes.
- The reason for the changes.
- The related issue number, if applicable.
- The tests you ran.

Please allow time for review and feedback.

## Contribution Guidelines

- Be respectful and constructive.
- Discuss major changes before implementing them.
- Do not submit copyrighted material without permission.
- Only contribute audio samples and assets that you have permission to distribute.
- Keep contributions focused and maintainable.

## Need Help?

If you have questions, encounter problems, or want to suggest an improvement, open an issue:

[SONAR SOUNDS — GitHub Issues](https://github.com/8Ashwinee/SONAR-SOUNDS/issues)

## Thank You!

Every contribution, no matter how small, helps SONAR SOUNDS grow.

**OPEN SOURCE. OPEN SOUND.**

Your music. Your tools. Your control.