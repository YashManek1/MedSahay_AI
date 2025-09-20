import socketio

sio = socketio.Client()

@sio.event
def connect():
    print('Connected! Sending symptom...')
    sio.emit('chat_message', 'Hi, I have a persistent cough and a slight fever.')

@sio.event
def response_message(data):
    print(f'AI ASSISTANT: {data}')
    sio.disconnect()

@sio.event
def disconnect():
    print('Disconnected.')

sio.connect('http://127.0.0.1:8000/ws', socketio_path='/ws/socket.io')
sio.wait()