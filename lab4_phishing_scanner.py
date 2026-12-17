PHISH_WORDS = [
    "urgent", "verify account", "click here", "password",
    "suspended", "act now", "confirm your identity", "winner",
]


if __name__ == "__main__":
    email = input("Paste email text: ").lower()
    hits = [word for word in PHISH_WORDS if word in email]
    print("Keywords found:", hits)
    print("Count:", len(hits))
    if len(hits) >= 3:
        print("Risk: HIGH - likely phishing")
    elif len(hits) >= 1:
        print("Risk: MEDIUM - be careful")
    else:
        print("Risk: LOW")
