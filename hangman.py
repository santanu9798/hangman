import random

def hangman():
    # Predefined list of words
    words = ["python", "game", "random", "program", "hangman"]
    
    # Randomly choose a word
    word = random.choice(words)
    guessed_letters = []
    attempts = 6  # Max incorrect guesses
    
    print("Welcome to Hangman!")
    print("_ " * len(word))  # Show blanks for the word
    
    # Game of loop
    while attempts > 0:
        guess = input("\nGuess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        
        guessed_letters.append(guess)
        
        # Check guess
        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            attempts -= 1
            print(f"Wrong guess! You have {attempts} attempts left.")
        
        # Show current word progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word)
        
        # Win condition
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", word)
            break
    else:
        print("\n💀 Game Over! The word was:", word)

# Run the game
hangman()
