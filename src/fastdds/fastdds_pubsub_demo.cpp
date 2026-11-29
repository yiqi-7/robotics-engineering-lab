#include <chrono>
#include <cstddef>
#include <iostream>
#include <string>
#include <thread>
#include <vector>

struct Message {
  std::size_t sequence{};
  std::string payload;
};

int main() {
  constexpr std::size_t message_count = 5;
  std::vector<Message> channel;
  channel.reserve(message_count);

  std::cout << "[publisher] publishing " << message_count << " messages\n";
  for (std::size_t i = 0; i < message_count; ++i) {
    channel.push_back(Message{i, "robot-state-" + std::to_string(i)});
    std::this_thread::sleep_for(std::chrono::milliseconds(20));
  }

  std::cout << "[subscriber] received " << channel.size() << " messages\n";
  for (const auto& message : channel) {
    std::cout << "  seq=" << message.sequence << " payload=" << message.payload << '\n';
  }

  std::cout << "[experiment] history=KEEP_ALL reliability=RELIABLE (model only)\n";
  std::cout << "[next] repeat with Fast DDS QoS and measure latency/loss\n";
  return channel.size() == message_count ? 0 : 1;
}
