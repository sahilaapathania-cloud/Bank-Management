import streamlit as st
from hello import Bank

bank = Bank()

st.title("🏦 Bank Management System")

menu = ["Create Account", "Deposit", "Withdraw", "Show Details", "Update", "Delete"]
choice = st.sidebar.selectbox("Menu", menu)

# CREATE
if choice == "Create Account":
    st.subheader("Create Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("PIN", type="password")

    if st.button("Create"):
        result = bank.create_account(name, age, email, pin)
        if isinstance(result, dict):
            st.success(f"Account Created! Acc No: {result['accountNo.']}")
        else:
            st.error(result)


# DEPOSIT
elif choice == "Deposit":
    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        result = bank.deposit(acc, int(pin), amt)
        if isinstance(result, int):
            st.success(f"New Balance: ₹{result}")
        else:
            st.error(result)


# WITHDRAW
elif choice == "Withdraw":
    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        result = bank.withdraw(acc, int(pin), amt)
        if isinstance(result, int):
            st.success(f"Remaining Balance: ₹{result}")
        else:
            st.error(result)


# SHOW DETAILS
elif choice == "Show Details":
    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        user = bank.get_details(acc, int(pin))
        if user:
            st.write(user)
        else:
            st.error("User not found")


# UPDATE
elif choice == "Update":
    st.subheader("Update Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("Old PIN", type="password")

    name = st.text_input("New Name (optional)")
    email = st.text_input("New Email (optional)")
    new_pin = st.text_input("New PIN (optional)", type="password")

    if st.button("Update"):
        result = bank.update_user(acc, int(pin), name, email, new_pin)
        if "success" in result.lower():
            st.success(result)
        else:
            st.error(result)


# DELETE
elif choice == "Delete":
    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        result = bank.delete_user(acc, int(pin))
        if "success" in result.lower():
            st.success(result)
        else:
            st.error(result)