"""
Hybrid Kernel Operating System Simulation
Main entry point for the simulation

This simulation demonstrates a hybrid kernel architecture where:
- The kernel coordinates requests
- User-space services handle the actual work
- All communication happens via IPC (message passing)
"""

from kernel.ipc import MessageBus
from kernel.kernel import Kernel
from services.file_service import FileService
from services.driver_service import DriverService
from user.user_process import UserProcess


def print_header(title):
    """Print a formatted header"""
    print(f"\n{'#'*70}")
    print(f"# {title.center(66)} #")
    print(f"{'#'*70}\n")


def main():
    """Main simulation entry point"""
    
    print_header("HYBRID KERNEL OPERATING SYSTEM SIMULATION")
    print("Demonstrating kernel-service separation with IPC-based communication\n")
    
    # Phase 1: Initialize IPC
    print_header("PHASE 1: SYSTEM INITIALIZATION")
    print("[System] Initializing IPC Message Bus...")
    ipc = MessageBus()
    
    # Phase 2: Initialize Kernel
    print("\n[System] Initializing Kernel...")
    kernel = Kernel(ipc)
    
    # Phase 3: Initialize and Register Services
    print("\n[System] Initializing User-Space Services...")
    file_service = FileService(ipc)
    driver_service = DriverService(ipc)
    
    print("\n[System] Registering services with kernel...")
    kernel.register_service("FILE", file_service)
    kernel.register_service("DRIVER", driver_service)
    
    print(f"\n[System] Registered services: {', '.join(kernel.get_registered_services())}")
    
    # Phase 4: Create User Process
    print("\n[System] Creating User Process...")
    user = UserProcess(kernel, ipc)
    
    # Phase 5: Demonstrate Request Flow
    print_header("PHASE 2: DEMONSTRATING REQUEST FLOW")
    
    # File operations
    print("\n--- FILE SYSTEM OPERATIONS ---")
    user.list_files()
    user.read_file("readme.txt")
    user.write_file("newfile.txt", "This is a new file created by the user process!")
    user.read_file("newfile.txt")
    
    # Device operations
    print("\n\n--- DEVICE DRIVER OPERATIONS ---")
    user.check_device_status()
    user.read_device("disk")
    user.check_device_status("network")
    
    # Phase 6: Summary
    print_header("PHASE 3: SIMULATION SUMMARY")
    stats = ipc.get_stats()
    print(f"[System] Total IPC messages exchanged: {stats['total_messages']}")
    print(f"[System] Services used: {', '.join(kernel.get_registered_services())}")
    print("\n[System] Simulation demonstrates:")
    print("  [OK] Kernel-service separation (hybrid kernel architecture)")
    print("  [OK] Message-based IPC for all communication")
    print("  [OK] Modular user-space services")
    print("  [OK] Clear request/response flow")
    
    print_header("SIMULATION COMPLETE")
    print("The hybrid kernel successfully coordinated requests to user-space services")
    print("using IPC-based message passing, demonstrating modularity and separation.\n")


if __name__ == "__main__":
    main()
