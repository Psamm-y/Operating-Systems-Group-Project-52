"""
Kernel Module
Core kernel that coordinates requests and routes them to appropriate services
"""


class Kernel:
    """
    Hybrid Kernel - coordinates requests but delegates work to user-space services.
    The kernel does NOT implement service logic directly.
    """
    
    def __init__(self, ipc):
        """
        Initialize the kernel
        
        Args:
            ipc (MessageBus): The IPC message bus for communication
        """
        self.ipc = ipc
        self.services = {}
        print("[Kernel] Kernel initialized")
    
    def register_service(self, service_type, service_instance):
        """
        Register a user-space service with the kernel
        
        Args:
            service_type (str): Type of service (e.g., 'FILE', 'DRIVER')
            service_instance: The service instance to register
        """
        self.services[service_type] = service_instance
        print(f"[Kernel] Registered service: {service_type}")
    
    def handle_request(self, request):
        """
        Handle a request from a user process.
        Routes the request to the appropriate service via IPC.
        
        Args:
            request (dict): The request message
            
        Returns:
            dict: Response from the service
        """
        print(f"[Kernel] Received request: {request}")
        
        # Determine which service should handle this request
        service_type = request.get("type")
        
        if service_type not in self.services:
            print(f"[Kernel] ERROR: No service registered for type '{service_type}'")
            return self.ipc.create_response(
                "ERROR",
                message=f"No service available for type '{service_type}'"
            )
        
        # Get the appropriate service
        service = self.services[service_type]
        
        # Forward request to service via IPC
        print(f"[Kernel] Routing request to {service_type} service")
        self.ipc.send_message("Kernel", f"{service_type}Service", request)
        
        # Service processes the request
        response = service.process_request(request)
        
        # Receive response from service via IPC
        self.ipc.send_message(f"{service_type}Service", "Kernel", response)
        
        print(f"[Kernel] Returning response to user process")
        return response
    
    def get_registered_services(self):
        """Get list of registered services"""
        return list(self.services.keys())
