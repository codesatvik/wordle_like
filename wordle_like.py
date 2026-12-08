import random

easy_words = ['apple', 'train', 'tiger', 'money', 'world', 'words',]
medium_words = ['python', 'program', 'somthing', 'planet', 'laptop']
hard_words = [ 'elephant', 'diamond', 'umbrella', 'computer', 'mountain']

print("wellcome to the wordle-like game")
print("choose a difficulty level: easy, medium, hard")


while True:
        
    level = input("Enter difficulty: ").lower()

    if level == "easy":
        secret = random.choice(easy_words)
        break
    elif level == "medium":
        secret = random.choice(medium_words)
        break
    elif level == "hard":
        secret = random.choice(hard_words)
        break
    else:
        print("Invalid difficulty level. Please choose easy, medium, or hard.")

attempts = 0
print("\n guess the secret word")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1

    if guess == secret:
        print(f'You guessed it right in {attempts} attempts.')
        break
    
    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"

    print("hint: ", hint)
print("game over")