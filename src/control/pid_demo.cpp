#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>

class PID {
 public:
  PID(double kp, double ki, double kd, double integral_limit)
      : kp_(kp), ki_(ki), kd_(kd), integral_limit_(integral_limit) {}

  double update(double target, double measurement, double dt) {
    const double error = target - measurement;
    integral_ = std::clamp(integral_ + error * dt, -integral_limit_, integral_limit_);
    const double derivative = (error - previous_error_) / dt;
    previous_error_ = error;
    return kp_ * error + ki_ * integral_ + kd_ * derivative;
  }

 private:
  double kp_;
  double ki_;
  double kd_;
  double integral_limit_;
  double integral_{0.0};
  double previous_error_{0.0};
};

int main() {
  PID controller(1.4, 0.25, 0.05, 2.0);
  constexpr double target = 1.0;
  constexpr double dt = 0.05;
  double position = 0.0;
  for (int step = 0; step < 60; ++step) {
    const double command = controller.update(target, position, dt);
    position += std::clamp(command, -1.0, 1.0) * dt;
    if (step % 5 == 0) {
      std::cout << std::fixed << std::setprecision(3) << "t=" << step * dt
                << " position=" << position << " error=" << target - position << '\n';
    }
  }
  std::cout << "final_error=" << std::abs(target - position) << '\n';
  return std::abs(target - position) < 0.2 ? 0 : 1;
}
