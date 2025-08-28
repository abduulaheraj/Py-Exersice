def even_or_odd(number):
   return "Even" if number % 2 == 0 else "Odd"

# --- Even and Odd ---
def number_to_string(num):
    return str(num)
# --- Number to String ---
def no_space(x):
    return x.replace(" ","")
# --- Remove String Spaces ---
def get_count(sentence):
    vowels="aioue"
    count = 0
    for char in sentence:
     if char in vowels:
      count+=1
         
    return count

# --- Vowel Count ---