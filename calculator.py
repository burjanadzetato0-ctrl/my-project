def calculator():
    print("--- ბიუჯეტის და ხარჯების კალკულატორი ---")
    budget = float(input("შეიყვანე ბიუჯეტი: "))
    expenses = []

    while True:
        item = input("შეიყვანე ხარჯი (ან 'stop' დასასრულებლად): ")
        if item.lower() == "stop":
            break
        try:
            amount = float(item)
            expenses.append(amount)
        except ValueError:
            print("გთხოვ, შეიყვანე სწორი რიცხვი ან 'stop'.")

    total_spent = sum(expenses)
    remaining = budget - total_spent

    print("\n--- შეჯამება ---")
    print("ბიუჯეტი:", budget)
    print("სულ დახარჯული:", total_spent)

    if len(expenses) > 0:
        max_expense = max(expenses)
        print("ყველაზე დიდი ხარჯი:", max_expense)
    else:
        print("ხარჯები არ დაფიქსირებულა.")

    if remaining < 0:
        print("გადააჭარბე ბიუჯეტს! დეფიციტი:", abs(remaining))
    elif remaining == 0:
        print("ბიუჯეტი ზუსტად ამოიწურა.")
    else:
        print("დარჩენილი ბიუჯეტი:", remaining)


calculator()
