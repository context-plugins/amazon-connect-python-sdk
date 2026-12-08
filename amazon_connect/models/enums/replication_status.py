from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationStatus(str, Enum):
    """The state of the replication."""

    INSTANCE_REPLICATION_COMPLETE = "INSTANCE_REPLICATION_COMPLETE"
    INSTANCE_REPLICATION_IN_PROGRESS = "INSTANCE_REPLICATION_IN_PROGRESS"
    INSTANCE_REPLICATION_FAILED = "INSTANCE_REPLICATION_FAILED"
    INSTANCE_REPLICA_DELETING = "INSTANCE_REPLICA_DELETING"
    INSTANCE_REPLICATION_DELETION_FAILED = "INSTANCE_REPLICATION_DELETION_FAILED"
    RESOURCE_REPLICATION_NOT_STARTED = "RESOURCE_REPLICATION_NOT_STARTED"

    __str__ = str.__str__


ReplicationStatusOrStr: TypeAlias = Annotated[ReplicationStatus | str, open_enum_validator(ReplicationStatus)]
