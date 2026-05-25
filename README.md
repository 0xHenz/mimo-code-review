# mimo-code-review

AI-powered code review automation using Xiaomi MiMo reasoning models for intelligent PR analysis, security scanning, and code quality assessment

## Overview

This project leverages Xiaomi MiMo reasoning models to provide intelligent code review and quality assessment. Built with Claude Code as the primary development agent, it demonstrates practical applications of chain-of-thought reasoning for software engineering tasks.

## Features

- **Intelligent PR Analysis** — Uses MiMo's chain-of-thought reasoning to understand code changes in context
- **Security Scanning** — Detects common vulnerabilities (SQL injection, XSS, SSRF, path traversal)
- **Code Quality Assessment** — Evaluates maintainability, complexity, and adherence to best practices
- **Multi-language Support** — Python, TypeScript, Go, Rust, Java
- **CI/CD Integration** — GitHub Actions workflow for automated review on every PR

## Architecture

```
PR Event → Diff Parser → MiMo Reasoning Engine → Review Report
                              ↓
                    Security Scanner Module
                              ↓
                    Quality Metrics Engine
```

## Installation

```bash
git clone https://github.com/0xHenz/mimo-code-review.git
cd mimo-code-review
pip install -r requirements.txt
```

## Usage

```python
from src import *
# See examples/ directory for detailed usage
```

## Tech Stack

- **Reasoning Engine**: Xiaomi MiMo (7B-RL / 8x7B)
- **Development Agent**: Claude Code
- **Language**: Python 3.11+
- **Testing**: pytest

## Project Structure

```
mimo-code-review/
├── src/
│   ├── __init__.py
│   └── engine.py
├── tests/
│   └── test_engine.py
├── requirements.txt
├── pyproject.toml
└── README.md
```

## License

MIT
