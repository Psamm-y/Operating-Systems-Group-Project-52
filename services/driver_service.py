"""
Driver Service Module
User-space service that handles device driver operations
"""


class DriverService:
    """
    User-space device driver service.
    Handles device operations independently from the kernel.
    """
    
    def __init__(self, ipc):
        """
        Initialize the driver service
        
        Args:
            ipc (MessageBus): The IPC message bus for communication
        """
        self.ipc = ipc
        self.devices = {
            "printer": {"status": "ready", "data": ""},
            "disk": {"status": "ready", "data": "Disk storage data"},
            "network": {"status": "connected", "data": "Network interface active"}
        }
        print("[DriverService] Driver Service initialized")
    
    def process_request(self, request):
        """
        Process a device driver request
        
        Args:
            request (dict): Request message with 'action' and 'data'
            
        Returns:
            dict: Response message
        """
        action = request.get("action")
        data = request.get("data", {})
        
        print(f"[DriverService] Processing {action} request")
        
        if action == "DEVICE_READ":
            return self._handle_device_read(data)
        elif action == "DEVICE_WRITE":
            return self._handle_device_write(data)
        elif action == "DEVICE_STATUS":
            return self._handle_device_status(data)
        else:
            return self.ipc.create_response(
                "ERROR",
                message=f"Unknown action: {action}"
            )
    
    def _handle_device_read(self, data):
        """Handle device read operation"""
        device_name = data.get("device")
        
        if not device_name:
            return self.ipc.create_response(
                "ERROR",
                message="No device name provided"
            )
        
        if device_name in self.devices:
            device_data = self.devices[device_name]["data"]
            print(f"[DriverService] Read from device '{device_name}'")
            return self.ipc.create_response(
                "OK",
                data={"device": device_name, "content": device_data},
                message=f"Successfully read from {device_name}"
            )
        else:
            print(f"[DriverService] Device not found: {device_name}")
            return self.ipc.create_response(
                "ERROR",
                message=f"Device not found: {device_name}"
            )
    
    def _handle_device_write(self, data):
        """Handle device write operation"""
        device_name = data.get("device")
        content = data.get("content")
        
        if not device_name or content is None:
            return self.ipc.create_response(
                "ERROR",
                message="Device name and content required"
            )
        
        if device_name in self.devices:
            self.devices[device_name]["data"] = content
            print(f"[DriverService] Wrote to device '{device_name}'")
            return self.ipc.create_response(
                "OK",
                data={"device": device_name},
                message=f"Successfully wrote to {device_name}"
            )
        else:
            return self.ipc.create_response(
                "ERROR",
                message=f"Device not found: {device_name}"
            )
    
    def _handle_device_status(self, data):
        """Handle device status check"""
        device_name = data.get("device")
        
        if not device_name:
            # Return status of all devices
            device_statuses = {name: dev["status"] for name, dev in self.devices.items()}
            print(f"[DriverService] Retrieved status for all devices")
            return self.ipc.create_response(
                "OK",
                data={"devices": device_statuses},
                message="Retrieved all device statuses"
            )
        
        if device_name in self.devices:
            status = self.devices[device_name]["status"]
            print(f"[DriverService] Device '{device_name}' status: {status}")
            return self.ipc.create_response(
                "OK",
                data={"device": device_name, "status": status},
                message=f"Device {device_name} is {status}"
            )
        else:
            return self.ipc.create_response(
                "ERROR",
                message=f"Device not found: {device_name}"
            )
