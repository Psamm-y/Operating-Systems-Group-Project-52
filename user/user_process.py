"""
User Process Module
Simulates user processes that make requests to the kernel
"""


class UserProcess:
    """
    Simulates a user process that interacts with the kernel.
    Sends requests and receives responses.
    """
    
    def __init__(self, kernel, ipc):
        """
        Initialize the user process
        
        Args:
            kernel (Kernel): The kernel instance to communicate with
            ipc (MessageBus): The IPC message bus for creating messages
        """
        self.kernel = kernel
        self.ipc = ipc
        print("[User] User Process initialized")
    
    def send_request(self, request):
        """
        Send a request to the kernel
        
        Args:
            request (dict): The request message
            
        Returns:
            dict: Response from the kernel
        """
        print(f"[User] Sending request: {request}")
        response = self.kernel.handle_request(request)
        print(f"[User] Response received: {response}")
        return response
    
    def read_file(self, filename):
        """
        Request to read a file
        
        Args:
            filename (str): Name of the file to read
        """
        print(f"\n{'='*60}")
        print(f"[User] Requesting to read file: {filename}")
        print(f"{'='*60}")
        
        request = self.ipc.create_message(
            "FILE",
            "READ",
            {"filename": filename}
        )
        response = self.send_request(request)
        
        if response["status"] == "OK":
            content = response["data"].get("content", "")
            print(f"[User] File content: {content}")
        else:
            print(f"[User] Error: {response.get('message', 'Unknown error')}")
        
        return response
    
    def write_file(self, filename, content):
        """
        Request to write to a file
        
        Args:
            filename (str): Name of the file to write
            content (str): Content to write
        """
        print(f"\n{'='*60}")
        print(f"[User] Requesting to write to file: {filename}")
        print(f"{'='*60}")
        
        request = self.ipc.create_message(
            "FILE",
            "WRITE",
            {"filename": filename, "content": content}
        )
        response = self.send_request(request)
        
        if response["status"] == "OK":
            print(f"[User] Successfully wrote to {filename}")
        else:
            print(f"[User] Error: {response.get('message', 'Unknown error')}")
        
        return response
    
    def list_files(self):
        """Request to list all files"""
        print(f"\n{'='*60}")
        print(f"[User] Requesting file list")
        print(f"{'='*60}")
        
        request = self.ipc.create_message("FILE", "LIST")
        response = self.send_request(request)
        
        if response["status"] == "OK":
            files = response["data"].get("files", [])
            print(f"[User] Available files: {', '.join(files)}")
        else:
            print(f"[User] Error: {response.get('message', 'Unknown error')}")
        
        return response
    
    def read_device(self, device_name):
        """
        Request to read from a device
        
        Args:
            device_name (str): Name of the device to read
        """
        print(f"\n{'='*60}")
        print(f"[User] Requesting to read from device: {device_name}")
        print(f"{'='*60}")
        
        request = self.ipc.create_message(
            "DRIVER",
            "DEVICE_READ",
            {"device": device_name}
        )
        response = self.send_request(request)
        
        if response["status"] == "OK":
            content = response["data"].get("content", "")
            print(f"[User] Device data: {content}")
        else:
            print(f"[User] Error: {response.get('message', 'Unknown error')}")
        
        return response
    
    def check_device_status(self, device_name=None):
        """
        Request device status
        
        Args:
            device_name (str): Optional device name, or None for all devices
        """
        print(f"\n{'='*60}")
        if device_name:
            print(f"[User] Requesting status for device: {device_name}")
        else:
            print(f"[User] Requesting status for all devices")
        print(f"{'='*60}")
        
        request = self.ipc.create_message(
            "DRIVER",
            "DEVICE_STATUS",
            {"device": device_name} if device_name else {}
        )
        response = self.send_request(request)
        
        if response["status"] == "OK":
            if device_name:
                status = response["data"].get("status", "")
                print(f"[User] Device {device_name} status: {status}")
            else:
                devices = response["data"].get("devices", {})
                print(f"[User] Device statuses: {devices}")
        else:
            print(f"[User] Error: {response.get('message', 'Unknown error')}")
        
        return response
    
    def run_interactive_cli(self):
        """
        Run an interactive CLI menu for the user to send requests to the kernel
        """
        print("\n" + "="*70)
        print("  HYBRID KERNEL SIMULATION - INTERACTIVE MODE")
        print("="*70)
        
        while True:
            print("\n" + "-"*70)
            print("MENU:")
            print("  1. List files")
            print("  2. Read file")
            print("  3. Write file")
            print("  4. Device status")
            print("  5. Read device")
            print("  6. Exit")
            print("-"*70)
            
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1":
                # List files
                self.list_files()
                
            elif choice == "2":
                # Read file
                filename = input("Enter filename to read: ").strip()
                if filename:
                    self.read_file(filename)
                else:
                    print("[User] Error: Filename cannot be empty")
                    
            elif choice == "3":
                # Write file
                filename = input("Enter filename to write: ").strip()
                if not filename:
                    print("[User] Error: Filename cannot be empty")
                    continue
                content = input("Enter content to write: ").strip()
                if not content:
                    print("[User] Error: Content cannot be empty")
                    continue
                self.write_file(filename, content)
                
            elif choice == "4":
                # Device status
                device_name = input("Enter device name (or press Enter for all devices): ").strip()
                if device_name:
                    self.check_device_status(device_name)
                else:
                    self.check_device_status()
                    
            elif choice == "5":
                # Read device
                device_name = input("Enter device name to read: ").strip()
                if device_name:
                    self.read_device(device_name)
                else:
                    print("[User] Error: Device name cannot be empty")
                    
            elif choice == "6":
                # Exit
                print("\n[User] Exiting interactive mode...")
                print("="*70)
                break
                
            else:
                print(f"[User] Invalid choice: {choice}. Please enter a number between 1 and 6.")

