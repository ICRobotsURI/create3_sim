# Copyright 2021 Clearpath Robotics, Inc.
# @author Roni Kreinin (rkreinin@clearpathrobotics.com)

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution

from irobot_create_common_bringup.namespace import GetNamespacedName

ARGUMENTS = [
    DeclareLaunchArgument('namespace1', default_value='robot1',
                          description='Robot namespace 1'),
    DeclareLaunchArgument('namespace2', default_value='robot2',
                          description='Robot namespace 2'),                          
    DeclareLaunchArgument('use_rviz', default_value='false',
                          choices=['true', 'false'], description='Start rviz.'),
    DeclareLaunchArgument('world', default_value='depot',
                          description='Ignition World'),
]
    
# Pose for Robot 1
for pose_element, default in zip(['x1', 'y1', 'z1', 'yaw1'],
                                    ['0.0', '0.0', '0.0', '0.0']):
    ARGUMENTS.append(DeclareLaunchArgument(pose_element, default_value=default,
                    description=f'{pose_element} component of the first robot pose.'))

# Pose for Robot 2
for pose_element, default in zip(['x2', 'y2', 'z2', 'yaw2'],
                                    ['2.0', '0.0', '0.0', '1.57']):
    ARGUMENTS.append(DeclareLaunchArgument(pose_element, default_value=default,
                    description=f'{pose_element} component of the second robot pose.'))


def generate_launch_description():

    # Directories
    pkg_irobot_create_gz_bringup = get_package_share_directory(
        'irobot_create_gz_bringup')

    # Paths
    ignition_launch = PathJoinSubstitution(
        [pkg_irobot_create_gz_bringup, 'launch', 'sim.launch.py'])
    robot_spawn_launch = PathJoinSubstitution(
        [pkg_irobot_create_gz_bringup, 'launch', 'create3_spawn.launch.py'])
    create3_nodes_launch = PathJoinSubstitution(
        [pkg_irobot_create_gz_bringup, 'launch', 'create3_gz_nodes.launch.py'])

    ignition = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([ignition_launch]),
        launch_arguments=[
            ('world', LaunchConfiguration('world'))
        ]
    )

    robot_spawn_1 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([robot_spawn_launch]),
        launch_arguments=[
            ('namespace', LaunchConfiguration('namespace1')),
            ('use_rviz', LaunchConfiguration('use_rviz')),
            ('x', LaunchConfiguration('x1')),
            ('y', LaunchConfiguration('y1')),
            ('z', LaunchConfiguration('z1')),
            ('yaw', LaunchConfiguration('yaw1'))])
    
    robot_spawn_2 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([robot_spawn_launch]),
        launch_arguments=[
            ('namespace', LaunchConfiguration('namespace2')),
            ('use_rviz', LaunchConfiguration('use_rviz')),
            ('x', LaunchConfiguration('x2')),
            ('y', LaunchConfiguration('y2')),
            ('z', LaunchConfiguration('z2')),
            ('yaw', LaunchConfiguration('yaw2'))])
        

    create3_nodes_1 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([create3_nodes_launch]),
        launch_arguments={
            'namespace': LaunchConfiguration('namespace1'),
            'robot_name': GetNamespacedName(LaunchConfiguration('namespace1'), 'create3'),
            'dock_name': GetNamespacedName(LaunchConfiguration('namespace1'), 'standard_dock')
        }.items()
    )

    create3_nodes_2 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([create3_nodes_launch]),
        launch_arguments={
            'namespace': LaunchConfiguration('namespace2'),
            'robot_name': GetNamespacedName(LaunchConfiguration('namespace2'), 'create3'),
            'dock_name': GetNamespacedName(LaunchConfiguration('namespace2'), 'standard_dock')
        }.items()
    )

    # Create launch description and add actions
    ld = LaunchDescription(ARGUMENTS)
    # ld.add_action(ignition)
    ld.add_action(robot_spawn_1)
    ld.add_action(create3_nodes_1)
    # ld.add_action(robot_spawn_2)
    # ld.add_action(create3_nodes_2)
    return ld
