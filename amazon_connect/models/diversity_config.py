from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .diversity_column import DiversityColumn, DiversityColumnDict


class DiversityConfig(SdkBaseModel):
    diversity_columns: Optional[list[DiversityColumn]] = Field(default=UNSET, alias="DiversityColumns")
    """A list of up to two diversity columns. Each column defines a cap on the number or percentage of recommended items
    that share the same value for that column."""


class DiversityConfigDict(TypedDict):
    diversity_columns: NotRequired[list[DiversityColumnDict]]
