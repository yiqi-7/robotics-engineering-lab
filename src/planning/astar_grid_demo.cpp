#include <algorithm>
#include <cmath>
#include <iostream>
#include <limits>
#include <queue>
#include <utility>
#include <vector>

struct Node {
  int cost;
  int index;
  bool operator>(const Node& other) const { return cost > other.cost; }
};

int main() {
  constexpr int width = 10;
  constexpr int height = 7;
  const std::pair<int, int> start{0, 0};
  const std::pair<int, int> goal{9, 6};
  const std::vector<std::pair<int, int>> blocked{{3, 0}, {3, 1}, {3, 2}, {6, 3}, {7, 3}, {8, 3}};

  auto id = [=](int x, int y) { return y * width + x; };
  auto is_blocked = [&](int x, int y) {
    return std::find(blocked.begin(), blocked.end(), std::pair{x, y}) != blocked.end();
  };
  auto heuristic = [&](int x, int y) { return std::abs(goal.first - x) + std::abs(goal.second - y); };

  const int cells = width * height;
  std::vector<int> distance(cells, std::numeric_limits<int>::max());
  std::vector<int> previous(cells, -1);
  std::priority_queue<Node, std::vector<Node>, std::greater<>> open;
  distance[id(start.first, start.second)] = 0;
  open.push(Node{heuristic(start.first, start.second), id(start.first, start.second)});

  const int dx[] = {1, -1, 0, 0};
  const int dy[] = {0, 0, 1, -1};
  while (!open.empty()) {
    const auto current = open.top();
    open.pop();
    const int x = current.index % width;
    const int y = current.index / width;
    if (std::pair{x, y} == goal) break;
    for (int k = 0; k < 4; ++k) {
      const int nx = x + dx[k];
      const int ny = y + dy[k];
      if (nx < 0 || nx >= width || ny < 0 || ny >= height || is_blocked(nx, ny)) continue;
      const int next = id(nx, ny);
      const int next_distance = distance[current.index] + 1;
      if (next_distance < distance[next]) {
        distance[next] = next_distance;
        previous[next] = current.index;
        open.push(Node{next_distance + heuristic(nx, ny), next});
      }
    }
  }

  std::vector<int> path;
  for (int current = id(goal.first, goal.second); current >= 0; current = previous[current]) {
    path.push_back(current);
    if (current == id(start.first, start.second)) break;
  }
  std::reverse(path.begin(), path.end());
  if (path.empty() || path.front() != id(start.first, start.second)) {
    std::cerr << "no path\n";
    return 1;
  }
  std::cout << "A* path length: " << path.size() - 1 << "\n";
  for (const int cell : path) std::cout << '(' << cell % width << ',' << cell / width << ") ";
  std::cout << '\n';
  return 0;
}
