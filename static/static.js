const socket = io(); // Initialize Socket.IO
const canvas = document.getElementById('drawingCanvas');
const ctx = canvas.getContext('2d');

// Set canvas size
canvas.width = 800;
canvas.height = 600;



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