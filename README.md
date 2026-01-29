# Hybrid Kernel Operating System Simulation

## Project Overview

This project is a **conceptual simulation** of a **hybrid kernel operating system architecture**. It demonstrates how a hybrid kernel coordinates user requests and delegates work to independent user-space services using message-based Inter-Process Communication (IPC).

> **Note**: This is an educational simulation, not a real operating system. It demonstrates OS architecture concepts without actual hardware interaction or kernel-level programming.

## What This Simulation Demonstrates

### Core Concepts

1. **Hybrid Kernel Architecture**
   - The kernel **coordinates** requests but does NOT implement service logic
   - Services are independent modules that **do the actual work**
   - Clear separation between kernel space and user space

2. **Message-Based IPC**
   - All communication between kernel and services uses message passing
   - No direct service-to-service communication
   - Every message is logged for visibility

3. **Modularity**
   - Services are independent, pluggable modules
   - Each service handles only its specific responsibility
   - New services can be added without modifying the kernel

## Project Structure

```
hybrid-kernel-simulation/
│
├── kernel/
│   ├── __init__.py
│   ├── kernel.py          # Core kernel logic - routes requests to services
│   └── ipc.py             # Message-passing mechanism (IPC)
│
├── services/
│   ├── __init__.py
│   ├── file_service.py    # User-space file system service
│   └── driver_service.py  # User-space device driver service
│
├── user/
│   ├── __init__.py
│   └── user_process.py    # Simulated user process
│
├── main.py                # Entry point - runs the simulation
├── README.md              # This file
└── ProjectDoc.md          # Development instructions
```

## How to Run

### Requirements
- Python 3.6 or higher
- No external dependencies (uses only standard Python library)

### Running the Simulation

1. Navigate to the project directory:
   ```bash
   cd hybrid-kernel-simulation
   ```

2. Run the simulation:
   ```bash
   python main.py
   ```

3. Observe the output showing the complete request/response flow

## Expected Output

The simulation will display:

1. **System Initialization**
   - IPC message bus creation
   - Kernel initialization
   - Service registration

2. **Request Flow Demonstration**
   - File system operations (list, read, write)
   - Device driver operations (read, status check)
   - Complete message flow for each request

3. **Summary Statistics**
   - Total IPC messages exchanged
   - Services utilized
   - Architecture features demonstrated

### Sample Output Flow

```
[User] Sending request
[Kernel] Received request
[Kernel] Routing request to FILE service
[IPC] Message #1: Kernel -> FILEService
[FileService] Processing READ request
[IPC] Message #2: FILEService -> Kernel
[Kernel] Returning response to user process
[User] Response received
```

## Architecture Explanation

### Kernel vs User-Space Separation

**Kernel Space:**
- Contains the kernel module (`kernel/kernel.py`)
- Responsible for:
  - Receiving requests from user processes
  - Determining which service should handle each request
  - Routing messages via IPC
  - Returning responses to users
- Does **NOT** implement any service logic directly

**User Space:**
- Contains service modules (`services/`)
- Each service:
  - Operates independently
  - Handles specific types of requests
  - Communicates only via IPC
  - Has no direct access to other services

### How IPC Supports Modularity

The IPC mechanism (`kernel/ipc.py`) provides:

1. **Standardized Communication**
   - All messages use a consistent format
   - Request: `{type, action, data}`
   - Response: `{status, data, message}`

2. **Loose Coupling**
   - Services don't need to know about each other
   - Kernel doesn't need to know service implementation details
   - Easy to add/remove/replace services

3. **Visibility**
   - All messages are logged
   - Clear audit trail of system behavior
   - Easy to debug and understand flow

4. **Scalability**
   - New services can be added by:
     - Creating a new service class
     - Registering it with the kernel
     - No changes needed to existing code

## Components Explained

### 1. IPC (kernel/ipc.py)
- `MessageBus` class handles all message passing
- Logs every message for visibility
- Provides helper methods for creating standardized messages

### 2. Kernel (kernel/kernel.py)
- `Kernel` class coordinates all requests
- Maintains a registry of available services
- Routes requests to appropriate services
- **Never** implements service logic directly

### 3. File Service (services/file_service.py)
- Handles file system operations (READ, WRITE, LIST)
- Maintains simulated in-memory file storage
- Completely independent from kernel

### 4. Driver Service (services/driver_service.py)
- Handles device operations (DEVICE_READ, DEVICE_WRITE, DEVICE_STATUS)
- Manages simulated device states
- Demonstrates multi-service architecture

### 5. User Process (user/user_process.py)
- Simulates a user application
- Creates requests and sends them to the kernel
- Receives and displays responses

### 6. Main (main.py)
- Entry point for the simulation
- Initializes all components
- Demonstrates various request types
- Shows complete system flow

## Key Design Principles

1. **Separation of Concerns**
   - Kernel coordinates, services execute
   - Each component has a single, clear responsibility

2. **Message-Based Communication**
   - No direct function calls between kernel and services
   - All communication goes through IPC

3. **Independence**
   - Services are self-contained modules
   - Can be developed, tested, and modified independently

4. **Clarity Over Complexity**
   - Simple, readable code
   - Extensive logging for understanding
   - Educational focus

## Educational Value

This simulation helps understand:

- How hybrid kernels differ from monolithic and microkernels
- Why message-based IPC is important for modularity
- How OS components communicate
- The benefits of separating kernel and user space
- How to design modular, scalable systems

## Extending the Simulation

To add a new service:

1. Create a new file in `services/` (e.g., `network_service.py`)
2. Implement a class with a `process_request(request)` method
3. In `main.py`, instantiate your service
4. Register it with the kernel: `kernel.register_service("NETWORK", network_service)`
5. Create requests with `type: "NETWORK"` from user processes

## License

This is an educational project created for learning purposes.

## Authors

Group 52 - Operating Systems Course
