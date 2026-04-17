#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${SCRIPT_DIR}/docker-compose.yml"
PROFILE_RESOLVER="${SCRIPT_DIR}/tools/resolve_stack_profile.py"

export PUBLISHER_IMAGE="${PUBLISHER_IMAGE:-vlp16zed2ifusion:ubuntu22humble}"
export ENABLE_RVIZ="${ENABLE_RVIZ:-true}"
export YOLO_DISPLAY="${YOLO_DISPLAY:-1}"
export DISPLAY="${DISPLAY:-:0}"
export SEGMENTED_MASK_DEPTH_RIG="${SEGMENTED_MASK_DEPTH_RIG:-zed2i_vlp16}"
export SEGMENTED_MASK_DEPTH_MODEL="${SEGMENTED_MASK_DEPTH_MODEL:-yolov8_seg}"

eval "$(python3 "${PROFILE_RESOLVER}" --rig "${SEGMENTED_MASK_DEPTH_RIG}" --model "${SEGMENTED_MASK_DEPTH_MODEL}" --format shell)"

if command -v xhost >/dev/null 2>&1; then
  xhost +local:root >/dev/null 2>&1 || true
fi

echo "Starting stack with publisher image: ${PUBLISHER_IMAGE}"
echo "Rig profile: ${SEGMENTED_MASK_DEPTH_RIG}"
echo "Model profile: ${SEGMENTED_MASK_DEPTH_MODEL}"
echo "RViz enabled: ${ENABLE_RVIZ}"
echo "YOLO display enabled: ${YOLO_DISPLAY}"
echo
echo "Streaming compose output. Press Ctrl+C to stop the stack."

set +e
docker compose -f "${COMPOSE_FILE}" up "$@"
compose_exit=$?
set -e

echo
echo "Stopping stack and removing compose resources..."
docker compose -f "${COMPOSE_FILE}" down || true

if [ "${compose_exit}" -ne 0 ] && [ "${compose_exit}" -ne 130 ]; then
  exit "${compose_exit}"
fi
