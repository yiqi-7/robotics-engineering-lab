// TODO(R2): implement a minimal rclcpp publisher.
// Target: publish std_msgs/msg/String on /chatter at a configurable rate.
// Record: frequency, QoS, timestamp and message content.
#include <rclcpp/rclcpp.hpp>

int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  RCLCPP_INFO(rclcpp::get_logger("talker"), "TODO: implement publisher");
  rclcpp::shutdown();
  return 0;
}
