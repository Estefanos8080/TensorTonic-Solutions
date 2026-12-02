def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    list_mean = []

    for n in range(len(categories)):
        add_count = 0
        count_pos = 0

        for i in range(len(categories)):
            if categories[n] == categories[i]:
                add_count += targets[i]
                count_pos += 1

        list_mean.append(add_count / count_pos)

    return list_mean