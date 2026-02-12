from utils import print_ranking

def rank_average(all_votes, bands, verbose=False):
    totals = [0] * len(bands)
    for ranks in all_votes:
        for i in range(len(bands)):
            totals[i] += ranks[i]

    count = len(all_votes)
    results = []
    for i in range(len(bands)):
        avg = totals[i] / count
        results.append({"Band": bands[i], "Avg Rank": avg})

    results.sort(key=lambda r: r["Avg Rank"])
    return results


def rank_eliminate_least_popular(all_votes, bands, verbose=False):
    active = set(range(len(bands)))
    elimination_order = []

    round_num = 1
    while len(active) > 1:
        first_place_counts = {i: 0 for i in active}
        for votes in all_votes:
            best_rank = None
            best_band = None
            for i in active:
                if best_rank is None or votes[i] < best_rank:
                    best_rank = votes[i]
                    best_band = i
            first_place_counts[best_band] += 1

        eliminated = min(active, key=lambda i: first_place_counts[i])

        if verbose:
            round_results = [{"Band": bands[i], "Votes": first_place_counts[i]}
                             for i in sorted(active, key=lambda x: first_place_counts[x], reverse=True)]
            print_ranking(round_results, title=f"--- Round {round_num} ---",
                          subtitle=f"Eliminated: {bands[eliminated]} ({first_place_counts[eliminated]} votes)")

        elimination_order.append(eliminated)
        active.remove(eliminated)
        round_num += 1

    winner = active.pop()
    elimination_order.append(winner)

    return [{"Band": bands[i]} for i in reversed(elimination_order)]


def rank_select_most_popular(all_votes, bands, verbose=False):
    active = set(range(len(bands)))
    placement_order = []

    round_num = 1
    while len(active) > 1:
        first_place_counts = {i: 0 for i in active}
        for votes in all_votes:
            best_rank = None
            best_band = None
            for i in active:
                if best_rank is None or votes[i] < best_rank:
                    best_rank = votes[i]
                    best_band = i
            first_place_counts[best_band] += 1

        winner = max(active, key=lambda i: first_place_counts[i])

        if verbose:
            round_results = [{"Band": bands[i], "Votes": first_place_counts[i]}
                             for i in sorted(active, key=lambda x: first_place_counts[x], reverse=True)]
            print_ranking(round_results, title=f"--- Round {round_num} ---",
                          subtitle=f"Placed #{len(placement_order) + 1}: {bands[winner]} ({first_place_counts[winner]} votes)")

        placement_order.append(winner)
        active.remove(winner)
        round_num += 1

    last = active.pop()
    placement_order.append(last)

    return [{"Band": bands[i]} for i in placement_order]


def rank_eliminate_most_unpopular(all_votes, bands, verbose=False):
    active = set(range(len(bands)))
    elimination_order = []

    round_num = 1
    while len(active) > 1:
        last_place_counts = {i: 0 for i in active}
        for votes in all_votes:
            worst_rank = None
            worst_band = None
            for i in active:
                if worst_rank is None or votes[i] > worst_rank:
                    worst_rank = votes[i]
                    worst_band = i
            last_place_counts[worst_band] += 1

        eliminated = max(active, key=lambda i: last_place_counts[i])

        if verbose:
            round_results = [{"Band": bands[i], "Last Place": last_place_counts[i]}
                             for i in sorted(active, key=lambda x: last_place_counts[x], reverse=True)]
            print_ranking(round_results, title=f"--- Round {round_num} ---",
                          subtitle=f"Eliminated: {bands[eliminated]} ({last_place_counts[eliminated]} last-place votes)")

        elimination_order.append(eliminated)
        active.remove(eliminated)
        round_num += 1

    winner = active.pop()
    elimination_order.append(winner)

    return [{"Band": bands[i]} for i in reversed(elimination_order)]


def rank_select_least_unpopular(all_votes, bands, verbose=False):
    active = set(range(len(bands)))
    placement_order = []

    round_num = 1
    while len(active) > 1:
        last_place_counts = {i: 0 for i in active}
        for votes in all_votes:
            worst_rank = None
            worst_band = None
            for i in active:
                if worst_rank is None or votes[i] > worst_rank:
                    worst_rank = votes[i]
                    worst_band = i
            last_place_counts[worst_band] += 1

        winner = min(active, key=lambda i: last_place_counts[i])

        if verbose:
            round_results = [{"Band": bands[i], "Last Place": last_place_counts[i]}
                             for i in sorted(active, key=lambda x: last_place_counts[x], reverse=True)]
            print_ranking(round_results, title=f"--- Round {round_num} ---",
                          subtitle=f"Placed #{len(placement_order) + 1}: {bands[winner]} ({last_place_counts[winner]} last-place votes)")

        placement_order.append(winner)
        active.remove(winner)
        round_num += 1

    last = active.pop()
    placement_order.append(last)

    return [{"Band": bands[i]} for i in placement_order]


def rank_select_highest_avg(all_votes, bands, verbose=False):
    active = set(range(len(bands)))
    placement_order = []
    count = len(all_votes)

    round_num = 1
    while len(active) > 1:
        averages = {}
        for i in active:
            averages[i] = sum(votes[i] for votes in all_votes) / count

        # Best = lowest average rank
        winner = min(active, key=lambda i: averages[i])

        if verbose:
            round_results = [{"Band": bands[i], "Avg Rank": averages[i]}
                             for i in sorted(active, key=lambda x: averages[x])]
            print_ranking(round_results, title=f"--- Round {round_num} ---",
                          subtitle=f"Placed #{len(placement_order) + 1}: {bands[winner]} (avg {averages[winner]:.2f})")

        placement_order.append(winner)
        active.remove(winner)
        round_num += 1

    last = active.pop()
    placement_order.append(last)

    return [{"Band": bands[i]} for i in placement_order]


def rank_eliminate_lowest_avg(all_votes, bands, verbose=False):
    active = set(range(len(bands)))
    elimination_order = []
    count = len(all_votes)

    round_num = 1
    while len(active) > 1:
        averages = {}
        for i in active:
            averages[i] = sum(votes[i] for votes in all_votes) / count

        # Worst = highest average rank
        eliminated = max(active, key=lambda i: averages[i])

        if verbose:
            round_results = [{"Band": bands[i], "Avg Rank": averages[i]}
                             for i in sorted(active, key=lambda x: averages[x])]
            print_ranking(round_results, title=f"--- Round {round_num} ---",
                          subtitle=f"Eliminated: {bands[eliminated]} (avg {averages[eliminated]:.2f})")

        elimination_order.append(eliminated)
        active.remove(eliminated)
        round_num += 1

    winner = active.pop()
    elimination_order.append(winner)

    return [{"Band": bands[i]} for i in reversed(elimination_order)]
