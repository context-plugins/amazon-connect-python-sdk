from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ObjectFilter(SdkBaseModel):
    key_name: str = Field(alias="KeyName")
    """A searchable identifier of a profile object. The predefined keys you can use to search for _asset include:
    _assetId, _assetName, and _serialNumber. The predefined keys you can use to search for _case include: _caseId. The
    predefined keys you can use to search for _order include: _orderId."""

    values: list[str] = Field(alias="Values")
    """A list of key values."""


class ObjectFilterDict(TypedDict):
    key_name: str
    values: list[str]
