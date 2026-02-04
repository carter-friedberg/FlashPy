import json
import sys
import random

def main():
    print("Starting... type quit to quit")
    score = 0
    with open("cards.json", "r") as f:
        cards = json.load(f)
    random.shuffle(cards)
    while True:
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
        break
    print("You finished!")
    print(f"Your score: {score} / {len(cards)}")
    answer = input("Would you like to play again? (y/n): ")
    if answer.lower() == "y":
        main()
    else:
        sys.exit()








if __name__ == "__main__":
    main()