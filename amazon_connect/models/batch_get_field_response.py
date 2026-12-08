from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_error import FieldError, FieldErrorDict
from .get_field_response import GetFieldResponse, GetFieldResponseDict


class BatchGetFieldResponse(SdkBaseModel):
    fields: list[GetFieldResponse]
    """A list of detailed field information."""

    errors: list[FieldError]
    """A list of field errors."""


class BatchGetFieldResponseDict(TypedDict):
    fields: list[GetFieldResponseDict]
    errors: list[FieldErrorDict]
