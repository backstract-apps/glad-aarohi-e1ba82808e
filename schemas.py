from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Clients(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None
    class Config:
        from_attributes = True


class ServiceProviders(BaseModel):
    name: Optional[str]=None


class ReadServiceProviders(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None


class ReadAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None
    class Config:
        from_attributes = True


class ProviderAvailability(BaseModel):
    provider_id: Optional[int]=None
    available_date: Optional[datetime.date]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None


class ReadProviderAvailability(BaseModel):
    provider_id: Optional[int]=None
    available_date: Optional[datetime.date]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    class Config:
        from_attributes = True




class PostClients(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsClientId(BaseModel):
    client_id: Optional[int]=None
    name: Optional[str]=None
    contact_information: Optional[str]=None

    class Config:
        from_attributes = True



class PostServiceProviders(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutServiceProvidersProviderId(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviderAvailability(BaseModel):
    provider_id: Optional[int]=None
    available_date: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutProviderAvailabilityAvailabilityId(BaseModel):
    availability_id: Optional[int]=None
    provider_id: Optional[int]=None
    available_date: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True

