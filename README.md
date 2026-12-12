# Interface for controlling the fossbot robot

- [Workspace configuration](#workspace-configuration)
  - [Clone the GitHub repository](#clone-the-github-repository)
  - [Prepare X11 access and allow for GUI-enabled Docker containers](#prepare-x11-access-and-allow-for-gui-enabled-docker-containers)
  - [Docker setup](#docker-setup)
    - [CPU-only version](#cpu-only-version)
    - [GPU version](#gpu-version)
- [Launching the control interface](#launching-the-control-interface)
- [Launch arguments](#launch-arguments)
  - [Examples](#examples)


## Workspace configuration

### Clone the GitHub repository 

```bash
git clone --recurse-submodules https://github.com/Pafcioo/ros2-laboratory-project.git
```
> [!WARNING]
> `--recurse-submodules` in this instance is essential to run the simulator with the fossbot

### Prepare X11 access and allow for GUI-enabled Docker containers
```bash
source ./configure_interface.sh
```
> [!WARNING]
> Make sure to use this command every time you open a new terminal, if you will compose up containers

### Docker setup
#### CPU-only version 
To **run** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml up -d
```
To **stop** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml down
```
#### GPU version 
To **run** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml -f .devcontainer/docker-compose.nvidia.yml up -d
```
To **stop** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml -f .devcontainer/docker-compose.nvidia.yml down
```

> [!WARNING]
> If you are using the interface for the first time, but previously used FOSSBotEduSim repository, add `--build` flag to `docker compose` command

## Launching the control interface

After you composed docker containers, to launch the interface you have to attach to a running container `ros2_fossbot_control_interface` by typing into CLI:
```
docker exec -it ros2_fossbot_control_interface bash
```
and then paste this command:
```
ros2 launch launch_control_interface launch.py
```

## Launch arguments

Every argument is optional and is passed in the form `name:=value`:

```bash
ros2 launch launch_control_interface launch.py steering_mode:=gesture window_width:=800
```

To list all arguments with their defaults and descriptions:

```bash
ros2 launch launch_control_interface launch.py --show-args
```

| Argument | Default | Allowed values | Description |
|---|---|---|---|
| `steering_mode` | `manual` | `manual`, `gesture` | Steering method of the FOSSBot. `manual` starts the window control (the robot drives forward or backwards depending of the cursor position in the window), `gesture` starts hand gesture steering using the camera image. |
| `camera_source` | `/camera/image_raw` | any `sensor_msgs/Image` topic | ROS topic the camera image is read from. |
| `window_width` | `512` | integer (pixels) | Width of the control window. |
| `window_height` | `512` | integer (pixels) | Height of the control window. |
| `line_thickness` | `5` | integer (pixels) | Thickness of the line drawn in the control window. |

### Examples

Default launch (manual steering with the cursor):

```bash
ros2 launch launch_control_interface launch.py
```

Steering with hand gestures:

```bash
ros2 launch launch_control_interface launch.py steering_mode:=gesture
```

Larger control window with a thinner line:

```bash
ros2 launch launch_control_interface launch.py window_width:=800 window_height:=600 line_thickness:=2
```

Using a different camera topic:

```bash
ros2 launch launch_control_interface launch.py camera_source:=/my_camera/image_raw
```

>[!NOTE]
>- If you don't have a camera, don't change the `steering_mode` at all, because you won't have an interface for controlling the robot(default is `manual`)
>- Only one steering mode runs at a time, so `manual` and `gesture` do not compete for `/cmd_vel`.
>- `window_width`, `window_height` and `line_thickness` only affect manual steering.
>- An invalid value for `steering_mode` is rejected at launch with an error listing the allowed choices.

