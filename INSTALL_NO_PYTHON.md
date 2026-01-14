# Installation Guide - No Python Required

This guide helps you run the Trauma Training Analytics Dashboard **without installing Python** on your computer.

---

## Method 1: Using Docker (Recommended)

Docker is a platform that packages applications with all their dependencies. Once installed, you can run this project without installing Python.

### Step 1: Install Docker Desktop

**Windows:**
1. Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/)
2. Run the installer
3. Restart your computer if prompted
4. Start Docker Desktop (it will appear in your system tray)

**Mac:**
1. Download [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/)
2. Open the `.dmg` file and drag Docker to Applications
3. Open Docker from Applications
4. Grant necessary permissions when prompted

**Linux:**
1. Follow the instructions for your distribution at [docs.docker.com](https://docs.docker.com/engine/install/)
2. Or install Docker Desktop for Linux from the [Docker website](https://www.docker.com/products/docker-desktop/)

### Step 2: Verify Docker Installation

Open a terminal (Command Prompt on Windows, Terminal on Mac/Linux) and type:

```bash
docker --version
```

You should see something like: `Docker version 24.0.0, build abc1234`

### Step 3: Download This Project

**Option A - Using Git:**
```bash
git clone https://github.com/Binkerton13/trauma-training-analytics.git
cd trauma-training-analytics
```

**Option B - Download ZIP:**
1. Go to https://github.com/Binkerton13/trauma-training-analytics
2. Click the green "Code" button → "Download ZIP"
3. Extract the ZIP file
4. Open terminal in the extracted folder

### Step 4: Launch the Application

**Easy Way (Double-Click):**
- **Windows**: Double-click `launch-docker.bat`
- **Mac/Linux**: Double-click `launch-docker.sh`

**Or run in terminal:**
```bash
docker-compose up
```

### Step 5: Open the Dashboard

Once you see "You can now view your Streamlit app in your browser" in the terminal, open your web browser and go to:

```
http://localhost:8501
```

### Stopping the Application

Press `Ctrl+C` in the terminal, or close the window.

---

## Method 2: GitHub Codespaces (Zero Installation)

Run this project entirely in your browser without installing anything:

1. Go to https://github.com/Binkerton13/trauma-training-analytics
2. Click the green "Code" button
3. Select "Codespaces" tab
4. Click "Create codespace on main"
5. Wait for the environment to load
6. In the terminal that appears, run:
   ```bash
   make setup
   make run
   ```
7. Click the "Open in Browser" button when prompted

**Note:** GitHub gives you 60 hours/month of free Codespaces usage.

---

## Troubleshooting

### Docker is not starting
- **Windows**: Make sure virtualization is enabled in your BIOS and WSL2 is installed
- **Mac**: Check System Preferences → Security & Privacy for any blocking notices
- **Linux**: Make sure you added your user to the docker group: `sudo usermod -aG docker $USER`

### Port 8501 is already in use
Another application is using that port. Stop it, or modify `docker-compose.yml` to use a different port:
```yaml
ports:
  - "8502:8501"  # Change 8502 to any available port
```

### Docker build fails
Try cleaning Docker's cache:
```bash
docker system prune -a
docker-compose up --build
```

### Still having issues?
Open an issue on GitHub: https://github.com/Binkerton13/trauma-training-analytics/issues

---

## System Requirements

- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: ~2GB for Docker images and data
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+, Debian, Fedora, etc.)
