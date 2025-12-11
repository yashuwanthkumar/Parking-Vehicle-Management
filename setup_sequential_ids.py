#!/usr/bin/env python3
"""
Setup script to add sequential IDs to existing MongoDB records
"""

if __name__ == "__main__":
    import sys
    import os
    
    # Add src directory to Python path
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
    
    # Import and run the sequential ID setup
    from sequential_id_setup import add_sequential_ids
    
    # Run the setup function
    add_sequential_ids()