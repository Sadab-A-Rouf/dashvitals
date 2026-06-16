# DashVitals Core

A lightweight, real-time system telemetry monitor built from scratch. This project features a low-level Python daemon that extracts live hardware metrics and pipes them continuously to a Node.js server using WebSockets, rendering them on a streamlined, native frontend dashboard.

## 🚀 Architecture Overview

- **The Daemon (`Python`):** Interfaces with the OS kernel using `psutil` to extract live CPU load and RAM usage metrics every 500ms.
- **The Core Server (`Node.js + Socket.IO`):** Acts as the central data broker, handling continuous network sockets and instantly broadcasting telemetry payloads.
- **The Dashboard (`HTML/JS`):** A clean utility interface that leverages the browser's native progress rendering engines to display real-time system tracking fluidly.

## 🛠️ Local Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-github-repo-url-here>
cd dashvitals