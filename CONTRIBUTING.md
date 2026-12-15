# Contributing

## Local Validation

Run the source syntax validation before opening a pull request:

``powershell
C:\Users\Owner\bin\python.cmd -m compileall src
``

The Gitea workflow runs the same compileall src command on pull requests and pushes to $base.

## Pull Request Expectations

- Keep changes scoped to the repository's research surface.
- Add tests when behavior becomes executable beyond syntax validation.
- Do not commit credentials, private data, generated caches, or local virtual environments.
- Include validation output in the pull request body.
