# Contributing Guide

First of all, thank you for taking the time to contribute to MbesBeacon! 🎉

We welcome any form of contribution — bug reports, feature suggestions, or direct code submissions.

**Languages: [中文](CONTRIBUTING.md) | English**

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Setting Up the Dev Environment](#setting-up-the-dev-environment)
- [Parallel-instance architecture](#parallel-instance-architecture)
- [Documentation and the Wiki](#documentation-and-the-wiki)
- [Code Standards](#code-standards)
- [Commit Message Convention](#commit-message-convention)
- [Reporting Bugs](#reporting-bugs)
- [Feature Suggestions](#feature-suggestions)
- [Pull Request Workflow](#pull-request-workflow)

---

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md) code of conduct. By participating, you agree to abide by its terms.

---

## How to Contribute

### 1. Report a Bug

If you found a bug, please file an [Issue](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/issues/new?template=bug_report.md) and include:

- OS version (Windows 10/11 or Ubuntu 20.04+; include `uname -a` on Linux)
- MbesBeacon version
- Reproduction steps
- Expected vs. actual behavior
- Screenshots/logs (if any)

### 2. Suggest a Feature

If you have an idea for a new feature, please file an [Issue](https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/issues/new?template=feature_request.md) and describe:

- The feature itself
- The problem it solves
- Expected implementation approach (optional)

### 3. Submit Code

If you want to contribute code directly, please follow the [Pull Request Workflow](#pull-request-workflow).

---

## Setting Up the Dev Environment

### Prerequisites

- Python 3.10+
- Windows 10/11 or Ubuntu 20.04+ (Windows and Linux are supported)
- Git

### Setup Steps

```bash
# 1. Fork and clone the project
git clone https://github.com/<your-username>/MbesBeacon-Minecraft-Bedrock-Server.git
cd MbesBeacon-Minecraft-Bedrock-Server

# 2. Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/macOS

# 3. Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # dev/test deps (pytest, pytest-cov, ruff)

# 4. Run the dev version
python run.py

# 5. Run tests (global floor 85%)
pytest --cov

# 5.1 Per-file coverage gate (important 85% / others 80%)
pytest --cov --cov-report=json:.coverage.json
python tools/check_coverage.py --strict

# 6. Frontend tests
node --test "tests/js/**/*.test.mjs"

# 7. Format code
ruff format .

# 8. Lint
ruff check .
```

### Building the EXE

```bash
# Install PyInstaller
pip install pyinstaller

# Build
python -m PyInstaller --noconfirm --clean BedrockServerManager.spec

# Build output at dist/MbesBeacon.exe
```

### Version manifest and built-in snapshot

Version lists come from a chain: **self-hosted manifest**
([`dixinkala/mbesbeacon-bds-versions`](https://github.com/dixinkala/mbesbeacon-bds-versions)) →
**built-in snapshot** (`bedrock_server_manager/builtin_versions.py`). The self-hosted manifest is the only remote source.

The self-hosted manifest is refreshed hourly by its own repo (a Cloudflare Worker dispatches its GitHub Actions every hour, while GitHub's built-in schedule is kept only as a daily fallback, and nothing is committed when the official versions do not change); this repo only consumes it.

The built-in snapshot is maintained by the `Manifest drift` workflow: when a new version appears it regenerates and commits the
snapshot to `main` automatically, with no manual step. The workflow only fails when the self-hosted manifest is unreachable
or the snapshot cannot be generated. To refresh locally:

```bash
# Regenerate the snapshot from the self-hosted manifest
# (use --from <local versions.json> when offline)
python tools/sync_builtin_versions.py

# Only check whether the snapshot is behind
python tools/sync_builtin_versions.py --check
```

`tests/test_version_sources.py` covers source ordering (the self-hosted manifest is the only remote source),
falling back to the built-in snapshot, snapshot ordering, and that the front-end fallback list matches the snapshot.

---

## Parallel-instance architecture

Each server directory owns one `ServerProcess` and one `ConsoleBuffer`. The registry lives in
`settings["instances"]`, while the active instance still uses `settings["server_dir"]` (which keeps
the many `resolve_server_dir()` call sites unchanged). Activating an instance also re-points
`AppContext.console` and `AppContext.server_proc`; new per-instance APIs should go through
`server.list_instances()` and friends instead of reading the global console directly.

## Documentation and the Wiki

User-facing docs live in three places:

| Location | Purpose |
|---|---|
| `docs/wiki/` | **Source of truth** (12 Chinese + 12 English chapters + two home pages, 26 files), reviewed with the code |
| GitHub Wiki | Published version, generated from `docs/wiki/` by the sync script |
| In-app help | `HELP` / `I18N_HELP_EN` in `web/index.html` — quick reference only, links to the Wiki |

**Workflow for doc changes:**

1. Edit `docs/wiki/` only — do not edit the Wiki pages in the browser (they get overwritten on the next sync)
2. Preview locally (touches nothing remote): `python tools/sync_wiki.py --dry-run`
3. Publish: `python tools/sync_wiki.py`
4. For in-app help, edit `web/index.html` and keep it a quick reference, not a full manual

**What `tools/sync_wiki.py` does:**

- `docs/wiki/README.md` → Wiki `Home` page
- `docs/wiki/01-xxx.md` → Wiki `01-xxx` page (page name = filename without `.md`)
- `docs/wiki/en-01-xxx.md` → Wiki `en-01-xxx`; `English.md` → `English`
- Chinese and English pages link to each other; the sidebar groups them as 中文 / English
- In-page `.md` links lose the extension; `../LICENSE`-style links become absolute GitHub URLs
- Generates `_Sidebar.md` / `_Footer.md`
- Produces no empty commit when nothing changed
- Flags: `--dry-run` (plan only), `--no-push` (commit locally only), `--prune` (remove stale Wiki pages), `--keep-workdir` (keep the temp clone)

> The very first time, create the Wiki home page in the GitHub web UI; until then the wiki repo does not exist and the script exits with a hint.

---

## Code Standards

### Python Code

- Follow [PEP 8](https://peps.python.org/pep-0008/) style
- Use `ruff` for formatting and linting
- Functions and methods must have docstrings
- Type annotations are recommended for public functions (not CI-enforced)
- All new features must include unit tests

### Front-end Code

- HTML/CSS/JS follows general best practices
- Use semantic HTML tags
- CSS class names use kebab-case
- JS variables use camelCase

### Pre-commit Checks

Before committing code, make sure:

```bash
# 1. Format
ruff format .

# 2. Lint passes
ruff check .

# 3. All tests pass
pytest --cov
node --test "tests/js/**/*.test.mjs"

# 4. Build test (optional)
python -m PyInstaller --noconfirm --clean BedrockServerManager.spec
```

---

## Commit Message Convention

This project follows the [Conventional Commits](https://www.conventionalcommits.org/) spec.

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

| Type | Description |
|------|------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation update |
| `style` | Code formatting (no functional change) |
| `refactor` | Code refactoring |
| `perf` | Performance improvement |
| `test` | Test-related |
| `chore` | Build/tooling/dependency updates |
| `ci` | CI/CD related |

### Examples

```
feat(player): add IP ban support

- Add /api/ipban/add and /api/ipban/remove endpoints
- Add IP ban management UI
- Add unit tests

Closes #123
```

```
fix(config): fix max-players range validation

- Change max-players range from (1, 99999) to (1, 100)
- Add boundary value tests

Fixes #456
```

---

## Reporting Bugs

When filing a bug report, describe the problem in as much detail as possible to help us locate and fix it quickly.

### Required Information

- [ ] OS version (e.g., Windows 10 22H2 / Windows 11 23H2 or Ubuntu 20.04+)
- [ ] MbesBeacon version (e.g., v1.0.26; see the title bar or `/api/health`)
- [ ] Reproduction steps (down to each operation)
- [ ] Expected behavior
- [ ] Actual behavior

### Optional Information

- [ ] Screenshot or screen recording
- [ ] Log files (`%APPDATA%\MbesBeacon\logs\`)
- [ ] Crash report (`%APPDATA%\MbesBeacon\logs\crash.log`)
- [ ] Server config file (`server.properties`; redact any sensitive info)

---

## Feature Suggestions

When suggesting a feature, please explain:

### Required Information

- [ ] Feature description (what it does)
- [ ] Problem solved (why it is needed)
- [ ] Use case (when it would be used)

### Optional Information

- [ ] Expected implementation approach
- [ ] Reference implementations (similar features in other software)
- [ ] UI/UX design sketches
- [ ] Related Issue or discussion links

---

## Pull Request Workflow

### 1. Create a Branch

Create a feature branch from `main`:

```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/xxx`: new feature
- `fix/xxx`: bug fix
- `docs/xxx`: documentation update
- `refactor/xxx`: code refactoring
- `perf/xxx`: performance improvement

### 2. Commit Changes

```bash
git add .
git commit -m "feat: add new feature"
```

### 3. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 4. Create a Pull Request

Create a Pull Request on GitHub containing:

- **Title**: A concise description (following Conventional Commits)
- **Description**:
  - What and why you changed
  - Related Issues (e.g., `Closes #123`)
  - Test results
  - Screenshots/screen recordings (for UI changes)
- **Checklist**:
  - [ ] Code follows project standards
  - [ ] Unit tests added
  - [ ] All tests pass
  - [ ] Documentation updated (if needed)

### 5. Code Review

- Maintainers will review your code
- Changes may be requested
- Please respond to review comments promptly

### 6. Merge

- Once approved, a maintainer will merge your PR
- Congratulations, you're now a contributor to this project! 🎉

---

## FAQ

### Q: Can I submit only documentation updates?

A: Of course! Documentation improvements are a very valuable contribution.

### Q: I'm a beginner, can I contribute code?

A: Absolutely welcome! We tag some `good first issue`s for newcomers to get started.

### Q: Is there a reward for contributing?

A: This is an open-source free project with no financial reward. But your contribution will be recorded in the contributor list and appreciated by the community!

### Q: Who do I ask questions?

A: File an Issue, or ask in Discussions.

---

## Thanks

Thank you again for your contribution! Every contribution makes this project better. ❤️

If you like this project, please give it a Star ⭐ to support it!
