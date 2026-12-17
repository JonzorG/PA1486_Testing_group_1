def recursive_list():
    data = [1, 2, 3]
    data.append(data)
    return data


def recursive_dict():
    data = {"value": 42}
    data["self"] = data
    return data


def mutual_recursion():
    a = [1, 2]
    b = [3, 4]

    a.append(b)
    b.append(a)

    return a
