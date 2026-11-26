# Create a library database (using a list) and allow the user to check if a book is in the library.
# E.g. books = [“My Book by Mr McD”,”A Book by Ms Jones”]
books = ["my book","a book"]
search = input("what book are you looking for? ")
if search in books:
    print(f"{search} is in books!")
else:
    print(f"{search} is not in books!")