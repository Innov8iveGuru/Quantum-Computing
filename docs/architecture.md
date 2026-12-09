# Architecture

Reusable numerical code belongs in src/quantum_computing; notebooks import that package rather than duplicating implementations. Tests validate dimensions, normalization, unitarity and known analytical results. Projects compose tested primitives. Benchmarks record environment, seeds, inputs and uncertainty.

Convention: computational basis vectors are ordered by integer index, with the leftmost displayed bit most significant. Explicitly document SDK qubit ordering when comparing with Qiskit.

The initial package contains only a computational basis state constructor, not a full simulator. Dense state vectors scale as 2^n. The introductory constructor caps allocations at 20 qubits.

No credentials, cloud tokens or private datasets belong in this public repository.
