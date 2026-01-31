"""
Streamlit Web Interface for Hybrid Kernel Simulation
Provides a browser-based UI for interacting with the kernel
"""

import streamlit as st
import io
import sys
from contextlib import redirect_stdout, redirect_stderr

from kernel.ipc import MessageBus
from kernel.kernel import Kernel
from services.file_service import FileService
from services.driver_service import DriverService


# Initialize session state for kernel components
def initialize_system():
    """Initialize the kernel system components once"""
    if 'initialized' not in st.session_state:
        # Initialize IPC
        st.session_state.ipc = MessageBus()
        
        # Initialize Kernel
        st.session_state.kernel = Kernel(st.session_state.ipc)
        
        # Create and register services
        file_service = FileService(st.session_state.ipc)
        driver_service = DriverService(st.session_state.ipc)
        
        st.session_state.kernel.register_service("FILE", file_service)
        st.session_state.kernel.register_service("DRIVER", driver_service)
        
        st.session_state.initialized = True
        st.session_state.log_history = []


def capture_output(func, *args, **kwargs):
    """Capture stdout/stderr from a function call"""
    output_buffer = io.StringIO()
    error_buffer = io.StringIO()
    
    with redirect_stdout(output_buffer), redirect_stderr(error_buffer):
        result = func(*args, **kwargs)
    
    output = output_buffer.getvalue()
    errors = error_buffer.getvalue()
    
    return result, output, errors


def send_request(request):
    """Send a request to the kernel and capture output"""
    result, output, errors = capture_output(
        st.session_state.kernel.handle_request,
        request
    )
    
    # Store in log history
    log_entry = {
        'request': request,
        'response': result,
        'output': output,
        'errors': errors
    }
    st.session_state.log_history.append(log_entry)
    
    return result, output


