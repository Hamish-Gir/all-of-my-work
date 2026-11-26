import random
output2 = 0
# 1. Source text to train the model
text = "the quick brown fox jumped over the lazy dog"
words = text.split()

# 1. Build the Markov chain database (dictionary)
chain = {}
for i in range(len(words) - 1):
    current_word = words[i]
    next_word = words[i + 1]
    
    if current_word not in chain:
        chain[current_word] = []
    chain[current_word].append(next_word)


# 2. Generate new text
current = "the"  # Starting seed word
output = [current]

for _ in range(9):
    if current in chain:
        # Randomly choose from the list of words that followed it in the source
        next_word = random.choice(chain[current])
        output.append(next_word)
        current = next_word

output2 = (" ".join(output))
print(output2)