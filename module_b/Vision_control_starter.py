#!/usr/bin/env python3
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool
import math

class VisionControlNode(Node):
    def __init__(self):
        super().__init__('vision_control_node')
        self.declare_parameter('video_path','/home/lenovo/greenswip_assignment/module_b/sample_path.mp4')
        self.declare_parameter('max_linear_vel', 0.5)
        self.declare_parameter('max_angular_vel', 0.8)

        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.manual_override = False           

        self.override_sub = self.create_subscription(  
            Bool, '/manual_override',
            self.override_callback, 10
        )
        video_path = self.get_parameter('video_path').value
        self.cap = cv2.VideoCapture(video_path)
        self.max_linear_vel = self.get_parameter('max_linear_vel').value
        self.max_angular_vel = self.get_parameter('max_angular_vel').value
        self.timer = self.create_timer(1.0 / 30.0, self.process_frame)
        self.last_frame_time = self.get_clock().now()
        self.watchdog_timer =0.5

    def override_callback(self, msg):         
        self.manual_override = msg.data

        if self.manual_override:
            self.cmd_pub.publish(Twist())
    def process_frame(self):
        ret, frame = self.cap.read()
        if self.manual_override:
            return
        if not ret:
            elapsed =(self.get_clock().now() - self.last_frame_time).nanoseconds/ 1e9
            if elapsed > self.watchdog_timer:
                self.cmd_pub.publish(Twist())
            return
        self.last_frame_time = self.get_clock().now()

        h, w, _ = frame.shape
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, np.array([35, 60, 60]), np.array([85, 255, 255]))

        moments = cv2.moments(mask)
        cmd = Twist()

        if moments['m00'] > 500:
            cx = int(moments['m10'] / moments['m00'])
            cy = int(moments['m01'] / moments['m00'])
            cv2.circle(frame, (cx,cy), 8,(0, 0,255), -1)

            cv2.putText(
                frame, "green object", (cx + 10, cy), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0,0), 2
            )

            e = (cx -w/2) /(w/2)
            if abs(e)<0.05:
                ang = 0.0
            else:
                ang = -1.0 *(e-math.copysign(0.05,e))
            ang = max(-self.max_angular_vel, min(self.max_angular_vel, ang))
            turn = abs(ang) / self.max_angular_vel
            cmd.angular.z = ang
            cmd.linear.x = self.max_linear_vel*(1.0-0.8*turn)

        self.cmd_pub.publish(cmd)
        cv2.imshow("tracking",frame)
        cv2.waitKey(1)
    


def main():
    rclpy.init()
    node = VisionControlNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()