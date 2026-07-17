from pydantic import BaseModel, ConfigDict, Field

class WarehouseCreate(BaseModel):
    warehouse_name: str = Field(min_length=1)
    location: str = Field(min_length=1)

class PackageResponse(BaseModel):
    id: int
    package_code: str
    weight: float
    model_config = ConfigDict(from_attributes=True)

class WarehouseDetailResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    packages: list[PackageResponse]
    model_config = ConfigDict(from_attributes=True)


class PackageUpdate(BaseModel):
    package_code: str | None = None
    weight: float | None = None
    warehouse_id: int | None = None

class WaybillResponse(BaseModel):
    id: int
    tracking_number: str
    shipping_status: str
    package_id: int
    model_config = ConfigDict(from_attributes=True)