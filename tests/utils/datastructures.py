def sets():
    return [
        ("empty_set", set()),
        ("integer_set", {1, 2, 3}),
        ("string_set", {"a", "b", "c"}),
        ("mixed_set", {1, "a", 3.14}),
    ]


def dictionaries():
    return [
        ("empty_dict", {}),
        ("integer_dict", {1: 2, 3: 4}),
        ("string_dict", {"a": "b", "c": "d"}),
        ("mixed_dict", {"a": 1, 2: "b"}),
        ("nested_dict", {"a": {"b": 1}}),
    ]
