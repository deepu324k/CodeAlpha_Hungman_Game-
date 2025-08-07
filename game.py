# Simple Hangman Game
# Made by: Python Student
# This is a basic hangman game where you guess letters to find the word
# i write the code in vry easy format which is easy to understand for any student who have a basic knowledge of python

import random

def get_word():
    """Pick a random word from our list"""
    # List of 5 words as mentioned in the task
    words = ["python", "computer", "programming", "student", "project"]
    return random.choice(words)

def display_word(word, guessed_letters):
    """Show the word with guessed letters filled in"""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display

def draw_hangman(wrong_guesses):
    """Draw the hangman based on wrong guesses"""
    stages = [
        """
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |      |
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |     / 
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |     / \\
           |     
           -
        """
    ] # so this is the style you can see 
    return stages[wrong_guesses]

def play_game():
    """Main function to play the hangman game"""
    print("Welcome to Hangman Game!")
    print("You have 6 wrong guesses before you lose!")
    print()
    
    # Get a random word
    word = get_word()
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6
    
    # Keep playing until game ends
    while wrong_guesses < max_wrong:
        # Show current state
        print(draw_hangman(wrong_guesses))
        print("Word: " + display_word(word, guessed_letters))
        print("Guessed letters: " + " ".join(guessed_letters))
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong}")
        print()
        
        # Check if player won
        if all(letter in guessed_letters for letter in word):
            print("Congratulations! You won!")
            print(f"The word was: {word}")
            break
        
        # Get player's guess
        guess = input("Enter a letter: ").lower()
        
        # Check if input is valid
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter!")
            continue
        
        # Check if already guessed
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        
        # Add to guessed letters
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word:
            print(f"Good guess! '{guess}' is in the word!")
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            wrong_guesses += 1
        
        print("-" * 30)
    
    # If loop ended because of too many wrong guesses
    if wrong_guesses >= max_wrong:
        print(draw_hangman(wrong_guesses))
        print("Game Over! You lost!")
        print(f"The word was: {word}")

def main():
    """Main function to start the game"""
    while True:
        play_game()
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes" and play_again != "y":
            print("Thanks for playing!")
            break
        print("\n" + "="*40 + "\n")

# Run the game when file is executed
if __name__ == "__main__":
    main()
