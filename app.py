from flask import Flask, request, render_template
from flask_socketio import SocketIO, emit, disconnect
#import random as r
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
    match data.action:
        case "create_user":
            users = os.listdir("./users")
            if data.username in users:
                emit("user already exists")
                disconnect()
            if len(data.hashed_password) != 64:
                emit("password hash is not 64 digits")
                disconnect()
            user_file = open(data.username, "x")
            user_file.write(data.hashed_password)
        
        case "login":
            user_name = data.username
            
            """
            the above system need to bee checked agian:
            requirements:
            never send the plaintext password
            never log in with the same data (if i were to cach one of your packets, i shouldnt be abel to log in with it anymore)
            
            idea:
            acc creation: send a hash of (password+timestamp)
            login: send a hash of (password+timestamp)
            somehow check if these two hashes had the same base string.
            
            info:
            timestamp will always have the same lenth
            len(str(int(t.time())))
            is always 10
            will be for a looong tiiiiiiiime
            so  basically forever
            """
            
            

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