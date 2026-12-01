import numpy as np

from adeeg.seeding import derive_seed, rng_for, set_global_seed


def test_derive_seed_is_deterministic_and_key_sensitive():
    assert derive_seed(42, "sub-001", 3) == derive_seed(42, "sub-001", 3)
    assert derive_seed(42, "sub-001", 3) != derive_seed(42, "sub-001", 4)
    assert derive_seed(42, "sub-001", 3) != derive_seed(43, "sub-001", 3)
    assert 0 <= derive_seed(0) < 2**32


def test_derive_seed_known_value():
    # Pinned so that a change in the derivation (which would silently change
    # every subsample and split) breaks loudly.
    assert derive_seed(20261201, "sub-001", 0) == 3854438900


def test_rng_for_reproduces_streams():
    a = rng_for(1, "x").integers(0, 1_000_000, size=5)
    b = rng_for(1, "x").integers(0, 1_000_000, size=5)
    np.testing.assert_array_equal(a, b)


def test_set_global_seed_controls_numpy():
    set_global_seed(7)
    a = np.random.rand(3)  # noqa: NPY002
    set_global_seed(7)
    b = np.random.rand(3)  # noqa: NPY002
    np.testing.assert_array_equal(a, b)
