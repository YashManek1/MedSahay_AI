import socketio
from google.adk.runners import InMemoryRunner


class ConnectionManager:
    def __init__(self, runner: InMemoryRunner):
        self.sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")
        self.runner = runner
        self._setup_handlers()

    def _setup_handlers(self):
        @self.sio.event
        async def connect(sid, environ):
            print(f"Socket connected: {sid}")

        @self.sio.event
        async def disconnect(sid):
            print(f"Socket disconnected: {sid}")

        @self.sio.on("chat_message")
        async def on_chat_message(sid, data):
            print(f"Received message from {sid}: {data}")

            # The instruction tells the agent what to do with the data.
            instruction = f"A patient is chatting. Here is the latest message in their conversation history: '{data}'. Analyze the patient's symptoms based on this."

            result_obj = await self.runner.run(instruction)
            ai_response = result_obj.output

            # Send the AI's next question back to the client
            if (
                ai_response
                and "next_question" in ai_response
                and ai_response["next_question"]
            ):
                await self.sio.emit(
                    "response_message", data=ai_response["next_question"], to=sid
                )
            else:
                await self.sio.emit(
                    "response_message",
                    data="Thank you. How else can I assist you?",
                    to=sid,
                )

    def get_app(self):
        return socketio.ASGIApp(self.sio)
