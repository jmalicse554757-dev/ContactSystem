class ContactManager:
    def __init__(self, filename="contacts.txt"):
        self.filename = filename

    # ADD CONTACT
    def add_contact(self, name, phone, email):
        with open(self.filename, "a") as file:
            file.write(f"{name},{phone},{email}\n")
        print("Contact saved successfully!")

    # VIEW CONTACTS
    def view_contacts(self):
        print("\n=== CONTACT LIST ===")
        try:
            with open(self.filename, "r") as file:
                contacts = file.readlines()
                if not contacts:
                    print("No contacts found.")
                for contact in contacts:
                    name, phone, email = contact.strip().split(",")
                    print(f"Name: {name} | Phone: {phone} | Email: {email}")
        except FileNotFoundError:
            print("No contacts yet.")

    # SEARCH CONTACT
    def search_contact(self, keyword):
        found = False
        try:
            with open(self.filename, "r") as file:
                for contact in file:
                    name, phone, email = contact.strip().split(",")
                    if keyword.lower() in name.lower():
                        print(f"Found: {name} | {phone} | {email}")
                        found = True
            if not found:
                print("Contact not found.")
        except FileNotFoundError:
            print("No contacts yet.")


manager = ContactManager()

while True:
    print("\n===== CONTACT LIST SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        manager.add_contact(name, phone, email)

    elif choice == "2":
        manager.view_contacts()

    elif choice == "3":
        keyword = input("Enter name to search: ")
        manager.search_contact(keyword)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")