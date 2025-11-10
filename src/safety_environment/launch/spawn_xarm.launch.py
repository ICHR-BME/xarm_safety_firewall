import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():

    # 1. Path to our custom environment package
    pkg_safety_environment = get_package_share_directory('safety_environment')
    
    # 2. Path to the xArm Gazebo launch files
    pkg_xarm_gazebo = get_package_share_directory('xarm_gazebo')

    # 3. Path to our custom world file
    # We must use the absolute path because the xArm launch file doesn't know
    # about our 'safety_environment' package's share directory.
    world_file_path = '/home/ian/xarm_safety_firewall/src/safety_environment/worlds/my_lab.world'
    
    # 4. Launch the xArm 'spawn' file and pass our world to it.
    spawn_xarm_with_custom_world = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_xarm_gazebo, 'launch', 'lite6_beside_table_gazebo.launch.py')
        ),
        launch_arguments={
            # Tell the xArm launch file to use OUR world
            'world': world_file_path, 
            
            # Set the robot's starting position (adjust as needed)
            'x': '0.0',   
            'y': '0.0',   
            'z': '0.9', # Desk height (e.g., 0.8m) + a bit
            'roll': '0.0',
            'pitch': '0.0',
            'yaw': '0.0'
        }.items()
    )

    # 5. Return the Launch Description
    return LaunchDescription([
        spawn_xarm_with_custom_world
    ])
