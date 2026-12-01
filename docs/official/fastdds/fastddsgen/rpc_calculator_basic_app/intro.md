# 6.3. Building a RPC Client/Server application

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastddsgen/rpc_calculator_basic_app/intro.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="building-a-rpc-client-server-application"></a>
<a id="fastddsgen-rpc-calculator-basic-app-intro"></a>

*Fast DDS-Gen* can be used to generate the source code required to build a *Remote Procedure Calls* (RPC) Client/Server application from an IDL file.

This section provides an overview of the steps required to build a *Fast DDS* RPC application from scratch, following the [RPC over DDS specification](https://www.omg.org/spec/DDS-RPC/1.0/PDF), using the *Fast DDS-Gen* tool.

The example consists of a simple CLI tool for a calculator service that allows the client to call asynchronously the following operations:

- **addition**: Adds two 32-bit integers and returns the result.
- **subtraction**: Subtracts two 32-bit integers and returns the result.
- **representation_limits**: Returns the minimum and maximum representable values for a 32-bit integer.

The entire example source code is available in this [link](https://github.com/eProsima/Fast-DDS-docs/tree/3.6.x/code/Examples/C++/RpcClientServerBasic)

<a id="background"></a>

## 6.3.1. Background

*eProsima Fast DDS-Gen* is a Java application that generates eProsima Fast DDS source code using the data types and interfaces defined in an IDL (Interface Definition Language) file. This generated source code can be used in any Fast DDS application in order to define the data type of a topic, or in a RPC application (see [RPC over DDS](../../rpc_dds/rpc_dds_intro.md)) to define the service and its operations.

In a RPC over DDS application (see [RPC over DDS](../../rpc_dds/rpc_dds_intro.md)), user provides through the IDL file the common interfaces that will be used by the client and server applications. An interface contains the collection of operations that can be invoked by the client on the server. Please refer to [IDL interfaces introduction](../interfaces/introduction.md) for more information.

Each interface defines a service, and *eProsima Fast DDS-Gen* generates the source code required to communicate a client with a server through that service using the internal *eProsima Fast DDS* [request-reply API](../../rpc_dds/request_reply/request_reply_api_intro.md).

<a id="prerequisites"></a>
<a id="fastddsgen-rpc-calculator-basic-app-prerequisites"></a>

## 6.3.2. Prerequisites

First of all, follow the steps outlined in the Installation Manual for the installation of *eProsima Fast DDS* and all its dependencies. Moreover, perform the steps outlined in [Linux installation of Fast DDS-Gen](../../installation/sources/sources_linux.md) or in [Window installation of Fast DDS-Gen](../../installation/sources/sources_windows.md), depending on the operating system, for the installation of the *eProsima Fast DDS-Gen* tool.

Warning

RPC over DDS request-reply API is only available in the *eProsima Fast DDS* version 3.2.0 or later. Please, make sure to have the correct version installed.

<a id="create-the-application-workspace"></a>
<a id="fastddsgen-rpc-calculator-basic-app-workspace"></a>

## 6.3.3. Create the application workspace

First, create a directory named *workspace_CalculatorBasic*, which will represent the workspace of the application.

The workspace will have the following structure at the end of the project. The files `build/client` and `build/server` corresponds to the generated *Fast DDS* client and server applications, respectively:

```
.
├── build
│   ├── basic_client
│   ├── basic_server
│   ├── ...
├── CMakeLists.txt
└── src
    ├── CalculatorClient.cpp
    ├── CalculatorServer.cpp
    ├── ServerImplementation.hpp
    └── types
        ├── calculatorCdrAux.hpp
        ├── calculatorCdrAux.ipp
        ├── calculatorClient.cxx
        ├── calculatorClient.hpp
        ├── calculator_details.hpp
        ├── calculator.hpp
        ├── calculator.idl
        ├── calculatorPubSubTypes.cxx
        ├── calculatorPubSubTypes.hpp
        ├── calculatorServer.cxx
        ├── calculatorServer.hpp
        ├── calculatorServerImpl.hpp
        ├── calculatorTypeObjectSupport.cxx
        └── calculatorTypeObjectSupport.hpp
```

<a id="import-linked-libraries-and-its-dependencies"></a>
<a id="fastddsgen-rpc-calculator-basic-app-dependencies"></a>

## 6.3.4. Import linked libraries and its dependencies

The DDS application requires the *Fast DDS* and *Fast CDR* libraries. The way of making these accessible from the workspace depends on the installation procedure followed in the Installation Manual.

<a id="installation-from-binaries"></a>

### 6.3.4.1. Installation from binaries

If the installation from binaries has been followed, these libraries are already accessible from the workspace.

- On Linux: The header files can be found in directories `/usr/include/fastdds/` and `/usr/include/fastcdr/` for *Fast DDS* and *Fast CDR* respectively. The compiled libraries of both can be found in the directory `/usr/lib/`.
- On Windows: The header files can be found in directories `C:\Program Files\eProsima\fastdds <major>.<minor>.<patch>\include\fastdds` and `C:\Program Files\eProsima\fastdds <major>.<minor>.<patch>\include\fastcdr\` for *Fast DDS* and *Fast CDR* respectively. The compiled libraries of both can be found in the directory `C:\Program Files\eProsima\fastdds
<major>.<minor>.<patch>\lib\`.

<a id="colcon-installation"></a>

### 6.3.4.2. Colcon installation

If the Colcon installation has been followed, there are several ways to import the libraries. To make these accessible only from the current shell session, run one of the following two commands.

- On Linux:

```
source <path/to/Fast-DDS/workspace>/install/setup.bash
```

- On Windows:

```
<path/to/Fast-DDS/workspace>/install/setup.bat
```

However, to make these accessible from any session, add the *Fast DDS* installation directory to the `$PATH` variable in the shell configuration files running the following command.

- On Linux:

```
echo 'source <path/to/Fast-DDS/workspace>/install/setup.bash' >> ~/.bashrc
```

- On Windows: Open the Edit the system environment variables control panel and add `<path/to/Fast-DDS/workspace>/install/setup.bat` to the `PATH`.

<a id="configure-the-cmake-project"></a>

## 6.3.5. Configure the CMake project

We will use the CMake tool to manage the building of the project. With your preferred text editor, create a new file called `CMakeLists.txt` and copy and paste the following code snippet. Save this file in the root directory of your workspace. If you have followed these steps, it should be workspace_CalculatorBasic.

```
cmake_minimum_required(VERSION 3.20)

project(RpcClientServerBasic)

# Find requirements
if(NOT fastcdr_FOUND)
    find_package(fastcdr 2 REQUIRED)
endif()

if(NOT fastdds_FOUND)
    find_package(fastdds 3.2.0 REQUIRED)
endif()

# Set C++11
include(CheckCXXCompilerFlag)
if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_COMPILER_IS_CLANG OR
        CMAKE_CXX_COMPILER_ID MATCHES "Clang")
    check_cxx_compiler_flag(-std=c++11 SUPPORTS_CXX11)
    if(SUPPORTS_CXX11)
        add_compile_options(-std=c++11)
    else()
        message(FATAL_ERROR "Compiler doesn't support C++11")
    endif()
endif()

message(STATUS "Configuring client server basic example...")
file(GLOB CLIENT_SERVER_BASIC_TYPES_SOURCES_CXX "src/types/*.cxx")
file(GLOB CLIENT_SERVER_BASIC_TYPES_SOURCES_IPP "src/types/*.ipp")
```

In each section we will complete this file to include the specific generated files.

<a id="build-the-client-server-interface"></a>

## 6.3.6. Build the client/server interface

The operations of the calculator service should be specified in an IDL file using an interface and following the syntax explained in [Defining an IDL interface](../interfaces/interfaces.md).

In the workspace directory, run the following commands:

```
mkdir src && cd src
mkdir types && cd types
touch calculator.idl
cd ../..
```

We have created a separated `types` subdirectory inside the workspace source directory to separate the source code generated by *Fast DDS-Gen* from the rest of the application code. Now open the *calculator.idl* file with a text editor and copy the following content inside it:

```
module calculator_example
{
    // This exception will be thrown when an operation result cannot be represented in a long
    exception OverflowException
    {
    };

    interface Calculator
    {
        // Returns the minimum and maximum representable values
        void representation_limits(out long min_value, out long max_value);

        // Returns the result of value1 + value2
        long addition(in long value1, in long value2) raises (OverflowException);

        // Returns the result of value1 - value2
        long subtraction(in long value1, in long value2) raises (OverflowException);
    };
};
```

For additions and subtractions, an overflow exception is raised in case of working with operands which produce a result that cannot be represented in a 32-bit integer. For more information about how to define exceptions in IDL files, please check [Exceptions](../interfaces/exceptions.md).

<a id="generate-the-fast-dds-source-code-from-the-idl-file"></a>
<a id="fastddsgen-rpc-calculator-basic-app-code-generation"></a>

## 6.3.7. Generate the Fast DDS source code from the IDL file

Once the IDL file is created, the application files can be generated using **Fast DDS-Gen**. In the workspace (*workspace_CalculatorBasic/types* directory), execute one of the following commands according to the installation followed and the operating system:

- On Linux: For an **installation from binaries** or a **colcon installation**: <path-to-Fast-DDS-workspace>/src/fastddsgen/scripts/fastddsgen calculator.idl For a **stand-alone installation**, run: <path-to-Fast-DDS-Gen>/scripts/fastddsgen calculator.idl

For an **installation from binaries** or a **colcon installation**:

For a **stand-alone installation**, run:

- On Windows: For a **colcon installation**: <path-to-Fast-DDS-workspace>/src/fastddsgen/scripts/fastddsgen.bat calculator.idl For a **stand-alone installation**, run: <path-to-Fast-DDS-Gen>/scripts/fastddsgen.bat calculator.idl For an **installation from binaries**, run: fastddsgen.bat calculator.idl

For a **colcon installation**:

For a **stand-alone installation**, run:

For an **installation from binaries**, run:

Warning

The colcon installation does not build the `fastddsgen.jar` file although it does download the Fast DDS-Gen repository. The following commands must be executed to build the Java executable:

```
cd <path-to-Fast-DDS-workspace>/src/fastddsgen
gradle assemble
```

After executing the command, the workspace directory will have the following structure:

```
.
├── CMakeLists.txt
└── src
    └── types
        ├── calculatorCdrAux.hpp
        ├── calculatorCdrAux.ipp
        ├── calculatorClient.cxx
        ├── calculatorClient.hpp
        ├── calculator_details.hpp
        ├── calculator.hpp
        ├── calculator.idl
        ├── calculatorPubSubTypes.cxx
        ├── calculatorPubSubTypes.hpp
        ├── calculatorServer.cxx
        ├── calculatorServer.hpp
        ├── calculatorServerImpl.hpp
        ├── calculatorTypeObjectSupport.cxx
        └── calculatorTypeObjectSupport.hpp
```

<a id="files-description"></a>
<a id="fastddsgen-rpc-code-generation-basic-example-files-description"></a>

### 6.3.7.1. Files description

A description of the generated files is as follows:

<a id="calculator"></a>

#### 6.3.7.1.1. calculator

Contains the definition of the interface and its operations:

- `OverflowException` class represents the exception defined in the IDL file. It inherits from the *eProsima* exception class `RpcOperationError`, which is the base class for all exceptions raised by the *Fast DDS* RPC API when the server communicates an error.
- `Calculator` class represents the interface defined in the IDL file. Each operation is defined as a pure virtual function, expecting the client to implement it.

Additionally, for operation containing *out* parameters, a `calculator_<operation_name>_Out` structure is defined, which is used to return the values of the *out* parameters after calling the operation.

Note that, due to the asynchronous nature of *Remote Procedure Calls*, operation calls return a `RpcFuture` object, which can be used to retrieve the result of the operation when it is ready.

<a id="calculator-details"></a>

#### 6.3.7.1.2. calculator_details

According to the [RPC over DDS specification](https://www.omg.org/spec/DDS-RPC/1.0/PDF) (sections 7.5.1.1.4 and 7.5.1.1.5), each operation defined in the interface should be mapped to a request type and a reply type, used in the request/reply topics:

- On one hand, the request type is defined by a `calculator_<operation_name>_In` structure, containing the *in* and *inout* parameters of the operation, in the same order as defined in the IDL file.
- On the other hand, the reply type is defined by `calculator_<operation_name>_Out` and `calculator_<operator_name>_Result` structures. The first one contains the result of the operation. The second one contains optional members for the `_Out` structure and for each exception that can be raised.

In the top level, two structures `Calculator_Request` and `Calculator_Reply` are defined, which are the types used to publish messages in the request and reply topics. They contain the previously explained members for each operation.

<a id="calculatorclient"></a>

#### 6.3.7.1.3. calculatorClient

Contains the `CalculatorClient` class, which represents a client in the RPC communication and can be instantiated calling `create_CalculatorClient` function.

In a lower level, it makes use of a Requester for sending requests and receiving replies, which support custom QoS passing it in client creation.

Internally, it implements the pure virtual functions of the `Calculator` abstract class, so user can call the operations directly. When a operation method is called, the client sends a new request using its internal Requester and waits for the reply to be received.

<a id="calculatorserver"></a>

#### 6.3.7.1.4. calculatorServer

Contains the `CalculatorServerLogic` class which implements the generic `RpcServer` interface, representing the public API of the server. User can run or stop a server calling `run()` or `stop()` methods, respectively.

The generated class can be instantiated by the user calling `create_CalculatorServer` function. Two overloads of this function are created, allowing the user to [customize the scheduling](../rpc_server_schedule/intro.md) of the incoming requests.

<a id="calculatorserverimpl"></a>

#### 6.3.7.1.5. calculatorServerImpl

Contains the base class for an implementation of the interface methods in the server side. By default, the server implementation is empty and the user must implement the methods inheriting from this class.

<a id="calculatorcdraux"></a>

#### 6.3.7.1.6. calculatorCdrAux

Contains a set of *Fast CDR* serialization and deserialization utilities for the types defined in the `calculator_details.hpp` file.

<a id="calculatorpubsubtypes"></a>

#### 6.3.7.1.7. calculatorPubSubTypes

Contains the implementation of the methods required to serialize and deserialize Request and Reply data types.

<a id="writing-the-application-source-code"></a>

## 6.3.8. Writing the application source code

Now that the interface source code has been generated, the next step is to generate the application source code. All the following files should be created in the `workspace_CalculatorBasic/src` directory.

<a id="server-application"></a>
<a id="fastddsgen-rpc-calculator-basic-server-application"></a>

### 6.3.8.1. Server application

The first step is to create the server application. Running it, the user can run an RPC server ready to process requests from client applications and send replies.

Create a `CalculatorServer.cpp` file and copy the following code into the file:

```
// Copyright 2025 Proyectos y Sistemas de Mantenimiento SL (eProsima).
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

#include <csignal>
#include <functional>
#include <iostream>
#include <memory>
#include <string>
#include <thread>

#include <fastdds/dds/domain/DomainParticipant.hpp>
#include <fastdds/dds/domain/DomainParticipantFactory.hpp>
#include <fastdds/dds/domain/qos/DomainParticipantQos.hpp>
#include <fastdds/dds/domain/qos/ReplierQos.hpp>

#include "ServerImplementation.hpp"
#include "types/calculatorServer.hpp"
#include "types/calculatorServerImpl.hpp"

using namespace calculator_example;
using namespace eprosima::fastdds::dds;
using namespace eprosima::fastdds::dds::rpc;

class Server
{

public:

    Server(
            const std::string& service_name)
        : server_(nullptr)
        , participant_(nullptr)
        , service_name_(service_name)
        , stop_(false)
    {
    }

//!--DESTRUCTOR
    ~Server()
    {
        server_.reset();

        if (participant_)
        {
            // Delete DDS entities contained within the DomainParticipant
            participant_->delete_contained_entities();

            // Delete DomainParticipant
            DomainParticipantFactory::get_shared_instance()->delete_participant(participant_);
        }
    }
//!--

//!--INIT
    void init()
    {
        // Create the participant in Domain 0 with default QoS
        auto factory = DomainParticipantFactory::get_shared_instance();

        if (!factory)
        {
            throw std::runtime_error("Failed to get participant factory instance");
        }

        DomainParticipantQos participant_qos;

        participant_ = factory->create_participant(0, participant_qos);

        if (!participant_)
        {
            throw std::runtime_error("Failed to create participant");
        }

        // Create the server with default QoS, using the user-implemented operations
        std::shared_ptr<CalculatorServer_IServerImplementation> server_impl =
            std::make_shared<ServerImplementation>();

        ReplierQos qos;

        server_ = create_CalculatorServer(
                        *participant_,
                        service_name_.c_str(),
                        qos,
                        0,
                        server_impl);

        if (!server_)
        {
            throw std::runtime_error("Server initialization failed");
        }

        std::cout << "Server initialized with ID: " << participant_->guid().guidPrefix << std::endl;
    }
//!--

//!--STOP
    void stop()
    {
        stop_.store(true);
        server_->stop();

        std::cout << "Server execution stopped" << std::endl;
    }
//!--

    bool is_stopped()
    {
        return stop_.load();
    }

//!--RUN
    void run()
    {
        if (is_stopped())
        {
            return;
        }

        server_->run();

        std::cout << "Server running" << std::endl;
    }
//!--

//!--SERVER_PROTECTED_MEMBERS
protected:

    std::shared_ptr<RpcServer> server_;
    DomainParticipant* participant_;
    std::string service_name_;
    std::atomic<bool> stop_;
//!--
};

std::function<void(int)> stop_handler;

void signal_handler(
        int signum)
{
    stop_handler(signum);
}

//!--MAIN
int main(
        int argc,
        char** argv)
{
    // Create the server
    std::shared_ptr<Server> server = std::make_shared<Server>("CalculatorService");

    server->init();

    std::thread thread(&Server::run, server);

    stop_handler = [&](int signum)
    {
        std::cout << "Signal received, stopping execution." << std::endl;
        server->stop();
    };

        signal(SIGINT, signal_handler);
        signal(SIGTERM, signal_handler);
    #ifndef _WIN32
        signal(SIGQUIT, signal_handler);
        signal(SIGHUP, signal_handler);
    #endif // _WIN32

    std::cout << "Server running. Please press Ctrl+C to stop the server at any time." << std::endl;

    thread.join();

    return 0;
}
//!--
```

Additionally, create a `ServerImplementation.hpp` file with the implementation of the server-side operations:

```
// Copyright 2025 Proyectos y Sistemas de Mantenimiento SL (eProsima).
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

/*!
 * @file ServerImplementation.hpp
 * File containing the implementation of the server operations
 */

#ifndef EXAMPLES_CPP_RPC_CLIENT_SERVER_BASIC__SERVER_IMPLEMENTATION_HPP
#define EXAMPLES_CPP_RPC_CLIENT_SERVER_BASIC__SERVER_IMPLEMENTATION_HPP

#include "types/calculatorServerImpl.hpp"
#include "types/calculator.hpp"
#include "types/calculatorServer.hpp"


struct ServerImplementation :
    public calculator_example::CalculatorServerImplementation
{

    calculator_example::detail::Calculator_representation_limits_Out representation_limits(
            const eprosima::fastdds::dds::rpc::RpcRequest& info) override
    {
        static_cast<void>(info);

        calculator_example::detail::Calculator_representation_limits_Out limits;
        limits.min_value = std::numeric_limits<int32_t>::min();
        limits.max_value = std::numeric_limits<int32_t>::max();

        return limits;
    }

    int32_t addition(
            const eprosima::fastdds::dds::rpc::RpcRequest& info,
            /*in*/ int32_t value1,
            /*in*/ int32_t value2) override
    {
        static_cast<void>(info);

        int32_t result = value1 + value2;
        bool negative_1 = value1 < 0;
        bool negative_2 = value2 < 0;
        bool negative_result = result < 0;

        if ((negative_1 == negative_2) && (negative_result != negative_1))
        {
            throw calculator_example::OverflowException();
        }

        return result;
    }

    int32_t subtraction(
            const eprosima::fastdds::dds::rpc::RpcRequest& info,
            /*in*/ int32_t value1,
            /*in*/ int32_t value2) override
    {
        static_cast<void>(info);

        int32_t result = value1 - value2;
        bool negative_1 = value1 < 0;
        bool negative_2 = value2 < 0;
        bool negative_result = result < 0;

        if ((negative_1 != negative_2) && (negative_result != negative_1))
        {
            throw calculator_example::OverflowException();
        }

        return result;
    }

};

#endif  // EXAMPLES_CPP_RPC_CLIENT_SERVER_BASIC__SERVER_IMPLEMENTATION_HPP
```

Warning

The user implementation of the server-side operations should be placed in a separate file and inherit from the `CalculatorServerImplementation` struct to avoid being overridden by *Fast DDS-Gen* when IDL interface’s source code is regenerated. User should use this derived class when creates the server instance.

<a id="examining-the-code"></a>

#### 6.3.8.1.1. Examining the code

The `CalculatorServer.cpp` file contains the implementation of the `Server` class, formed by a Server instance and its related DomainParticipant instance:

```
protected:

    std::shared_ptr<RpcServer> server_;
    DomainParticipant* participant_;
    std::string service_name_;
    std::atomic<bool> stop_;
```

When a `Server` instance is initialized, both `DomainParticipant` and `CalculatorServer` instances are created. The `CalculatorServer` instance is created using the previously created `DomainParticipant` instance, the implementation of the server-side IDL interface’s operations and the name of the RPC service:

```
    void init()
    {
        // Create the participant in Domain 0 with default QoS
        auto factory = DomainParticipantFactory::get_shared_instance();

        if (!factory)
        {
            throw std::runtime_error("Failed to get participant factory instance");
        }

        DomainParticipantQos participant_qos;

        participant_ = factory->create_participant(0, participant_qos);

        if (!participant_)
        {
            throw std::runtime_error("Failed to create participant");
        }

        // Create the server with default QoS, using the user-implemented operations
        std::shared_ptr<CalculatorServer_IServerImplementation> server_impl =
            std::make_shared<ServerImplementation>();

        ReplierQos qos;

        server_ = create_CalculatorServer(
                        *participant_,
                        service_name_.c_str(),
                        qos,
                        0,
                        server_impl);

        if (!server_)
        {
            throw std::runtime_error("Server initialization failed");
        }

        std::cout << "Server initialized with ID: " << participant_->guid().guidPrefix << std::endl;
    }
```

Once all the Server’s entities are created, the RPC server is started using the `CalculatorServer::run()` method:

```
    void run()
    {
        if (is_stopped())
        {
            return;
        }

        server_->run();

        std::cout << "Server running" << std::endl;
    }
```

Similarly, when the application is stopped, the RPC server is also stopped using the `CalculatorServer::stop()` method:

```
    void stop()
    {
        stop_.store(true);
        server_->stop();

        std::cout << "Server execution stopped" << std::endl;
    }
```

Before finishing the application, all the internal DDS and RPC entities involved in the RPC communication are deleted by calling `CalculatorServer` and `DomainParticipant` destructors:

```
    ~Server()
    {
        server_.reset();

        if (participant_)
        {
            // Delete DDS entities contained within the DomainParticipant
            participant_->delete_contained_entities();

            // Delete DomainParticipant
            DomainParticipantFactory::get_shared_instance()->delete_participant(participant_);
        }
    }
```

The `main()` function contains all the steps described above. It runs the `Server::run()` method in a different thread to allow the user to stop the server by sending a signal (for example, Ctrl+C):

```
int main(
        int argc,
        char** argv)
{
    // Create the server
    std::shared_ptr<Server> server = std::make_shared<Server>("CalculatorService");

    server->init();

    std::thread thread(&Server::run, server);

    stop_handler = [&](int signum)
    {
        std::cout << "Signal received, stopping execution." << std::endl;
        server->stop();
    };

        signal(SIGINT, signal_handler);
        signal(SIGTERM, signal_handler);
    #ifndef _WIN32
        signal(SIGQUIT, signal_handler);
        signal(SIGHUP, signal_handler);
    #endif // _WIN32

    std::cout << "Server running. Please press Ctrl+C to stop the server at any time." << std::endl;

    thread.join();

    return 0;
}
```

<a id="client-application"></a>

### 6.3.8.2. Client application

Now, we will create the client application. Running it, a new RPC client will be created and ready to send requests to the server application. User can send requests by specifying the operation name and through the CLI, and the results will be printed on the screen after receiving the reply from the server.

Create a `CalculatorClient.cpp` file with this [content](https://github.com/eProsima/Fast-DDS-docs/tree/3.6.x/code/Examples/C++/RpcClientServerBasic/src/CalculatorClient.cpp):

<a id="id2"></a>

#### 6.3.8.2.1. Examining the code

The `CalculatorClient.cpp` file contains the implementation of the `Client` class, formed by a `Calculator` client instance and its related `DomainParticipant`. Additionally, the operation to be performed is also stored:

```
    std::shared_ptr<Calculator> client_;
    DomainParticipant* participant_;
    std::unique_ptr<Operation> operation_;
    std::string service_name_;
```

All this members are initialized calling `init()` method, in the same way as in the `Server` class:

```
    void init()
    {
        // Create the participant in Domain 0 with default QoS
        auto factory = DomainParticipantFactory::get_shared_instance();

        if (!factory)
        {
            throw std::runtime_error("Failed to get participant factory instance");
        }

        DomainParticipantQos participant_qos;

        participant_ = factory->create_participant(0, participant_qos);

        if (!participant_)
        {
            throw std::runtime_error("Participant initialization failed");
        }

        // Create the client with default QoS
        RequesterQos qos;

        client_ = create_CalculatorClient(*participant_, service_name_.c_str(), qos);

        if (!client_)
        {
            throw std::runtime_error("Failed to create client");
        }

        std::cout << "Client initialized with ID: " << participant_->guid().guidPrefix << std::endl;
    }
```

When the client performs an operation (*i.e*: sends a request), three different situations can happen:

- The operation is successful (*i.e* the client sends the request and receives the reply from the server).
- The operation fails (*i.e* the client sends the request but an exception occurs). For example, if the operation is not implemented in the server side or an RPC exception occurs (for example, if computing the result raises an `OverflowException`).
- A timeout is configured to avoid blocking the thread infinitely if no replies are received for a given request and the maximum time is reached. In this case, the client will stop waiting for the reply and return a timeout error.

To process each operation in the same way, the following design pattern is used: each operation implements a `Operation` abstract class, which contains a `execute()` method:

```
class Operation
{

public:

    virtual OperationStatus execute() = 0;

};
```

After calling this method, it will return an enum `OperationStatus` indicating the result of the operation (and addressing each of the cases previously described):

```
enum class OperationStatus
{
    SUCCESS,
    TIMEOUT,
    ERROR
};
```

It makes easier to add new operations (for example, `@feed` operations) without modifying the main execution flow. Each operation stores the data required to execute the operation, for example, a reference to the client used to send the request, as well as the operation input data.

When `RepresentationLimits` operation is executed, client sends a request to the server and waits for the server reply, printing the received result. If something fails or the timeout is exceeded (for example, if no servers are available), the operation fails:

```
class RepresentationLimits : public Operation
{

public:

    RepresentationLimits(
            std::shared_ptr<Calculator> client)
        : client_(client)
    {
    };

    OperationStatus execute() override
    {
        // Send the request to the server and wait for the reply
        if (auto client = client_.lock())
        {
            RpcFuture<Calculator_representation_limits_Out> future = client->representation_limits();

            if (future.wait_for(std::chrono::milliseconds(1000)) != std::future_status::ready)
            {
                std::cerr << "Operation timed out" << std::endl;

                return OperationStatus::TIMEOUT;
            }

            try
            {
                out_param_values_ = future.get();

                // Print the results
                std::cout <<
                        "Representation limits received: min_value = " << out_param_values_.min_value
                        << ", max_value = " << out_param_values_.max_value << std::endl;

                return OperationStatus::SUCCESS;
            }
            catch (const RpcException& e)
            {
                std::cerr << "RPC exception occurred: " << e.what() << std::endl;

                return OperationStatus::ERROR;
            }
        }
        else
        {
            throw std::runtime_error("Client reference expired");
        }
    };

protected:

    Calculator_representation_limits_Out out_param_values_;
    std::weak_ptr<Calculator> client_;

};
```

Similarly for `Addition` operation:

```
class Addition : public Operation
{

public:

    Addition(
            std::shared_ptr<Calculator> client,
            std::int32_t x,
            std::int32_t y)
        : x_(x)
        , y_(y)
        , client_(client)
    {
    }

    OperationStatus execute() override
    {
        // Send the request to the server and wait for the reply
        if (auto client = client_.lock())
        {
            RpcFuture<int32_t> future = client->addition(x_, y_);

            if (future.wait_for(std::chrono::milliseconds(1000)) != std::future_status::ready)
            {
                std::cerr << "Operation timed out" << std::endl;

                return OperationStatus::TIMEOUT;
            }

            try
            {
                result_ = future.get();
                // Print the result
                std::cout << "Addition result: " << x_ << " + " << y_ << " = " << result_ << std::endl;

                return OperationStatus::SUCCESS;
            }
            catch (const RpcException& e)
            {
                std::cerr << "RPC exception occurred: " << e.what() << std::endl;

                return OperationStatus::ERROR;
            }
        }
        else
        {
            throw std::runtime_error("Client reference expired");
        }
    };

protected:

    std::int32_t x_;
    std::int32_t y_;
    std::int32_t result_;
    std::weak_ptr<Calculator> client_;

};
```

and `Subtraction` operation:

```
class Subtraction : public Operation
{

public:

    Subtraction(
            std::shared_ptr<Calculator> client,
            std::int32_t x,
            std::int32_t y)
        : x_(x)
        , y_(y)
        , client_(client)
    {
    }

    OperationStatus execute() override
    {
        // Send the request to the server and wait for the reply
        if (auto client = client_.lock())
        {
            RpcFuture<int32_t> future = client->subtraction(x_, y_);

            if (future.wait_for(std::chrono::milliseconds(1000)) != std::future_status::ready)
            {
                std::cerr << "Operation timed out" << std::endl;

                return OperationStatus::TIMEOUT;
            }

            try
            {
                result_ = future.get();

                // Print the result
                std::cout << "Subtraction result: " << x_ << " - " << y_ << " = " << result_ << std::endl;

                return OperationStatus::SUCCESS;
            }
            catch (const RpcException& e)
            {
                std::cerr << "RPC exception occurred: " << e.what() << std::endl;

                return OperationStatus::ERROR;
            }
        }
        else
        {
            throw std::runtime_error("Client reference expired");
        }
    };

protected:

    std::int32_t x_;
    std::int32_t y_;
    std::int32_t result_;
    std::weak_ptr<Calculator> client_;

};
```

The operation to be performed is configured from the parsed CLI input using the `set_operation()` factory method. Input operands are hardcoded to simply the input parsing:

```
    void set_operation(
            const OperationType& operation)
    {
        switch (operation)
        {
            case OperationType::ADDITION:
                operation_ = std::unique_ptr<Operation>(new Addition(client_, 5, 3));
                break;
            case OperationType::SUBTRACTION:
                operation_ = std::unique_ptr<Operation>(new Subtraction(client_, 5, 3));
                break;
            case OperationType::REPRESENTATION_LIMITS:
                operation_ = std::unique_ptr<Operation>(new RepresentationLimits(client_));
                break;
            default:
                throw std::runtime_error("Invalid operation type");
        }
    }
```

When `send_request()` method is called, the input operation is configured and the client executes it. A boolean is returned, `true` if the operation is successful or `false` otherwise:

```
    bool send_request(const OperationType& operation)
    {
        // Set the operation to be executed
        set_operation(operation);

        // Execute the operation
        if (operation_)
        {
            OperationStatus status = operation_->execute();

            return (status == OperationStatus::SUCCESS);
        }

        return false;
    }
```

Finally, the `main()` function process the user input (specifying the operation to be performed), initializes a new client and tries to execute the operation until a max number of attempts `n_attempts`:

```
int main(
        int argc,
        char** argv)
{
    // Parse operation type from command line arguments
    if (argc < 2)
    {
        std::cerr << "Usage: " << argv[0] << " <operation_type>" << std::endl;
        std::cerr << "Available operations: add, sub, rep" << std::endl;
        return 1;
    }

    OperationType operation;

    if (std::string(argv[1]) == "add")
    {
        operation = OperationType::ADDITION;
    }
    else if (std::string(argv[1]) == "sub")
    {
        operation = OperationType::SUBTRACTION;
    }
    else if (std::string(argv[1]) == "rep")
    {
        operation = OperationType::REPRESENTATION_LIMITS;
    }
    else
    {
        std::cerr << "Invalid operation type" << std::endl;
        return 1;
    }

    // Create the client
    Client client("CalculatorService");

    // Initialize the client
    client.init();

    // Wait for endpoint matching
    std::this_thread::sleep_for(std::chrono::milliseconds(1000));

    int n_attempts = 10;
    for (int i = 0; i < n_attempts; ++i)
    {
        std::cout << "Attempting to send request, attempt " << (i + 1) << "/" << n_attempts << std::endl;

        // Send a request to the server
        if (client.send_request(operation))
        {
            std::cout << "Request sent successfully" << std::endl;
            break;
        }
        else
        {
            std::cerr << "Failed to send request" << std::endl;
        }

        if (i == n_attempts - 1)
        {
            std::cerr << "Failed to send request after " << n_attempts << " attempts" << std::endl;
            return 1;
        }
        // Wait for a while before trying again
        std::this_thread::sleep_for(std::chrono::milliseconds(1000));
    }

    return 0;
}
```

Note that, before sending the first request, we are waiting some time to make sure that all internal DDS entities are matched. This way, we avoid losing requests by sending them before client and server are discovered each other.

<a id="update-the-cmakelists-txt-file"></a>

### 6.3.8.3. Update the *CMakeLists.txt* file

Before building the application, we need to update the *CMakeLists.txt* file of the workspace to add the executable and the required libraries. The following code should be added at the end of the file:

```
add_executable(basic_client src/CalculatorClient.cpp
    ${CLIENT_SERVER_BASIC_TYPES_SOURCES_CXX}
    ${CLIENT_SERVER_BASIC_TYPES_SOURCES_IPP}
)

target_link_libraries(basic_client fastdds fastcdr)

add_executable(basic_server src/CalculatorServer.cpp
    ${CLIENT_SERVER_BASIC_TYPES_SOURCES_CXX}
    ${CLIENT_SERVER_BASIC_TYPES_SOURCES_IPP}
)

target_link_libraries(basic_server fastdds fastcdr)
```

<a id="build-the-application"></a>

## 6.3.9. Build the application

Now that all the files are created, the application can be built. To do so, open a terminal in the *workspace_CalculatorBasic* directory and run the following commands:

```
mkdir build && cd build
cmake ..
cmake --build .
```

The generated executable will be located in the *build* subdirectory.

<a id="run-the-application"></a>

## 6.3.10. Run the application

To test the application, open two terminals in the *workspace_CalculatorBasic* directory and execute the following commands:

- In the first terminal, run the server application:

```
./build/basic_server
```

- In the second terminal, run the client application and specify the operation to be performed. For example, to perform an addition of two numbers (5 and 3), run the following command:

```
./build/basic_client add
```

You should see the result of the operation printed on the screen:

```
Attempting to send request, attempt 2/10
Addition result: 5 + 3 = 8
Request sent successfully
```

The output of the rest operations should be similar to the following:

- Subtraction:

```
./build/basic_client sub

Attempting to send request, attempt 2/10
Subtraction result: 5 - 3 = 2
Request sent successfully
```

- Representation limits:

```
./build/basic_client rep

Attempting to send request, attempt 2/10
Representation limits received: min_value = -2147483648, max_value = 2147483647
Request sent successfully
```

<a id="next-steps"></a>

## 6.3.11. Next steps

The application that we have created only contains basic asynchronous RPC operations. This example can be extended to include streaming of input and output data by defining `@feed` annotated operations in the interface of the IDL file. An example of this can be seen in the next section ([Building a RPC Client/Server application with data streaming](../rpc_calculator_feed_app/intro.md)).
