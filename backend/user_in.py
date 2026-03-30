# for the time being, user input will be through terminal
# to simulate sending in different handsigns

# this will be replaced by image input from camera to verify
# what handsign the user is ending

def get_user_input():
    handsigns = ["bird", "boar", "dog", "dragon", "hare", "horse",
                 "monkey", "ox", "ram", "rat", "serpent", "tiger", "clear"]
    print("Handsigns:")
    for i, sign in enumerate(handsigns):
        print(f"\t{i + 1}. {sign}")

    while True:
        user_input = input("Enter handsign number: ")
        if user_input.isdigit() and 1 <= int(user_input) <= len(handsigns):
            break

    return handsigns[int(user_input) - 1]

if __name__ == "__main__":
    curr_combo = []
    jutsus = { "chidori": ["ox", "hare", "monkey"]} #, dragon, rat, bird, ox, serpent, dog, tiger, monkey"] }

    while True:
        user_input = get_user_input()
        print(f"You entered: {user_input}")

        if user_input == "clear":
            curr_combo = []
            print("Combo cleared.")
        else:
            curr_combo.append(user_input)

        print("Current combo: ", curr_combo)

        if curr_combo in jutsus.values():
            key = list(jutsus.keys())[list(jutsus.values()).index(curr_combo)]
            print(f"Jutsu {key} activated!")
            curr_combo = [] 
