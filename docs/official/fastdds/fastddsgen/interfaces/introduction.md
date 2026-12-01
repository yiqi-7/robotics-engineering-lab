# 6. IDL interfaces Pro

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastddsgen/interfaces/introduction.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="fastddsgen-interfaces-introduction"></a>
<a id="idl-interfaces-pro"></a>

*eProsima FastDDS-Gen* tool allows the generation of source code for a [RPC over DDS](../../rpc_dds/rpc_dds_intro.md) application from an IDL file. The IDL file must contain the operation that can be called on both the client and server sides, and the parameters that can be passed to them. These operations are specified using the concept of interfaces defined in the OMG IDL [specification](https://www.omg.org/spec/IDL/4.2/PDF).

The next subsections serves as a guide to how to define your own IDL interface, how to define exceptions for its operations, and how to develop RPC Client/Server applications.

- [6.1. Defining an IDL interface](interfaces.md) [6.1.1. IDL specification overview](interfaces.md) [6.1.2. Defining data streaming operations](interfaces.md) [6.1.3. Example](interfaces.md)

[6.1.1. IDL specification overview](interfaces.md)

[6.1.2. Defining data streaming operations](interfaces.md)

[6.1.3. Example](interfaces.md)

- [6.2. Exceptions](exceptions.md)
- [6.3. Building a RPC Client/Server application](../rpc_calculator_basic_app/intro.md) [6.3.1. Background](../rpc_calculator_basic_app/intro.md) [6.3.2. Prerequisites](../rpc_calculator_basic_app/intro.md) [6.3.3. Create the application workspace](../rpc_calculator_basic_app/intro.md) [6.3.4. Import linked libraries and its dependencies](../rpc_calculator_basic_app/intro.md) [6.3.5. Configure the CMake project](../rpc_calculator_basic_app/intro.md) [6.3.6. Build the client/server interface](../rpc_calculator_basic_app/intro.md) [6.3.7. Generate the Fast DDS source code from the IDL file](../rpc_calculator_basic_app/intro.md) [6.3.8. Writing the application source code](../rpc_calculator_basic_app/intro.md) [6.3.9. Build the application](../rpc_calculator_basic_app/intro.md) [6.3.10. Run the application](../rpc_calculator_basic_app/intro.md) [6.3.11. Next steps](../rpc_calculator_basic_app/intro.md)

[6.3.1. Background](../rpc_calculator_basic_app/intro.md)

[6.3.2. Prerequisites](../rpc_calculator_basic_app/intro.md)

[6.3.3. Create the application workspace](../rpc_calculator_basic_app/intro.md)

[6.3.4. Import linked libraries and its dependencies](../rpc_calculator_basic_app/intro.md)

[6.3.5. Configure the CMake project](../rpc_calculator_basic_app/intro.md)

[6.3.6. Build the client/server interface](../rpc_calculator_basic_app/intro.md)

[6.3.7. Generate the Fast DDS source code from the IDL file](../rpc_calculator_basic_app/intro.md)

[6.3.8. Writing the application source code](../rpc_calculator_basic_app/intro.md)

[6.3.9. Build the application](../rpc_calculator_basic_app/intro.md)

[6.3.10. Run the application](../rpc_calculator_basic_app/intro.md)

[6.3.11. Next steps](../rpc_calculator_basic_app/intro.md)

- [6.4. Building a RPC Client/Server application with data streaming](../rpc_calculator_feed_app/intro.md) [6.4.1. Background](../rpc_calculator_feed_app/intro.md) [6.4.2. Create the application workspace](../rpc_calculator_feed_app/intro.md) [6.4.3. Configure the CMake project](../rpc_calculator_feed_app/intro.md) [6.4.4. Build the client/server interface](../rpc_calculator_feed_app/intro.md) [6.4.5. Generate the Fast DDS source code from the IDL file](../rpc_calculator_feed_app/intro.md) [6.4.6. Writing the application source code](../rpc_calculator_feed_app/intro.md) [6.4.7. Build the application](../rpc_calculator_feed_app/intro.md) [6.4.8. Run the application](../rpc_calculator_feed_app/intro.md)

[6.4.1. Background](../rpc_calculator_feed_app/intro.md)

[6.4.2. Create the application workspace](../rpc_calculator_feed_app/intro.md)

[6.4.3. Configure the CMake project](../rpc_calculator_feed_app/intro.md)

[6.4.4. Build the client/server interface](../rpc_calculator_feed_app/intro.md)

[6.4.5. Generate the Fast DDS source code from the IDL file](../rpc_calculator_feed_app/intro.md)

[6.4.6. Writing the application source code](../rpc_calculator_feed_app/intro.md)

[6.4.7. Build the application](../rpc_calculator_feed_app/intro.md)

[6.4.8. Run the application](../rpc_calculator_feed_app/intro.md)

- [6.5. Customizing RPC Server request scheduling](../rpc_server_schedule/intro.md) [6.5.1. Example](../rpc_server_schedule/intro.md)

[6.5.1. Example](../rpc_server_schedule/intro.md)
