import json
import sys
import random

def main():
    print("Starting... type quit to quit")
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








if __name__ == "__main__":
    main()