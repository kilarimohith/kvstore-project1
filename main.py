# Simple Persistent Key-Value Store
# Project 1 - Build Your Own Database
# Author: Your Name (EUID: your_student_id)

DATA_FILE = "data.db"

# Step 1: Read data file on startup to rebuild in-memory store
store = []  # list of (key, value) pairs

try:
    with open(DATA_FILE, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 3 and parts[0].upper() == "SET":
                key, value = parts[1], parts[2]
                # update key if it exists, else append new
                found = False
                for i in range(len(store)):
                    if store[i][0] == key:
                        store[i] = (key, value)
                        found = True
                        break
                if not found:
                    store.append((key, value))
except FileNotFoundError:
    pass  # no data file yet


# Step 2: Command-line interface
while True:
    try:
        command = input().strip().split()
        if not command:
            continue

        cmd = command[0].upper()

        if cmd == "EXIT":
            break

        elif cmd == "SET" and len(command) == 3:
            key, value = command[1], command[2]

            # update in-memory store
            found = False
            for i in range(len(store)):
                if store[i][0] == key:
                    store[i] = (key, value)
                    found = True
                    break
            if not found:
                store.append((key, value))

            # append to file
            with open(DATA_FILE, "a") as f:
                f.write(f"SET {key} {value}\n")

        elif cmd == "GET" and len(command) == 2:
            key = command[1]
            value = None
            for k, v in store:
                if k == key:
                    value = v
                    break
            print(value if value is not None else "NULL")

        else:
            print("Invalid command")

    except EOFError:
        break
