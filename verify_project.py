#!/usr/bin/env python3
"""Verify project completeness"""

import os
import sys

REQUIRED_FILES = [
    'config.py',
    'models.py', 
    'scraper.py',
    'database.py',
    'main.py',
    'test_scraper.py',
    'setup.py',
    'export_data.py',
    'utils.py',
    'examples.py',
    'requirements.txt',
    '.env.example',
    '.gitignore',
    'LICENSE',
    'README.md',
    'QUICKSTART.md',
    'DATABASE_SCHEMA.md',
    'CONTRIBUTING.md',
    'PROJECT_SUMMARY.md',
    'install.sh'
]

def verify_files():
    missing = []
    for file in REQUIRED_FILES:
        if not os.path.exists(file):
            missing.append(file)
    return missing

def main():
    print("Verifying project structure...")
    print("=" * 50)
    
    missing = verify_files()
    
    if missing:
        print(f"❌ Missing {len(missing)} file(s):")
        for f in missing:
            print(f"  - {f}")
        sys.exit(1)
    else:
        print(f"✅ All {len(REQUIRED_FILES)} required files present")
        
    print("\nProject structure verified successfully!")
    print("=" * 50)
    
if __name__ == "__main__":
    main()
