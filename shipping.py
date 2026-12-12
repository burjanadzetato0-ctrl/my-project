budget = float(input("შეიყვანე საწყისი ბიუჯეტი: "))
expenses = []

while True:
    user_input = input("შეიყვანე ხარჯი ან დაწერე stop: ")
    if user_input == "stop":
        break

    expense = float(user_input)
    if expense > 0:
        expenses.append(expense)
    else:
        print("არასწორი თანხა! შეიყვანე 0-ზე მეტი რიცხვი.")

total_spent = sum(expenses)
remaining = budget - total_spent

print("\n--- ბიუჯეტის ანგარიში ---")
print("საწყისი ბიუჯეტი:", budget)
print("სულ დახარჯული:", total_spent)

if len(expenses) > 0:
    max_expense = max(expenses)
    print("ყველაზე დიდი ხარჯი:", max_expense)
else:
    print("ხარჯები არ დაგიმატებია.")

if remaining < 0:
    print("გაფრთხილება! ბიუჯეტს გადააჭარბე:", abs(remaining), "ლარით")
else:
    print("დარჩენილი ბიუჯეტი:", remaining, "ლარი")