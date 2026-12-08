from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutputDataConfig(SdkBaseModel):
    s3_uri: str = Field(alias="S3Uri")
    """The S3 path of the folder where Voice ID writes the job output file. It has a *.out extension. For example, if
    the input file name is input-file.json and the output folder path is s3://output-bucket/output-folder, the full
    output file path is s3://output-bucket/output-folder/job-Id/input-file.json.out."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier of the KMS key you want Voice ID to use to encrypt the output file of a speaker enrollment
    job/fraudster registration job."""


class OutputDataConfigDict(TypedDict):
    s3_uri: str
    kms_key_id: NotRequired[str]
