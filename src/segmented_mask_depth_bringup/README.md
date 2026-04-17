# segmented_mask_depth_bringup

Parent-owned ROS 2 bringup package for selecting:

- a sensor rig profile
- a segmentation model profile

Current profiles:

- `config/rigs/zed2i_vlp16.yaml`
- `config/models/yolov8_seg.yaml`

The package is intentionally small. Its job is to give the top-level repo a stable place to add new rigs
and models without forcing those choices into the child workspaces.

## Current Flow

1. The start script selects `SEGMENTED_MASK_DEPTH_RIG` and `SEGMENTED_MASK_DEPTH_MODEL`.
2. `tools/resolve_stack_profile.py` reads the YAML profiles and exports the environment variables used by Docker Compose.
3. The publisher container builds this package and launches `pipeline.launch.py`.
4. `pipeline.launch.py` includes the rig-specific publisher launch file.
5. The model container receives the selected topics and model runtime settings from the same profile selection.

## Add A New Rig

Create a new file in `config/rigs/`, for example `vlp16_gremsy_vio2.yaml`, and define:

- `publisher.launch_file`
- `publisher.launch_arguments`
- `topics.image_topic`
- `topics.camera_info_topic`
- `topics.lidar_topic`
- `topics.fusion_config_path`

## Add A New Model

Create a new file in `config/models/`, for example `sam2.yaml`, and define:

- `model.id`
- `model.backend`
- `runtime.compose_service`
- `runtime.env`
- `outputs.masked_projected_image_topic`

## Launch

Inside a ROS 2 environment:

```bash
ros2 launch segmented_mask_depth_bringup pipeline.launch.py rig:=zed2i_vlp16 model:=yolov8_seg
```
