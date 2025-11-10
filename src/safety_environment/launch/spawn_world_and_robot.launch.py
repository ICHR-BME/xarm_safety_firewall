import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():

    # Path to the xArm Gazebo launch files
    pkg_xarm_gazebo = get_package_share_directory('xarm_gazebo')

    # This is the full, absolute path to your custom world file
    # This is the path you confirmed works
    my_world_path = '/home/ian/xarm_safety_firewall/src/safety_environment/worlds/my_lab.world'

    # This is the launch file from the xArm package we want to use
    xarm_launch_file_path = os.path.join(
        pkg_xarm_gazebo, 'launch', 'lite6_beside_table_gazebo.launch.py'
    )

    # Launch the xArm's "beside table" launch file
    # but OVERRIDE its 'world' argument with our custom world.
    spawn_xarm_with_custom_world = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(xarm_launch_file_path),

        launch_arguments={
            # Tell the xArm launch file to use OUR world
            'world': my_world_path, 

            # Set the robot's starting position (adjust as needed)
            # These coordinates are relative to the world origin (0,0,0)
            # You may need to tweak these to get it on the desk
            'x': '0.0',   
            'y': '0.0',   
            'z': '0.9', # Desk is ~0.8m, so 0.9m should be just above it
            'roll': '0.0',
            'pitch': '0.0',
            'yaw': '0.0'
        }.items()
    )

    # Return the Launch Description
    return LaunchDescription([
        spawn_xarm_with_custom_world
    ])
