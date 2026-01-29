"""
File Service Module
User-space service that handles file system operations
"""


class FileService:
    """
    User-space file system service.
    Handles file operations independently from the kernel.
    """
    
    def __init__(self, ipc):
        """
        Initialize the file service
        
        Args:
            ipc (MessageBus): The IPC message bus for communication
        """
        self.ipc = ipc
        self.files = {
            "readme.txt": "Welcome to the Hybrid Kernel Simulation!",
            "data.txt": "This is simulated file data.",
            "config.txt": "System configuration file."
        }
        print("[FileService] File Service initialized")
    
    def process_request(self, request):
        """
        Process a file system request
        
        Args:
            request (dict): Request message with 'action' and 'data'
            
        Returns:
            dict: Response message
        """
        action = request.get("action")
        data = request.get("data", {})
        
        print(f"[FileService] Processing {action} request")
        
        if action == "READ":
            return self._handle_read(data)
        elif action == "WRITE":
            return self._handle_write(data)
        elif action == "LIST":
            return self._handle_list()
        else:
            return self.ipc.create_response(
                "ERROR",
                message=f"Unknown action: {action}"
            )
    
    def _handle_read(self, data):
        """Handle file read operation"""
        filename = data.get("filename")
        
        if not filename:
            return self.ipc.create_response(
                "ERROR",
                message="No filename provided"
            )
        
        if filename in self.files:
            content = self.files[filename]
            print(f"[FileService] Read file '{filename}': {content[:50]}...")
            return self.ipc.create_response(
                "OK",
                data={"filename": filename, "content": content},
                message=f"Successfully read {filename}"
            )
        else:
            print(f"[FileService] File not found: {filename}")
            return self.ipc.create_response(
                "ERROR",
                message=f"File not found: {filename}"
            )
    
    def _handle_write(self, data):
        """Handle file write operation"""
        filename = data.get("filename")
        content = data.get("content")
        
        if not filename or content is None:
            return self.ipc.create_response(
                "ERROR",
                message="Filename and content required"
            )
        
        self.files[filename] = content
        print(f"[FileService] Wrote to file '{filename}'")
        return self.ipc.create_response(
            "OK",
            data={"filename": filename},
            message=f"Successfully wrote to {filename}"
        )
    
    def _handle_list(self):
        """Handle file listing operation"""
        file_list = list(self.files.keys())
        print(f"[FileService] Listed {len(file_list)} files")
        return self.ipc.create_response(
            "OK",
            data={"files": file_list},
            message=f"Found {len(file_list)} files"
        )
