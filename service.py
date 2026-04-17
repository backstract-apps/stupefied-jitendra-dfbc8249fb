from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_booking_items(request: Request, db: Session):

    query = db.query(models.BookingItems)

    booking_items_all = query.all()
    booking_items_all = (
        [new_data.to_dict() for new_data in booking_items_all]
        if booking_items_all
        else booking_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_items_all": booking_items_all},
    }
    return res


async def get_booking_items_booking_id(
    request: Request, db: Session, booking_id: Union[int, float]
):

    query = db.query(models.BookingItems)
    query = query.filter(and_(models.BookingItems.booking_id == booking_id))

    booking_items_one = query.first()

    booking_items_one = (
        (
            booking_items_one.to_dict()
            if hasattr(booking_items_one, "to_dict")
            else vars(booking_items_one)
        )
        if booking_items_one
        else booking_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_items_one": booking_items_one},
    }
    return res


async def post_booking_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostBookingItems,
):
    booking_id: Union[int, float] = raw_data.booking_id
    service_id: Union[int, float] = raw_data.service_id
    price_charged: float = raw_data.price_charged

    record_to_be_added = {
        "booking_id": booking_id,
        "service_id": service_id,
        "price_charged": price_charged,
    }
    new_booking_items = models.BookingItems(**record_to_be_added)
    db.add(new_booking_items)
    db.commit()
    db.refresh(new_booking_items)
    booking_items_inserted_record = new_booking_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_items_inserted_record": booking_items_inserted_record},
    }
    return res


async def put_booking_items_booking_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBookingItemsBookingId,
):
    booking_id: Union[int, float] = raw_data.booking_id
    service_id: Union[int, float] = raw_data.service_id
    price_charged: float = raw_data.price_charged

    query = db.query(models.BookingItems)
    query = query.filter(and_(models.BookingItems.booking_id == booking_id))
    booking_items_edited_record = query.first()

    if booking_items_edited_record:
        for key, value in {
            "booking_id": booking_id,
            "service_id": service_id,
            "price_charged": price_charged,
        }.items():
            setattr(booking_items_edited_record, key, value)

        db.commit()

        db.refresh(booking_items_edited_record)

        booking_items_edited_record = (
            booking_items_edited_record.to_dict()
            if hasattr(booking_items_edited_record, "to_dict")
            else vars(booking_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_items_edited_record": booking_items_edited_record},
    }
    return res


async def get_bookings(request: Request, db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def get_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostBookings,
):
    user_id: Union[int, float] = raw_data.user_id
    pet_id: Union[int, float] = raw_data.pet_id
    appointment_date_dt: str = convert_to_datetime(raw_data.appointment_date_dt)
    status: str = raw_data.status
    total_price: float = raw_data.total_price

    record_to_be_added = {
        "pet_id": pet_id,
        "status": status,
        "user_id": user_id,
        "total_price": total_price,
        "appointment_date_dt": appointment_date_dt,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBookingsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    pet_id: Union[int, float] = raw_data.pet_id
    appointment_date_dt: str = convert_to_datetime(raw_data.appointment_date_dt)
    status: str = raw_data.status
    total_price: float = raw_data.total_price

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "pet_id": pet_id,
            "status": status,
            "user_id": user_id,
            "total_price": total_price,
            "appointment_date_dt": appointment_date_dt,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()

        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    auth_provider: str = raw_data.auth_provider
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "auth_provider": auth_provider,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    auth_provider: str = raw_data.auth_provider
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "auth_provider": auth_provider,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_pets(request: Request, db: Session):

    query = db.query(models.Pets)

    pets_all = query.all()
    pets_all = [new_data.to_dict() for new_data in pets_all] if pets_all else pets_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_all": pets_all},
    }
    return res


async def get_pets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Pets)
    query = query.filter(and_(models.Pets.id == id))

    pets_one = query.first()

    pets_one = (
        (pets_one.to_dict() if hasattr(pets_one, "to_dict") else vars(pets_one))
        if pets_one
        else pets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_one": pets_one},
    }
    return res


async def post_pets(
    request: Request,
    db: Session,
    raw_data: schemas.PostPets,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    breed: str = raw_data.breed
    size_category: str = raw_data.size_category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "breed": breed,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "size_category": size_category,
    }
    new_pets = models.Pets(**record_to_be_added)
    db.add(new_pets)
    db.commit()
    db.refresh(new_pets)
    pets_inserted_record = new_pets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_inserted_record": pets_inserted_record},
    }
    return res


async def put_pets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPetsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    breed: str = raw_data.breed
    size_category: str = raw_data.size_category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Pets)
    query = query.filter(and_(models.Pets.id == id))
    pets_edited_record = query.first()

    if pets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "breed": breed,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "size_category": size_category,
        }.items():
            setattr(pets_edited_record, key, value)

        db.commit()

        db.refresh(pets_edited_record)

        pets_edited_record = (
            pets_edited_record.to_dict()
            if hasattr(pets_edited_record, "to_dict")
            else vars(pets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_edited_record": pets_edited_record},
    }
    return res


async def delete_pets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Pets)
    query = query.filter(and_(models.Pets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pets_deleted = record_to_delete.to_dict()
    else:
        pets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_deleted": pets_deleted},
    }
    return res


async def get_services(request: Request, db: Session):

    query = db.query(models.Services)

    services_all = query.all()
    services_all = (
        [new_data.to_dict() for new_data in services_all]
        if services_all
        else services_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_all": services_all},
    }
    return res


async def get_services_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))

    services_one = query.first()

    services_one = (
        (
            services_one.to_dict()
            if hasattr(services_one, "to_dict")
            else vars(services_one)
        )
        if services_one
        else services_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_one": services_one},
    }
    return res


async def post_services(
    request: Request,
    db: Session,
    raw_data: schemas.PostServices,
):
    name: str = raw_data.name
    category: str = raw_data.category
    base_price: float = raw_data.base_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "category": category,
        "base_price": base_price,
        "created_at_dt": created_at_dt,
    }
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_inserted_record": services_inserted_record},
    }
    return res


async def put_services_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutServicesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    base_price: float = raw_data.base_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "category": category,
            "base_price": base_price,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()

        db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_edited_record": services_edited_record},
    }
    return res


async def delete_booking_items_booking_id(
    request: Request, db: Session, booking_id: Union[int, float]
):

    query = db.query(models.BookingItems)
    query = query.filter(and_(models.BookingItems.booking_id == booking_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        booking_items_deleted = record_to_delete.to_dict()
    else:
        booking_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_items_deleted": booking_items_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    record_to_be_added = {"email": user_identity, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """nzruL3ZkMFnBsv4c8KkTNRmQumXVtaAI1OA9Kt97ebQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """nzruL3ZkMFnBsv4c8KkTNRmQumXVtaAI1OA9Kt97ebQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def delete_services_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_deleted": services_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzaGl2YW00Mzg2ODdAeW9wbWFpbC5jb20iLCAidXNlcl9pZCI6ICI0YmE4ZDMyZDdhMDM0OGE5ODdhYmNmZTIzZDU3YmYyYyIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTEzIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICI0YmE4ZDMyZDdhMDM0OGE5ODdhYmNmZTIzZDU3YmYyYyIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3NzAxOTA0MiwgImV4cGlyeV90aW1lIjogMTc3NzAxOTA0Mn3yagWpi7mw0D_K2_DSP4tebJy9Yra57hQ1u-m_h0yu7qOaz0gWpiPUCnRE2DJYmgttgjV7nql0dgM7uXD7XQgL",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api-release.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_d1ad10e7f9644d688f8a7bf205708e00",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res
