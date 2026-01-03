# Aegis Intelligence - Run Instructions

## 🚀 How to Run the Project

The entire system (Backend Stream + Frontend Dashboard) can be started with a single command.

1.  **Open Terminal** in the project root (`c:\Users\lalit\Desktop\Aegis`).
2.  Run the start script:
    ```powershell
    start_all.bat
    ```
    Or simply double-click the `start_all.bat` file in File Explorer.

**What happens:**
- A **Python** window will open running the `stream_generator.py` and `app.py` (Backend).
- A **Node.js** window will open running the `Next.js` frontend.
- The Dashboard will be available at [http://localhost:3000](http://localhost:3000).

---

## 🛑 How to Stop the Project

To ensure all background streaming processes are terminated correctly:

1.  Run the stop script:
    ```powershell
    stop_all.bat
    ```
    Or double-click `stop_all.bat`.

This will forcefully close the Python (Stream Engine) and Node (Frontend) processes.

---

## 🛠 Manual Commands (Optional)

If you prefer to run components individually:

### 1. Start Stream Generator
```bash
python stream_generator.py
```

### 2. Start Pathway Engine
```bash
python app.py
```

### 3. Start Frontend
```bash
cd frontend
npm run dev
```
