cmake_minimum_required(VERSION 3.20)
project(robotics_engineering_lab LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(MSVC)
  # 源文件是 UTF-8：必须显式指定，否则 MSVC 会按系统代码页(936)解析并破坏字符串字面量。
  add_compile_options(/W4 /permissive- /utf-8)
else()
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

add_executable(fastdds_pubsub_demo src/fastdds/fastdds_pubsub_demo.cpp)
add_executable(cdr_idl_demo src/fastdds/cdr_idl_demo.cpp)
add_executable(astar_grid_demo src/planning/astar_grid_demo.cpp)
add_executable(pid_demo src/control/pid_demo.cpp)
add_executable(icp_1d_demo src/slam/icp_1d_demo.cpp)

install(TARGETS fastdds_pubsub_demo cdr_idl_demo astar_grid_demo pid_demo icp_1d_demo
        RUNTIME DESTINATION bin)
