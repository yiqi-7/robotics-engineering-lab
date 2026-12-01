// CDR / IDL 可验证实验：为什么 Type 必须来自同一份 IDL
//
// 这个 demo 不依赖 Fast DDS SDK，但实现了 CDR 的核心编码规则：
//   小端、按成员大小对齐、只写值不写字段名、不写类型标签。
//
// 目的：亲眼看到"结构体看着一样、字节解释错位、双方都不报错"。
// 对应文档：docs/tutorials/01-fastdds.md 第 3.4 节。

#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

#if defined(_WIN32)
#include <windows.h>
#endif

namespace {

// Windows 控制台默认按系统代码页(936/GBK)解释字节，UTF-8 中文会显示成乱码。
// 程序输出的是 UTF-8，所以在写任何内容前把控制台切到 UTF-8(65001)。
void configure_console_encoding() {
#if defined(_WIN32)
  SetConsoleOutputCP(CP_UTF8);
  SetConsoleCP(CP_UTF8);
#endif
}

// ---------------------------------------------------------------- CDR 写入
// 规则：每个成员先补齐到自身大小的整数倍，再按小端写入值。
class CdrWriter {
 public:
  void align(std::size_t alignment) {
    while (bytes_.size() % alignment != 0) {
      bytes_.push_back(0);
    }
  }

  void put_u32(std::uint32_t value) {
    align(4);
    for (int shift = 0; shift < 32; shift += 8) {
      bytes_.push_back(static_cast<std::uint8_t>((value >> shift) & 0xFFu));
    }
  }

  void put_u64(std::uint64_t value) {
    align(8);
    for (int shift = 0; shift < 64; shift += 8) {
      bytes_.push_back(static_cast<std::uint8_t>((value >> shift) & 0xFFu));
    }
  }

  void put_f64(double value) {
    std::uint64_t bits = 0;
    std::memcpy(&bits, &value, sizeof(bits));
    put_u64(bits);
  }

  // CDR 字符串：先写"长度 + 结尾 NUL"，再写字符和 NUL，最后补 0。
  void put_string(const std::string& value) {
    put_u32(static_cast<std::uint32_t>(value.size() + 1));
    for (const char c : value) {
      bytes_.push_back(static_cast<std::uint8_t>(c));
    }
    bytes_.push_back(0);
  }

  const std::vector<std::uint8_t>& bytes() const { return bytes_; }

 private:
  std::vector<std::uint8_t> bytes_;
};

// ---------------------------------------------------------------- CDR 读取
// 关键：读取端完全依据自己那份类型定义决定去哪里取字节。
// 字节流里没有字段名、没有类型标签，所以取错位置也不会被发现。
class CdrReader {
 public:
  CdrReader(const std::uint8_t* data, std::size_t size) : data_(data), size_(size) {}

  bool ok() const { return ok_; }
  std::size_t position() const { return pos_; }

  void align(std::size_t alignment) {
    if (!ok_) {
      return;
    }
    const std::size_t aligned = (pos_ + alignment - 1) / alignment * alignment;
    if (aligned > size_) {
      ok_ = false;
      return;
    }
    pos_ = aligned;
  }

  std::uint32_t u32() {
    align(4);
    if (!need(4)) {
      return 0;
    }
    std::uint32_t value = 0;
    for (int i = 0; i < 4; ++i) {
      value |= static_cast<std::uint32_t>(data_[pos_ + static_cast<std::size_t>(i)]) << (8 * i);
    }
    pos_ += 4;
    return value;
  }

  std::uint64_t u64() {
    align(8);
    if (!need(8)) {
      return 0;
    }
    std::uint64_t value = 0;
    for (int i = 0; i < 8; ++i) {
      value |= static_cast<std::uint64_t>(data_[pos_ + static_cast<std::size_t>(i)]) << (8 * i);
    }
    pos_ += 8;
    return value;
  }

  double f64() {
    const std::uint64_t bits = u64();
    double value = 0.0;
    std::memcpy(&value, &bits, sizeof(value));
    return value;
  }

  std::string string() {
    const std::uint32_t length = u32();
    if (!ok_ || length == 0) {
      return {};
    }
    // 一个字节能塞下多少字符，就读多少；越界直接判失败，而不是崩溃。
    const std::size_t readable = length - 1;
    if (!need(readable)) {
      return {};
    }
    const std::string value(reinterpret_cast<const char*>(data_ + pos_), readable);
    pos_ += readable;
    return value;
  }

 private:
  bool need(std::size_t count) {
    if (!ok_) {
      return false;
    }
    if (pos_ + count > size_) {
      ok_ = false;
      return false;
    }
    return true;
  }

