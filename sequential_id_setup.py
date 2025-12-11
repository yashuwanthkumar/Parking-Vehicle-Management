#!/usr/bin/env python3
"""
Script to add sequential IDs to existing MongoDB records
"""

import pymongo
from mongo_config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME

def add_sequential_ids():
    """Add sequential IDs to all existing records"""
    try:
        print("Connecting to MongoDB...")
        
        # Connect to MongoDB
        client = pymongo.MongoClient(MONGO_URI)
        
        # Access database and collection
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]
        
        # Get all records sorted by entry time
        records = list(collection.find().sort("entry_time", 1))
        
        print(f"Found {len(records)} records to update")
        
        # Add sequential IDs
        for i, record in enumerate(records, 1):
            # Update the record with a sequential ID
            collection.update_one(
                {"_id": record["_id"]},
                {"$set": {"seq_id": i}}
            )
            print(f"Updated record {record['_id']} with seq_id: {i}")
        
        # Create an index on seq_id for better performance
        collection.create_index("seq_id")
        
        print("Sequential IDs added successfully!")
        
        # Show updated records
        print("\nUpdated records:")
        updated_records = list(collection.find().sort("seq_id", 1))
        for record in updated_records:
            print(f"seq_id: {record.get('seq_id', 'N/A')} | _id: {record['_id']} | Vehicle: {record['vehicle_no']}")
        
        # Close connection
        client.close()
        print("\nDatabase connection closed.")
        
    except Exception as e:
        print(f"Error: {e}")

def show_records_with_seq_ids():
    """Show records with their sequential IDs"""
    try:
        # Connect to MongoDB
        client = pymongo.MongoClient(MONGO_URI)
        
        # Access database and collection
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]
        
        # Get records with sequential IDs
        records = list(collection.find().sort("seq_id", 1))
        
        print("Records with Sequential IDs:")
        print("=" * 80)
        print(f"{'Seq ID':<8} {'MongoDB ID':<24} {'Vehicle No':<12} {'Owner Name':<20} {'Slot':<6} {'Status':<10}")
        print("-" * 80)
        
        for record in records:
            seq_id = record.get('seq_id', 'N/A')
            mongo_id = str(record['_id'])[:8] + "..."  # Truncate for display
            print(f"{seq_id:<8} {mongo_id:<24} {record['vehicle_no']:<12} {record['owner_name']:<20} {record['slot_no']:<6} {record['status']:<10}")
        
        client.close()
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("Sequential ID Solution for MongoDB Records")
    print("=" * 50)
    
    # Add sequential IDs to existing records
    add_sequential_ids()
    
    print("\n" + "=" * 50)
    
    # Show records with sequential IDs
    show_records_with_seq_ids()