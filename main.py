import random

# Des-Chiffres-Et-Des-Lettres
def generate_target():
  """Generate a random three-digit number."""
  target = random.randint(100, 999)
  return target


def generate_numbers():
  """ Generate 6 random numbers"""
  n = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 25, 50, 75, 100]
  result = []
  for i in range(6):
    number = random.choice(n)
    result.append(number)
  return result


def calculate_difference(target, guess):
  """ Calculate the difference between the target and the player's guess."""
  difference = abs(target - guess)
  return difference


def calculate_numbers_score(target, guess):
  """ Calculate the score for the numbers round. """
  difference = calculate_difference(target, guess)
  score = 100 - difference // 10
  if score < 0:
e enter v or c.")
  return result
          score = 0
  return score


def generate_letters():
  """ Generate 10 random letters."""
  v = "aeiyou"
  c = "bcdfghjklmnpqrstvwxz"
  result = []
  while len(result) < 10:
    choose = input("choose between v and c: ").lower()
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
  """count how many times each letter appears."""
  counts = {}
  for i in letters:
    counts[i] = counts.get(i, 0) + 1
  return counts

def can_build(word, counts):
  """ Check if a word can be built with the available letters."""
  word_counts = count_letters(word)
  for key, value in word_counts.items():
    if value > counts.get(key, 0):
      return False
  return True




    


  
 
    
      
  
  

 


    
