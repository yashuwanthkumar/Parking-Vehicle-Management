#!/usr/bin/env python3
"""
Script to show the contents of the MongoDB database for the Vehicle Parking Management System
"""

import pymongo
from mongo_config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME

def show_database_contents():
    """Show the contents of the MongoDB database"""
    try:
        print("Connecting to MongoDB...")
        print(f"URI: {MONGO_URI}")
        print(f"Database: {DATABASE_NAME}")
        print(f"Collection: {COLLECTION_NAME}")
        print("-" * 50)
        
        # Connect to MongoDB
        client = pymongo.MongoClient(MONGO_URI)
        
        # Access database and collection
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]
        
        # Get database statistics
        stats = db.command("dbStats")
        print(f"Database Size: {stats.get('dataSize', 0)} bytes")
        print(f"Collections: {stats.get('collections', 0)}")
        print(f"Objects: {stats.get('objects', 0)}")
        print("-" * 50)
        
        # Count documents
        total_count = collection.count_documents({})
        parked_count = collection.count_documents({"status": "PARKED"})
        exited_count = collection.count_documents({"status": "EXITED"})
        
        print(f"Total Records: {total_count}")
        print(f"Currently Parked: {parked_count}")
        print(f"Exited Vehicles: {exited_count}")
        print("-" * 50)
        
        # Show all documents
        print("All Parking Records:")
        print("=" * 80)
        
        documents = list(collection.find().sort("entry_time", -1).limit(20))
        
        if not documents:
            print("No records found in the database.")
        else:
            print(f"{'ID':<24} {'Vehicle No':<12} {'Owner Name':<20} {'Slot':<6} {'Entry Time':<20} {'Exit Time':<20} {'Status':<10}")
            print("-" * 80)
            
            for doc in documents:
                exit_time = doc.get('exit_time', 'N/A') or 'N/A'
                print(f"{str(doc['_id']):<24} {doc['vehicle_no']:<12} {doc['owner_name']:<20} {doc['slot_no']:<6} {doc['entry_time']:<20} {exit_time:<20} {doc['status']:<10}")
        
        # Close connection
        client.close()
        print("\n" + "=" * 80)
        print("Database connection closed.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    show_database_contents()