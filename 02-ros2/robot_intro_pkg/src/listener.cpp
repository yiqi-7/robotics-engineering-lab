// TODO(R2): implement a minimal rclcpp subscriber.
// Target: receive std_msgs/msg/String from /chatter and log latency.
// Record: subscriber QoS and callback processing time.
#include <rclcpp/rclcpp.hpp>

int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  RCLCPP_INFO(rclcpp::get_logger("listener"), "TODO: implement subscriber");
  rclcpp::shutdown();
  return 0;
}
