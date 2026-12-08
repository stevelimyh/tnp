import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():

    # Physical TurtleBot3: bringup and the camera driver run on the robot.
    # Before running, set marker_size in ros2_aruco/config/aruco_parameters.yaml
    # to the printed marker size and the tag_distance threshold in task.py to 0.3.

    # ArUco detector -> publishes /aruco_markers (opens an OpenCV window, so needs a display)
    aruco_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros2_aruco'),
                'launch',
                'aruco_recognition.launch.py'
            )
        )
    )

    rotate_angle_node = Node(
        package='assessment_packages',
        executable='rotate_angle',
        output='screen'
    )

    task_node = Node(
        package='b1_01_john_artc',
        executable='task',
        output='screen'
    )

    return LaunchDescription([
        aruco_launch,
        rotate_angle_node,
        task_node,
    ])
