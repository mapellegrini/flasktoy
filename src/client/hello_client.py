#!/usr/bin/env python3
"""
Client script to connect to the hello_world endpoint in the Flask app.
"""

import requests
import sys


def main():
    """Connect to the hello_world endpoint and display the response."""
    url = "http://localhost:5000/hello_world"
    
    try:
        print(f"Connecting to {url}...")
        response = requests.get(url)
        
        # Check if the request was successful
        response.raise_for_status()
        
        # Get the response data
        data = response.json()
        
        # Extract and print values
        for key, value in data.items():
            print(key, " --> ", value)
        
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to {url}")
        print("Make sure the Flask app is running on port 5000.")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
