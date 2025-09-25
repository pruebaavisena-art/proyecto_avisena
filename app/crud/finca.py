from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Optional
import logging

from app.schemas.finca import FincaCreate, FincaUpdate

logger = logging.getLogger(__name__)

def create_finca(db: Session, finca: FincaCreate) -> Optional[bool]:
    try:
        sentencia = text("""
            INSERT INTO fincas (
                nombre, longitud,
                latitud, id_usuario,
                estado
            ) VALUES (
                :nombre, :longitud,
                :latitud, :id_usuario, 
                :estado
            )
        """)
        db.execute(sentencia, finca.model_dump())
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        logger.error(f"Error al crear la finca: {e}")
        raise Exception("Error de base de datos al crear la finca")
    
def update_finca_by_id(db: Session, finca_id: int, finca: FincaUpdate) -> Optional[bool]:
    try:
        # Solo los campos enviados por el cliente
        finca_data = finca.model_dump(exclude_unset=True)
        if not finca_data:
            return False  # nada que actualizar

        # Construir dinámicamente la sentencia UPDATE
        set_clauses = ", ".join([f"{key} = :{key}" for key in finca_data.keys()])
        sentencia = text(f"""
            UPDATE fincas
            SET {set_clauses}
            WHERE id_finca = :id_finca
        """)

        # Agregar el id_finca
        finca_data["id_finca"] = finca_id

        result = db.execute(sentencia, finca_data)
        db.commit()

        return result.rowcount > 0
    except Exception as e:
        db.rollback()
        logger.error(f"Error al actualizar finca {finca_id}: {e}")
        raise Exception("Error de base de datos al actualizar la finca")
    
def get_finca_by_id(db:Session, id: int):
    try:
        query = text("""
                     SELECT  fincas.id_finca, fincas.nombre, fincas.longitud, fincas.latitud, fincas.id_usuario, fincas.estado, usuarios.nombre as nombre_usuario 
                     FROM fincas INNER JOIN usuarios ON usuarios.id_usuario = fincas.id_usuario 
                     WHERE id_finca = :id_finca
                     """)
        result = db.execute(query, {"id_finca": id}).mappings().first()
        return result
    except Exception as e:
        logger.error(f"Error al obtener finca por id: {e}")
        raise Exception("Error de base de datos al obtener la finca")