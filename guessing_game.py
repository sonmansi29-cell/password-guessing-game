import random

easy_words = ['cat', 'dog', 'apple', 'ball', 'tree']
medium_words = ['elephant', 'butterfly', 'computer', 'sunshine', 'mountain']
hard_words = ['unbelievable', 'extraordinary', 'incomprehensible', 'phenomenon', 'mysterious']

print("🎯 Welcome to the Password Guessing Game!")
print("Choose a difficulty level: easy, medium, hard")

level = input("Enter difficulty level: ").strip().lower()

if level == 'easy':
    secret_word = random.choice(easy_words)
elif level == 'medium':
    secret_word = random.choice(medium_words)
elif level == 'hard':
    secret_word = random.choice(hard_words)
else:
    print("⚠️ Invalid level. Defaulting to easy.")
    secret_word = random.choice(easy_words)

attempts = 0
print("🔐 Guess the secret password!")

while True:
    guess = input("Enter your guess: ").strip().lower()
    attempts += 1

    if guess == secret_word:
        print(f"🎉 Congratulations! You guessed '{secret_word}' in {attempts} attempts.")
        break

    hint = ""
    for i in range(len(secret_word)):
        if i < len(guess) and guess[i] == secret_word[i]:
            hint += guess[i]
        else:
            hint += "_"

    print(f"💡 Hint: {hint}")
    print("❌ Wrong guess. Try again!\n")

print("👋 Game is over. Thanks for playing!")
