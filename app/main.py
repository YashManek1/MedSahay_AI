from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.v1 import appointments_router, users_router, consultations_router
from app.websocket.manager import ConnectionManager
from app.agents.medisync_agent import agent
from app.services.firebase_service import FirebaseService
from app.services.firestore_service import FirestoreService
from google.adk.runners import InMemoryRunner


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("INFO:     Initializing ADK Runner and services...")

    # The runner is the execution engine for the agent.
    runner = InMemoryRunner(agent=agent)
    connection_manager = ConnectionManager(runner=runner)

    # Store instances on the app's state for dependency injection.
    app.state.runner = runner
    app.state.connection_manager = connection_manager
    app.state.firebase_service = FirebaseService()
    app.state.firestore_service = FirestoreService()

    print("INFO:     Startup complete.")
    yield
    print("INFO:     Shutting down application.")


app = FastAPI(title="Medisync ADK Backend", lifespan=lifespan)

# --- API Routers ---
app.include_router(
    appointments_router.router, prefix="/api/v1/appointments", tags=["Appointments"]
)
app.include_router(users_router.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(
    consultations_router.router, prefix="/api/v1/consultations", tags=["Consultations"]
)


# --- WebSocket Mounting ---
@app.on_event("startup")
async def startup_event():
    # Mount the websocket app after the state has been initialized.
    socket_app = app.state.connection_manager.get_app()
    app.mount("/ws", socket_app)


@app.get("/")
def read_root():
    return {"status": "healthy"}
