#!/usr/bin/env python3
"""
Simple launch script for Garden Building Generator
Handles potential import errors gracefully
"""

import sys
import os

def check_dependencies():
    """Check if all required dependencies are available"""
    missing_deps = []
    
    try:
        import tkinter
        print("✅ tkinter available")
    except ImportError:
        missing_deps.append("tkinter")
        print("❌ tkinter not available")
    
    try:
        import numpy
        print("✅ numpy available")
    except ImportError:
        missing_deps.append("numpy")
        print("❌ numpy not available")
    
    try:
        import matplotlib
        print("✅ matplotlib available")
    except ImportError:
        missing_deps.append("matplotlib")
        print("❌ matplotlib not available")
    
    try:
        import PIL
        print("✅ Pillow available")
    except ImportError:
        missing_deps.append("Pillow")
        print("❌ Pillow not available")
    
    return missing_deps

def install_dependencies():
    """Provide instructions for installing missing dependencies"""
    print("\n📦 To install missing dependencies, run:")
    print("pip3 install numpy matplotlib pillow")
    print("\nNote: tkinter is usually included with Python")

def main():
    print("Garden Building Generator - Dependency Check")
    print("=" * 50)
    
    missing = check_dependencies()
    
    if missing:
        print(f"\n❌ Missing dependencies: {', '.join(missing)}")
        install_dependencies()
        return False
    
    print("\n✅ All dependencies available!")
    print("Launching application...")
    
    try:
        # Import and run the simplified application
        from main_simple import main as run_app
        run_app()
        return True
    except Exception as e:
        print(f"\n❌ Failed to launch application: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
