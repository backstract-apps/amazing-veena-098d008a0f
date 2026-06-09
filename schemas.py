from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppTags(BaseModel):
    app_id: int
    tag_id: int


class ReadAppTags(BaseModel):
    app_id: int
    tag_id: int
    class Config:
        from_attributes = True


class Apps(BaseModel):
    profile_id: int
    name: str
    short_description: Optional[str]=None
    long_story: Optional[str]=None
    category: Optional[str]=None
    status: Optional[str]=None
    build_date_dt: Optional[Any]=None
    live_url: Optional[str]=None
    screenshots: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    show_badge: Optional[Union[int, float]]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadApps(BaseModel):
    profile_id: int
    name: str
    short_description: Optional[str]=None
    long_story: Optional[str]=None
    category: Optional[str]=None
    status: Optional[str]=None
    build_date_dt: Optional[Any]=None
    live_url: Optional[str]=None
    screenshots: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    show_badge: Optional[Union[int, float]]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LegacyUsers(BaseModel):
    email: str
    password: str
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLegacyUsers(BaseModel):
    email: str
    password: str
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    display_name: str
    slug: str
    bio: Optional[str]=None
    profile_image_url: Optional[str]=None
    social_links: Optional[str]=None
    showcase_theme: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    display_name: str
    slug: str
    bio: Optional[str]=None
    profile_image_url: Optional[str]=None
    social_links: Optional[str]=None
    showcase_theme: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    name: str
    created_at_dt: Optional[Any]=None


class ReadTags(BaseModel):
    name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    bio: Optional[str]=None
    profile_image_url: Optional[str]=None
    social_links: Optional[str]=None
    showcase_theme: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLegacyUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLegacyUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostApps(BaseModel):
    profile_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=150)
    short_description: Optional[str]=None
    long_story: Optional[str]=None
    category: Optional[str]=None
    status: Optional[str]=None
    build_date_dt: Optional[str]=None
    live_url: Optional[str]=None
    screenshots: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    show_badge: Optional[Union[int, float]]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppsId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=150)
    short_description: Optional[str]=None
    long_story: Optional[str]=None
    category: Optional[str]=None
    status: Optional[str]=None
    build_date_dt: Optional[str]=None
    live_url: Optional[str]=None
    screenshots: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    show_badge: Optional[Union[int, float]]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppTags(BaseModel):
    app_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutAppTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    app_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    bio: Optional[str]=None
    profile_image_url: Optional[str]=None
    social_links: Optional[str]=None
    showcase_theme: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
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

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLegacyUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_legacy_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppsIdQueryParams(BaseModel):
    """Query parameter validation for get_apps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppsIdQueryParams(BaseModel):
    """Query parameter validation for delete_apps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLegacyUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_legacy_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
