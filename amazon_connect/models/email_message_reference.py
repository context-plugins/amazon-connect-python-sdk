from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailMessageReference(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the email message reference"""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the email message reference"""


class EmailMessageReferenceDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
