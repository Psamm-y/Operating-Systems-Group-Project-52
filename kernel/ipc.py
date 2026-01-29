"""
IPC (Inter-Process Communication) Module
Handles message passing between kernel and user-space services
"""


class MessageBus:
    """
    Simulates message-based IPC for communication between kernel and services.
    All communication must go through this message bus.
    """
    
    def __init__(self):
        """Initialize the message bus"""
        self.message_count = 0
    
    def send_message(self, sender, receiver, message):
        """
        Send a message from sender to receiver
        
        Args:
            sender (str): Name of the sending component
            receiver (str): Name of the receiving component
            message (dict): The message to send
            
        Returns:
            dict: The message that was sent
        """
        self.message_count += 1
        print(f"[IPC] Message #{self.message_count}: {sender} -> {receiver}")
        print(f"[IPC] Content: {message}")
        return message
    
    @staticmethod
    def create_message(msg_type, action, data=None):
        """
        Create a standardized message format
        
        Args:
            msg_type (str): Type of message (e.g., 'FILE', 'DRIVER')
            action (str): Action to perform (e.g., 'READ', 'WRITE')
            data (dict): Optional data payload
            
        Returns:
            dict: Formatted message
        """
        return {
            "type": msg_type,
            "action": action,
            "data": data or {}
        }
    
    @staticmethod
    def create_response(status, data=None, message=None):
        """
        Create a standardized response format
        
        Args:
            status (str): Status of the response ('OK' or 'ERROR')
            data (dict): Optional response data
            message (str): Optional status message
            
        Returns:
            dict: Formatted response
        """
        response = {
            "status": status,
            "data": data or {}
        }
        if message:
            response["message"] = message
        return response
    
    def get_stats(self):
        """Get IPC statistics"""
        return {
            "total_messages": self.message_count
        }
