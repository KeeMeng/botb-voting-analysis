from utils import print_red, print_green
from constants import NUM_BANDS, ORDER, VOTES_FILE, RAW_INPUT_FILE
all_votes = []

def reorder_with_abstentions(votes):
	"""Reorders votes so abstained bands (0) are moved to the end."""
	# Find positions of abstentions
	abstained_positions = [i for i, v in enumerate(votes) if v == 0]

	if not abstained_positions:
		return votes

	# Create a list of (position, rank) for non-abstained votes
	non_abstained = [(i, votes[i]) for i in range(len(votes)) if votes[i] != 0]

	# Sort by rank to reassign them compactly
	non_abstained.sort(key=lambda x: x[1])

	# Build final votes list
	final_votes = [0] * len(votes)

	# Assign new ranks (1, 2, 3, ...) to non-abstained bands
	for (new_rank, (pos, _)) in enumerate(non_abstained, 1):
		final_votes[pos] = new_rank

	# Assign abstained bands to the end
	num_abstained = len(abstained_positions)
	for (idx, abs_pos) in enumerate(abstained_positions):
		final_votes[abs_pos] = len(votes) - num_abstained + idx + 1

	return final_votes

with open(VOTES_FILE, "a") as file:
	with open(RAW_INPUT_FILE, "a") as raw_file:
		# take in string input of single digit numbers, separated with nothing, and store them in a list, ensure that each number is from 1 to NUM_BANDS, and are unique numbers
		# if "-" is entered that means the voter is abstaining for a specific band, and we will need to reorder the list so that the abstained band is at the end of the list, and the rest of the bands are in the order they were entered
		while True:
			prompt = "\n".join(f"{i+1}) {b}" for (i, b) in enumerate(ORDER)) + "\nInput: "
			input_string = input(prompt)
			raw_file.write(input_string + "\n")
			if input_string == "q":
				break
			if len(input_string) != NUM_BANDS:
				print_red(f"Please enter exactly {NUM_BANDS} characters.")
				continue
			if not all(char.isdigit() or char == '-' for char in input_string):
				print_red("Please enter only digits or '-' for abstaining.")
				continue

			# Convert input to votes, treating "-" as 0
			votes = [int(char) if char != '-' else 0 for char in input_string]

			# Reorder votes if there are abstentions
			if 0 in votes:
				votes = reorder_with_abstentions(votes)

			# Validate votes
			if any(num < 1 or num > NUM_BANDS for num in votes):
				print_red(f"Please enter numbers between 1 and {NUM_BANDS}.")
				continue
			if len(set(votes)) != len(votes):
				print_red(f"Please enter unique numbers.")
				continue

			all_votes.append(votes)
			file.write(", ".join(map(str, votes)) + "\n")
			print_green(votes)
