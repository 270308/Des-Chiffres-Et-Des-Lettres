
import random

# Des-Chiffres-Et-Des-Lettres
def generate_target():
    """Generate a random three-digit number."""
    target = random.randint(100, 999)
    return target


def generate_numbers():
    """Generate 6 random numbers."""
    n = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 25, 50, 75, 100]
    result = []
    for i in range(6):
        number = random.choice(n)
        result.append(number)
    return result


def calculate_difference(target, guess):
    """Calculate the difference between the target and the player's guess."""
    difference = abs(target - guess)
    return difference


def calculate_numbers_score(target, guess):
    """Calculate the score for the numbers round."""
    difference = calculate_difference(target, guess)
    score = 100 - difference // 10
    if score < 0:
        score = 0
    return score


def generate_letters():
    """Generate 10 random letters."""
    v = "aeiou"
    c = "bcdfghjklmnpqrstvwxyz"
    result = []
    while len(result) < 10:
        choose = input("Choose between v and c: ").lower()
        if choose == "v":
            letters = random.choice(v)
            result.append(letters)
        elif choose == "c":
            letters = random.choice(c)
            result.append(letters)
        else:
            print("Please enter v or c")
    return result


def count_letters(letters):
    """Count how many times each letter appears."""
    counts = {}
    for i in letters:
        counts[i] = counts.get(i, 0) + 1
    return counts


def can_build(word, counts):
    """Check if a word can be built with the available letters."""
    word_counts = count_letters(word.lower())
    for key, value in word_counts.items():
        if value > counts.get(key, 0):
            return False
    return True



def calculate_letters_score(longest_word, player_word):
    """Calculate the score for the letters round."""
    difference = len(longest_word) - len(player_word)
    score = 100 - difference * 10
    if score < 0:
        score = 0
    if score > 100:
        score = 100
    return score



def load_words():
    """Load English words from the file."""
    words = set()
    try:
        file = open("words.txt", "r", encoding="utf-8")
        for line in file:
            word = line.strip().lower()
            if word != "":
                words.add(word)
        file.close()
    except FileNotFoundError:
        print("The file words.txt was not found.")
    return words


def validate_player_word(letters, words, word):
    """Check if the player's word is valid."""
    counts = count_letters(letters)

    if word not in words:
        print("This word does not exist in the English dictionary.")
        return False

    elif can_build(word, counts) == False:
        print("You cannot build this word with the available letters.")
        return False

    else:
        print("Your word is valid!")
        return True

def find_longest_word(letters, words):
    """Find the longest word that can be built with the available letters."""
    counts = count_letters(letters)
    longest_word = ""

    for word in words:
        if len(word) <= len(letters):
            if can_build(word, counts):
                if len(word) > len(longest_word):
                    longest_word = word

    return longest_word


def main():
    """Play a complete game of Des Chiffres et Des Lettres."""

    total_score = 0

 
    print("\n--- NUMBERS ROUND ---")

    target = generate_target()
    numbers = generate_numbers()

    print("Target:", target)
    print("Available numbers:", numbers)

    guess = int(input("Enter your result: "))

    difference = calculate_difference(target, guess)
    score = calculate_numbers_score(target, guess)

    print("Difference:", difference)
    print("Numbers score:", score)

    total_score = total_score + score


    print("\n--- LETTERS ROUND ---")

    letters = generate_letters()

    print("Available letters:", letters)

    words = load_words()
    if len(words) == 0:
        print("No words available")
        return

    player_word = input("Enter your word: ").lower().strip()

    valid = validate_player_word(letters, words, player_word)

    longest_word = find_longest_word(letters, words)

    print("Longest word:", longest_word)
    print("Length:", len(longest_word))

    if valid == True:
        score = calculate_letters_score(longest_word, player_word)
    else:
        score = 0

    print("Letters score:", score)

    total_score = total_score + score

 
    print("\n--- FINAL RESULTS ---")
    print("Numbers score:", calculate_numbers_score(target, guess))
    print("Letters score:", score)
    print("Total score:", total_score)



    
if __name__ == "__main__":
    main()



