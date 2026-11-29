import json
import os
from typing import List, Dict, Any

class JSONDatabase:
    def __init__(self, collection_name: str):
        self.collection_name = collection_name
        self.filepath = f"data/{collection_name}.json"
        self._ensure_file()
    
    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            with open(self.filepath, 'w') as f:
                json.dump([], f)
    
    def insert_one(self, document: Dict[str, Any]) -> str:
        """Insert a single document"""
        data = self._read()
        if '_id' not in document:
            document['_id'] = str(len(data) + 1)
        data.append(document)
        self._write(data)
        return document['_id']
    
    def insert_many(self, documents: List[Dict[str, Any]]) -> List[str]:
        """Insert multiple documents"""
        ids = []
        for doc in documents:
            id = self.insert_one(doc)
            ids.append(id)
        return ids
    



    def find(self, query: Dict[str, Any] = None, projection: Dict[str, int] = None) -> List[Dict[str, Any]]:
        """Find documents matching query"""
        data = self._read()
        if query is None:
            return data

        results = []
        for doc in data:
            if self._matches(doc, query):
                results.append(doc)

        if projection is None:
            return results

        projectedResult = []

        for row in results:
            projectedRow = {}
            for key,value in projection.items():
                if key in row and value == 1:
                    projectedRow[key] = row[key]
            projectedResult.append(projectedRow)

        return projectedResult






    
    def find_one(self, query: Dict[str, Any], projection: Dict[str, int] = None ) -> Dict[str, Any]:
        """Find first document matching query"""
        results = self.find(query)

        if projection is None:
            return results[0] if results else None

        result = {}

        for key,value in projection.items():
            if key in results[0] and value == 1:
                result[key] = results[0][key]

        return result

    def update_one(self, query: Dict[str, Any], update: Dict[str, Any]) -> int:
        """Update first matching document"""
        data = self._read()
        for i, doc in enumerate(data):
            if self._matches(doc, query):
                data[i].update(update)
                self._write(data)
                return 1
        return 0
    
    def delete_one(self, query: Dict[str, Any]) -> int:
        """Delete first matching document"""
        data = self._read()
        for i, doc in enumerate(data):
            if self._matches(doc, query):
                data.pop(i)
                self._write(data)
                return 1
        return 0
        
    def delete_many(self, query: Dict[str, Any]) -> int:
        """You to complete this """
        data = self._read()
        new_data = []
        deleted_count = 0
        for i, doc in enumerate(data):
            if not self._matches(doc, query):
                new_data.append(doc)
            deleted_count += 1
            
        self._write(new_data)
        return deleted_count
    
    def count(self, query: Dict[str, Any] = None) -> int:
        """Count documents matching query"""
        return len(self.find(query))
    
    def _matches(self, doc: Dict[str, Any], query: Dict[str, Any]) -> bool:
        """Check if document matches query"""
        for key, value in query.items():
            if key not in doc:
                return False
            if isinstance(value, dict) and '$gte' in value:
                if doc[key] < value['$gte']:
                    return False
            elif isinstance(value, dict) and '$lte' in value:
                if doc[key] > value['$lte']:
                    return False
            elif isinstance(value, dict) and '$gt' in value:
                if doc[key] <= value['$gt']:
                    return False
            elif isinstance(value, dict) and '$lt' in value:
                if doc[key] >= value['$lt']:
                    return False
            elif doc[key] != value:
                return False
        return True
    
    def _read(self) -> List[Dict[str, Any]]:
        """Read data from file"""
        with open(self.filepath, 'r') as f:
            return json.load(f)
    
    def _write(self, data: List[Dict[str, Any]]):
        """Write data to file"""
        with open(self.filepath, 'w') as f:
            json.dump(data, f, indent=2)

# Example usage
if __name__ == "__main__":
    db = JSONDatabase("movie")

    #Comment this next line out, if you want.
    ##print(db.find())


    ##
    # Task 1:
    # Write a query to give the number of movies in the collection
    ##
    num_movies = db.count() #Replace this value with a query

    print(f"\n The total number of movies in the collection is {num_movies}. \n")

    ##
    # Task 2:
    # Find all films released 2012 or after (print the result as in Line 144)
    print("Movies released on or after 2012:")
    print(" ")

    #Give the number of films released 2012 or after
    num_movies = db.count({"year" : {"$gte" : 2012}})
    
    print(f"\n The total number of movies released on or after 2012 is {num_movies}. \n")

    # Find all films released 2012 or after and with a rating greater then 3.5
    print("Movies released on or after 2012 and with a rating greater than 3.5:")
    print(" ")

     #Give the number of films released 2012 or after and with rating greater than 3.5
    num_movies = db.count({"year" : {"$gte" : 2012}, "rating": {"$gt" : 3.5}}) #Replace this value num_movies = 0 #Replace this value with a query
    print(f"\n The total number of movies released on or after 2012 and with a rating greater than 3.5 is {num_movies}. \n")


    ##
    # Task 3:

    #Give the titles of all the movies
    print("Titles of All movies:\n")
    print()
    
    test = db.find({}, {"title": 1})
    print(test)


    # Give the titles, director, and year of movies that were released between 1995 and 2012, and have a rating below 4
    ##
    print("\nTitles, director, and year of movies that were released between 1995 and 2012, and have a rating of 3 or below:\n")
    print(" ")
    
    another_test = db.find({"year" : {"$gte" : 1995}, "year" : {"$lte" : 2012},  "rating": {"$lte" : 3}}, {"title": 1, "director": 1})
    print(another_test)
    
    



    ###
    # Task 4

    #Update the Name of the film "Top Hat" to "Top Cat",  change the rating to 5, change the director to Officer Dibble (You can use multiple queries and python statements if you wish))
    #Print the record BEFORE the updates
    before = db.find_one({"title": "Top Hat"})
    print(" ")
    print(before)

    # and print the record AFTER the updates
    print(" ")
    after = db.update_one({"title": "Top Hat"}, {"title": "Top Cat", "director": "Officer Dibble", "rating": 5})
    before = db.find_one({"title": "Top Cat"})
    
    print(before)

    #Delete ONE movie made before 2000
    delete_one = db.delete_one({"year": {"$lte": 2000}})
    print(delete_one)
    
    # Complete the delete_many function (above)
    
    # Delete all movies made before 2000 using your delete_many function
    delete_many = db.delete_many({"year": {"$lt": 2000}})
    

    #How many films are left?
    num_movies = db.count() #Replace this value with a query
    print(f"\n The total number of remaining movies in the collection is {num_movies}. \n")













