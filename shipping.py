def get_even_numbers(numbers):
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers


# მაგალითი:
result = get_even_numbers([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(result)  # [2, 4, 6]