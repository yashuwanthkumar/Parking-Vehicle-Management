import pymongo
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from bson import ObjectId
from mongo_config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this in production

# MongoDB client
client = None
db = None
collection = None

def init_db():
    """Initialize the MongoDB connection"""
    global client, db, collection
    
    try:
        client = pymongo.MongoClient(MONGO_URI)
        # Test the connection
        client.admin.command('ping')
        print("MongoDB connection successful!")
        
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]
        
        # Create indexes for better performance
        collection.create_index("vehicle_no")
        collection.create_index("owner_name")
        collection.create_index("slot_no")
        collection.create_index("status")
        collection.create_index("seq_id")  # Index for sequential IDs
        
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        raise e

# Initialize the database when the app starts
with app.app_context():
    init_db()

def get_next_seq_id():
    """Get the next sequential ID for new records"""
    try:
        # Find the highest seq_id and increment by 1
        last_record = collection.find_one(sort=[("seq_id", -1)])
        if last_record and "seq_id" in last_record:
            return last_record["seq_id"] + 1
        else:
            return 1
    except Exception:
        # If there's any error, fallback to 1
        return 1

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/park', methods=['GET', 'POST'])
def park():
    """Park a new vehicle"""
    if request.method == 'POST':
        vehicle_no = request.form['vehicle_no'].strip()
        owner_name = request.form['owner_name'].strip()
        slot_no = request.form['slot_no']
        
        # Validation
        if not vehicle_no:
            flash('Vehicle number is required!', 'error')
            return render_template('park.html')
        
        if not owner_name:
            flash('Owner name is required!', 'error')
            return render_template('park.html')
        
        try:
            slot_no = int(slot_no)
        except ValueError:
            flash('Slot number must be an integer!', 'error')
            return render_template('park.html')
        
        # Insert into MongoDB with sequential ID
        entry_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "PARKED"
        seq_id = get_next_seq_id()
        
        try:
            document = {
                "seq_id": seq_id,
                "vehicle_no": vehicle_no,
                "owner_name": owner_name,
                "slot_no": slot_no,
                "entry_time": entry_time,
                "exit_time": None,
                "status": status
            }
            
            result = collection.insert_one(document)
            flash(f'Vehicle parked successfully! Record ID: {seq_id}', 'success')
            return redirect(url_for('current'))
        except Exception as e:
            flash(f'Error parking vehicle: {str(e)}', 'error')
            return render_template('park.html')
    
    return render_template('park.html')

@app.route('/current')
def current():
    """View currently parked vehicles"""
    try:
        records = list(collection.find({"status": "PARKED"}).sort("slot_no", 1))
        # Convert ObjectId to string for template rendering
        for record in records:
            record['_id'] = str(record['_id'])
        return render_template('current.html', records=records)
    except Exception as e:
        flash(f'Error fetching current vehicles: {str(e)}', 'error')
        return render_template('current.html', records=[])

@app.route('/history')
def history():
    """View complete parking history"""
    try:
        records = list(collection.find().sort("entry_time", -1))
        # Convert ObjectId to string for template rendering
        for record in records:
            record['_id'] = str(record['_id'])
        return render_template('history.html', records=records)
    except Exception as e:
        flash(f'Error fetching parking history: {str(e)}', 'error')
        return render_template('history.html', records=[])

@app.route('/search', methods=['GET', 'POST'])
def search():
    """Search parking records"""
    records = []
    search_type = None
    search_term = None
    
    if request.method == 'POST':
        search_type = request.form['search_type']
        search_term = request.form['search_term'].strip()
        
        try:
            if search_type == 'vehicle_no' and search_term:
                records = list(collection.find({"vehicle_no": {"$regex": search_term, "$options": "i"}}).sort("entry_time", -1))
            elif search_type == 'owner_name' and search_term:
                records = list(collection.find({"owner_name": {"$regex": search_term, "$options": "i"}}).sort("entry_time", -1))
            elif search_type == 'slot_no' and search_term:
                try:
                    slot_no = int(search_term)
                    records = list(collection.find({"slot_no": slot_no}).sort("entry_time", -1))
                except ValueError:
                    flash('Slot number must be an integer!', 'error')
                    return render_template('search.html', records=[], search_type=search_type, search_term=search_term)
            else:
                flash('Please provide a search term!', 'error')
                return render_template('search.html', records=[], search_type=search_type, search_term=search_term)
            
            # Convert ObjectId to string for template rendering
            for record in records:
                record['_id'] = str(record['_id'])
            
            if not records:
                flash('No records found matching your search criteria.', 'info')
        except Exception as e:
            flash(f'Error searching records: {str(e)}', 'error')
            return render_template('search.html', records=[], search_type=search_type, search_term=search_term)
    
    return render_template('search.html', records=records, search_type=search_type, search_term=search_term)

