"""Feature engineering shared by the notebooks and (later) the API."""


def add_ratio_features(df):
    """Add per-household / per-room ratios.

    Raw totals mostly measure how BIG a block is; ratios describe what the homes are LIKE.
    Each ratio uses only its own row, so this is safe to apply before splitting (no leakage).
    """
    df = df.copy()
    df["rooms_per_household"] = df["total_rooms"] / df["households"]
    df["bedrooms_per_room"] = df["total_bedrooms"] / df["total_rooms"]
    df["people_per_household"] = df["population"] / df["households"]
    return df
