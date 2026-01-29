

# Development Instructions

## Hybrid Kernel Operating System Simulation (Group 52)

### Project Goal

Build a **simple, runnable simulation** that demonstrates a **hybrid kernel operating system architecture**, showing how user requests are handled by a kernel and forwarded to user-space services using message passing (IPC).

This is a **conceptual OS simulation**, not a real operating system.



## Scope and Constraints

### In Scope

* Kernel vs user-space separation
* Message-based communication (IPC)
* Modular services
* Clear execution flow shown via logs/output

### Out of Scope

* Real hardware interaction
* Actual process scheduling
* Real file I/O
* Kernel-level programming
* Threads, interrupts, bootloaders



## Technology Requirements

* **Language:** Python 3 (preferred for clarity and speed)
* **Interface:** Command Line (CLI)
* **Dependencies:** None (standard Python only)



## Project Structure (Mandatory)

```
hybrid-kernel-simulation/
│
├─ kernel/
│   ├─ kernel.py        # Core kernel logic
│   └─ ipc.py           # Message-passing mechanism
│
├─ services/
│   ├─ file_service.py  # User-space file system service
│   └─ driver_service.py# User-space driver service (optional but recommended)
│
├─ user/
│   └─ user_process.py  # Simulated user process
│
├─ main.py              # Entry point
└─ README.md            # Documentation
```

This structure itself must reflect **modularity**.



## Functional Requirements

### 1. Kernel Component

The kernel must:

* Receive requests from user processes
* Decide which service should handle the request
* Forward requests using IPC
* Receive responses and return them to the user

The kernel **must not** process file or driver logic directly.



### 2. IPC Component

The IPC mechanism must:

* Simulate message passing
* Act as the only communication path between:

  * Kernel
  * User-space services
* Be implemented using:

  * Function calls or message queues (no threads required)

IPC must log when messages are sent and received.



### 3. User-Space Services

Each service must:

* Exist as an independent module
* Handle only its own responsibility
* Respond to kernel messages
* Not communicate directly with other services

Required service:

* **File System Service** (simulated)

Optional but recommended:

* **Device Driver Service**



### 4. User Process

The user process must:

* Create a request (e.g. file read)
* Send it to the kernel
* Receive and display the response



## Message Format (Standardized)

Requests and responses should use a simple dictionary/object format.

Example request:

```text
{
  "type": "FILE",
  "action": "READ"
}
```

Example response:

```text
{
  "status": "OK",
  "data": "Simulated file content"
}
```



## Required Execution Flow

The simulation must clearly demonstrate the following sequence:

1. User process sends a request
2. Kernel receives the request
3. Kernel forwards the request via IPC
4. User-space service processes the request
5. Service sends a response back via IPC
6. Kernel returns the response to the user

This flow must be visible in logs/output.

---

## Logging Requirements (Very Important)

Each major step must print a message, e.g.:

* `[User] Sending request`
* `[Kernel] Received request`
* `[IPC] Forwarding message to File Service`
* `[File Service] Processing request`
* `[Kernel] Returning response`
* `[User] Response received`

These logs are **part of the demonstration**.

---

## README.md Requirements

The README must include:

1. Project description
2. What the simulation demonstrates
3. How to run the program
4. Explanation of kernel vs user-space separation
5. Explanation of how IPC supports modularity

---

## Acceptance Criteria (When Is This “Done”?)

The simulation is complete when:

* It runs successfully from `main.py`
* The console output clearly shows the full request flow
* Kernel and services are cleanly separated
* IPC is the only communication method
* The code structure reflects modular design
* The simulation can be explained in under 2 minutes

---

## Optional Enhancements (Only If Time Allows)

* Simulate service failure (e.g. file service error)
* Add a second user-space service
* Add simple performance counters (message count)

These are **not required**.

---

## Key Design Principle (Do Not Violate This)

The kernel **coordinates**; services **do the work**.
Services are **independent modules**, not kernel extensions.

---

## Final Reminder

Clarity > complexity.
Architecture demonstration > technical depth.