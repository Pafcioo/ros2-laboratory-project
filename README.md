# Interface for controlling the fossbot robot


## Workspace configuration

### Clone the GitHub repository 

```bash
git clone https://github.com/Pafcioo/ros2-laboratory-project.git
```

### Prepare X11 access and allow for GUI-enabled Docker containers
```bash
. ./configure_interface.sh
```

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

ros2 launch fossbot_educational_description single.launch.py world:=sample_rooms.sdf