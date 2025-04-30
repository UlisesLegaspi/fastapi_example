from pydantic import BaseModel, Field

from models.alumno import Alumno


class Grupo(BaseModel):
    nombre: str
    nota: int = Field(gt=0, le=10)
    integrantes: list[Alumno] | None = []
