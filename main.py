import json
import sys
import random

def create_card(q, a, c):
    with open("cards.json", "r") as f:
        cards = json.load(f)

    cards.append({"question": q, "answer": a, "category": c})

    with open("cards.json", "w") as f:
        json.dump(cards, f)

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
        while True:
            if len(used_cards) == len(cards):
                break
            input("Press a key to continue...")
            card = 0
            while card in used_cards:
                card = random.randint(0, len(cards) - 1)
            used_cards.append(card)
            print("\nCategory: " + cards[card]["category"])
            print("Question: " + cards[card]["question"])
            user_answer = input("Answer: ")
            if user_answer.lower() == cards[card]["answer"].lower():
                print("Correct! +1 points.")
                score += 1
            elif user_answer.lower() == "quit":
                sys.exit()
            else:
                print("Wrong answer. The answer is: " + cards[card]["answer"])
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