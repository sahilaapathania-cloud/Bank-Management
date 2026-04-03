import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self.load_data()

    def load_data(self):
        if Path(self.database).exists():
            with open(self.database, "r") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    def generate_account(self):
        chars = random.choices(string.ascii_letters, k=3) + \
                random.choices(string.digits, k=3) + \
                [random.choice("!@#$%")]
        random.shuffle(chars)
        return "".join(chars)

    def find_user(self, acc, pin):
        for user in self.data:
            if user["accountNo."] == acc and user["pin"] == pin:
                return user
        return None

    # CREATE
    def create_account(self, name, age, email, pin):
        if age < 18 or len(pin) != 4 or not pin.isdigit():
            return "Invalid details"

        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "accountNo.": self.generate_account(),
            "balance": 0
        }

        self.data.append(user)
        self.save_data()
        return user

    # DEPOSIT
    def deposit(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if amount <= 0:
            return "Invalid amount"

        user["balance"] += amount
        self.save_data()
        return user["balance"]

    # WITHDRAW
    def withdraw(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if amount > user["balance"]:
            return "Insufficient balance"

        user["balance"] -= amount
        self.save_data()
        return user["balance"]

    # SHOW DETAILS
    def get_details(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return None
        return user

    # UPDATE
    def update_user(self, acc, pin, name, email, new_pin):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if name:
            user["name"] = name
        if email:
            user["email"] = email
        if new_pin:
            if not new_pin.isdigit() or len(new_pin) != 4:
                return "Invalid PIN"
            user["pin"] = int(new_pin)

        self.save_data()
        return "Updated successfully"

    # DELETE
    def delete_user(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        self.data.remove(user)
        self.save_data()
        return "Deleted successfully"