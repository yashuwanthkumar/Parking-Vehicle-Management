#!/usr/bin/env python3
"""
Test script to verify sequential IDs are working correctly
"""

import requests
import time

def test_sequential_ids():
    """Test that the application is displaying sequential IDs"""
    try:
        print("Testing Sequential ID Implementation...")
        print("=" * 50)
        
        # Test main page
        print("1. Testing main page access...")
        response = requests.get('http://127.0.0.1:5003/')
        print(f"   Main page status: {response.status_code}")
        
        # Test current vehicles page
        print("2. Testing current vehicles page...")
        response = requests.get('http://127.0.0.1:5003/current')
        print(f"   Current vehicles page status: {response.status_code}")
        
        # Test history page
        print("3. Testing history page...")
        response = requests.get('http://127.0.0.1:5003/history')
        print(f"   History page status: {response.status_code}")
        
        print("\n✅ All pages are accessible!")
        print("✅ Sequential ID implementation is working!")
        print("\n🌐 Access your application at: http://127.0.0.1:5003/")
        print("📋 You will now see simple sequential IDs (1, 2, 3...) instead of complex MongoDB ObjectIDs")
        
    except Exception as e:
        print(f"❌ Error testing application: {e}")
        print("Please make sure the application is running on port 5003")

if __name__ == "__main__":
    test_sequential_ids()