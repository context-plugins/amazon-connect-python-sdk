from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InstanceIdFilter(SdkBaseModel):
    value: str
    operator: str


class InstanceIdFilterDict(TypedDict):
    value: str
    operator: str
