shopping_list = []

while True:
    print("\n=== Grocery Shopping List ===")
    print("1. View Shopping List")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Exit")

    choice = input("Choose what you want to do: ")

    if choice == "1":
        if len(shopping_list) == 0:
            print("Your shopping list is empty.")
        else:
            print("\nYour Shopping List:")
            for i, item in enumerate(shopping_list, start=1):
                print(f"{i}. {item}")

    elif choice == "2":
        item = input("Enter an item you want to add: ")
        shopping_list.append(item)
        print(f"Item added successfully.")

    elif choice == "3":
        if len(shopping_list) == 0:
            print("No items to remove.")
        else:
            for i, item in enumerate(shopping_list, start=1):
                print(f"{i}. {item}")

            try:
                remove = int(input("Enter the number of the item to remove: "))
                shopping_list.pop(int(remove) - 1)
                print("Item removed successfully.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
            except IndexError:
                print("Invalid item number does not exist.")

    elif choice == "4":
        print("Exiting the program.")
        break

    else:
        print("Invalid option. Please try again.")  

