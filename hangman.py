import random
import os

# Visual ASCII gallows art updating with each incorrect guess (0 to 6 mistakes)
HANGMAN_STAGES = [
    """
       +---+

       |   |
           |
           |
           |
           |
     =========
    """,
    """
       +---+

       |   |
       O   |
           |
           |
           |
     =========
    """,
    """
       +---+

       |   |
       O   |

       |   |
           |
           |
     =========
    """,
    """
       +---+

       |   |
       O   |
      /|   |
           |
           |
     =========
    """,
    """
       +---+

       |   |
       O   |
      /|\\  |
           |
           |
     =========
    """,
    """
       +---+

       |   |
       O   |
      /|\\  |
      /    |
           |
     =========
    """,
    """
       +---+

       |   |
       O   |
      /|\\  |
      / \\  |
           |
     =========
    """
]

def load_words_from_file(file_name="English_word.docx"):
    """
    english_word.txt file se words load karne ka function.
    Agar file nahi milti hai, toh default fallback words use honge.
    """
    fallback_words = [
        "DATHEON", "PYTHON", "AUTOMATION", "DEVELOPER", "TERMINAL", 
        "INTERFACE", "SOFTWARE", "CODING", "CHALLENGE", "WORKFLOW"
    ]
    
    if os.path.exists(file_name):
        try:
            with open(file_name, "r", encoding="utf-8") as file:
                # File ki har line ko read karke, faaltu spaces/newlines hatakar uppercase list banana
                words = [line.strip().upper() for line in file if line.strip()]
                
                # Agar file khali na ho tabhi use karein
                if words:
                    print(f"✅ Success: '{file_name}' se successfully words load ho gaye hain!")
                    return words
        except Exception as e:
            print(f"⚠️ File read karne me dikkat aayi: {e}")
            
    print(f"⚠️ '{file_name}' nahi mili ya khali hai! Fallback words use kiye ja rahe hain.")
    return fallback_words

def play_hangman():
    # 1. Initialize Game State (File se words load karna)
    word_bank = load_words_from_file("english_word.txt")
    secret_word = random.choice(word_bank).upper()
    guessed_letters = set()
    incorrect_attempts = 0
    max_attempts = 6

    print("\n=======================================")
    print("      WELCOME TO TERMINAL HANGMAN      ")
    print("=======================================")

    # 2. Main Game Loop
    while incorrect_attempts < max_attempts:
        # Display current gallows state
        print(HANGMAN_STAGES[incorrect_attempts])
        
        # Display masked word (e.g., "_ _ T H _ _ N")
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print(f"Word: {' '.join(display_word)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Remaining attempts: {max_attempts - incorrect_attempts}")
        print("-" * 40)

        # Check for victory condition
        if "_" not in display_word:
            print(f"\n🎉 VICTORY! You guessed the word: {secret_word} 🎉\n")
            return

        # 3. Input Handling & Validation
        guess = input("Guess a letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("\n❌ Invalid input! Please enter a single alphabetical character.\n")
            continue

        if guess in guessed_letters:
            print(f"\n⚠️ You already guessed '{guess}'! No penalty applied.\n")
            continue

        # Add guess to tracking set
        guessed_letters.add(guess)

        # 4. Evaluate Guess
        if guess in secret_word:
            print(f"\n✅ Good job! '{guess}' is in the word.\n")
        else:
            incorrect_attempts += 1
            print(f"\n❌ Incorrect! '{guess}' is not in the word.\n")

    # 5. Defeat Screen (Triggers if loop runs out of attempts)
    print(HANGMAN_STAGES[incorrect_attempts])
    print("=======================================")
    print("               GAME OVER               ")
    print("=======================================")
    print(f"The correct word was: {secret_word}\n")

if __name__ == "__main__":
    play_hangman()
