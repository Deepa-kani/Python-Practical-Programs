def calculate_late_fee(days):
    if days < 0:
        print("Error: Delayed days cannot be negative.")
    elif days == 0:
        fine = 0
        print(f"Delayed Days: {days}")
        print(f"Total Fine: Rs. {fine}")
    elif days <= 5:
        fine = days * 5
        print(f"Delayed Days: {days}")
        print(f"Total Fine: Rs. {fine}")
    else:
        fine = days * 10
        print(f"Delayed Days: {days}")
        print(f"Total Fine: Rs. {fine}")


days = int(input("Enter the number of delayed days: "))
calculate_late_fee(days)
