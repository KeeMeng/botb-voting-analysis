import json

CONFIG_FILE = "tues_config.json"

with open(CONFIG_FILE) as f:
    _config = json.load(f)

ORDER = _config["bands"]
NUM_BANDS = len(ORDER)
ABSENT_BANDS = _config["absent_bands"]
VOTES_FILE = _config["votes_file"]
RAW_INPUT_FILE = _config["raw_input_file"]
