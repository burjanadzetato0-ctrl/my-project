def A_B_F_scores(numbers):
    if numbers >= 90:
        return 'A'
    elif 89 >= numbers >= 80:
        return 'B'
    else:
        return 'F'

user = int(input('Enter, what is you exam number? : '))

result = A_B_F_scores(user)
print(f'tqveni shedegia {result}')
