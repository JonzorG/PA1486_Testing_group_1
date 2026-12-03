import hashlib
import pickle

import pytest

PICKLE_PROTOCOL = 4


def sha256_pickle(value: float, protocol: int = PICKLE_PROTOCOL) -> str:
    data = pickle.dumps(value, protocol=protocol)
    return hashlib.sha256(data).hexdigest()


@pytest.mark.parametrize("value", [-0.0, 0.0, float("inf"), float("-inf")])
def test_float_hash_stability(value: float) -> None:
    first = sha256_pickle(value)
    second = sha256_pickle(value)

    assert first == second
