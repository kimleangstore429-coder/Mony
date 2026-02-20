phonebook = {
   "B20250366": ["Vibol", "M"],
   "B20245251": ["Socheat", "M"],
   "Charlie": "555-9999",
   "Alice":"012252730"
}

# Read
print(phonebook)
print(phonebook["Charlie"])
# Create
phonebook["sothea"]="012-252 730"
print(phonebook)
#Update
phonebook["sothea"]="52730"
print(phonebook)

# Removing Charlie's contact
del phonebook["Charlie"]
# Alternatively, using pop()
phonebook.pop("Alice")

print(phonebook)

