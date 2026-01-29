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
