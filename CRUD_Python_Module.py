"""
CRUD_Python_Module.py

CS 340 Project One
Reusable PyMongo module that provides full Create, Read, Update, and
Delete (CRUD) access to the Austin Animal Center (AAC) "animals"
collection in MongoDB.

Usage from another script or notebook:
    from CRUD_Python_Module import AnimalShelter
    shelter = AnimalShelter("aacuser", "your_password")
    shelter.create({"name": "Rex", "animal_type": "Dog"})
    results = shelter.read({"animal_type": "Dog"})
    names = shelter.read({"animal_type": "Dog"}, {"name": 1, "breed": 1})
    changed = shelter.update({"name": "Rex"}, {"$set": {"color": "Black"}})
    removed = shelter.delete({"name": "Rex"})
"""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the Animal collection in MongoDB."""

    def __init__(self, username, password,
                 host="localhost", port=27017,
                 db_name="aac", collection_name="animals"):
        """
        Open an authenticated connection to MongoDB and bind to the
        requested database and collection.

        :param username: MongoDB account name (e.g. "aacuser")
        :param password: password for that account
        :param host: MongoDB host (Codio runs it locally)
        :param port: MongoDB port (default 27017)
        :param db_name: database to use (default "aac")
        :param collection_name: collection to use (default "animals")
        """
        # aacuser was created in the admin database, so authenticate there
        self.client = MongoClient(
            host=host,
            port=port,
            username=username,
            password=password,
            authSource="admin",
        )
        self.database = self.client[db_name]
        self.collection = self.database[collection_name]

    def get_next_rec_num(self):
        """
        Find the next available record number for a new document.

        :return: highest existing rec_num + 1, or 1 if none exist
        """
        try:
            # Sort descending on rec_num and take only the top document
            cursor = (self.collection.find({"rec_num": {"$exists": True}},
                                           {"rec_num": 1})
                      .sort("rec_num", -1)
                      .limit(1))
            top = list(cursor)
            return int(top[0]["rec_num"]) + 1 if top else 1
        except (PyMongoError, ValueError, TypeError) as error:
            print(f"Could not determine next rec_num: {error}")
            return None

    def create(self, data):
        """
        Insert a single document into the collection.

        :param data: dict of key/value pairs accepted by insert_one()
        :return: True if the insert was acknowledged, otherwise False
        """
        # Reject empty or non-dict input before touching the database
        if not data or not isinstance(data, dict):
            print("Create failed: data must be a non-empty dictionary.")
            return False

        try:
            # Assign the next record number if the caller didn't supply one
            if "rec_num" not in data:
                next_num = self.get_next_rec_num()
                if next_num is not None:
                    data["rec_num"] = next_num

            result = self.collection.insert_one(data)
            # acknowledged is True when the server confirmed the write
            return result.acknowledged
        except PyMongoError as error:
            print(f"Create failed: {error}")
            return False

    def read(self, query, projection=None):
        """
        Query the collection for every document matching the lookup.

        :param query: dict of key/value pairs passed to find()
        :param projection: optional dict choosing which fields to return,
                           such as {"name": 1, "breed": 1}. None returns
                           every field.
        :return: list of matching documents, or an empty list on error
        """
        # find() needs a dict; an empty dict {} would match all documents
        if query is None or not isinstance(query, dict):
            print("Read failed: query must be a dictionary.")
            return []

        # A projection, when given, must also be a dict
        if projection is not None and not isinstance(projection, dict):
            print("Read failed: projection must be a dictionary.")
            return []

        try:
            # find() returns a cursor; list() pulls every result off it
            cursor = self.collection.find(query, projection)
            return list(cursor)
        except PyMongoError as error:
            print(f"Read failed: {error}")
            return []

    def update(self, query, new_values):
        """
        Change every document that matches the lookup.

        :param query: dict of key/value pairs used to find the documents
        :param new_values: dict accepted by update_many(), such as
                           {"$set": {"color": "Black"}}. A plain dict with
                           no "$" operator is wrapped in "$set" for you.
        :return: number of documents modified, or 0 on error
        """
        # Both arguments must be dictionaries
        if not isinstance(query, dict) or not isinstance(new_values, dict):
            print("Update failed: query and new_values must be dictionaries.")
            return 0

        # An empty query would change every document, so refuse it
        if not query:
            print("Update failed: query must not be empty.")
            return 0

        # Nothing to change means nothing to do
        if not new_values:
            print("Update failed: new_values must not be empty.")
            return 0

        # update_many() needs operators like $set; add one if missing
        if not any(key.startswith("$") for key in new_values):
            new_values = {"$set": new_values}

        try:
            result = self.collection.update_many(query, new_values)
            # modified_count only counts documents that actually changed
            return result.modified_count
        except PyMongoError as error:
            print(f"Update failed: {error}")
            return 0

    def delete(self, query):
        """
        Remove every document that matches the lookup.

        :param query: dict of key/value pairs used to find the documents
        :return: number of documents removed, or 0 on error
        """
        # The query must be a dictionary
        if not isinstance(query, dict):
            print("Delete failed: query must be a dictionary.")
            return 0

        # An empty query would wipe the whole collection, so refuse it
        if not query:
            print("Delete failed: query must not be empty.")
            return 0

        try:
            result = self.collection.delete_many(query)
            # deleted_count is how many documents were removed
            return result.deleted_count
        except PyMongoError as error:
            print(f"Delete failed: {error}")
            return 0