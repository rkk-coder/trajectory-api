from pydantic import BaseModel

class Car(BaseModel):
    id: int
    x: float
    y: float
    vx: float
    vy: float
