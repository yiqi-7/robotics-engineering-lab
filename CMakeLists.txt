cmake_minimum_required(VERSION 3.20)
project(robotics_engineering_lab LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(MSVC)
  add_compile_options(/W4 /permissive-)
else()
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

add_executable(fastdds_pubsub_demo src/fastdds/fastdds_pubsub_demo.cpp)
add_executable(astar_grid_demo src/planning/astar_grid_demo.cpp)
add_executable(pid_demo src/control/pid_demo.cpp)
add_executable(icp_1d_demo src/slam/icp_1d_demo.cpp)

install(TARGETS fastdds_pubsub_demo astar_grid_demo pid_demo icp_1d_demo
        RUNTIME DESTINATION bin)
