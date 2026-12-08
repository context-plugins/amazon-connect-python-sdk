from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainsRecommenderSchemasRequest(SdkBaseModel):
    fields: dict[str, Any] = Field(alias="Fields")
    """A map of dataset type to column definitions that specifies which data columns to include in the schema. The
    _webAnalytics and _catalogItem keys are supported."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsRecommenderSchemasRequestDict(TypedDict):
    fields: dict[str, Any]
    tags: NotRequired[dict[str, str]]
