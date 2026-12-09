# Quantum Computing | Innov8iveGuru

Research-oriented educational software for quantum information, algorithms, simulation and hybrid quantum-classical computing. This repository connects mathematical derivations with tested numerical implementations.

## Status

Initial infrastructure and computational basis state constructor. Full simulator, algorithms and SDK validation are planned, not completed.

## Getting started

Requires Python 3.12 or newer (CI targets 3.12). Create and activate a virtual environment, then run:

```bash
python -m pip install -e '.[dev]'
ruff check .
pytest
```

For interactive lessons install `python -m pip install -e '.[notebooks]'`.

```python
from quantum_computing import basis_state

print(basis_state(2, 2))  # |10> in computational basis order
```

## Repository guide

- [Source package](src/quantum_computing/): reusable numerical primitives.
- [Tests](tests/): automated numerical and input-validation checks.
- [Curriculum](docs/curriculum.md): accelerated 12-week learning roadmap.
- [Architecture](docs/architecture.md): conventions and design decisions.
- [Notebooks](notebooks/): interactive lessons.
- [Projects](projects/): portfolio applications.
- [Benchmarks](benchmarks/): reproducible experimental comparisons.
- [Assets](assets/): scientific figures.
- [Contributing](CONTRIBUTING.md): development workflow.

## Research direction

State-vector simulation, quantum algorithms, noise and error correction, quantum key distribution and hybrid quantum machine learning. Post-quantum cryptography is a complementary classical-computing research track. Educational prototypes are not production security systems.

## License

[MIT](LICENSE).
