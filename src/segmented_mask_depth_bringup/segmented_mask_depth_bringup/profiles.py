from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f'Profile file not found: {path}')

    with path.open('r', encoding='utf-8') as handle:
        data = yaml.safe_load(handle) or {}

    if not isinstance(data, dict):
        raise ValueError(f'Profile file must contain a mapping: {path}')

    return data


def load_profile(config_root: Path, category: str, name: str) -> dict[str, Any]:
    return _load_yaml(config_root / category / f'{name}.yaml')


def load_profile_set(config_root: Path, rig_name: str, model_name: str) -> tuple[dict[str, Any], dict[str, Any]]:
    return (
        load_profile(config_root, 'rigs', rig_name),
        load_profile(config_root, 'models', model_name),
    )


def render_placeholders(value: Any, placeholders: dict[str, str]) -> Any:
    if isinstance(value, str):
        return value.format(**placeholders)
    if isinstance(value, list):
        return [render_placeholders(item, placeholders) for item in value]
    if isinstance(value, dict):
        return {key: render_placeholders(item, placeholders) for key, item in value.items()}
    return value


def _stringify_env_value(value: Any) -> str:
    if isinstance(value, bool):
        return '1' if value else '0'
    return str(value)


def build_compose_environment(
    config_root: Path,
    rig_name: str,
    model_name: str,
    package_container_root: str = '/ros2_ws/src/segmented_mask_depth_bringup',
) -> dict[str, str]:
    rig_config, model_config = load_profile_set(config_root, rig_name, model_name)

    topics = rig_config.get('topics', {})
    outputs = model_config.get('outputs', {})
    runtime_env = model_config.get('runtime', {}).get('env', {})
    model_meta = model_config.get('model', {})

    env_map = {
        'SEGMENTED_MASK_DEPTH_RIG': rig_name,
        'SEGMENTED_MASK_DEPTH_MODEL': model_name,
        'SEGMENTED_MASK_DEPTH_RIG_CONFIG': f'{package_container_root}/config/rigs/{rig_name}.yaml',
        'SEGMENTED_MASK_DEPTH_MODEL_CONFIG': f'{package_container_root}/config/models/{model_name}.yaml',
        'SEGMENTED_MASK_DEPTH_IMAGE_TOPIC': topics.get('image_topic', ''),
        'SEGMENTED_MASK_DEPTH_CAMERA_INFO_TOPIC': topics.get('camera_info_topic', ''),
        'SEGMENTED_MASK_DEPTH_LIDAR_TOPIC': topics.get('lidar_topic', ''),
        'SEGMENTED_MASK_DEPTH_MASKED_IMAGE_TOPIC': outputs.get('masked_projected_image_topic', ''),
        'SEGMENTED_MASK_DEPTH_MODEL_BACKEND': model_meta.get('backend', ''),
        'FUSION_CONFIG_PATH': topics.get('fusion_config_path', ''),
        'YOLO_IMAGE_TOPIC': topics.get('image_topic', ''),
        'YOLO_CAMERA_INFO_TOPIC': topics.get('camera_info_topic', ''),
        'YOLO_LIDAR_TOPIC': topics.get('lidar_topic', ''),
        'YOLO_OUTPUT_TOPIC': outputs.get('masked_projected_image_topic', ''),
    }

    for key, value in runtime_env.items():
        env_map[key] = _stringify_env_value(value)

    return {key: value for key, value in env_map.items() if value != ''}
