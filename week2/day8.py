def word_counts(text: str) -> dict[str, int]:
    # Lowercase everything, treat anything that isn't a letter or digit as a space, then count the words.
    # word_counts("The cat and the hat.") -> {"the": 2, "cat": 1, "and": 1, "hat": 1}
    text = "".join(ch if ch.isalnum() else " " for ch in text)
    text = text.split()
    counts = {}
    for word in text:
        alnum_only = "".join(ch for ch in word if ch.isalnum())
        alnum_only = alnum_only.lower()
        counts[alnum_only] = counts.get(alnum_only, 0) + 1
    return counts


def top_words(counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    # Return the n most common words, most common first. Break ties alphabetically.
    # top_words({"the": 2, "cat": 1, "and": 1, "hat": 1}, 2) -> [("the", 2), ("and", 1)]
    counts = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [counts[item] for item in range(min(n, len(counts)))]

CONTACTS = [
    {"name": "Rahim", "phone": "01711000001", "city": "Dhaka"},
    {"name": "Karim", "phone": "01811000002", "city": "Chattogram"},
    {"name": "Nusrat", "phone": "01911000003", "city": "Dhaka"},
    {"name": "Tania", "phone": "01711000001", "city": "Sylhet"},
]

def names_in_city(contacts: list[dict], city: str) -> list[str]:
    # Return the names in the order they appear. Ignore uppercase/lowercase.
    # names_in_city(CONTACTS, "dhaka") -> ["Rahim", "Nusrat"]
    return [item["name"] for item in contacts if item["city"].lower() == city.lower()]



def count_by_city(contacts: list[dict]) -> dict[str, int]:
    # count_by_city(CONTACTS) -> {"Dhaka": 2, "Chattogram": 1, "Sylhet": 1}
    city_count = {}
    for item in contacts:
        city_count[item["city"]] = city_count.get(item["city"], 0) + 1
    return city_count


def duplicate_phones(contacts: list[dict]) -> set[str]:
    # Return the phone numbers used by more than one contact.
    # duplicate_phones(CONTACTS) -> {"01711000001"}
    unique_phones = set()
    duplicates = set()
    for user in contacts:
        if user["phone"] not in unique_phones:
            unique_phones.add(user["phone"])
        else:
            duplicates.add(user["phone"])
    return duplicates


if __name__ == "__main__":
    assert word_counts("The cat and the hat.") == {"the": 2, "cat": 1, "and": 1, "hat": 1}
    assert word_counts("Wait - what?") == {"wait": 1, "what": 1}
    assert word_counts("cat,dog") == {"cat": 1, "dog": 1}
    assert word_counts("") == {}
    assert word_counts("The end!") == {"the": 1, "end": 1}
    assert top_words({"the": 2, "cat": 3, "and": 1, "hat": 1}, 2) == [('cat', 3), ('the', 2)]
    assert top_words({"the": 2, "cat": 3, "and": 1, "hat": 1}, 10) == [('cat', 3), ('the', 2), ("and", 1), ("hat", 1)]
    assert top_words({}, 2) == []
    assert top_words({"the": 2, "cat": 3, "and": 1, "hat": 1}, 0) == []
    assert names_in_city(CONTACTS, "dhaka") == ['Rahim', 'Nusrat']
    assert names_in_city(CONTACTS, "barisal") == []
    assert names_in_city(CONTACTS, "cHattOgraM") == ["Karim"]
    assert count_by_city(CONTACTS) == {"Dhaka": 2, "Chattogram": 1, "Sylhet": 1}
    assert count_by_city([]) == {}
    assert duplicate_phones(CONTACTS) == {'01711000001'}
    assert duplicate_phones([]) == set()
    print("All tests passed!")