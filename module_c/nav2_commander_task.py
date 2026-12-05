#!/usr/bin/env python3

import rclpy
import math
import time

from nav2_simple_commander.robot_navigator import (
    BasicNavigator,
    TaskResult
)

from geometry_msgs.msg import PoseStamped
from std_msgs.msg import Bool


class Nav2Commander(BasicNavigator):

    def __init__(self):
        super().__init__()
        self.pause_requested = False
        self.pause_sub = self.create_subscription(Bool,'/pause_nav',self.pause_callback,10)
        self.get_logger().info('Nav2 Commander initialized')

    def pause_callback(self, msg):
        self.pause_requested = msg.data
        if msg.data:
            self.get_logger().warn('Navigation abort requested.')
    def create_waypoint(self, x, y, yaw):

        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.header.stamp = self.get_clock().now().to_msg()

        pose.pose.position.x = float(x)
        pose.pose.position.y = float(y)
        pose.pose.position.z = 0.0

        pose.pose.orientation.z = math.sin(yaw / 2.0)
        pose.pose.orientation.w = math.cos(yaw / 2.0)
        return pose
    def run_mission(self):
        self.pause_requested = False

        waypoints = [
            self.create_waypoint(3.0, 0.0, 0.0),
            self.create_waypoint(6.0, 2.0, 0.588),
            self.create_waypoint(9.0, 0.0, -0.588)
        ]
        self.get_logger().info('Starting waypoint navigation')

        self.followWaypoints(waypoints)

        while not self.isTaskComplete():
            if self.pause_requested:
                self.get_logger().warn('ABORTING ACTIVE NAVIGATION TASK!')
                self.cancelTask()
                break
            time.sleep(0.05)

        while not self.isTaskComplete():
            time.sleep(0.05)

        result = self.getResult()
        if result == TaskResult.SUCCEEDED:
            self.get_logger().info('Mission succeded')
        elif result == TaskResult.CANCELED:
            self.get_logger().warn('Mission cancelled')
        else:
            self.get_logger().error('Mission failed')


def main():
    rclpy.init()
    navigator = Nav2Commander()
    try:
        navigator.run_mission()
    except KeyboardInterrupt:
        navigator.get_logger().warn('Commander interrupted by keyboard.')
    finally:
        navigator.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
