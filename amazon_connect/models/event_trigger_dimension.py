from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .object_attribute import ObjectAttribute, ObjectAttributeDict


class EventTriggerDimension(SdkBaseModel):
    object_attributes: list[ObjectAttribute] = Field(alias="ObjectAttributes")
    """A list of object attributes to be evaluated."""


class EventTriggerDimensionDict(TypedDict):
    object_attributes: list[ObjectAttributeDict]
