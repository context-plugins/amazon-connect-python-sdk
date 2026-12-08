from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateUploadJobResponse(SdkBaseModel):
    job_id: str = Field(alias="JobId")
    """The unique identifier for the created upload job."""


class CreateUploadJobResponseDict(TypedDict):
    job_id: str
