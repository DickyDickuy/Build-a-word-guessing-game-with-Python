import random

word_bank = ["bigger", "dancer", "digger", "night", "singer"]

#setup the game
word = random.choice(word_bank)
guessedword = ["_"] * len(word)
attempts = 3

#Game loop
while attempts > 0:
    print('\nCurrent Word: ' + ' '.join(guessedword))

    guess = input("Guess a Letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedword[i] = guess
        print("Correct!")
    else:
        attempts -= 1
        print("Incorrect! Attempts Left: " + str(attempts))
        
    if "_" not in guessedword:
        print("Congratulations! You've guessed the word: " + word)
        break

if attempts == 0 and "_" in guessedword:
    print('\nYou\'ve run out of attempts! The word was: ' + word)