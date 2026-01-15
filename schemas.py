from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_latitude: Optional[float]=None
    location_longitude: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_latitude: Optional[float]=None
    location_longitude: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Swipes(BaseModel):
    swiper_user_id: Optional[int]=None
    swiped_user_id: Optional[int]=None
    action_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSwipes(BaseModel):
    swiper_user_id: Optional[int]=None
    swiped_user_id: Optional[int]=None
    action_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reports(BaseModel):
    reporter_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReports(BaseModel):
    reporter_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutMatchesId(BaseModel):
    id: int = Field(...)
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_latitude: Optional[Any]=None
    location_longitude: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_latitude: Optional[Any]=None
    location_longitude: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSwipesId(BaseModel):
    id: int = Field(...)
    swiper_user_id: Optional[int]=None
    swiped_user_id: Optional[int]=None
    action_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportsId(BaseModel):
    id: int = Field(...)
    reporter_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: int = Field(...)
    match_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSwipes(BaseModel):
    swiper_user_id: Optional[int]=None
    swiped_user_id: Optional[int]=None
    action_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReports(BaseModel):
    reporter_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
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


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSwipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_swipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSwipesIdQueryParams(BaseModel):
    """Query parameter validation for get_swipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
