# DashVitals

I made this project to see how much power my computer is using right now. It tracks my CPU and RAM numbers and updates them on a webpage very quickly.

## How it works

There are three main parts that talk to each other to make this project work:

1. The Python part: This file sits inside the computer and checks the memory and processor usage every half a second.
2. The Server part: This is a Node.js program. It acts like a bridge. It takes the numbers from the Python file and passes them along immediately.
3. The Webpage part: This is a basic HTML file. It uses the standard loading bars built into the web browser to show the numbers moving up and down.

## How to run it on your computer

First, download all the files into a folder. You will need to have Node.js and Python installed on your computer before you start.

**### 1. Start the server**
Open your terminal, go inside the server folder, and run these commands to install the parts and start the bridge:
cd server
npm install
node index.js
**### 2. Start the Python tracker**
Leave the server running and open a new, second terminal window. Go into the daemon folder:
cd daemon
Before the Python script can read your computer, you have to download two tools for it. Run this command to install them:

pip install psutil "python-socketio[client]"

After the tools download, start the tracker by typing:

python main.py
