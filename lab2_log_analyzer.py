KEYWORDS = ["ERROR", "WARNING", "FAILED LOGIN"]


def analyze_log(filename="server.log"):
    counts = {keyword: 0 for keyword in KEYWORDS}
    try:
        with open(filename, encoding="utf-8") as log_file:
            for line in log_file:
                for keyword in KEYWORDS:
                    if keyword in line.upper():
                        counts[keyword] += 1
    except FileNotFoundError:
        print(f"{filename} not found")
        return None

    for keyword, count in counts.items():
        print(f"{keyword:<14}: {count}")
    if counts["FAILED LOGIN"] >= 3:
        print("ALERT: possible brute-force attack")
    return counts


if __name__ == "__main__":
    analyze_log()
