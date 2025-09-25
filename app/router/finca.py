from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.crud.permisos import verify_permissions
from core.database import get_db
from app.schemas.finca import FincaCreate, FincaOut, FincaUpdate
from app.schemas.users import UserOut
from app.crud import finca as crud_finca
from app.router.dependencies import get_current_finca
from app.router.dependencies import get_current_user


router2 = APIRouter()
modulo = 3
@router2.post("/crear", status_code=status.HTTP_201_CREATED)
def create_finca(
    finca: FincaCreate, 
    db: Session = Depends(get_db),
    user_token: UserOut = Depends(get_current_user)
):
    id_rol = user_token.id_rol

    if not verify_permissions(db, id_rol, modulo, 'insertar'):
        raise HTTPException(status_code=401, detail="Usuario no autorizado")
    
    try:
        crud_finca.create_finca(db, finca)
        return {"message": "Finca creada correctamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router2.get("/by-id", response_model=FincaOut)
def get_user(id: int, db: Session = Depends(get_db)):
    try:
        user = crud_finca.get_finca_by_id(db, id)
        if not user:
            raise HTTPException(status_code=404, detail="Finca no encontrada")
        return user
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router2.put("/update-by-id/{user_id}")
def update_user(finca_id: int, finca: FincaUpdate, db: Session = Depends(get_db)):
    try:
        success = crud_finca.update_finca_by_id(db, finca_id, finca)
        if not success:
            raise HTTPException(status_code=400, detail="No se pudo actualizar la finca")
        return {"message": "Finca actualizada correctamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))