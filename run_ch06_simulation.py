import sys
import os

# Get the directory of the script itself
script_dir = os.path.dirname(os.path.abspath(__file__))

# Add the 'src' directory of the SDK to the Python path
sdk_src_path = os.path.join(script_dir, 'CHS-ckg-2', 'water_system_sdk', 'src')
sys.path.insert(0, sdk_src_path)

# Add the root of the CHS-ckg-2 project to the path.
project_root_path = os.path.join(script_dir, 'CHS-ckg-2')
sys.path.insert(0, project_root_path)

# Define the output path for the plot
# The script is in /home/agent, so the plot will be in /home/agent/CHS-ckg-2
output_plot_path = os.path.join(script_dir, 'CHS-ckg-2', 'ch06_simulation_result.png')

# Now we can import and run the simulation
try:
    from water_system_sdk.docs.guide.source.ch06.ch06_gate_control import run_simulation
    print("Successfully imported run_simulation.")
    run_simulation(output_path=output_plot_path)
    print(f"Simulation finished. Plot saved to {output_plot_path}")
except ImportError as e:
    print(f"Failed to import run_simulation: {e}")
    print("Current Python path:")
    for p in sys.path:
        print(p)
