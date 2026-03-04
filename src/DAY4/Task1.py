# Create the contacts dictionary
contacts = {
    "Alice": "555-1234",
    "Bob": "555-5678",
    "Charlie": "555-9012"
}

# Add a new contact
contacts["Diana"] = "555-3456"

# Update an existing contact's phone number
contacts["Bob"] = "555-0000"

# Safe access using .get()
existing_contact = contacts.get("Alice", "Contact not found")
missing_contact = contacts.get("Eve", "Contact not found")

# Print safe lookup results
print("Safe Lookup Results:")
print("Alice:", existing_contact)
print("Eve:", missing_contact)
print()

# Iterate and print all contacts
print("Contact List:")
for name, phone in contacts.items():
    print(f"Contact: {name} | Phone: {phone}")
