# 6.5. Customizing RPC Server request scheduling

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastddsgen/rpc_server_schedule/intro.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="customizing-rpc-server-request-scheduling"></a>
<a id="fastddsgen-rpc-server-schedule-intro"></a>

When processing an interface inside an IDL file, *Fast DDS-Gen* generates two method overloads for the creation of a server.

The first overload creates a server with a request scheduling based on a thread pool. Each request will be processed in a separate thread. The number of threads in the pool is specified in the `thread_pool_size` argument of the method.

The second overload allows the user to inject a custom scheduling strategy for the created server. This is done by creating a custom class implementing the `RpcServerSchedulingStrategy` interface. A shared pointer to the custom class is then passed in the `scheduler` argument of the method.

Special care must be taken when implementing a custom scheduling strategy. Calls to `schedule_request()` will be performed from the thread executing the server’s `run()` method. This means that incoming messages will not be processed until the execution of `schedule_request()` finishes. This becomes particularly important for operations that have input feed parameters, since values for input feeds will not be processed while inside that method.

<a id="example"></a>

## 6.5.1. Example

The following code snippet shows two examples of custom RPC server scheduling strategies:

```
// A scheduling strategy where requests are processed in the same thread where they are received.
// Should not be used in servers with feed operations.
struct DirectRequestScheduling : public eprosima::fastdds::dds::rpc::RpcServerSchedulingStrategy
{
    void schedule_request(
            const std::shared_ptr<eprosima::fastdds::dds::rpc::RpcRequest>& request,
            const std::shared_ptr<eprosima::fastdds::dds::rpc::RpcServer>& server) override
    {
        server->execute_request(request);
    }

    void server_stopped(
            const std::shared_ptr<eprosima::fastdds::dds::rpc::RpcServer>& server) override
    {
        static_cast<void>(server);
    }
};

// A scheduling strategy where each request is processed in a detached thread.
struct DetachedThreadRequestScheduling : public eprosima::fastdds::dds::rpc::RpcServerSchedulingStrategy
{
    void schedule_request(
            const std::shared_ptr<eprosima::fastdds::dds::rpc::RpcRequest>& request,
            const std::shared_ptr<eprosima::fastdds::dds::rpc::RpcServer>& server) override
    {
        std::thread([server, request](){server->execute_request(request);}).detach();
    }

    void server_stopped(
            const std::shared_ptr<eprosima::fastdds::dds::rpc::RpcServer>& server) override
    {
        static_cast<void>(server);
    }
};
```
