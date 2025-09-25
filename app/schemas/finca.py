from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class FincaBase(BaseModel):
    nombre: str = Field(min_length=3, max_length=80)
    id_usuario: int
    longitud: float 
    latitud: float 

class FincaCreate(FincaBase):
    estado: bool


    
class FincaUpdate(BaseModel):
    nombre: Optional[str] = Field(default=None, min_length=3, max_length=80)
    longitud: Optional[float] = Field(default=None)
    latitud: Optional[float] = Field(default=None)


class FincaEstado(BaseModel):
    estado: Optional[bool] = None

class FincaOut(FincaBase):
    id_finca: int
    nombre_usuario: str