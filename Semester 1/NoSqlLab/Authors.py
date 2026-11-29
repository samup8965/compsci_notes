from db_helper import JSONDatabase


authors = JSONDatabase("authors")

authors.insert_one({
    "name": "Road Dahl",
    "books": ["Matilda", "The Minpins", "The Witches"],
    "bio": ""
})

authors.insert_one({
    "name": "J.K. Rowling",
    "books": ["Harry Potter and the Philosopher's Stone", "Harry Potter and the Chamber of Secrets", "Harry Potter and the Prisoner of Azkaban"],
    "bio": ""
})

authors.insert_one({
    "name": "Stephen King",
    "books": ["The Shining", "It", "Carrie"],
    "bio": ""
})

all_authors = authors.find()

for author in all_authors:
    print (f"The authors name is {author['name']} who has written the books {author['books']} and some extra information is here -> {author['bio']}")
    
