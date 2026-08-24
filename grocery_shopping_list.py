try:
    with open("shopping_list.txt", "r") as file:
        shopping_list = [line.strip() for line in file]
except FileNotFoundError:
    shopping_list = []

def greet_user():
    print("\n==== Welcome to your Grocery Shopping List Manager! =====")

greet_user()

def view_shopping_list(my_list):
    if len(my_list) == 0:
        print("Your shopping list is empty.")
    else:
        print("\nYour Shopping List:")
        for i, item in enumerate(my_list, start=1):
            print(f"{i}. {item}")

def add_item():
    item = input("Enter an item you want to add: ")
    if item in shopping_list:
        print(f"You have added '{item}' to your shopping list.")
    else:
        shopping_list.append(item)
        print(f"'{item}' added successfully.")

def remove_item():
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

def edit_item():
    if len(shopping_list) == 0:
        print("No items to edit.")
    else:
        for i, item in enumerate(shopping_list, start=1):
            print(f"{i}. {item}")

        try:
            edit = int(input("Enter the number of the item to edit: "))
            new_item = input("Enter the new item: ")
            shopping_list[edit - 1] = new_item
            print("Item updated successfully.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except IndexError:
            print("Invalid item number does not exist.")

def search_item():
    if len(shopping_list) == 0:
        print("No items to search.")
    else:
        for i, item in enumerate(shopping_list, start=1):
            print(f"{i}. {item}")

        try:
            search = int(input("Enter the number of the item to search: "))
            searched_item = shopping_list[search - 1]
            print(f"Item found: {searched_item}")
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except IndexError:
            print("Invalid item number does not exist.")

def clear_list():
    shopping_list.clear()
    print("Shopping list cleared.")
while True:
    print("\n=== Grocery Shopping List ===")
    print("1. View Shopping List")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Edit Item")
    print("5. Search Item")
    print("6. Clear List")
    print("7. Exit")

    choice = input("Choose what you want to do: ")

    if choice == "1":
        view_shopping_list(shopping_list)

    elif choice == "2":
        add_item()

    elif choice == "3":
        remove_item()

    elif choice == "4":
        edit_item()

    elif choice == "5":
        search_item()

    elif choice == "6":
        clear_list()

    elif choice == "7":
        print("Exiting the program.")
        break

    else:
        print("Invalid option. Please try again.")  
    
with open("shopping_list.txt", "w") as file:
    for item in shopping_list:
        file.write(item + "\n")

