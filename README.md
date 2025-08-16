# Garden Building Generator

A Python application for designing garden buildings and generating supporting documentation including 3D models, cut lists, and material purchase lists.

## Features

- **Graphical User Interface**: Easy-to-use interface for inputting building dimensions and specifications
- **3D Model Visualization**: Interactive 3D model of the building with walls, roof, and foundation
- **Cut List Generation**: Detailed list of all timber pieces required with dimensions and quantities
- **Buy List Optimization**: Optimized list of timber to purchase considering standard available lengths
- **Export Functionality**: Export cut lists and buy lists to CSV files
- **Customizable Specifications**: Adjustable timber spacing, dimensions, and building parameters

## Requirements

- Python 3.7+
- Required packages (install via `pip install -r requirements.txt`):
  - tkinter (usually included with Python)
  - numpy
  - matplotlib
  - pillow

## Installation

1. Clone or download this repository
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## Usage

### Input Parameters

#### Building Dimensions
- **Width**: Building width in millimeters
- **Length**: Building length in millimeters  
- **Height**: Wall height in millimeters
- **Roof Pitch**: Roof angle in degrees (typically 15-45°)

#### Timber Specifications
- **Stud Spacing**: Distance between wall studs (typically 400mm)
- **Joist Spacing**: Distance between floor joists (typically 400mm)
- **Rafter Spacing**: Distance between roof rafters (typically 600mm)
- **Timber Width**: Width of timber pieces (typically 47mm)
- **Timber Thickness**: Thickness of timber pieces (typically 100mm)

### Workflow

1. **Set Dimensions**: Enter the desired building dimensions
2. **Adjust Specifications**: Modify timber spacing and dimensions as needed
3. **Generate Building**: Click "Generate Building" to create the 3D model and calculations
4. **Review Results**: View the 3D model, cut list, and buy list in the respective tabs
5. **Export Data**: Export cut lists and buy lists to CSV files for use in construction

### Output Tabs

#### 3D Model
- Interactive 3D visualization of the building
- Shows foundation (blue), walls (red), and roof (green)
- Rotate and zoom to examine different angles

#### Cut List
- Complete list of all timber pieces needed
- Organized by category (foundation, walls, roof)
- Shows individual piece dimensions and quantities

#### Buy List
- Optimized list of timber to purchase
- Considers standard available lengths to minimize waste
- Includes estimated costs (configurable pricing)

## Standard Timber Lengths

The application uses these standard timber lengths (in mm):
- 2400mm (8ft)
- 3000mm (10ft) 
- 3600mm (12ft)
- 4200mm (14ft)
- 4800mm (16ft)

## File Outputs

- **cut_list.csv**: Detailed list of all required timber pieces
- **buy_list.csv**: Optimized purchase list with costs

## Customization

You can modify the default timber specifications in the `main.py` file:
- Standard timber lengths
- Default spacing values
- Cost per meter calculations
- Available timber dimensions

## Technical Details

- Built with Python and tkinter for cross-platform compatibility
- Uses matplotlib for 3D visualization
- Implements greedy algorithm for timber optimization
- All calculations done in millimeters for precision

## Support

For questions or issues, please refer to the code comments or create an issue in the repository.

## License

This project is open source and available under the MIT License.
