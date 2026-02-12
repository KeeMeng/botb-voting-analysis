from constants import NUM_BANDS, ABSENT_BANDS

def filter_absent(votes):
    """Remove votes that don't rank absent bands at the bottom positions."""
    num_absent = len(ABSENT_BANDS)
    bottom_ranks = set(range(NUM_BANDS - num_absent + 1, NUM_BANDS + 1))
    for band_num in ABSENT_BANDS:
        if votes[band_num - 1] not in bottom_ranks:
            return False
    return True
