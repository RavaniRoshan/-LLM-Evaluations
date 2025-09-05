# Contributing to LLM Evaluations

Thank you for your interest in contributing to the LLM Evaluations project! We welcome contributions from the community to help improve this project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Code Style](#code-style)
- [Testing](#testing)
- [Submitting a Pull Request](#submitting-a-pull-request)
- [Reporting Issues](#reporting-issues)
- [License](#license)

## Code of Conduct

This project and everyone participating in it is governed by our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

## Getting Started

1. **Fork the repository** on GitHub.
2. **Clone your fork** to your local machine:
   ```bash
   git clone https://github.com/your-username/llm-evaluations.git
   cd llm-evaluations
   ```
3. **Set up the development environment** (see [README.md](README.md) for detailed instructions).
4. **Create a new branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

1. **Make your changes** following the code style guidelines below.
2. **Write tests** for any new functionality or bug fixes.
3. **Run the tests** to ensure everything works:
   ```bash
   pytest
   ```
4. **Commit your changes** with a clear and descriptive commit message:
   ```bash
   git commit -m "Add new feature: brief description"
   ```
5. **Push your changes** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Open a Pull Request** against the `main` branch.

## Code Style

We follow the [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide for Python code. We use the following tools to maintain code quality:

- **Black** for code formatting
- **isort** for import sorting
- **Flake8** for linting
- **mypy** for static type checking

Before committing, please run:

```bash
black .
isort .
flake8 .
mypy .
```

## Testing

We use `pytest` for testing. To run the test suite:

```bash
pytest
```

For test coverage:

```bash
pytest --cov=src --cov-report=term-missing
```

## Submitting a Pull Request

1. Ensure your code passes all tests and follows the style guidelines.
2. Update the documentation if necessary.
3. Write a clear PR description explaining the changes and why they're needed.
4. Reference any related issues in your PR description (e.g., "Fixes #123").
5. Request reviews from maintainers if needed.

## Reporting Issues

If you find a bug or have a feature request, please open an issue on GitHub with the following information:

- A clear title and description
- Steps to reproduce the issue (for bugs)
- Expected vs. actual behavior
- Python version and environment details
- Any relevant error messages or screenshots

## License

By contributing to this project, you agree that your contributions will be licensed under the project's [MIT License](LICENSE).

## Questions?

If you have any questions, feel free to open an issue or reach out to the maintainers.
