from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str
    user_id: str

@app.get("/")
def home():
    return {"message": "Zumba Bot funcionando 💃"}

@app.post("/chat")
def chat(message: Message):
    text = message.text.lower().strip()

    if "hola" in text or "buenas" in text or "hey" in text:
        return {
            "reply": "¡Hola! 💃 Bienvenido a Urban. Puedes preguntarme por horarios, precios, ubicación, ropa recomendada o si quieres hablar con el profesor."
        }

    if "horario" in text or "horarios" in text:
        return {
            "reply": "🕒 Horarios disponibles:\nLunes, miércoles y viernes a las 7:00 p. m.\nSábados a las 7:00 p. m."
        }

    if "precio" in text or "precios" in text or "cuánto vale" in text or "cuanto vale" in text:
        return {
            "reply": "💰 Precios:\nClase individual: $30.000\nPaquete mensual: $180.000"
        }

    if "ubicacion" in text or "ubicación" in text or "direccion" in text or "dirección" in text:
        return {
            "reply": "📍 Estamos ubicados en Medellín. Luego ponemos el resto jajaja."
        }

    if "principiante" in text or "nunca he ido" in text or "puedo empezar" in text:
        return {
            "reply": "🌟 Sí, claro. Las clases son aptas para principiantes. Puedes empezar poco a poco y seguir el ritmo que te quede cómodo."
        }

    if "ropa" in text or "qué llevo" in text or "que llevo" in text or "llevar" in text:
        return {
            "reply": "👟 Te recomendamos llevar ropa cómoda, tenis, agua y muchas ganas de disfrutar la clase."
        }

    if "profe" in text or "profesor" in text or "hablar con el profesor" in text:
        return {
            "reply": "📲 Claro. Más adelante podemos conectar este botón directamente al WhatsApp del profesor."
        }

    return {
        "reply": "¡Hola! 💃 Bienvenido a Urban. Puedes preguntarme por horarios, precios, ubicación, ropa recomendada o si quieres hablar con el profesor."
    }