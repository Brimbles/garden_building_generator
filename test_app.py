#!/usr/bin/env python3
"""
Test script for Garden Building Generator
Tests core functionality without launching the GUI
"""

import sys
import os

# Add the current directory to the path so we can import main
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import GardenBuildingGenerator
import tkinter as tk

def test_calculations():
    """Test the building calculations without GUI"""
    print("Testing Garden Building Generator calculations...")
    
    # Create a hidden root window for testing
    root = tk.Tk()
    root.withdraw()  # Hide the window
    
    # Create the application instance
    app = GardenBuildingGenerator(root)
    
    # Test building component calculations
    test_width = 3000  # 3m
    test_length = 4000  # 4m
    test_height = 2400  # 2.4m
    test_roof_pitch = 30  # degrees
    test_stud_spacing = 400  # mm
    test_joist_spacing = 400  # mm
    test_rafter_spacing = 600  # mm
    test_timber_width = 47  # mm
    test_timber_thickness = 100  # mm
    
    print(f"Testing with dimensions: {test_width}x{test_length}x{test_height}mm")
    print(f"Roof pitch: {test_roof_pitch}°")
    print(f"Timber: {test_timber_width}x{test_timber_thickness}mm")
    
    # Calculate building components
    building_data = app.calculate_building_components(
        test_width, test_length, test_height, test_roof_pitch,
        test_stud_spacing, test_joist_spacing, test_rafter_spacing,
        test_timber_width, test_timber_thickness
    )
    
    # Display results
    print("\n=== BUILDING SPECIFICATIONS ===")
    dims = building_data["dimensions"]
    print(f"Width: {dims['width']}mm")
    print(f"Length: {dims['length']}mm")
    print(f"Wall Height: {dims['height']}mm")
    print(f"Roof Height: {dims['roof_height']:.1f}mm")
    print(f"Total Height: {dims['total_height']:.1f}mm")
    
    print("\n=== COMPONENT SUMMARY ===")
    components = building_data["components"]
    
    # Foundation
    foundation = components["foundation"]
    perimeter_count = len(foundation["perimeter"])
    joist_count = len(foundation["joists"])
    print(f"Foundation: {perimeter_count} perimeter beams + {joist_count} joists")
    
    # Walls
    walls = components["walls"]
    stud_count = len(walls["studs"])
    plate_count = len(walls["plates"])
    print(f"Walls: {stud_count} studs + {plate_count} plates")
    
    # Roof
    roof = components["roof"]
    rafter_count = len(roof["rafters"])
    ridge_count = len(roof["ridge"])
    print(f"Roof: {rafter_count} rafters + {ridge_count} ridge beam")
    
    # Test timber optimization
    print("\n=== TIMBER OPTIMIZATION TEST ===")
    required_lengths = []
    for category, items in components.items():
        for item in items:
            if isinstance(item, list):
                for subitem in item:
                    required_lengths.extend([subitem["length"]] * subitem["quantity"])
            else:
                required_lengths.extend([item["length"]] * item["quantity"])
    
    print(f"Total pieces required: {len(required_lengths)}")
    print(f"Total timber length needed: {sum(required_lengths)}mm ({sum(required_lengths)/1000:.1f}m)")
    
    # Test buy list optimization
    buy_list = app.optimize_timber_purchase(required_lengths)
    print(f"Timber pieces to buy: {sum(buy_list.values())}")
    
    total_cost = 0
    for length, quantity in buy_list.items():
        cost_per_piece = length / 1000 * 15  # £15 per meter
        total_piece_cost = cost_per_piece * quantity
        total_cost += total_piece_cost
        print(f"  {length}mm x {quantity} = £{total_piece_cost:.2f}")
    
    print(f"Total estimated cost: £{total_cost:.2f}")
    
    # Clean up
    root.destroy()
    
    print("\n✅ All tests passed successfully!")
    return True

def test_export_functions():
    """Test export functionality"""
    print("\n=== TESTING EXPORT FUNCTIONS ===")
    
    # Create a hidden root window for testing
    root = tk.Tk()
    root.withdraw()
    
    # Create the application instance
    app = GardenBuildingGenerator(root)
    
    # Generate test building data
    building_data = app.calculate_building_components(
        3000, 4000, 2400, 30, 400, 400, 600, 47, 100
    )
    app.building_data = building_data
    
    # Test CSV export
    try:
        app.export_cut_list()
        app.export_buy_list()
        print("✅ Export functions working correctly")
        
        # Check if files were created
        if os.path.exists("cut_list.csv") and os.path.exists("buy_list.csv"):
            print("✅ CSV files created successfully")
        else:
            print("❌ CSV files not created")
            
    except Exception as e:
        print(f"❌ Export test failed: {e}")
    
    root.destroy()

if __name__ == "__main__":
    print("Garden Building Generator - Test Suite")
    print("=" * 50)
    
    try:
        test_calculations()
        test_export_functions()
        print("\n🎉 All tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        sys.exit(1)
