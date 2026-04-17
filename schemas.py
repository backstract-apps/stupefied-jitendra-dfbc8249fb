from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Pets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    size_category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    size_category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    pet_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[Any]=None
    status: Optional[str]=None
    total_price: Optional[float]=None


class ReadBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    pet_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[Any]=None
    status: Optional[str]=None
    total_price: Optional[float]=None
    class Config:
        from_attributes = True


class BookingItems(BaseModel):
    booking_id: int
    service_id: int
    price_charged: Optional[float]=None


class ReadBookingItems(BaseModel):
    booking_id: int
    service_id: int
    price_charged: Optional[float]=None
    class Config:
        from_attributes = True




class PostBookingItems(BaseModel):
    booking_id: Union[int, float] = Field(...)
    service_id: Union[int, float] = Field(...)
    price_charged: Optional[Any]=None

    class Config:
        from_attributes = True



class PutBookingItemsBookingId(BaseModel):
    booking_id: Union[int, float] = Field(...)
    service_id: Union[int, float] = Field(...)
    price_charged: Optional[Any]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    pet_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[str]=None
    status: Optional[str]=None
    total_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    pet_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[str]=None
    status: Optional[str]=None
    total_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    size_category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPetsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    breed: Optional[str]=None
    size_category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBookingItemsBookingIdQueryParams(BaseModel):
    """Query parameter validation for get_booking_items_booking_id"""
    booking_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPetsIdQueryParams(BaseModel):
    """Query parameter validation for get_pets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_pets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetServicesIdQueryParams(BaseModel):
    """Query parameter validation for get_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingItemsBookingIdQueryParams(BaseModel):
    """Query parameter validation for delete_booking_items_booking_id"""
    booking_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteServicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
