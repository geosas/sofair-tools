import sys
import os
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
application = create_app()