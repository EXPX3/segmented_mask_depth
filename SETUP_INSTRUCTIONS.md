# Project Setup Instructions

This file documents repetitive setup steps to be executed after cloning a repo.

## IMPORTANT: Required Information
**When executing this setup, you MUST ask the user for:**
1. **Docker base image** to use (e.g., `ubuntu/python:3.10-22.04_stable`)
2. **Repo mount path** - the container path where the repo folder should be mounted (e.g., `/workspace`, `/repo`, `/project`)
3. **Repo source path** - the absolute or relative path to the repo folder (e.g., `../`, `../../`, or full path)

## Standard Project Setup Steps

### 1. Create Test Branch
```bash
git checkout -b test
```

### 2. Verify Project Contents
```bash
ls
```

### 3. Create Docker Directory Structure
```bash
mkdir docker
cd docker/
```

### 4. Create Docker Configuration Files
```bash
touch Dockerfile
touch build.sh
touch launch.sh
```

### 5. Populate Dockerfile
- Base image: Use the Docker image provided by the user
- Install dependencies from `requirements.txt`
- Set working directory to `/app`
- Copy project files into container
- Set `main.py` as entry point

### 6. Populate build.sh
- Script to build Docker image with name `yolo-lidar-fusion:latest`
- Include error checking and status messages
- Make it executable

### 7. Populate launch.sh
- Script to launch Docker container
- Mount the app directory (parent of docker folder) to `/app`
- Mount the repo folder to the user-specified container path (e.g., `/workspace`)
- Include X11 display support for GUI applications:
  - `-e DISPLAY=$DISPLAY`
  - `-v /tmp/.X11-unix:/tmp/.X11-unix`
  - `--network host`
- Make it executable

## Quick Reference Command
Run initial setup steps in sequence:
```bash
git checkout -b test && \
mkdir docker && \
cd docker && \
touch Dockerfile build.sh launch.sh
```

## Instructions for Copilot
When you see "follow SETUP_INSTRUCTIONS.md" or similar reference:
1. **FIRST**: Ask the user for:
   - Docker base image to use
   - Repo mount container path (where to mount in the container)
   - Repo source path (relative or absolute path to mount)
2. Create the directory structure and files as outlined above
3. Populate Dockerfile, build.sh, and launch.sh with appropriate content based on user input
4. Ensure X11 display support is included in launch.sh for GUI access
5. Include both volume mounts:
   - App directory mount to `/app`
   - Repo directory mount to user-specified path
