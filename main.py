import json
import sys
import random

def create_card(q, a, c):
    try:
        with open("cards.json", "r") as f:
            cards = json.load(f)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        cards = []

    cards.append({"question": q, "answer": a, "category": c})

    with open("cards.json", "w") as f:
        json.dump(cards, f, indent=4)

def main():
    print("1. Play Quiz")
    print("2. Add New Card")
    print("3. Exit")
    action = input("Enter your choice: ")
    if action == "1":
        score = 0
        used_cards = []
        with open("cards.json", "r") as f:
            cards = json.load(f)
        input("Press a key to continue...")
        for card in cards:
            print("\nCategory: " + card["category"])
            print("Question: " + card["question"])
            user_answer = input("Answer: ")
            if user_answer.lower() == card["answer"].lower():
                print("Correct! +1 points.")
                score += 1
            elif user_answer.lower() == "quit":
                sys.exit()
            else:
                print("Wrong answer. The answer is: " + card["answer"])
        print("You finished!")
        print("Your score: " + str(score) + " / " + str(len(cards)))
        answer = input("Would you like to play again? (y/n): ")
        if answer.lower() == "y":
            main()
        else:
            sys.exit()
    elif action == "2":
        building = True
        while building:
            print("Q/A Builder:\n")
            question = input("What is the question?: ")
            answer = input("What is the answer?: ")
            category = input("What is the category?: ")
            create_card(question, answer, category)
            print("Card created!")
            print(f"Question: {question} | Answer: {answer} | Category: {category}")
            choice = input("Would you like to create another card? (y/n)")
            if choice.lower() == "n":
                break
        main()










if __name__ == "__main__":
    main()