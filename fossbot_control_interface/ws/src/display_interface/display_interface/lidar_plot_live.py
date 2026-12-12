import threading
import time
import math
from collections import deque

import matplotlib.animation as animation
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
import rclpy
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node


class LivePlotter(Node):
    def __init__(self):
        super().__init__('lidar_plotter')
        self.data_lock = threading.Lock()
        self.lidar_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self._on_lidar_data,
            10
        )
        self.ranges = []
        self.angles = []
        
        self.fig, self.ax_lidar = plt.subplots()
        self.fig.canvas.manager.set_window_title("Lidar")
        # First we have to create plots without any data
        self.lidar_points = self.ax_lidar.scatter([], [], label='Lidar')
        self.position_point = self.ax_lidar.scatter([], [], marker='s')
        self.position_point.set_offsets((0,0))
        # Customizing plots
        self.ax_lidar.set_title("Lidar data")
        self.ax_lidar.set_ylabel("y[m]")
        self.ax_lidar.set_xlabel("x[m]")
        self.ax_lidar.grid()
        self.ax_lidar.set_aspect('equal')

        self.animation = animation.FuncAnimation(self.fig, self.update, interval=100, blit=False, cache_frame_data=False)

    def _on_lidar_data(self, msg):
        with self.data_lock:
            self.ranges = msg.ranges
            self.range_min = msg.range_min
            self.range_max = msg.range_max
            self.angles = [
                msg.angle_min + i*msg.angle_increment + math.pi/2
                for i in range(len(msg.ranges))
            ]

    def update(self, _frame):
        with self.data_lock:
            points = [
                (r * math.cos(a), r * math.sin(a))
                for r, a in zip(self.ranges, self.angles)
                if self.range_min < r < self.range_max
            ]
        if not points:
            return self.lidar_points
        
        self.lidar_points.set_offsets(points)
        limit = 1.1 * max(max(abs(x), abs(y)) for x, y in points)
        self.ax_lidar.set_xlim(-limit, limit)
        self.ax_lidar.set_ylim(-limit, limit)
        return self.lidar_points


def main(args=None):
    rclpy.init(args=args)
    plotter = LivePlotter()
    ros_thread = threading.Thread(target=rclpy.spin, args=(plotter,), daemon=True)
    ros_thread.start()
    try:
        plt.show()
    finally:
        plotter.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()