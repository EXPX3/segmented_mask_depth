#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shlex
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = REPO_ROOT / 'src' / 'segmented_mask_depth_bringup'

if str(PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(PACKAGE_ROOT))

from segmented_mask_depth_bringup.profiles import build_compose_environment  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description='Resolve segmented_mask_depth rig/model profiles for Docker Compose.')
    parser.add_argument('--rig', required=True, help='Rig profile name from config/rigs')
    parser.add_argument('--model', required=True, help='Model profile name from config/models')
    parser.add_argument(
        '--format',
        choices=['shell', 'dotenv'],
        default='shell',
        help='Output format for resolved variables.',
    )
    args = parser.parse_args()

    env_map = build_compose_environment(
        config_root=PACKAGE_ROOT / 'config',
        rig_name=args.rig,
        model_name=args.model,
    )

    for key, value in env_map.items():
        if args.format == 'shell':
            print(f'export {key}={shlex.quote(value)}')
        else:
            print(f'{key}={value}')

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