@app.route('/update/<record_id>', methods=['GET', 'POST'])
def update(record_id):
    """Update a parking record"""
    try:
        # Try to find by seq_id first (for user-friendly IDs)
        record = collection.find_one({"seq_id": int(record_id), "status": "PARKED"})
        if not record:
            # Fallback to MongoDB _id
            record = collection.find_one({"_id": ObjectId(record_id), "status": "PARKED"})
        
        if not record:
            flash('Record not found or vehicle is not currently parked!', 'error')
            return redirect(url_for('current'))
        
        # Convert ObjectId to string for template rendering
        record['_id'] = str(record['_id'])
        
        if request.method == 'POST':
            new_owner_name = request.form['owner_name'].strip()
            new_slot_no = request.form['slot_no'].strip()
            
            # Prepare updates
            updates = {}
            
            if new_owner_name:
                updates["owner_name"] = new_owner_name
            
            if new_slot_no:
                try:
                    updates["slot_no"] = int(new_slot_no)
                except ValueError:
                    flash('Slot number must be an integer!', 'error')
                    return render_template('update.html', record=record)
            
            if not updates:
                flash('No changes made.', 'info')
                return render_template('update.html', record=record)
            
            # Update the record
            collection.update_one({"_id": ObjectId(record['_id'])}, {"$set": updates})
            
            flash('Record updated successfully!', 'success')
            return redirect(url_for('current'))
        
        return render_template('update.html', record=record)
    except Exception as e:
        flash(f'Error updating record: {str(e)}', 'error')
        return redirect(url_for('current'))

@app.route('/unpark/<record_id>')
def unpark(record_id):
    """Unpark a vehicle"""
    try:
        # Try to find by seq_id first (for user-friendly IDs)
        record = collection.find_one({"seq_id": int(record_id), "status": "PARKED"})
        if not record:
            # Fallback to MongoDB _id
            record = collection.find_one({"_id": ObjectId(record_id), "status": "PARKED"})
        
        if not record:
            flash('Record not found or vehicle is already exited!', 'error')
            return redirect(url_for('current'))
        
        # Convert ObjectId to string for template rendering
        record['_id'] = str(record['_id'])
        
        # Set exit time and change status
        exit_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "EXITED"
        
        collection.update_one(
            {"_id": ObjectId(record['_id'])}, 
            {"$set": {"exit_time": exit_time, "status": status}}
        )
        
        flash(f'Vehicle {record["vehicle_no"]} unparked successfully!', 'success')
        return redirect(url_for('current'))
    except Exception as e:
        flash(f'Error unparking vehicle: {str(e)}', 'error')
        return redirect(url_for('current'))

@app.route('/delete/<record_id>')
def delete(record_id):
    """Delete a parking record"""
    try:
        # Try to find by seq_id first (for user-friendly IDs)
        record = collection.find_one({"seq_id": int(record_id)})
        if not record:
            # Fallback to MongoDB _id
            record = collection.find_one({"_id": ObjectId(record_id)})
        
        if not record:
            flash('Record not found!', 'error')
            return redirect(url_for('history'))
        
        # Convert ObjectId to string for template rendering
        record['_id'] = str(record['_id'])
        
        # Delete the record
        collection.delete_one({"_id": ObjectId(record['_id'])})
        
        flash('Record deleted successfully!', 'success')
        return redirect(url_for('history'))
    except Exception as e:
        flash(f'Error deleting record: {str(e)}', 'error')
        return redirect(url_for('history'))

@app.route('/api/current')
def api_current():
    """API endpoint for currently parked vehicles"""
    try:
        records = list(collection.find({"status": "PARKED"}).sort("slot_no", 1))
        # Convert ObjectId to string and prepare for JSON serialization
        result = []
        for record in records:
            result.append({
                'seq_id': record.get('seq_id', 'N/A'),
                '_id': str(record['_id']),
                'vehicle_no': record['vehicle_no'],
                'owner_name': record['owner_name'],
                'slot_no': record['slot_no'],
                'entry_time': record['entry_time']
            })
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    try:
        # Initialize database
        init_db()
        # Run the Flask app on port 5003 to avoid conflicts
        app.run(debug=True, host='0.0.0.0', port=5003)
        print("MongoDB application with sequential IDs started on http://127.0.0.1:5003")
    except Exception as e:
        print(f"Failed to start application: {e}")
        print("Please make sure MongoDB is running and the connection settings are correct.")