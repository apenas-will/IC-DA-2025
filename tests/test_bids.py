import pandas as pd

from adeeg.data.bids import select_subjects


def test_select_subjects_keeps_columns_and_is_deterministic():
    table = pd.DataFrame(
        {
            "subject": [f"sub-{i:03d}" for i in range(1, 10)],
            "group": ["AD", "AD", "AD", "CN", "CN", "CN", "FTD", "FTD", "FTD"],
            "age": range(9),
        }
    )
    picked = select_subjects(table, 2)
    assert list(picked.columns) == ["subject", "group", "age"]
    assert picked["subject"].tolist() == [
        "sub-001",
        "sub-002",
        "sub-004",
        "sub-005",
        "sub-007",
        "sub-008",
    ]
    assert select_subjects(table, None).equals(table)
