transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
print("Transaction:", transaction)

transaction = transaction.strip()
parts = transaction.split("|")
full_name = parts[0].title().strip()
id_number = parts[1].upper().strip()
amount = int(parts[2].strip())
status = parts[3].upper().strip()

amount= f"{amount:,}"

print("\nFull Name:", full_name)
print("ID Number:", id_number)
print("Amount:", amount, "VND")
print("Status:", status)