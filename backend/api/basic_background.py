from fastapi import BackgroundTasks, APIRouter
import time

router = APIRouter()

def write_log(mensaje: str):
    print(f"tarea BACKGROUND: {mensaje}")
    time.sleep(5)
    with open("log.txt", mode="a") as log:
        log.write(f"{mensaje}\n")
    print(f"Background task completed for {mensaje}")

@router.post("/enviar-notificacion/{email:path}")
def enviar_notificacion(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(write_log, f"Notificación enviada a {email}")
    return {"mensaje": f"Notificación enviada al background"}