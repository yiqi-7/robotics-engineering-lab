# 19.6. PERSISTENCE SERVICE Frequently Asked Questions

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/faq/persistence_service/persistence_service.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="persistence-service-frequently-asked-questions"></a>
<a id="freq-persistence-service-questions"></a>

What is persistence in eProsima Fast DDS? Persistence is a mechanism that allows recovering a previous state on starting the DDS. This is done by configuring the DataWriter’s history to be stored in a persistent database, so that the DataWriter can load its history from it on creation. Furthermore, DataReaders can be configured to store the last notified change in the database, so that they can recover their state on creation. For more information, refer to [Persistence Service](../../persistence/persistence.md).

Why is it useful? It adds robustness to applications in case of unexpected shutdowns. For further information, refer to [Persistence Service](../../persistence/persistence.md).

How is the persistence database managed? A persistence plugin must be configured for managing the database using the property `dds.persistence.plugin`. For more information, refer to [Configuration](../../persistence/persistence.md).

What type of database does the persistence plugin use? It uses SQLite3 API. For more information, refer to [PERSISTENCE:SQLITE3 built-in plugin](../../persistence/persistence.md).
