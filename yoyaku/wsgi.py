#!/usr/bin/env python3
"""
WSGI entry point for the yoyaku Flask application.
This file is used by Apache mod_wsgi to serve the Flask app.
"""

import sys
import os

# Add the application directory to Python path
sys.path.insert(0, '/home/pi')

# Import the Flask application
from main import application

# WSGI callable object for mod_wsgi
if __name__ == "__main__":
    application.run()