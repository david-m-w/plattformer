from flask import Flask, request, render_template
from flask_socketio import SocketIO, emit
import ransom as r


app = Flask(__name__)
# cors_allowed_origins="*" allows connection from different ports/domains if needed
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def user_connected(data):

@socketio.on('client_keypress')
def handle_keypress(data):
    # request.sid is the unique ID of the client who sent the message
    print(f"Client {request.sid} pressed: {data['key']}")

class game:
    def __init__(self):
        self.gravity_acc=-9.81 #aplied to vel_y
class user:
    def __init__(self):
        self.color=r.choices(range(255), k=3)
        self.pos_x=0
        self.pos_y=0
        self.vel_x=0
        self.vel_y=0
    def set_color(self, color):
        self.color=color

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)