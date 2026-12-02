from adeeg.data.harmonize import nearest_channel_map

CHANNELS = [
    "Fp1",
    "Fp2",
    "F7",
    "F3",
    "Fz",
    "F4",
    "F8",
    "T3",
    "C3",
    "Cz",
    "C4",
    "T4",
    "T5",
    "P3",
    "Pz",
    "P4",
    "T6",
    "O1",
    "O2",
]


def test_biosemi128_to_1020_is_one_to_one_and_close():
    mapping = nearest_channel_map(CHANNELS, "biosemi128")
    sources = [s for s, _ in mapping.values()]
    assert len(set(sources)) == 19
    assert max(d for _, d in mapping.values()) < 20.0  # every target within ~2 cm
    assert mapping["Cz"][0] == "A1"  # Biosemi 128: A1 sits at the vertex
