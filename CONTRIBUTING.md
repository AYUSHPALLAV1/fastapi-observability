# Contributing to FastAPI Observability

Thank you for your interest in contributing to this project!

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch
4. Make your changes
5. Submit a pull request

## Development Setup

1. Install Docker and Docker Compose
2. Install the Loki Docker Driver plugin
3. Run `docker compose up -d` to start all services
4. Make changes to the FastAPI app in `fastapi_app/`
5. Rebuild with `docker compose up -d --build`

## Code Style

- Follow PEP 8 for Python code
- Use type hints where possible
- Add docstrings to new functions
- Keep functions focused and small

## Commit Messages

Use conventional commit format:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation
- `chore:` for maintenance
- `ci:` for CI/CD changes
- `test:` for test changes
