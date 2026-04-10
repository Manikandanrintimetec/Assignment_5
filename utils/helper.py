def chose_model():
    print("Choose model:")
    print("1. CBOW")
    print("2. Skip-gram")

    choice = int(input("Enter choice: "))

    if choice == 1:
        return 0   # CBOW
    elif choice == 2:
        return 1   # Skip-gram
    else:
        print("Invalid, default CBOW")
        return 0