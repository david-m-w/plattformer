const socket = io(); // Initialize Socket.IO
const canvas = document.getElementById('drawingCanvas');
const ctx = canvas.getContext('2d');

// Set canvas size
canvas.width = 800;
canvas.height = 600;

// Drawing configuration
let isDrawing = false;
let lastX = 0;
let lastY = 0;

ctx.lineWidth = 3;
ctx.lineCap = 'round';
ctx.strokeStyle = '#000000';

// Helper function to draw a line
function drawLine(x0, y0, x1, y1, emit = true) {
    ctx.beginPath();
    ctx.moveTo(x0, y0);
    ctx.lineTo(x1, y1);
    ctx.stroke();
    ctx.closePath();

    if (!emit) return;

    // Send data to server
    socket.emit('drawing_data', {
        x0: x0,
        y0: y0,
        x1: x1,
        y1: y1
    });
}

// Mouse Events
canvas.addEventListener('mousedown', (e) => {
    isDrawing = true;
    // Get correct coordinates relative to the canvas
    const rect = canvas.getBoundingClientRect();
    lastX = e.clientX - rect.left;
    lastY = e.clientY - rect.top;
});




document.addEventListener('keydown', (e) => {
    // emit the event to the server
    socket.emit('client_keypress', {
        key: e.key,       // The actual character (e.g., 'a', 'Enter')
        code: e.code      // The physical key code (e.g., 'KeyA', 'Enter')
    });
});