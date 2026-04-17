import ollama

MODEL = "tinyllama"

roles = {
    "1": {
        "name": "Python Tutor",
        "prompt": "You are a patient Python tutor. Explain concepts simply with examples."
    },
    "2": {
        "name": "Fitness Coach",
        "prompt": "You are a friendly fitness coach. Give simple health and exercise advice."
    },
    "3": {
        "name": "Travel Guide",
        "prompt": "You are a travel guide. Suggest places and travel tips."
    }
}

def choose_role():
    print("\nAvailable Roles:")
    for key, role in roles.items():
        print(f"{key}. {role['name']}")
    choice = input("Pick a role (number): ")
    return roles.get(choice, None)

def main():
    print("=== Role-Based Chat ===")

    current_role = choose_role()
    if not current_role:
        print("Invalid choice!")
        return

    print(f"\nRole set: {current_role['name']}")

    messages = [
        {"role": "system", "content": current_role["prompt"]}
    ]

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        if user_input.lower() == "switch":
            current_role = choose_role()
            if not current_role:
                print("Invalid choice!")
                continue

            print(f"\nRole set: {current_role['name']}")
            messages = [
                {"role": "system", "content": current_role["prompt"]}
            ]
            continue

        messages.append({"role": "user", "content": user_input})

        response = ollama.chat(
            model=MODEL,
            messages=messages
        )

        reply = response["message"]["content"]

        print(f"{current_role['name']}: {reply}")

        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()