  const std::uint8_t* data_;
  std::size_t size_;
  std::size_t pos_{0};
  bool ok_{true};
};

// ------------------------------------------------- 两份"同名"的类型定义
// 发布端：x, y, theta。字段顺序就是 CDR 里的字节顺序。
void encode_pose_v1(CdrWriter& writer, double x, double y, double theta) {
  writer.put_f64(x);
  writer.put_f64(y);
  writer.put_f64(theta);
}

struct PoseV1 {
  double x{};
  double y{};
  double theta{};
};

PoseV1 decode_pose_v1(CdrReader& reader) {
  PoseV1 pose;
  pose.x = reader.f64();
  pose.y = reader.f64();
  pose.theta = reader.f64();
  return pose;
}

// 订阅端：有人"整理"了字段顺序，类型名和字段数量都没变。
// DDS 的类型匹配只看名字，于是匹配成功——但字节偏移全错。
struct PoseV2 {
  double theta{};
  double x{};
  double y{};
};

PoseV2 decode_pose_v2(CdrReader& reader) {
  PoseV2 pose;
  pose.theta = reader.f64();
  pose.x = reader.f64();
  pose.y = reader.f64();
  return pose;
}

// ------------------------------------------------------ 带 padding 的类型
// struct NamedPose { unsigned long id; double x; string label; double y; };
// id(4) + padding(4) + x(8) + len(4) + "arm\0"(4) + y(8) = 32 字节
void encode_named_pose(CdrWriter& writer, std::uint32_t id, double x, const std::string& label,
                       double y) {
  writer.put_u32(id);
  writer.put_f64(x);
  writer.put_string(label);
  writer.put_f64(y);
}

struct NamedPose {
  std::uint32_t id{};
  double x{};
  std::string label;
  double y{};
};

NamedPose decode_named_pose(CdrReader& reader) {
  NamedPose pose;
  pose.id = reader.u32();
  pose.x = reader.f64();
  pose.label = reader.string();
  pose.y = reader.f64();
  return pose;
}

// 订阅端只认识两个字段的旧版本。
struct PoseXy {
  double x{};
  double y{};
};

PoseXy decode_xy(CdrReader& reader) {
  PoseXy pose;
  pose.x = reader.f64();
  pose.y = reader.f64();
  return pose;
}

// --------------------------------------------------------------- 工具函数
void print_hex(const std::vector<std::uint8_t>& bytes) {
  const std::ios::fmtflags old_flags = std::cout.flags();
  for (std::size_t i = 0; i < bytes.size(); i += 4) {
    std::cout << "    " << std::setw(2) << std::setfill(' ') << i << " : ";
    for (std::size_t j = i; j < i + 4 && j < bytes.size(); ++j) {
      std::cout << std::hex << std::setw(2) << std::setfill('0')
                << static_cast<int>(bytes[j]) << ' ';
    }
    std::cout << '\n';
  }
  std::cout.flags(old_flags);
  std::cout << std::setfill(' ');
}

void section(const char* title) {
  std::cout << "\n== " << title << " ==\n";
}

bool nearly_equal(double lhs, double rhs) {
  const double diff = lhs > rhs ? lhs - rhs : rhs - lhs;
  return diff < 1e-9;
}

}  // namespace

