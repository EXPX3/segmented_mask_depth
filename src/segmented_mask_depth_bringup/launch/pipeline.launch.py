from __future__ import annotations

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, LogInfo, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

from segmented_mask_depth_bringup.profiles import load_profile_set, render_placeholders


def _build_launch(context):
    package_share = Path(get_package_share_directory('segmented_mask_depth_bringup'))
    rig_name = LaunchConfiguration('rig').perform(context)
    model_name = LaunchConfiguration('model').perform(context)
    zed_serial_number = LaunchConfiguration('zed_serial_number').perform(context)
    enable_rviz = LaunchConfiguration('enable_rviz').perform(context)

    rig_config, model_config = load_profile_set(package_share / 'config', rig_name, model_name)

    placeholders = {
        'rig': rig_name,
        'model': model_name,
        'zed_serial_number': zed_serial_number,
        'enable_rviz': enable_rviz,
    }

    publisher_config = rig_config.get('publisher', {})
    launch_file = Path(render_placeholders(publisher_config.get('launch_file', ''), placeholders))
    launch_arguments = render_placeholders(publisher_config.get('launch_arguments', {}), placeholders)

    if not launch_file.is_file():
        raise RuntimeError(f'Rig profile "{rig_name}" points to missing launch file: {launch_file}')

    rig_description = rig_config.get('rig', {}).get('description', '')
    model_description = model_config.get('model', {}).get('description', '')
    model_backend = model_config.get('model', {}).get('backend', '')

    return [
        LogInfo(msg=f'segmented_mask_depth rig={rig_name}: {rig_description}'),
        LogInfo(msg=f'segmented_mask_depth model={model_name}: {model_description}'),
        LogInfo(msg=f'segmented_mask_depth backend={model_backend}'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(launch_file)),
            launch_arguments=launch_arguments.items(),
        ),
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'rig',
            default_value='zed2i_vlp16',
            description='Rig profile name from segmented_mask_depth_bringup/config/rigs',
        ),
        DeclareLaunchArgument(
            'model',
            default_value='yolov8_seg',
            description='Model profile name from segmented_mask_depth_bringup/config/models',
        ),
        DeclareLaunchArgument(
            'zed_serial_number',
            default_value='0',
            description='Optional ZED serial number. Use 0 to open the first available camera.',
        ),
        DeclareLaunchArgument(
            'enable_rviz',
            default_value='true',
            description='Launch RViz together with the selected sensor stack.',
        ),
        OpaqueFunction(function=_build_launch),
    ])
