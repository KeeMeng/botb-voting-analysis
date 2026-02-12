from constants import ORDER, NUM_BANDS, VOTES_FILE

def load_votes(filters=None):
    all_votes = []
    with open(VOTES_FILE) as f:
        for line in f:
            parts = line.strip()
            if not parts:
                continue
            ranks = [int(x.strip()) for x in parts.split(",") if x.strip()]
            if len(ranks) == NUM_BANDS:
                all_votes.append(ranks)
    total_votes = len(all_votes)
    print(f"Loaded {total_votes} votes")
    if filters:
        for f in filters:
            all_votes = [v for v in all_votes if f(v)]
        print(f"Filtered {total_votes - len(all_votes)} votes, {len(all_votes)} remaining")
    print()
    return all_votes

def load_bands():
    print(f"Loaded {NUM_BANDS} bands")
    print()
    return ORDER
