from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_user_hierarchy_group_error import (
    CreateUserHierarchyGroupErrorBody,
    create_user_hierarchy_group_error_mapper,
)
from ..errors.delete_user_hierarchy_group_error import (
    DeleteUserHierarchyGroupErrorBody,
    delete_user_hierarchy_group_error_mapper,
)
from ..errors.describe_user_hierarchy_group_error import (
    DescribeUserHierarchyGroupErrorBody,
    describe_user_hierarchy_group_error_mapper,
)
from ..models.create_user_hierarchy_group_response import CreateUserHierarchyGroupResponse
from ..models.describe_user_hierarchy_group_response import DescribeUserHierarchyGroupResponse
from ..models.user_hierarchy_groups_request import UserHierarchyGroupsRequest, UserHierarchyGroupsRequestDict
from ..server.server import Server


class UserHierarchyGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserHierarchyGroupsWithRawResponse(client, server, auth)

    def create_user_hierarchy_group(
        self,
        instance_id: str,
        *,
        body: UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateUserHierarchyGroupResponse:
        """Creates a new user hierarchy group.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_user_hierarchy_group(instance_id, body=body, request_options=request_options)
        )

    def delete_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an existing user hierarchy group. It must not be associated with any agents or have any active child
        groups.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_user_hierarchy_group(
                hierarchy_group_id, instance_id, request_options=request_options
            ),
        )

    def describe_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeUserHierarchyGroupResponse:
        """Describes the specified hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_user_hierarchy_group(
                hierarchy_group_id, instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> UserHierarchyGroupsWithRawResponse:
        return self._with_raw_response


class AsyncUserHierarchyGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserHierarchyGroupsWithRawResponse(client, server, auth)

    async def create_user_hierarchy_group(
        self,
        instance_id: str,
        *,
        body: UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateUserHierarchyGroupResponse:
        """Creates a new user hierarchy group.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_user_hierarchy_group(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an existing user hierarchy group. It must not be associated with any agents or have any active child
        groups.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_user_hierarchy_group(
                hierarchy_group_id, instance_id, request_options=request_options
            ),
        )

    async def describe_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeUserHierarchyGroupResponse:
        """Describes the specified hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_user_hierarchy_group(
                hierarchy_group_id, instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUserHierarchyGroupsWithRawResponse:
        return self._with_raw_response


class UserHierarchyGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user_hierarchy_group(
        self,
        instance_id: str,
        *,
        body: UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserHierarchyGroupResponse, CreateUserHierarchyGroupErrorBody]:
        """Creates a new user hierarchy group.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateUserHierarchyGroupResponse],
            error_mapper=create_user_hierarchy_group_error_mapper,
            request_options=request_options,
        )

    def delete_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUserHierarchyGroupErrorBody]:
        """Deletes an existing user hierarchy group. It must not be associated with any agents or have any active child
        groups.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}"),
            path_params=[param[str]("HierarchyGroupId", hierarchy_group_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_user_hierarchy_group_error_mapper,
            request_options=request_options,
        )

    def describe_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeUserHierarchyGroupResponse, DescribeUserHierarchyGroupErrorBody]:
        """Describes the specified hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}"),
            path_params=[param[str]("HierarchyGroupId", hierarchy_group_id), param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeUserHierarchyGroupResponse],
            error_mapper=describe_user_hierarchy_group_error_mapper,
            request_options=request_options,
        )


class AsyncUserHierarchyGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user_hierarchy_group(
        self,
        instance_id: str,
        *,
        body: UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserHierarchyGroupResponse, CreateUserHierarchyGroupErrorBody]:
        """Creates a new user hierarchy group.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateUserHierarchyGroupResponse],
            error_mapper=create_user_hierarchy_group_error_mapper,
            request_options=request_options,
        )

    async def delete_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUserHierarchyGroupErrorBody]:
        """Deletes an existing user hierarchy group. It must not be associated with any agents or have any active child
        groups.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}"),
            path_params=[param[str]("HierarchyGroupId", hierarchy_group_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_user_hierarchy_group_error_mapper,
            request_options=request_options,
        )

    async def describe_user_hierarchy_group(
        self, hierarchy_group_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeUserHierarchyGroupResponse, DescribeUserHierarchyGroupErrorBody]:
        """Describes the specified hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}"),
            path_params=[param[str]("HierarchyGroupId", hierarchy_group_id), param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeUserHierarchyGroupResponse],
            error_mapper=describe_user_hierarchy_group_error_mapper,
            request_options=request_options,
        )
