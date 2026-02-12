def print_red(s): print("\033[91m {}\033[00m".format(s))
def print_green(s): print("\033[92m {}\033[00m".format(s))
def print_yellow(s): print("\033[93m {}\033[00m".format(s))
def print_lightPurple(s): print("\033[94m {}\033[00m".format(s))
def print_purple(s): print("\033[95m {}\033[00m".format(s))
def print_cyan(s): print("\033[96m {}\033[00m".format(s))
def print_gray(s): print("\033[90m {}\033[00m".format(s))
def print_lightGray(s): print("\033[97m {}\033[00m".format(s))
def print_black(s): print("\033[90m {}\033[00m".format(s))
def print_bold(s): print("\033[1m {}\033[00m".format(s))

def print_ranking(results, title=None, subtitle=None, format=False):
    """
    Print a ranked table from an ordered list of dicts.
    Each dict must have a "Band" key. Any other keys are shown as extra columns.
    """
    if title:
        if format:
            print_bold(title)
        else:
            print(title)
    extra_keys = [k for k in results[0] if k != "Band"]

    # Build format widths
    band_width = max(len(r["Band"]) for r in results)
    band_width = max(band_width, len("Band"))

    col_widths = {}
    for key in extra_keys:
        val_width = max(len(format_value(r[key])) for r in results)
        col_widths[key] = max(val_width, len(key))

    # Header
    header = f"{'Rank':<6} {'Band':<{band_width}}"
    for key in extra_keys:
        header += f"   {key:>{col_widths[key]}}"
    print(header)

    total_width = len(header)
    print("-" * total_width)

    # Rows
    for (pos, row) in enumerate(results, 1):
        line = f"{pos:<6} {row['Band']:<{band_width}}"
        for key in extra_keys:
            line += f"   {format_value(row[key]):>{col_widths[key]}}"
        print(line)
    if subtitle:
        if format:
            print_gray(subtitle)
        else:
            print(subtitle)
    
    print()


def format_value(val):
    if isinstance(val, float):
        return f"{val:.2f}"
    return str(val)
