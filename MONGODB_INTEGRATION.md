# Vehicle Parking Management System - MongoDB Version

A professional web-based CRUD application built with Python Flask and MongoDB for managing vehicle parking entries.

## 🗄️ MongoDB Setup

Before running this application, you need to have MongoDB installed and running.

### Option 1: Local MongoDB Installation
1. Download and install MongoDB from [mongodb.com](https://www.mongodb.com/try/download/community)
2. Start the MongoDB service

### Option 2: Docker (Recommended for testing)
```bash
docker run --name mongodb -p 27017:27017 -d mongo
```

### Option 3: MongoDB Atlas (Cloud)
1. Sign up at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free cluster
3. Get your connection string

## ⚙️ Configuration

Edit `mongo_config.py` to match your MongoDB setup:

```python
# For local MongoDB
MONGO_URI = "mongodb://localhost:27017/"

# For MongoDB Atlas
# MONGO_URI = "mongodb+srv://username:password@cluster.mongodb.net/"

DATABASE_NAME = "parking_system"
COLLECTION_NAME = "parking_entries"
```

## 📦 Installation

1. Install required packages:
   ```bash
   pip install flask pymongo
   ```

2. Configure MongoDB connection in `mongo_config.py`

## ▶️ Running the Application

```bash
python mongo_app.py
```

The application will be available at: http://127.0.0.1:5001

## 🏗️ Technical Architecture

- **Backend**: Python Flask with PyMongo
- **Database**: MongoDB
- **Frontend**: Same templates as the SQLite version (HTML, Bootstrap 5)
- **Connection**: MongoClient with connection pooling

## 🔧 Key Differences from SQLite Version

### Database Operations
- **SQLite**: SQL queries with JOINs and complex WHERE clauses
- **MongoDB**: Document-based queries with filters and aggregations

### Data Model
- **SQLite**: Relational with fixed schema
- **MongoDB**: Flexible document model with dynamic schema

### Query Examples
```python
# SQLite
cursor.execute("SELECT * FROM parking_entries WHERE status = 'PARKED' ORDER BY slot_no")

# MongoDB
collection.find({"status": "PARKED"}).sort("slot_no", 1)
```

## 🔄 Migration from SQLite

If you want to migrate existing data from SQLite to MongoDB:

1. Export data from SQLite:
   ```sql
   .output parking_data.json
   .mode json
   SELECT * FROM parking_entries;
   ```

2. Import to MongoDB:
   ```bash
   mongoimport --db parking_system --collection parking_entries --file parking_data.json
   ```

## 🛠️ MongoDB Specific Features

### Indexes
The application automatically creates indexes on:
- `vehicle_no`
- `owner_name`
- `slot_no`
- `status`

### Document Structure
```json
{
  "_id": ObjectId("..."),
  "vehicle_no": "KA01MG1234",
  "owner_name": "John Smith",
  "slot_no": 101,
  "entry_time": "2025-12-10 15:30:45",
  "exit_time": null,
  "status": "PARKED"
}
```

## 📊 API Endpoints

All endpoints are the same as the SQLite version:
- `GET /` - Dashboard
- `GET/POST /park` - Park new vehicle
- `GET /current` - View currently parked vehicles
- `GET /history` - View parking history
- `GET/POST /search` - Search records
- `GET/POST /update/<id>` - Update record
- `GET /unpark/<id>` - Unpark vehicle
- `GET /delete/<id>` - Delete record
- `GET /api/current` - JSON API for current vehicles

## 🚀 Performance Benefits

### MongoDB Advantages
- Horizontal scaling capabilities
- Flexible schema for future enhancements
- Built-in replication and sharding
- Rich query language
- Better performance for document-based operations

### Indexing
MongoDB automatically creates indexes for better query performance:
```python
collection.create_index("vehicle_no")
collection.create_index("owner_name")
collection.create_index("slot_no")
collection.create_index("status")
```

## 🔒 Data Integrity

- Atomic operations for consistency
- Duplicate detection through queries
- Validation at application level
- Error handling for connection issues

## 📁 Project Structure

```
├── mongo_app.py          # Main Flask application with MongoDB
├── mongo_config.py       # MongoDB configuration
├── MONGODB_README.md     # This file
├── templates/            # Shared HTML templates
│   ├── base.html
│   ├── index.html
│   ├── park.html
│   ├── current.html
│   ├── history.html
│   ├── search.html
│   └── update.html
└── ...                   # Other shared files
```

## ⚠️ Troubleshooting

### Common Issues

1. **Connection Refused**:
   - Ensure MongoDB is running
   - Check connection string in `mongo_config.py`

2. **Authentication Failed**:
   - Verify username/password for MongoDB Atlas
   - Check IP whitelist for MongoDB Atlas

3. **Module Not Found**:
   ```bash
   pip install pymongo flask
   ```

4. **Port Conflict**:
   - The MongoDB version runs on port 5001 to avoid conflict with SQLite version

### Testing Connection
```python
import pymongo

try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    client.admin.command('ping')
    print("MongoDB connection successful!")
except Exception as e:
    print(f"Connection failed: {e}")
```

## 🔄 Future Enhancements

1. **Aggregation Pipelines**: For complex reporting
2. **Change Streams**: For real-time updates
3. **GridFS**: For storing vehicle images
4. **Geospatial Queries**: For multi-location parking systems

Enjoy using the MongoDB-powered Vehicle Parking Management System!