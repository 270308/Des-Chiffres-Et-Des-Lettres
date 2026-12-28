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
 


    
