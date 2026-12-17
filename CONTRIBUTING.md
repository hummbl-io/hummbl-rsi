# Contributing

## Local Validation

Run the source syntax validation before opening a pull request:

```powershell
python -m compileall src
```

The GitHub Actions workflow runs the same compileall src command on pull requests and pushes to the base branch.

## Pull Request Expectations

- Keep changes scoped to the repository's research surface.
- Add tests when behavior becomes executable beyond syntax validation.
- Do not commit credentials, private data, generated caches, or local virtual environments.
- Include validation output in the pull request body.
