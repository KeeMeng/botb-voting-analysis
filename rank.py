from loader import load_votes, load_bands
from filters import filter_absent
from utils import print_ranking
from rankers import (
    rank_average,
    rank_eliminate_least_popular,
    rank_select_most_popular,
    rank_eliminate_most_unpopular,
    rank_select_least_unpopular,
    rank_eliminate_lowest_avg,
    rank_select_highest_avg,
)

# all_votes = load_votes()
all_votes = load_votes(filters=[filter_absent])
bands = load_bands()

rankers = [
    ("Average Rank", rank_average),
    ("Eliminate Least Popular", rank_eliminate_least_popular),
    ("Select Most Popular", rank_select_most_popular),
    ("Eliminate Most Unpopular", rank_eliminate_most_unpopular),
    ("Select Least Unpopular", rank_select_least_unpopular),
    ("Eliminate Lowest Avg", rank_eliminate_lowest_avg),
    ("Select Highest Avg", rank_select_highest_avg),
]

for (name, ranker) in rankers:
    print(f"=== {name} ===")
    results = ranker(all_votes, bands, verbose=False)
    print_ranking(results)
