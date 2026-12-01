# 9.3. Logging Thread

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_thread.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="logging-thread"></a>
<a id="dds-layer-log-thread"></a>

Calls to the macros presented in [Logging Messages](logging_messages.md) merely add the log entry to a ready-to-consume queue. Upon creation, the logging module spawns a thread that awakes every time an entry is added to the queue. When awaken, this thread feeds all the entries in the queue to all the registered [Consumers](consumer.md). Once the work is done, the thread falls back into idle state. This strategy prevents the module from blocking the application thread when a logging operation is performed. However, sometimes applications may want to wait until the logging routine is done to continue their operation. The logging module provides this capability via the member function [`Log::Flush()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log5FlushEv). Furthermore, it is possible to completely eliminate the thread and its resources using member function [`Log::KillThread()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log10KillThreadEv). In addition, it is possible to configure certain settings of this logging thread via the member function [`Log::SetThreadConfig()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log15SetThreadConfigERKN4rtps14ThreadSettingsE).

```
// Block current thread until the log queue is empty.
Log::Flush();

// Stop the loggin thread and free its resources.
Log::KillThread();

// Configure ThreadSettings for the logging thread
Log::SetThreadConfig(eprosima::fastdds::rtps::ThreadSettings{-1, 0, 0, -1});
```

Warning

A call to any of the macros present in [Logging Messages](logging_messages.md) will spawn the logging thread even if it has been previously killed with [`Log::KillThread()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log10KillThreadEv).
