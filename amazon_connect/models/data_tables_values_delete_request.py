from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_delete_value_identifier import DataTableDeleteValueIdentifier, DataTableDeleteValueIdentifierDict


class DataTablesValuesDeleteRequest(SdkBaseModel):
    values: list[DataTableDeleteValueIdentifier] = Field(alias="Values")
    """A list of value identifiers to delete, each specifying primary values, attribute name, and lock version
    information."""


class DataTablesValuesDeleteRequestDict(TypedDict):
    values: list[DataTableDeleteValueIdentifierDict]
