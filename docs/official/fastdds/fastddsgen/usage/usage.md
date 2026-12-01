# 2. Usage

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastddsgen/usage/usage.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="usage"></a>
<a id="fastddsgen-usage"></a>

This section explains the usage of *Fast DDS-Gen* tool and briefly describes the generated files.

<a id="running-the-fast-dds-gen-java-application"></a>

## 2.1. Running the *Fast DDS-Gen* Java application

First, the steps outlined in [Linux installation of Fast DDS-Gen](../../installation/sources/sources_linux.md) or [Window installation of Fast DDS-Gen](../../installation/sources/sources_windows.md) must be accomplished for the installation of *Fast DDS-Gen*. According to this section, an executable file for Linux and Windows that runs the Java *Fast DDS-Gen* application is available in the `scripts` folder. If the `scripts` folder path is added to the `PATH` environment variable, *Fast DDS-Gen* can be executed running the following commands:

- Linux: $ fastddsgen
- Windows: > fastddsgen.bat

Note

In case the PATH has not been modified, these scripts can be found in the `<fastddsgen_directory>/scripts` directory.

<a id="supported-options"></a>
<a id="fastddsgen-supported-options"></a>

## 2.2. Supported options

The expected argument list of the application is:

```
fastddsgen [<options>] <IDL file> [<IDL file> ...]
```

Where the options are:

| Option | Description |
|---|---|
| -cs | Enables case sensitivity in variable names. |
| -d <directory> | Sets the output directory for the generated files. |
| -default-container-prealloc-size | Sets the default preallocated size for unbounded collections (sequences and maps) Default value: 0 (empty collection). |
| -default_extensibility <extensibility> -de <extensibility> | Sets the default extensibility for types without the @extensibility annotation. Values: - final - appendable (default) - mutable |
| -example <platform> | Generates an example and a solution to compile the generated source code for a specific platform. The help command shows the supported platforms. |
| -extrastg <template> <output> | Specifies a custom template used for generating source code. This option expects the location of the template and the location of the file where source code output will be stored. A custom template example can be found in this [link](https://raw.githubusercontent.com/eProsima/Fast-DDS-Gen/3.6.x/resources/Custom.stg) |
| -flat-output-dir | Ignores input files relative paths and place all generated files in the specified output directory. |
| -help | Shows the help information |
| -I <directory> | Adds directory to preprocessor include paths. |
| -no-typesupport | Avoids generating the type support files. |
| -no-typeobjectsupport | Avoids generating the TypeObject support specific files. Enabled automatically if -no-typesupport argument is used. |
| -no-dependencies | Avoids processing the dependent IDL files. |
| -disable-buffers | Avoids generating custom buffers for unbounded octet sequences. |
| -ppDisable | Disables the preprocessor. |
| -ppPath | Specifies the preprocessor path. |
| -python | Generates source code and a CMake solution to compile a library containing the data types Python bindings required to run a *Fast DDS* Python-based application. This option is incompatible with -example. |
| -replace | Replaces the generated source code files even if they exist. |
| -t <directory> | Sets a specific directory as a temporary directory. |
| -typeros2 | Generates type naming compatible with ROS 2. |
| -license <license_text_file> Pro | Specifies file with custom license text to be prepended to every generated file. Every line of the license text file will be prepended with appropriate comment syntax (i.e. `//` for C++ files, `#` for CMake files, etc.) to be compatible with the generated file type. |
| -version | Shows the current version of eProsima *Fast DDS-Gen*. |

Please refer to [XTypes](../../xtypes/xtypes.md) for more information on TypeObject representation.
