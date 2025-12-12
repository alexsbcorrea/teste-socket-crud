from flask_socketio import emit

def register_handlers(socketio):
    @socketio.on('connect')
    def handle_connect():
        print('Client connected')
        emit('response', {'data': 'Connected'})

    @socketio.on('disconnect')
    def handle_disconnect():
        print('Client disconnected')

    @socketio.on('test_event')
    def handle_test_event(json):
        print('received json: ' + str(json))
        emit('response', {'data': 'Test event received!', 'payload': json})
