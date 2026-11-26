# Ask the user for a sentence and count the number of words.
sentence = input("enter a sentence: ")
words = sentence.split()
word_count = len(words)
print(f"there are {word_count} words in '{sentence}'!")