# Streamlit Deployment Guide

## Local Deployment

### Prerequisites
- Python 3.6 or higher
- pip package manager

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:
```bash
streamlit run app.py
```

3. Open your browser to the URL shown (typically `http://localhost:8501`)

## Cloud Deployment

### Streamlit Cloud (Recommended)

1. **Push code to GitHub:**
   ```bash
   git add .
   git commit -m "Add Streamlit web interface"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository: `Psamm-y/Operating-Systems-Group-Project-52`
   - Main file path: `app.py`
   - Click "Deploy"

3. **Your app will be live at:**
   ```
   https://[your-app-name].streamlit.app
   ```

### Render Deployment

1. **Create `render.yaml`** (optional):
   ```yaml
   services:
     - type: web
       name: hybrid-kernel-sim
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: streamlit run app.py --server.port $PORT --server.address 0.0.0.0
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com)
   - Create a new Web Service
   - Connect your GitHub repository
   - Build command: `pip install -r requirements.txt`
   - Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
   - Click "Create Web Service"

## Using the Web Interface

### File Operations Tab
- **List Files**: Click to view all available files
- **Read File**: Enter filename and click to read content
- **Write File**: Enter filename and content, then click to create/update file

### Device Operations Tab
- **Device Status**: Check status of all devices or a specific device
- **Read Device**: Enter device name to read its data

### Logs Tab
- View complete request/response flow
- See IPC messages and kernel routing
- Clear logs with the "Clear Logs" button

### System Status (Sidebar)
- View total IPC messages
- See registered services
- Reset system to initial state

## Features

✅ **No CLI input()** - All interactions via buttons and text inputs  
✅ **Visual feedback** - Success/error messages for all operations  
✅ **Complete logs** - View kernel/IPC/service communication  
✅ **Persistent state** - System maintains state during session  
✅ **Responsive UI** - Works on desktop and mobile browsers  

## Troubleshooting

### Port already in use
```bash
streamlit run app.py --server.port 8502
```

### Module not found
```bash
pip install -r requirements.txt
```

### Browser doesn't open automatically
Manually navigate to `http://localhost:8501`
