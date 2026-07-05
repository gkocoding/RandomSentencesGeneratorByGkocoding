import random

names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hannah", "Ian", "Jack"]
places = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"]
verbs = ["eats", "drinks", "sleeps", "runs", "jumps", "reads", "writes", "plays", "sings", "dances"]
nouns = ["apple", "banana", "car", "dog", "elephant", "flower", "guitar", "house", "ice cream", "jacket"]
adverbs = ["quickly", "slowly", "happily", "sadly", "loudly", "silently", "gracefully", "awkwardly", "eagerly", "reluctantly"]
detail = ["in the park", "at the beach", "on the mountain", "under the tree", "by the river", "in the city", "at home", "in the car", "on the street", "in the garden"]


def get_random_word(words):
    return random.choice(words)

print("Hello, this is your first random sentence:")

while True:
    random_name = get_random_word(names)
    random_place = get_random_word(places)
    random_verb = get_random_word(verbs)
    random_noun = get_random_word(nouns)
    random_adverb = get_random_word(adverbs)
    random_detail = get_random_word(detail)
    
    print(f"{random_name} from {random_place} {random_adverb} {random_verb} {random_noun}.")
    input("Click [Enter] to generate a new one.")