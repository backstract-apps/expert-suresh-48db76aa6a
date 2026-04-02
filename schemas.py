from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    hourly_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    hourly_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpaces(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    space_label: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadParkingSpaces(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    space_label: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    space_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    status: Optional[str]=None


class ReadReservations(BaseModel):
    space_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class VehicleLogs(BaseModel):
    space_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[Any]=None
    exit_time_dt: Optional[Any]=None
    fee_charged: Optional[float]=None


class ReadVehicleLogs(BaseModel):
    space_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[Any]=None
    exit_time_dt: Optional[Any]=None
    fee_charged: Optional[float]=None
    class Config:
        from_attributes = True




class PostParkingSpaces(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    space_label: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpacesId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Optional[Union[int, float]]=None
    space_label: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    hourly_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Union[int, float] = Field(...)
    operator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    hourly_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    space_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Union[int, float] = Field(...)
    space_id: Optional[Union[int, float]]=None
    driver_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostVehicleLogs(BaseModel):
    space_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[str]=None
    exit_time_dt: Optional[str]=None
    fee_charged: Optional[Any]=None

    class Config:
        from_attributes = True



class PutVehicleLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    space_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[str]=None
    exit_time_dt: Optional[str]=None
    fee_charged: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetParkingSpacesIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehicleLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicle_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehicleLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicle_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpacesIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