def main():
    st.set_page_config(
        page_title="Hybrid Kernel Simulation",
        page_icon="",
        layout="wide"
    )
    
    # Initialize system
    initialize_system()
    
    # Header
    st.title(" Hybrid Kernel Operating System Simulation")
    st.markdown("**Interactive web-based interface for kernel-service communication**")
    st.divider()
    
    # Sidebar for system info
    with st.sidebar:
        st.header(" System Status")
        stats = st.session_state.ipc.get_stats()
        st.metric("Total IPC Messages", stats['total_messages'])
        
        services = st.session_state.kernel.get_registered_services()
        st.write("**Registered Services:**")
        for service in services:
            st.write(f" {service}")
        
        st.divider()
        
        if st.button(" Reset System", use_container_width=True):
            # Clear session state to reset
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    # Main content area with tabs
    tab1, tab2, tab3, tab4 = st.tabs(["File Operations", " Device Operations", "Logs", "About"])
    
    # Tab 1: File Operations
    with tab1:
        st.header("File System Operations")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("List Files")
            if st.button(" List All Files", use_container_width=True):
                request = st.session_state.ipc.create_message("FILE", "LIST")
                response, output = send_request(request)
                
                if response['status'] == 'OK':
                    files = response['data'].get('files', [])
                    st.success(f"Found {len(files)} files")
                    for file in files:
                        st.write(f" {file}")
                else:
                    st.error(response.get('message', 'Unknown error'))
        
        with col2:
            st.subheader("Read File")
            read_filename = st.text_input("Filename to read:", key="read_file")
            if st.button(" Read File", use_container_width=True):
                if read_filename:
                    request = st.session_state.ipc.create_message(
                        "FILE", 
                        "READ", 
                        {"filename": read_filename}
                    )
                    response, output = send_request(request)
                    
                    if response['status'] == 'OK':
                        content = response['data'].get('content', '')
                        st.success("File read successfully!")
                        st.code(content, language=None)
                    else:
                        st.error(response.get('message', 'Unknown error'))
                else:
                    st.warning("Please enter a filename")
        
        with col3:
            st.subheader("Write File")
            write_filename = st.text_input("Filename to write:", key="write_file")
            write_content = st.text_area("Content:", key="write_content")
            if st.button(" Write File", use_container_width=True):
                if write_filename and write_content:
                    request = st.session_state.ipc.create_message(
                        "FILE",
                        "WRITE",
                        {"filename": write_filename, "content": write_content}
                    )
                    response, output = send_request(request)
                    
                    if response['status'] == 'OK':
                        st.success(f"Successfully wrote to {write_filename}")
                    else:
                        st.error(response.get('message', 'Unknown error'))
                else:
                    st.warning("Please enter both filename and content")
    
    # Tab 2: Device Operations
    with tab2:
        st.header("Device Driver Operations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Device Status")
            device_name = st.text_input(
                "Device name (leave empty for all):", 
                key="status_device"
            )
            if st.button(" Check Status", use_container_width=True):
                data = {"device": device_name} if device_name else {}
                request = st.session_state.ipc.create_message(
                    "DRIVER",
                    "DEVICE_STATUS",
                    data
                )
                response, output = send_request(request)
                
                if response['status'] == 'OK':
                    if device_name:
                        status = response['data'].get('status', '')
                        st.success(f"Device '{device_name}' status: **{status}**")
                    else:
                        devices = response['data'].get('devices', {})
                        st.success("All device statuses:")
                        for dev, status in devices.items():
                            st.write(f"🔌 **{dev}**: {status}")
                else:
                    st.error(response.get('message', 'Unknown error'))
        
        with col2:
            st.subheader("Read Device")
            read_device = st.text_input("Device name to read:", key="read_device")
            if st.button(" Read Device", use_container_width=True):
                if read_device:
                    request = st.session_state.ipc.create_message(
                        "DRIVER",
                        "DEVICE_READ",
                        {"device": read_device}
                    )
                    response, output = send_request(request)
                    
                    if response['status'] == 'OK':
                        content = response['data'].get('content', '')
                        st.success(f"Data from '{read_device}':")
                        st.code(content, language=None)
                    else:
                        st.error(response.get('message', 'Unknown error'))
                else:
                    st.warning("Please enter a device name")
    
    # Tab 3: Logs
    with tab3:
        st.header("System Logs")
        st.markdown("View the complete request/response flow with IPC messages")
        
        if st.button(" Clear Logs"):
            st.session_state.log_history = []
            st.rerun()
        
        if st.session_state.log_history:
            for idx, log in enumerate(reversed(st.session_state.log_history)):
                with st.expander(f"Request #{len(st.session_state.log_history) - idx}: {log['request'].get('action', 'N/A')}", expanded=(idx == 0)):
                    st.json(log['request'], expanded=False)
                    st.markdown("**Response:**")
                    st.json(log['response'], expanded=False)
                    
                    if log['output']:
                        st.markdown("**System Output:**")
                        st.code(log['output'], language=None)
        else:
            st.info("No logs yet. Perform some operations to see the logs here.")
    
    # Tab 4: About
    with tab4:
        st.header("About This Simulation")
        st.markdown("""
        ### Hybrid Kernel Architecture
        
        This simulation demonstrates a **hybrid kernel operating system** where:
        
        - **Kernel** coordinates requests but doesn't implement service logic
        - **IPC (Message Bus)** handles all communication between components
        - **Services** (File Service, Driver Service) run independently in user space
        - **Message-based communication** ensures modularity and separation
        
        ### How It Works
        
        1. User interacts with the web interface
        2. Request is created and sent to the kernel
        3. Kernel routes the request to the appropriate service via IPC
        4. Service processes the request and returns a response via IPC
        5. Kernel returns the response to the user
        6. All communication is logged for visibility
        
        ### Architecture Benefits
        
        - **Modularity**: Services are independent and replaceable
        - **Separation of Concerns**: Kernel coordinates, services execute
        - **Scalability**: Easy to add new services without modifying kernel
        - **Visibility**: All IPC messages are logged and traceable
        
        ### Components
        
        - **Kernel** (`kernel/kernel.py`): Routes requests to services
        - **IPC** (`kernel/ipc.py`): Message-passing mechanism
        - **File Service** (`services/file_service.py`): Handles file operations
        - **Driver Service** (`services/driver_service.py`): Handles device operations
        
        ---
        
        **DCIT 303 - Group 52**   
        Hybrid Kernel Operating System Simulation Project
        - Samuel Ampadu
        - Musharafa Moro
        - Amoah 
        - Asante Joel
        - Matin
        - Fauziya
        """)


if __name__ == "__main__":
    main()
