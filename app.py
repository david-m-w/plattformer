from flask import Flask, request, render_template
from flask_socketio import SocketIO, emit
import ransom as r
#from hashlib import sha256
import os


app = Flask(__name__)
# cors_allowed_origins="*" allows connection from different ports/domains if needed
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def user_connected(data):
    if data.action = "create_user":
        users = os.listdir("./users")
        if data.username in users:
            emit("user already exists")
            socket.shutdown()
        if len(data.hashed_password) != 64:
            emit("password hash is not 64 digits")
            socket.shutdown()
        user_file = open(data.username, "x")
        user_file.write(data.hashed_password)

@socketio.on('client_keypress')
def handle_keypress(data):
    # request.sid is the unique ID of the client who sent the message
    print(f"Client {request.sid} pressed: {data['key']}")

class game:
    def __init__(self):
        self.gravity_acc = -9.81 #aplied to vel_y
        self.users = []
        self.solid_hitboxes = [(x, y, w, h)]
        self.damage_hitboxes = [(x, y, w, h)]

class user:
    def __init__(self):
        self.color = r.choices(range(255), k=3)
        self.pos_x = 0
        self.pos_y = 0
        self.vel_x = 0
        self.vel_y = 0

    def set_color(self, color):
        self.color = color


if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)