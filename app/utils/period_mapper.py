PERIOD_NAME_TO_ID = {
    "Overnight": 1,
    "Early Morning": 2,
    "AM Peak": 3,
    "Midday": 4,
    "Early Afternoon": 5,
    "PM Peak": 6,
    "Evening": 7,
}


def get_period_id_from_name(name: str) -> int:
    if name not in PERIOD_NAME_TO_ID:
        raise ValueError(f"Invalid period name: {name}")
    return PERIOD_NAME_TO_ID[name]