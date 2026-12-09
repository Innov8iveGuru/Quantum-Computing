"""Elementary computational basis states."""

import numpy as np
from numpy.typing import NDArray


def basis_state(index: int, num_qubits: int) -> NDArray[np.complex128]:
    """Return |index> in big-endian computational basis order.

    Limit allocations to 20 qubits for this introductory implementation.
    """
    if type(num_qubits) is not int or not 1 <= num_qubits <= 20:
        raise ValueError("num_qubits must be an integer between 1 and 20")
    if type(index) is not int or not 0 <= index < 2**num_qubits:
        raise ValueError("index must be a valid computational basis index")
    state = np.zeros(2**num_qubits, dtype=np.complex128)
    state[index] = 1
    return state
