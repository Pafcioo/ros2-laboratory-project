# Interface for controlling the fossbot robot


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
## Launching the control interface

By default, the control interface will automatically open up, but if you want to start it manually, firstly you have to attach to a running container `ros2_fossbot_control_interface` by typing into CLI:
```
docker exec -it ros2_fossbot_control_interface bash
```
and then paste this command:
```
ros2 run launch launch_control_interface launch.py
```
