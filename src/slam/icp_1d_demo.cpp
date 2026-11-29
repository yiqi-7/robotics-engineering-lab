#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>

int main() {
  const std::vector<double> reference{0.0, 1.0, 2.0, 3.0, 4.0};
  const std::vector<double> observed{0.8, 1.8, 2.8, 3.8, 4.8};
  double translation = 0.0;
  for (int iteration = 0; iteration < 20; ++iteration) {
    double correction = 0.0;
    for (std::size_t i = 0; i < reference.size(); ++i) {
      correction += (reference[i] - (observed[i] + translation));
    }
    correction /= static_cast<double>(reference.size());
    translation += correction;
    std::cout << "iteration=" << iteration << " translation=" << std::fixed
              << std::setprecision(4) << translation << '\n';
    if (std::abs(correction) < 1e-6) break;
  }
  std::cout << "expected=-0.8 estimated=" << translation << '\n';
  return std::abs(translation + 0.8) < 1e-3 ? 0 : 1;
}
