from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_option import FieldOption, FieldOptionDict


class DomainsFieldsOptionsRequest(SdkBaseModel):
    options: list[FieldOption]
    """A list of FieldOption objects."""


class DomainsFieldsOptionsRequestDict(TypedDict):
    options: list[FieldOptionDict]
