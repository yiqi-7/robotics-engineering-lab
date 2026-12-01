# 8.5. PKCS#11 support

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/security/pkcs11_support/pkcs11_support.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="pkcs-11-support"></a>
<a id="pkcs11-support"></a>

The *private key* property used for the DDS:Auth:PKI-DH plugin configuration can be specified using a PKCS#11 compliant URI that represents a key stored in a HSM (Hardware Security Module). When a PKCS#11 URI is given, the *private key* is never taken out of the HSM, providing a more secure setup.

Support for PKCS#11 URIs is provided by the [libp11](https://github.com/OpenSC/libp11) library. This library provides a PKCS#11 engine for OpenSSL that acts as a proxy between OpenSSL and the HSM driver provided by the manufacturer. To make OpenSSL aware of the new engine, the OpenSSL configuration file might need to be updated. For details on how to set up the PKCS#11 engine in different platforms follow the dedicated documentation:

- [Libp11 and SoftHSM libraries](../../installation/sources/sources_windows.md) on Windows.
- [Libp11 and SoftHSM libraries](../../installation/sources/sources_linux.md) on Linux distributions
