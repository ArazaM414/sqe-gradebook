# Contributing

Thank you for helping improve SQE GradeBook.

## Development Setup

1. Fork the repository on GitHub.
2. Clone your fork and move into the project directory.
3. Make sure Python 3.10 or newer is installed.
4. Create a feature branch:

   ```bash
   git checkout -b feature/your-change
   ```

The project uses only the Python standard library, so no dependency installation is needed for development or testing.

## Before Submitting Changes

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

Please keep changes focused, use clear names, handle invalid input, and add or update tests when behavior changes.

## Commit Guidelines

Use short, descriptive commit messages. Examples:

- `Add student search support`
- `Fix validation for empty subject names`
- `Improve gradebook report output`
- `Add tests for student deletion`

## Pull Requests

1. Push your feature branch to your fork.
2. Open a pull request against the `main` branch.
3. Describe what changed and how you tested it.
4. Ensure the automated test workflow passes.

Please do not commit generated files, local student data, Python cache folders, or virtual environments.
