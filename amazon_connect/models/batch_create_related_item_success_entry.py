from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .case_identifier import CaseIdentifier, CaseIdentifierDict


class BatchCreateRelatedItemSuccessEntry(SdkBaseModel):
    case_identifier: CaseIdentifier = Field(alias="caseIdentifier")
    related_item_id: str = Field(alias="relatedItemId")
    """The unique identifier of the related item."""

    related_item_arn: str = Field(alias="relatedItemArn")
    """The Amazon Resource Name (ARN) of the related item."""


class BatchCreateRelatedItemSuccessEntryDict(TypedDict):
    case_identifier: CaseIdentifierDict
    related_item_id: str
    related_item_arn: str
