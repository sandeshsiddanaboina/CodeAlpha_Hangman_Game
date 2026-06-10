import random

def play_hangman():
    # Predefined list of 5 words as per simplified scope
    word_list = ["python", "internship", "developer", "program", "alpha"]
    
    # Secretly select a random word from the list
    secret_word = random.choice(word_list)
    
    # Track letters guessed by the player
    guessed_letters = []
    
    # Maximum allowed incorrect guesses
    incorrect_guesses_left = 6

    print("=======================================")
    print("      Welcome to CodeAlpha Hangman!     ")
    print("=======================================")
    print("Guess the word letter by letter.")
    
    # Main game loop
    while incorrect_guesses_left > 0:
        # Display the current state of the word (e.g., p _ t h o _ )
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print(f"\nWord: {display_word.strip()}")
        print(f"Incorrect guesses remaining: {incorrect_guesses_left}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        
        # Check if the player has uncovered all letters
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word correctly!")
            break

        # Get player input
        guess = input("Enter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input. Please enter a single alphabetical letter.")
            continue
        
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter.")
            continue

        # Process the guess
        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Oops! '{guess}' is not in the word.")
            incorrect_guesses_left -= 1

    # End of game state
    if incorrect_guesses_left == 0:
        print("\n💥 Game Over! You ran out of guesses.")
        print(f"The correct word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()