from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Warehouse, Package, Waybill
from schemas import (WarehouseCreate,WarehouseDetailResponse,PackageUpdate,WaybillResponse)

router = APIRouter()


@router.post("/warehouses",status_code=status.HTTP_201_CREATED)
def create_warehouse(data: WarehouseCreate,db: Session = Depends(get_db)):
    warehouse = Warehouse(**data.model_dump())

    try:
        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)
        return warehouse
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Không thể tạo nhà kho"
        )


@router.get("/warehouses/{warehouse_id}",response_model=WarehouseDetailResponse)
def get_warehouse(warehouse_id: int,db: Session = Depends(get_db)):
    warehouse = (db.query(Warehouse).filter(Warehouse.id == warehouse_id).first())

    if warehouse is None:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse


@router.patch("/packages/{package_id}")
def update_package(package_id: int,data: PackageUpdate,db: Session = Depends(get_db)):
    package = (db.query(Package).filter(Package.id == package_id).first())

    if package is None:
        raise HTTPException(
            status_code=404,
            detail="Package not found"
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(package, key, value)
    try:
        db.commit()
        db.refresh(package)
        return package
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Không thể cập nhật package"
        )


@router.delete("/waybills/{waybill_id}",response_model=WaybillResponse)
def delete_waybill(waybill_id: int,db: Session = Depends(get_db)):
    waybill = (db.query(Waybill).filter(Waybill.id == waybill_id).first())

    if waybill is None:
        raise HTTPException(
            status_code=404,
            detail="Waybill not found"
        )

    try:
        db.delete(waybill)
        db.commit()
        return waybill
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Không thể xóa waybill"
        )