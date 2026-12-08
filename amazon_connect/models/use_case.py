from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.use_case_type import UseCaseTypeOrStr


class UseCase(SdkBaseModel):
    use_case_id: Optional[str] = Field(default=UNSET, alias="UseCaseId")
    """The identifier for the use case."""

    use_case_arn: Optional[str] = Field(default=UNSET, alias="UseCaseArn")
    """The Amazon Resource Name (ARN) for the use case."""

    use_case_type: Optional[UseCaseTypeOrStr] = Field(default=UNSET, alias="UseCaseType")
    """The type of use case to associate to the integration association. Each integration association can have only one
    of each use case type."""


class UseCaseDict(TypedDict):
    use_case_id: NotRequired[str]
    use_case_arn: NotRequired[str]
    use_case_type: NotRequired[UseCaseTypeOrStr]
