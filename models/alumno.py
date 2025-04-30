from pydantic import BaseModel

from models.grupo import Grupo


class Alumno(BaseModel):
    padron: int
    nombre: str
    apellido: str
    edad: int
    grupos: list[Grupo] | None = []


class AlumnoUpsert(BaseModel):
    nombre: str
    apellido: str
    edad: int


class Error(BaseModel):
    detail: str
