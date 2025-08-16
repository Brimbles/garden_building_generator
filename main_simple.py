import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
import json
import os

class GardenBuildingGeneratorSimple:
    def __init__(self, root):
        self.root = root
        self.root.title("Garden Building Generator (Simple)")
        self.root.geometry("1000x700")
        
        # Default timber specifications
        self.timber_specs = {
            "standard_lengths": [2400, 3000, 3600, 4200, 4800],  # mm
            "standard_widths": [47, 75, 100, 125, 150],  # mm
            "standard_thicknesses": [47, 75, 100],  # mm
            "stud_spacing": 400,  # mm - standard stud spacing
            "joist_spacing": 400,  # mm - standard joist spacing
            "rafter_spacing": 600,  # mm - standard rafter spacing
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # Create main frames
        left_frame = ttk.Frame(self.root, padding="10")
        left_frame.grid(row=0, column=0, sticky="nsew")
        
        right_frame = ttk.Frame(self.root, padding="10")
        right_frame.grid(row=0, column=1, sticky="nsew")
        
        # Configure grid weights
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Left frame - Input controls
        self.setup_input_controls(left_frame)
        
        # Right frame - Output display
        self.setup_output_display(right_frame)
        
    def setup_input_controls(self, parent):
        # Building dimensions
        dim_frame = ttk.LabelFrame(parent, text="Building Dimensions", padding="10")
        dim_frame.pack(fill="x", pady=(0, 10))
        
        # Width
        ttk.Label(dim_frame, text="Width (mm):").grid(row=0, column=0, sticky="w", pady=2)
        self.width_var = tk.StringVar(value="3000")
        self.width_entry = ttk.Entry(dim_frame, textvariable=self.width_var, width=15)
        self.width_entry.grid(row=0, column=1, padx=(10, 0), pady=2)
        
        # Length
        ttk.Label(dim_frame, text="Length (mm):").grid(row=1, column=0, sticky="w", pady=2)
        self.length_var = tk.StringVar(value="4000")
        self.length_entry = ttk.Entry(dim_frame, textvariable=self.length_var, width=15)
        self.length_entry.grid(row=1, column=1, padx=(10, 0), pady=2)
        
        # Height
        ttk.Label(dim_frame, text="Height (mm):").grid(row=2, column=0, sticky="w", pady=2)
        self.height_var = tk.StringVar(value="2400")
        self.height_entry = ttk.Entry(dim_frame, textvariable=self.height_var, width=15)
        self.height_entry.grid(row=2, column=1, padx=(10, 0), pady=2)
        
        # Roof pitch
        ttk.Label(dim_frame, text="Roof Pitch (degrees):").grid(row=3, column=0, sticky="w", pady=2)
        self.roof_pitch_var = tk.StringVar(value="30")
        self.roof_pitch_entry = ttk.Entry(dim_frame, textvariable=self.roof_pitch_var, width=15)
        self.roof_pitch_entry.grid(row=3, column=1, padx=(10, 0), pady=2)
        
        # Timber specifications
        timber_frame = ttk.LabelFrame(parent, text="Timber Specifications", padding="10")
        timber_frame.pack(fill="x", pady=(0, 10))
        
        # Stud spacing
        ttk.Label(timber_frame, text="Stud Spacing (mm):").grid(row=0, column=0, sticky="w", pady=2)
        self.stud_spacing_var = tk.StringVar(value=str(self.timber_specs["stud_spacing"]))
        self.stud_spacing_entry = ttk.Entry(timber_frame, textvariable=self.stud_spacing_var, width=15)
        self.stud_spacing_entry.grid(row=0, column=1, padx=(10, 0), pady=2)
        
        # Joist spacing
        ttk.Label(timber_frame, text="Joist Spacing (mm):").grid(row=1, column=0, sticky="w", pady=2)
        self.joist_spacing_var = tk.StringVar(value=str(self.timber_specs["joist_spacing"]))
        self.joist_spacing_entry = ttk.Entry(timber_frame, textvariable=self.joist_spacing_var, width=15)
        self.joist_spacing_entry.grid(row=1, column=1, padx=(10, 0), pady=2)
        
        # Rafter spacing
        ttk.Label(timber_frame, text="Rafter Spacing (mm):").grid(row=2, column=0, sticky="w", pady=2)
        self.rafter_spacing_var = tk.StringVar(value=str(self.timber_specs["rafter_spacing"]))
        self.rafter_spacing_entry = ttk.Entry(timber_frame, textvariable=self.rafter_spacing_var, width=15)
        self.rafter_spacing_entry.grid(row=2, column=1, padx=(10, 0), pady=2)
        
        # Standard timber dimensions
        ttk.Label(timber_frame, text="Timber Width (mm):").grid(row=3, column=0, sticky="w", pady=2)
        self.timber_width_var = tk.StringVar(value="47")
        self.timber_width_entry = ttk.Entry(timber_frame, textvariable=self.timber_width_var, width=15)
        self.timber_width_entry.grid(row=3, column=1, padx=(10, 0), pady=2)
        
        ttk.Label(timber_frame, text="Timber Thickness (mm):").grid(row=4, column=0, sticky="w", pady=2)
        self.timber_thickness_var = tk.StringVar(value="100")
        self.timber_thickness_entry = ttk.Entry(timber_frame, textvariable=self.timber_thickness_var, width=15)
        self.timber_thickness_entry.grid(row=4, column=1, padx=(10, 0), pady=2)
        
        # Generate button
        generate_btn = ttk.Button(parent, text="Generate Building", command=self.generate_building)
        generate_btn.pack(fill="x", pady=10)
        
        # Export buttons
        export_frame = ttk.Frame(parent)
        export_frame.pack(fill="x", pady=(0, 10))
        
        export_cut_btn = ttk.Button(export_frame, text="Export Cut List", command=self.export_cut_list)
        export_cut_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        export_buy_btn = ttk.Button(export_frame, text="Export Buy List", command=self.export_buy_list)
        export_buy_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))
        
    def setup_output_display(self, parent):
        # Create notebook for tabs
        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True)
        
        # Building Summary tab
        self.summary_frame = ttk.Frame(notebook)
        notebook.add(self.summary_frame, text="Building Summary")
        
        # Cut List tab
        self.cut_list_frame = ttk.Frame(notebook)
        notebook.add(self.cut_list_frame, text="Cut List")
        
        # Buy List tab
        self.buy_list_frame = ttk.Frame(notebook)
        notebook.add(self.buy_list_frame, text="Buy List")
        
        # Initialize summary display
        self.setup_summary_display()
        
    def setup_summary_display(self):
        """Setup the building summary display with ASCII art"""
        self.summary_text = scrolledtext.ScrolledText(self.summary_frame, wrap=tk.WORD, height=20)
        self.summary_text.pack(fill="both", expand=True)
        
    def generate_building(self):
        try:
            # Get input values
            width = float(self.width_var.get())
            length = float(self.length_var.get())
            height = float(self.height_var.get())
            roof_pitch = float(self.roof_pitch_var.get())
            stud_spacing = float(self.stud_spacing_var.get())
            joist_spacing = float(self.joist_spacing_var.get())
            rafter_spacing = float(self.rafter_spacing_var.get())
            timber_width = float(self.timber_width_var.get())
            timber_thickness = float(self.timber_thickness_var.get())
            
            # Generate building components
            self.building_data = self.calculate_building_components(
                width, length, height, roof_pitch, stud_spacing, 
                joist_spacing, rafter_spacing, timber_width, timber_thickness
            )
            
            # Update displays
            self.update_summary_display()
            self.update_cut_list()
            self.update_buy_list()
            
            messagebox.showinfo("Success", "Building generated successfully!")
            
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")
    
    def calculate_building_components(self, width, length, height, roof_pitch, 
                                   stud_spacing, joist_spacing, rafter_spacing, 
                                   timber_width, timber_thickness):
        """Calculate all building components and their dimensions"""
        
        # Convert to radians
        roof_pitch_rad = np.radians(roof_pitch)
        
        # Calculate roof height
        roof_height = (width / 2) * np.tan(roof_pitch_rad)
        total_height = height + roof_height
        
        # Calculate number of components
        num_studs_width = int(width / stud_spacing) + 1
        num_studs_length = int(length / stud_spacing) + 1
        num_joists = int(length / joist_spacing) + 1
        num_rafters = int(length / rafter_spacing) + 1
        
        # Generate component lists
        components = {
            "foundation": {
                "perimeter": [
                    {"name": "Front Beam", "length": width, "quantity": 1},
                    {"name": "Back Beam", "length": width, "quantity": 1},
                    {"name": "Left Beam", "length": length, "quantity": 1},
                    {"name": "Right Beam", "length": length, "quantity": 1}
                ],
                "joists": [
                    {"name": f"Joist {i+1}", "length": width, "quantity": 1}
                    for i in range(num_joists)
                ]
            },
            "walls": {
                "studs": [
                    {"name": f"Stud {i+1}", "length": height, "quantity": 1}
                    for i in range(num_studs_width * 2 + num_studs_length * 2)
                ],
                "plates": [
                    {"name": "Bottom Plate Front", "length": width, "quantity": 1},
                    {"name": "Bottom Plate Back", "length": width, "quantity": 1},
                    {"name": "Bottom Plate Left", "length": length, "quantity": 1},
                    {"name": "Bottom Plate Right", "length": length, "quantity": 1},
                    {"name": "Top Plate Front", "length": width, "quantity": 1},
                    {"name": "Top Plate Back", "length": width, "quantity": 1},
                    {"name": "Top Plate Left", "length": length, "quantity": 1},
                    {"name": "Top Plate Right", "length": length, "quantity": 1}
                ]
            },
            "roof": {
                "rafters": [
                    {"name": f"Rafter {i+1}", "length": width / (2 * np.cos(roof_pitch_rad)), "quantity": 1}
                    for i in range(num_rafters)
                ],
                "ridge": [
                    {"name": "Ridge Beam", "length": length, "quantity": 1}
                ]
            }
        }
        
        return {
            "dimensions": {"width": width, "length": length, "height": height, 
                          "roof_height": roof_height, "total_height": total_height},
            "components": components,
            "timber_specs": {"width": timber_width, "thickness": timber_thickness}
        }
    
    def update_summary_display(self):
        """Update the building summary display with ASCII art and details"""
        if not hasattr(self, 'building_data'):
            return
            
        self.summary_text.delete(1.0, tk.END)
        
        dims = self.building_data["dimensions"]
        width, length, height, roof_height = (dims["width"], dims["length"], 
                                             dims["height"], dims["roof_height"])
        
        # Convert to meters for display
        width_m, length_m, height_m, roof_height_m = (width/1000, length/1000, 
                                                      height/1000, roof_height/1000)
        
        # Create ASCII art representation
        summary = f"""
╔══════════════════════════════════════════════════════════════╗
║                    GARDEN BUILDING SUMMARY                   ║
╚══════════════════════════════════════════════════════════════╝

BUILDING DIMENSIONS:
• Width:  {width_m:.1f}m ({width:.0f}mm)
• Length: {length_m:.1f}m ({length:.0f}mm)
• Height: {height_m:.1f}m ({height:.0f}mm)
• Roof Pitch: {self.roof_pitch_var.get()}°
• Roof Height: {roof_height_m:.1f}m ({roof_height:.0f}mm)
• Total Height: {dims['total_height']/1000:.1f}m ({dims['total_height']:.0f}mm)

TIMBER SPECIFICATIONS:
• Timber Width: {self.timber_width_var.get()}mm
• Timber Thickness: {self.timber_thickness_var.get()}mm
• Stud Spacing: {self.stud_spacing_var.get()}mm
• Joist Spacing: {self.joist_spacing_var.get()}mm
• Rafter Spacing: {self.rafter_spacing_var.get()}mm

BUILDING LAYOUT (Top View):
"""
        
        # Create a simple ASCII top view
        scale_factor = min(40 / width_m, 30 / length_m)  # Scale to fit in display
        display_width = int(width_m * scale_factor)
        display_length = int(length_m * scale_factor)
        
        for i in range(display_length + 2):
            if i == 0 or i == display_length + 1:
                summary += "┌" + "─" * display_width + "┐\n"
            else:
                summary += "│" + " " * display_width + "│\n"
        
        summary += f"""
BUILDING COMPONENTS:
• Foundation: 4 perimeter beams + {len(self.building_data['components']['foundation']['joists'])} joists
• Walls: {len(self.building_data['components']['walls']['studs'])} studs + {len(self.building_data['components']['walls']['plates'])} plates
• Roof: {len(self.building_data['components']['roof']['rafters'])} rafters + 1 ridge beam

TOTAL TIMBER REQUIRED:
• Total pieces: {self.calculate_total_pieces()}
• Total length: {self.calculate_total_length()/1000:.1f}m
• Estimated cost: £{self.calculate_estimated_cost():.2f}

Note: This is a simplified representation. Use the Cut List and Buy List tabs
for detailed component information and export functionality.
"""
        
        self.summary_text.insert(1.0, summary)
    
    def calculate_total_pieces(self):
        """Calculate total number of timber pieces"""
        total = 0
        for category, items in self.building_data["components"].items():
            for item in items:
                if isinstance(item, list):
                    for subitem in item:
                        total += subitem["quantity"]
                else:
                    total += item["quantity"]
        return total
    
    def calculate_total_length(self):
        """Calculate total timber length required"""
        total = 0
        for category, items in self.building_data["components"].items():
            for item in items:
                if isinstance(item, list):
                    for subitem in item:
                        total += subitem["length"] * subitem["quantity"]
                else:
                    total += item["length"] * item["quantity"]
        return total
    
    def calculate_estimated_cost(self):
        """Calculate estimated total cost"""
        total_length = self.calculate_total_length()
        return total_length / 1000 * 15  # £15 per meter
    
    def update_cut_list(self):
        """Update the cut list display"""
        if not hasattr(self, 'building_data'):
            return
            
        # Clear existing content
        for widget in self.cut_list_frame.winfo_children():
            widget.destroy()
        
        # Create treeview for cut list
        columns = ("Component", "Length (mm)", "Quantity", "Total Length (mm)")
        tree = ttk.Treeview(self.cut_list_frame, columns=columns, show="headings")
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Add data
        for category, items in self.building_data["components"].items():
            tree.insert("", "end", values=(f"--- {category.upper()} ---", "", "", ""), tags=("header",))
            tree.tag_configure("header", background="lightgray", font=("TkDefaultFont", 10, "bold"))
            
            for item in items:
                if isinstance(item, list):
                    for subitem in item:
                        total_length = subitem["length"] * subitem["quantity"]
                        tree.insert("", "end", values=(
                            subitem["name"],
                            f"{subitem['length']:.0f}",
                            subitem["quantity"],
                            f"{total_length:.0f}"
                        ))
                else:
                    total_length = item["length"] * item["quantity"]
                    tree.insert("", "end", values=(
                        item["name"],
                        f"{item['length']:.0f}",
                        item["quantity"],
                        f"{total_length:.0f}"
                    ))
        
        tree.pack(fill="both", expand=True)
    
    def update_buy_list(self):
        """Update the buy list display"""
        if not hasattr(self, 'building_data'):
            return
            
        # Clear existing content
        for widget in self.buy_list_frame.winfo_children():
            widget.destroy()
        
        # Calculate required timber lengths
        required_lengths = []
        for category, items in self.building_data["components"].items():
            for item in items:
                if isinstance(item, list):
                    for subitem in item:
                        required_lengths.extend([subitem["length"]] * subitem["quantity"])
                else:
                    required_lengths.extend([item["length"]] * item["quantity"])
        
        # Calculate optimal timber purchases
        buy_list = self.optimize_timber_purchase(required_lengths)
        
        # Create treeview for buy list
        columns = ("Standard Length (mm)", "Quantity", "Total Cost")
        tree = ttk.Treeview(self.buy_list_frame, columns=columns, show="headings")
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200)
        
        # Add data
        total_cost = 0
        for length, quantity in buy_list.items():
            # Estimate cost (this would be configurable)
            cost_per_piece = length / 1000 * 15  # £15 per meter as example
            total_piece_cost = cost_per_piece * quantity
            total_cost += total_piece_cost
            
            tree.insert("", "end", values=(
                f"{length}",
                quantity,
                f"£{total_piece_cost:.2f}"
            ))
        
        # Add total row
        tree.insert("", "end", values=("--- TOTAL ---", "", f"£{total_cost:.2f}"), tags=("total",))
        tree.tag_configure("total", background="lightblue", font=("TkDefaultFont", 10, "bold"))
        
        tree.pack(fill="both", expand=True)
    
    def optimize_timber_purchase(self, required_lengths):
        """Optimize timber purchase to minimize waste"""
        standard_lengths = self.timber_specs["standard_lengths"]
        buy_list = {}
        
        # Sort required lengths in descending order
        required_lengths.sort(reverse=True)
        
        # Simple greedy algorithm
        for length in required_lengths:
            # Find the smallest standard length that can accommodate this piece
            for std_length in standard_lengths:
                if std_length >= length:
                    if std_length not in buy_list:
                        buy_list[std_length] = 0
                    buy_list[std_length] += 1
                    break
        
        return buy_list
    
    def export_cut_list(self):
        """Export cut list to CSV"""
        if not hasattr(self, 'building_data'):
            messagebox.showwarning("Warning", "Please generate a building first")
            return
            
        try:
            filename = "cut_list.csv"
            with open(filename, 'w') as f:
                f.write("Component,Length (mm),Quantity,Total Length (mm)\n")
                
                for category, items in self.building_data["components"].items():
                    f.write(f"--- {category.upper()} ---\n")
                    
                    for item in items:
                        if isinstance(item, list):
                            for subitem in item:
                                total_length = subitem["length"] * subitem["quantity"]
                                f.write(f"{subitem['name']},{subitem['length']:.0f},{subitem['quantity']},{total_length:.0f}\n")
                        else:
                            total_length = item["length"] * item["quantity"]
                            f.write(f"{item['name']},{item['length']:.0f},{item['quantity']},{total_length:.0f}\n")
            
            messagebox.showinfo("Success", f"Cut list exported to {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {e}")
    
    def export_buy_list(self):
        """Export buy list to CSV"""
        if not hasattr(self, 'building_data'):
            messagebox.showwarning("Warning", "Please generate a building first")
            return
            
        try:
            filename = "buy_list.csv"
            with open(filename, 'w') as f:
                f.write("Standard Length (mm),Quantity,Cost per Piece,Total Cost\n")
                
                required_lengths = []
                for category, items in self.building_data["components"].items():
                    for item in items:
                        if isinstance(item, list):
                            for subitem in item:
                                required_lengths.extend([subitem["length"]] * subitem["quantity"])
                        else:
                            required_lengths.extend([item["length"]] * item["quantity"])
                
                buy_list = self.optimize_timber_purchase(required_lengths)
                
                total_cost = 0
                for length, quantity in buy_list.items():
                    cost_per_piece = length / 1000 * 15  # £15 per meter as example
                    total_piece_cost = cost_per_piece * quantity
                    total_cost += total_piece_cost
                    
                    f.write(f"{length},{quantity},{cost_per_piece:.2f},{total_piece_cost:.2f}\n")
                
                f.write(f"TOTAL,,,{total_cost:.2f}\n")
            
            messagebox.showinfo("Success", f"Buy list exported to {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {e}")

def main():
    root = tk.Tk()
    app = GardenBuildingGeneratorSimple(root)
    root.mainloop()

if __name__ == "__main__":
    main()
