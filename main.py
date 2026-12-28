import random

# Des-Chiffres-Et-Des-Lettres
def generate_target():
  """Generate a random three-digit number."""
  target = random.randint(100, 999)
  return target
print(generate_target())
