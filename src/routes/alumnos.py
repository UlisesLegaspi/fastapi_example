from fastapi import APIRouter, status

from src.dependencies.database import DatabaseDep
from src.dependencies.sqlmodel import SessionDep
from src.models.alumno import Alumno, AlumnoUpsert, Error

router = APIRouter()


@router.get("/")
def list(session: SessionDep, db: DatabaseDep) -> list[Alumno]:
    return db.list(session)


@router.get("/{padron}", responses={status.HTTP_404_NOT_FOUND: {"model": Error}})
def show(session: SessionDep, db: DatabaseDep, padron: int) -> Alumno:
    return db.find(session, padron)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create(session: SessionDep, db: DatabaseDep, alumno_a_crear: AlumnoUpsert) -> Alumno:
    alumno = db.add(session, alumno_a_crear)
    return alumno


@router.put("/{padron}", responses={status.HTTP_404_NOT_FOUND: {"model": Error}})
def update(session: SessionDep, db: DatabaseDep, padron: int, alumno_actualizado: AlumnoUpsert) -> Alumno:
    alumno = db.update(session, padron, alumno_actualizado)
    return alumno


@router.delete("/{padron}", responses={status.HTTP_404_NOT_FOUND: {"model": Error}})
def delete(session: SessionDep, db: DatabaseDep, padron: int) -> Alumno:
    alumno = db.delete(session, padron)
    return alumno


@router.put("/{padron}/cargar_nota", responses={status.HTTP_404_NOT_FOUND: {"model": Error}})
def cargar_nota(session: SessionDep, db: DatabaseDep, padron: int, nota: int) -> Alumno:
    alumno = db.cargar_nota(session, padron, nota)
    return alumno
