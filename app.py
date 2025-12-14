from flask import Flask, request, render_template
from flask_socketio import SocketIO, emit


app = Flask(__name__)
# cors_allowed_origins="*" allows connection from different ports/domains if needed
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')


@socketio.on('client_keypress')
def handle_keypress(data):
    # request.sid is the unique ID of the client who sent the message
    print(f"Client {request.sid} pressed: {data['key']}")

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)