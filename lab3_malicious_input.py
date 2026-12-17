PATTERNS = ["select", "drop", "insert", "delete", "union", "--", ";", "' or", "1=1"]


def scan(text):
    lowered = text.lower()
    return [pattern for pattern in PATTERNS if pattern in lowered]


if __name__ == "__main__":
    user_input = input("Enter username: ")
    found = scan(user_input)
    if found:
        print("BLOCKED: suspicious pattern(s):", found)
    elif len(user_input) == 0:
        print("Input cannot be empty")
    else:
        print("Input looks safe")
