from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_identifier import FieldIdentifier, FieldIdentifierDict


class FieldsConfiguration(SdkBaseModel):
    field_ids: list[FieldIdentifier] = Field(alias="fieldIds")
    """The fields whose values to take from the source case. Each field must exist on the source case and must be a
    field that can be merged. Don't list the same field more than once."""

    source_case_id: str = Field(alias="sourceCaseId")
    """The unique identifier of the case to take the field values from. This must be the secondary case."""


class FieldsConfigurationDict(TypedDict):
    field_ids: list[FieldIdentifierDict]
    source_case_id: str
