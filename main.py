import json
import sys
import random

def create_card(q, a):
    with open("cards.json", "r") as file:
        data = json.load(file)

    data.append({"question": q, "answer": a})

    with open("cards.json", "w") as file:
        json.dump(data, file)

def main():
    score = 0
    used_cards = []
    with open("cards.json", "r") as f:
        cards = json.load(f)
    while True:
        if len(used_cards) == len(cards):
            break
        print("Starting... type quit to quit")
        input("Press a key to continue...")
        try:
            card = random.randint(0, len(cards) - 1)
        except ValueError:
            print("Error!")
            print("Please enter a valid number.")
        else:
            used_cards.append(card)
            print("Category: " + cards[card]["category"])
            print("Question: " + cards[card]["question"])
            user_answer = input("Answer: ")
            if user_answer.lower() in cards[card]["answer"].lower():
                print("Correct! +1 points.")
                score += 1
            elif user_answer.lower() == "quit":
                sys.exit()
            else:
                print("Wrong answer. The answer is: " + cards[card]["answer"])
    print("You finished!")
    print("Your score: " + str(score) + " / " + str(len(cards)))








if __name__ == "__main__":
    main()