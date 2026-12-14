items = [1, 2, 3]
    for i in range(len(items) - 1, -1, -1):
        reversed_items.append(items[i])
    return reversed_items


result = reverse_list([10, 20, 30])
print(result)  # [30, 20, 10]