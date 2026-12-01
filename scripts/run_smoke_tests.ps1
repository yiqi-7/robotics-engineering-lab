#Requires -Version 5.1
$ErrorActionPreference = 'Stop'

cmake -S . -B build
if ($LASTEXITCODE -ne 0) { throw "cmake configure failed" }
cmake --build build --config Debug
if ($LASTEXITCODE -ne 0) { throw "cmake build failed" }

$targets = @(
  '.\build\Debug\fastdds_pubsub_demo.exe',
  '.\build\Debug\cdr_idl_demo.exe',
  '.\build\Debug\astar_grid_demo.exe',
  '.\build\Debug\pid_demo.exe',
  '.\build\Debug\icp_1d_demo.exe'
)
foreach ($target in $targets) {
  & $target
  if ($LASTEXITCODE -ne 0) { throw "smoke test failed: $target" }
}

Write-Output 'PASS: build and all C++ smoke tests'
