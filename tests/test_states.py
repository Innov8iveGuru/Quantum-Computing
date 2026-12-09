import numpy as np
import pytest

from quantum_computing import basis_state


@pytest.mark.parametrize("index", range(4))
def test_basis_state(index):
    state = basis_state(index, 2)
    np.testing.assert_array_equal(state, np.eye(4)[index])
    assert state.dtype == np.complex128
    assert np.linalg.norm(state) == 1


@pytest.mark.parametrize("index,qubits", [(-1, 2), (4, 2), (0, 0), (0, 21),
                                         (0, 1.5), (True, 2)])
def test_invalid_basis_state(index, qubits):
    with pytest.raises(ValueError):
        basis_state(index, qubits)
