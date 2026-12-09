# Development workflow

Use a feature branch and draft pull request. Do not commit directly to main during supervised development.

Install Python 3.12, create a virtual environment, then run:

    python -m pip install -e '.[dev,notebooks]'
    ruff check .
    pytest

Add tests for new numerical behavior, document conventions and cite scientific references. Record seeds and dependency versions for experiments. Do not commit credentials or notebook outputs containing private information. Review CI before merging.