int main() {
  configure_console_encoding();
  bool pass = true;

  // 发布端认为机器人在 (1.5, 2.0)，朝向 0.5 rad。
  CdrWriter writer;
  encode_pose_v1(writer, 1.5, 2.0, 0.5);
  const std::vector<std::uint8_t>& wire = writer.bytes();

  section("1. v1 编码后的字节布局（24 字节，无字段名、无类型标签）");
  std::cout << "  CDR 规则：每个 double 前补齐到 8 的整数倍，小端写入。\n";
  std::cout << "    offset 0  : x     = 1.5\n";
  std::cout << "    offset 8  : y     = 2.0\n";
  std::cout << "    offset 16 : theta = 0.5\n";
  print_hex(wire);

  section("2. 用同一份 v1 定义解码：正确");
  {
    CdrReader reader(wire.data(), wire.size());
    const PoseV1 pose = decode_pose_v1(reader);
    std::cout << "  x=" << pose.x << " y=" << pose.y << " theta=" << pose.theta
              << "  reader.ok=" << (reader.ok() ? "true" : "false") << '\n';
    const bool correct = nearly_equal(pose.x, 1.5) && nearly_equal(pose.y, 2.0) &&
                         nearly_equal(pose.theta, 0.5) && reader.ok();
    std::cout << "  判定：" << (correct ? "PASS 值一致" : "FAIL 值不一致") << '\n';
    pass = pass && correct;
  }

  section("3. 用 v2 定义解码：类型匹配成功，但字节偏移错位");
  {
    CdrReader reader(wire.data(), wire.size());
    const PoseV2 pose = decode_pose_v2(reader);
    std::cout << "  订阅端读到：theta=" << pose.theta << " x=" << pose.x << " y=" << pose.y
              << '\n';
    std::cout << "  reader.ok=" << (reader.ok() ? "true" : "false")
              << "（没有越界，所以没有任何错误）\n";
    // 关键结论：没有报错，而且每个值本身都是"合法"的 double。
    const bool silent = reader.ok();
    const bool all_plausible = nearly_equal(pose.theta, 1.5) && nearly_equal(pose.x, 2.0) &&
                               nearly_equal(pose.y, 0.5);
    const bool wrong = !(nearly_equal(pose.x, 1.5) && nearly_equal(pose.y, 2.0));
    std::cout << "  实际位置变成 (" << pose.x << ", " << pose.y << ")，误差约 "
              << (pose.x - 1.5) << " / " << (pose.y - 2.0) << " 米\n";
    std::cout << "  判定："
              << ((silent && all_plausible && wrong) ? "PASS 复现了静默错误"
                                                     : "FAIL 未复现静默错误")
              << '\n';
    pass = pass && silent && all_plausible && wrong;
  }

  section("4. padding 与字符串长度前缀：偏移不能靠猜");
  {
    CdrWriter named_writer;
    encode_named_pose(named_writer, 7, 1.5, "arm", 2.0);
    const std::vector<std::uint8_t>& named = named_writer.bytes();
    std::cout << "  布局：id@0, padding@4, x@8, len@16, \"arm\\0\"@20, y@24，共 " << named.size()
              << " 字节\n";
    print_hex(named);

    CdrReader reader(named.data(), named.size());
    const NamedPose pose = decode_named_pose(reader);
    std::cout << "  id=" << pose.id << " x=" << pose.x << " label=" << pose.label << " y=" << pose.y
              << "  reader.ok=" << (reader.ok() ? "true" : "false") << '\n';
    const bool correct = pose.id == 7 && nearly_equal(pose.x, 1.5) && pose.label == "arm" &&
                         nearly_equal(pose.y, 2.0) && reader.ok();
    std::cout << "  判定：" << (correct ? "PASS 长度前缀和 padding 都对上" : "FAIL 解码不一致")
              << '\n';
    pass = pass && correct;
  }

  section("5. 字段增减：只有一侧会报错");
  {
    // 订阅端比发布端多一个字段：读到最后发现字节不够，可以检测。
    CdrWriter small_writer;
    encode_pose_v1(small_writer, 1.5, 0.0, 0.0);  // 实际只有 x, y, theta 三个 double
    std::vector<std::uint8_t> truncated(small_writer.bytes().begin(),
                                        small_writer.bytes().begin() + 16);  // 只保留 x, y
    CdrReader strict_reader(truncated.data(), truncated.size());
    (void)strict_reader.f64();
    (void)strict_reader.f64();
    (void)strict_reader.f64();  // 第三个数已越界
    std::cout << "  发布 16 字节，订阅端要读 3 个 double → ok="
              << (strict_reader.ok() ? "true" : "false") << "（越界可检测）\n";
    const bool detected = !strict_reader.ok();

    // 订阅端比发布端少一个字段：多出来的字节被静默忽略。
    CdrReader lenient_reader(wire.data(), wire.size());
    const PoseXy pose = decode_xy(lenient_reader);
    std::cout << "  发布 24 字节，订阅端只读 2 个 double → ok="
              << (lenient_reader.ok() ? "true" : "false") << "（多余字段静默丢弃）\n";
    const bool silently_truncated = lenient_reader.ok() && nearly_equal(pose.x, 1.5) &&
                                    nearly_equal(pose.y, 2.0);
    std::cout << "  判定："
              << ((detected && silently_truncated) ? "PASS 不对称失败已复现"
                                                   : "FAIL 未复现不对称失败")
              << '\n';
    pass = pass && detected && silently_truncated;
  }

  section("结论");
  std::cout << "  CDR 只保证「怎么把值摆成字节」，不保证「字节属于哪个字段」。\n";
  std::cout << "  类型名相同即可匹配，字段错位不会报错，因此 Type 必须由同一份 IDL 生成，\n";
  std::cout << "  并用契约测试或类型哈希固定版本。\n";

  std::cout << '\n' << (pass ? "PASS: CDR 静默错位已复现" : "FAIL: 实验结果与预期不符") << '\n';
  return pass ? 0 : 1;
}
