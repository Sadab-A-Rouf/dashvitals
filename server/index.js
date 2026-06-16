const express = require('express');
const http = require('http');
const { Server } = require('socket.io');

const app = express();
const server = http.createServer(app);
const io = new Server(server, {
    cors: { origin: "*" }
});

const PORT = 3000;

io.on('connection', (socket) => {
    console.log(`🔌 New connection established: ${socket.id}`);

    socket.on('register_device', (data) => {
        console.log(`🤖 Device registered -> ID: ${data.device_id} | Role: ${data.role}`);
    });

    socket.on('metrics_payload', (data) => {
        console.log(`📊 Data from [${data.device_id}] -> CPU: ${data.cpu}% | RAM: ${data.ram.pct}%`);
        io.emit('ui_update', data);
    });

    socket.on('disconnect', () => {
        console.log(`❌ Connection dropped: ${socket.id}`);
    });
});

server.listen(PORT, () => {
    console.log(`🚀 Core server live on http://localhost:${PORT}`);
});