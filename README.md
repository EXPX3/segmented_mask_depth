# segmented_mask_depth

Meta-repository for the live segmentation-mask-and-depth stack.

This repository is the orchestration layer around two child codebases:

- `ws_vlp16zed2ifusion/`: ROS 2 ZED + Velodyne publisher and fusion workspace
- `external/YOLO-LiDAR-Fusion/`: YOLO-based segmentation and mask-filtered LiDAR projection

The root repository owns:

- `docker-compose.yml` for the integrated live stack
- `start_docker_compose_stack.sh` and `stop_docker_compose_stack.sh`
- integration notes and future environment-level docs
- submodule pins for the sensor-publisher and segmentation repos

## Layout

```text
segmented_mask_depth/
  docker-compose.yml
  start_docker_compose_stack.sh
  start_docker_compose_stack_attached.sh
  stop_docker_compose_stack.sh
  tools/
    resolve_stack_profile.py
  src/
    segmented_mask_depth_bringup/
  ws_vlp16zed2ifusion/        # git submodule
  external/
    YOLO-LiDAR-Fusion/        # git submodule
```

## Profile Selection

The parent repo now owns the first extension layer for selecting:

- a sensor rig profile
- a segmentation model profile

Current profiles:

- `SEGMENTED_MASK_DEPTH_RIG=zed2i_vlp16`
- `SEGMENTED_MASK_DEPTH_MODEL=yolov8_seg`

They are defined in:

- `src/segmented_mask_depth_bringup/config/rigs/`
- `src/segmented_mask_depth_bringup/config/models/`

## Start

From the parent repo root:

```bash
REPO_ROOT="$(pwd)"
export SEGMENTED_MASK_DEPTH_RIG="${SEGMENTED_MASK_DEPTH_RIG:-zed2i_vlp16}"
export SEGMENTED_MASK_DEPTH_MODEL="${SEGMENTED_MASK_DEPTH_MODEL:-yolov8_seg}"
"${REPO_ROOT}/start_docker_compose_stack.sh"
```

This script starts the stack in detached mode and returns after showing `docker compose ps`.

## Start Attached

From the parent repo root:

```bash
REPO_ROOT="$(pwd)"
export SEGMENTED_MASK_DEPTH_RIG="${SEGMENTED_MASK_DEPTH_RIG:-zed2i_vlp16}"
export SEGMENTED_MASK_DEPTH_MODEL="${SEGMENTED_MASK_DEPTH_MODEL:-yolov8_seg}"
"${REPO_ROOT}/start_docker_compose_stack_attached.sh"
```

This variant keeps the compose output attached to the terminal and stops the stack when you press `Ctrl+C`.

## Stop

From the parent repo root:

```bash
REPO_ROOT="$(pwd)"
"${REPO_ROOT}/stop_docker_compose_stack.sh"
```

## Clone

Clone with submodules so both child repos are checked out immediately:

```bash
git clone --recurse-submodules <repo-url> segmented_mask_depth
```

If the parent repo is already cloned, initialize the children with:

```bash
git submodule update --init --recursive
```
