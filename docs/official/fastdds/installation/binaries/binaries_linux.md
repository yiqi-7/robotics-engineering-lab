# 1. Linux installation from binaries

> 来源：https://fast-dds.docs.eprosima.com/en/latest/installation/binaries/binaries_linux.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="linux-installation-from-binaries"></a>
<a id="linux-binaries"></a>

The instructions for installing *eProsima Fast DDS* in a Linux environment from binaries are provided in this page.

<a id="install"></a>
<a id="install-bl"></a>

## 1.1. Install

The latest release of *eProsima Fast DDS* for Linux is available at the eProsima website [Downloads tab](https://eprosima.com/index.php/downloads-all). Once downloaded, install the package using apt.

```
sudo apt update && sudo apt install ./fastdds-3.6.2_amd64.deb
```

<a id="contents"></a>
<a id="contents-bl"></a>

### 1.1.1. Contents

By default, the installation will download all the available packages, namely:

- `foonathan_memory_vendor`, an STL compatible C++ memory allocator [library](https://github.com/foonathan/memory).
- `fastcdr`, a C++ library that serializes according to the [standard CDR](https://www.omg.org/cgi-bin/doc?formal/02-06-51) serialization mechanism.
- `fastdds`, the core library of *eProsima Fast DDS* library.
- `fastddsgen`, a Java application that generates source code using the data types defined in an IDL file. Note To run this application, a Java Runtime Environment (JRE) must be installed in the system. The recommended version is 17 or higher. sudo apt install openjdk-17-jre

See also

For further information about Fast DDS dependencies, as well as for the corresponding versions of other related products, please refer to the Fast DDS [Dependencies and compatibilities](https://fast-dds.docs.eprosima.com/en/latest/notes/versions.html#dependencies-compatibilities) section.

<a id="including-fast-dds-in-a-cmake-project"></a>
<a id="linking-bl"></a>

### 1.1.2. Including Fast-DDS in a CMake project

The installer deploys *CMake config* files that simplify to incorporate **Fast-DDS** to any CMake project via the *find_package* CMake API.

Shared and static libraries are provided by the installer. The user can select which one will be used in the CMake project using next mechanisms.

1. Through CMake package components when calling find_package(). find_package(fastdds shared) # Load shared library target find_package(fastdds static) # Load static library target
2. Through the custom CMake variable fastdds_SHARED_LIBS. cmake -Dfastdds_SHARED_LIBS=ON .. # Load shared library target cmake -Dfastdds_SHARED_LIBS=OFF .. # Load static library target
3. Through the built-in CMake variable BUILD_SHARED_LIBS. cmake -DBUILD_SHARED_LIBS=ON .. # Load shared library target cmake -DBUILD_SHARED_LIBS=OFF .. # Load static library target
4. In case no previous mechanism is used, CMake will try to load static library target. If it fails then CMake will try to load shared library target.

For example in order to build the examples dynamically linked to **Fast-DDS** do:

```
cmake -Bbuildexample -DBUILD_SHARED_LIBS=ON .
cmake --build buildexample --target install
```

<a id="fast-dds-cli-optional"></a>
<a id="cli-bl"></a>

## 1.2. Fast DDS CLI (optional)

The [Fast DDS CLI](../../fastddscli/cli/cli.md) (Command Line Interface) is a tool that provides a set commands and sub-commands to perform, Fast DDS related, maintenance and configuration tasks. As an optional tool, its dependencies are not installed by default, but they can be installed by running the following command:

```
pip install psutil xmlschema
```

Python3 is required to run the CLI tool, and the [xmlschema](https://pypi.org/project/xmlschema/) dependency is needed to use the [XML validation command](../../fastddscli/cli/cli.md).
