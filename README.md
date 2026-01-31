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
├── app.py                 # Streamlit web interface (NEW)
├── main.py                # CLI entry point
├── requirements.txt       # Python dependencies (NEW)
├── README.md              # This file
└── DEPLOYMENT.md          # Web deployment guide (NEW)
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

## Running Options

### Option 1: Web Interface (Recommended)

Run the **browser-based Streamlit interface** for a visual experience:

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

**Features:**
- 🖥️ Visual interface with buttons and forms
- 📊 Real-time system status and IPC message count
- 📜 Complete logs viewer showing kernel/IPC/service flow
- 🎨 Organized tabs for file operations and device operations
- 🔄 Reset system functionality

See [DEPLOYMENT.md](DEPLOYMENT.md) for cloud deployment instructions (Streamlit Cloud, Render).

### Option 2: Interactive CLI

Run the **command-line interactive menu**:

```bash
python main.py
```

3. **Interact with the menu** - Choose from the following options:
   - **1. List files** - Display all available files
   - **2. Read file** - Read content from a specific file
   - **3. Write file** - Create or update a file
   - **4. Device status** - Check device status (all or specific)
   - **5. Read device** - Read data from a device
   - **6. Exit** - Exit the simulation

## Interactive CLI Menu

The simulation now features an **interactive menu-driven interface** that allows you to send live requests to the kernel:

```
MENU:
  1. List files
  2. Read file
  3. Write file
  4. Device status
  5. Read device
  6. Exit

Enter your choice (1-6):
```

### Example Interaction

```
Enter your choice (1-6): 1
[User] Requesting file list
[Kernel] Received request
[IPC] Message #1: Kernel -> FILEService
[FileService] Processing LIST request
[User] Available files: readme.txt, data.txt, config.txt

Enter your choice (1-6): 2
Enter filename to read: readme.txt
[User] Requesting to read file: readme.txt
[Kernel] Routing request to FILE service
[User] File content: Welcome to the Hybrid Kernel Simulation!
```

## Expected Output

The simulation will display:

1. **System Initialization**
   - IPC message bus creation
   - Kernel initialization
   - Service registration

2. **Interactive Menu**
   - User-driven request flow
   - Live file system operations (list, read, write)
   - Live device driver operations (read, status check)
   - Complete message flow for each request

3. **Summary Statistics** (on exit)
   - Total IPC messages exchanged
   - Services utilized
   - Architecture features demonstrated

### Sample Message Flow

When you select an option from the interactive menu, you'll see the complete message flow:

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
