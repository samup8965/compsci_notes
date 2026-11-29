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

    def find(self, query: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Find documents matching query"""
        data = self._read()
        if query is None:
            return data

        results = []
        for doc in data:
            if self._matches(doc, query):
                results.append(doc)
        return results

    def find_one(self, query: Dict[str, Any]) -> Dict[str, Any]:
        """Find first document matching query"""
        results = self.find(query)
        return results[0] if results else None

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
    db = JSONDatabase("test")
    db.insert_one({"name": "Alice", "age": 30})
    print(db.find())
