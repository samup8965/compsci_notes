from db_helper import JSONDatabase

# Create books collection
books = JSONDatabase("books")

# Insert documents with varying structures
books.insert_one({
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "year": 1925,
    "genres": ["Fiction", "Classic"],
    "rating": 4.5,
    "pages": 180
})

books.insert_one({
    "title": "1984",
    "author": "George Orwell",
    "year": 1949,
    "genres": ["Dystopian", "Political Fiction"],
    "rating": 4.7,
    "inStock": True
})

books.insert_one({
    "title": "To Kill a Mockingbird",
    "author": "Harper Lee",
    "year": 1960,
    "genres": ["Fiction", "Classic"],
    "rating": 4.8,
    "awards": ["Pulitzer Prize"]
})

books.insert_one({
    "title": "Harry Potter",
    "ISBN": 978-0-134-68599-1,
})

books.insert_one({
    "title": "Lord of the Rings",
    "ISBN": 978-0-134-68599-1,
    "publisher": {
        "name": "Samuel Parra",
        "location": "Manchester",
    }
})

books.insert_one({
    "title": "The power of habit",
    "reviews": ["Best book ever", "Changed my life"],
})





# Retrieve all books
all_books = books.find()
print(f"Total books: {len(all_books)}")
for book in all_books:
    print(f"- {book['title']} by {book['author']}")
    

    
