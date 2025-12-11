#!/usr/bin/env python3
"""
Run script for the Vehicle Parking Management System
"""

if __name__ == "__main__":
    import sys
    import os
    
    # Add src directory to Python path
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
    
    # Import and run the main application
    from app import app
    
    # Run the Flask application
    app.run(debug=True, host='0.0.0.0', port=5003)