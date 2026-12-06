# Contributing to ApInsight

Contributions to ApInsight are welcome.

## Reporting bugs and requesting features

Please use the GitHub issue tracker to report bugs, suggest improvements, or request new features.

When reporting a bug, please include where possible:

- the ApInsight version or release used;
- operating system and Python version;
- a description of the problem and the steps needed to reproduce it;
- the complete error message or traceback;
- relevant information about the GPR dataset or file format.

Please do not upload research data that cannot be shared publicly.

## Code contributions

Code contributions can be submitted through pull requests.

Before submitting a pull request:

1. briefly describe the proposed change in an issue when the change is substantial;
2. keep changes focused on a specific problem or feature;
3. install ApInsight in editable mode with the development dependencies from the repository root:

   ```bash
   python -m pip install -e ".[dev]"
   ```

4. run the automated tests before submitting changes:

   ```bash
   python -m pytest -v
   ```

5. add or update tests where appropriate for new or modified functionality, particularly numerical algorithms, data processing, configuration management and application resources;
6. update documentation where the behaviour or user workflow changes;
7. ensure that all automated GitHub Actions checks pass before merging changes.

Pull requests are automatically tested using GitHub Actions.

## Development and maintenance

ApInsight is currently developed and maintained by Erich Nau.

The software was originally developed for archaeological GPR analysis at the Norwegian Institute for Cultural Heritage Research (NIKU). Development is driven primarily by research requirements, archaeological applications, and feedback from users.

Issues and contributions are reviewed as time and project resources permit. No specific response or implementation time can be guaranteed.