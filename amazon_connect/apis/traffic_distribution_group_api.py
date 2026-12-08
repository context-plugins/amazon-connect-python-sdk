from __future__ import annotations

from typing import Any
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
from ..errors.create_traffic_distribution_group_error import (
    CreateTrafficDistributionGroupErrorBody,
    create_traffic_distribution_group_error_mapper,
)
from ..errors.delete_traffic_distribution_group_error import (
    DeleteTrafficDistributionGroupErrorBody,
    delete_traffic_distribution_group_error_mapper,
)
from ..errors.describe_traffic_distribution_group_error import (
    DescribeTrafficDistributionGroupErrorBody,
    describe_traffic_distribution_group_error_mapper,
)
from ..errors.list_traffic_distribution_groups2_error import (
    ListTrafficDistributionGroups2ErrorBody,
    list_traffic_distribution_groups2_error_mapper,
)
from ..models.create_traffic_distribution_group_response import CreateTrafficDistributionGroupResponse
from ..models.describe_traffic_distribution_group_response import DescribeTrafficDistributionGroupResponse
from ..models.list_traffic_distribution_groups_response import ListTrafficDistributionGroupsResponse
from ..models.traffic_distribution_group_request import (
    TrafficDistributionGroupRequest,
    TrafficDistributionGroupRequestDict,
)
from ..server.server import Server


class TrafficDistributionGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrafficDistributionGroupApiWithRawResponse(client, server, auth)

    def create_traffic_distribution_group(
        self,
        *,
        body: TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTrafficDistributionGroupResponse:
        """Creates a traffic distribution group given an Connect Customer instance that has been replicated. The
        SignInConfig distribution is available only on a default TrafficDistributionGroup (see the IsDefault parameter
        in the TrafficDistributionGroup data type). If you call UpdateTrafficDistribution with a modified SignInConfig
        and a non-default TrafficDistributionGroup, an InvalidRequestException is returned. For more information about
        creating traffic distribution groups, see Set up traffic distribution groups in the Connect Customer
        Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException;
                ResourceNotReadyException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_traffic_distribution_group(body=body, request_options=request_options)
        )

    def delete_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a traffic distribution group. This API can be called only in the Region where the traffic
        distribution group is created. For more information about deleting traffic distribution groups, see Delete
        traffic distribution groups in the Connect Customer Administrator Guide.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceInUseException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceInUseException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_traffic_distribution_group(
                traffic_distribution_group_id, request_options=request_options
            ),
        )

    def describe_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeTrafficDistributionGroupResponse:
        """Gets details and status of a traffic distribution group.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_traffic_distribution_group(
                traffic_distribution_group_id, request_options=request_options
            ),
        )

    def list_traffic_distribution_groups2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrafficDistributionGroupsResponse:
        """Lists traffic distribution groups.

        Args:
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ThrottlingException
                ``error`` is ``InvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_traffic_distribution_groups2(
                max_results=max_results, next_token=next_token, instance_id=instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TrafficDistributionGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncTrafficDistributionGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrafficDistributionGroupApiWithRawResponse(client, server, auth)

    async def create_traffic_distribution_group(
        self,
        *,
        body: TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTrafficDistributionGroupResponse:
        """Creates a traffic distribution group given an Connect Customer instance that has been replicated. The
        SignInConfig distribution is available only on a default TrafficDistributionGroup (see the IsDefault parameter
        in the TrafficDistributionGroup data type). If you call UpdateTrafficDistribution with a modified SignInConfig
        and a non-default TrafficDistributionGroup, an InvalidRequestException is returned. For more information about
        creating traffic distribution groups, see Set up traffic distribution groups in the Connect Customer
        Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException;
                ResourceNotReadyException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_traffic_distribution_group(body=body, request_options=request_options)
        )

    async def delete_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a traffic distribution group. This API can be called only in the Region where the traffic
        distribution group is created. For more information about deleting traffic distribution groups, see Delete
        traffic distribution groups in the Connect Customer Administrator Guide.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceInUseException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceInUseException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_traffic_distribution_group(
                traffic_distribution_group_id, request_options=request_options
            ),
        )

    async def describe_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeTrafficDistributionGroupResponse:
        """Gets details and status of a traffic distribution group.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_traffic_distribution_group(
                traffic_distribution_group_id, request_options=request_options
            ),
        )

    async def list_traffic_distribution_groups2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrafficDistributionGroupsResponse:
        """Lists traffic distribution groups.

        Args:
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ThrottlingException
                ``error`` is ``InvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_traffic_distribution_groups2(
                max_results=max_results, next_token=next_token, instance_id=instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTrafficDistributionGroupApiWithRawResponse:
        return self._with_raw_response


class TrafficDistributionGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_traffic_distribution_group(
        self,
        *,
        body: TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrafficDistributionGroupResponse, CreateTrafficDistributionGroupErrorBody]:
        """Creates a traffic distribution group given an Connect Customer instance that has been replicated. The
        SignInConfig distribution is available only on a default TrafficDistributionGroup (see the IsDefault parameter
        in the TrafficDistributionGroup data type). If you call UpdateTrafficDistribution with a modified SignInConfig
        and a non-default TrafficDistributionGroup, an InvalidRequestException is returned. For more information about
        creating traffic distribution groups, see Set up traffic distribution groups in the Connect Customer
        Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/traffic-distribution-group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTrafficDistributionGroupResponse],
            error_mapper=create_traffic_distribution_group_error_mapper,
            request_options=request_options,
        )

    def delete_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTrafficDistributionGroupErrorBody]:
        """Deletes a traffic distribution group. This API can be called only in the Region where the traffic
        distribution group is created. For more information about deleting traffic distribution groups, see Delete
        traffic distribution groups in the Connect Customer Administrator Guide.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_traffic_distribution_group_error_mapper,
            request_options=request_options,
        )

    def describe_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeTrafficDistributionGroupResponse, DescribeTrafficDistributionGroupErrorBody]:
        """Gets details and status of a traffic distribution group.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeTrafficDistributionGroupResponse],
            error_mapper=describe_traffic_distribution_group_error_mapper,
            request_options=request_options,
        )

    def list_traffic_distribution_groups2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrafficDistributionGroupsResponse, ListTrafficDistributionGroups2ErrorBody]:
        """Lists traffic distribution groups.

        Args:
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/traffic-distribution-groups"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("instanceId", instance_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrafficDistributionGroupsResponse],
            error_mapper=list_traffic_distribution_groups2_error_mapper,
            request_options=request_options,
        )


class AsyncTrafficDistributionGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_traffic_distribution_group(
        self,
        *,
        body: TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrafficDistributionGroupResponse, CreateTrafficDistributionGroupErrorBody]:
        """Creates a traffic distribution group given an Connect Customer instance that has been replicated. The
        SignInConfig distribution is available only on a default TrafficDistributionGroup (see the IsDefault parameter
        in the TrafficDistributionGroup data type). If you call UpdateTrafficDistribution with a modified SignInConfig
        and a non-default TrafficDistributionGroup, an InvalidRequestException is returned. For more information about
        creating traffic distribution groups, see Set up traffic distribution groups in the Connect Customer
        Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/traffic-distribution-group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTrafficDistributionGroupResponse],
            error_mapper=create_traffic_distribution_group_error_mapper,
            request_options=request_options,
        )

    async def delete_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTrafficDistributionGroupErrorBody]:
        """Deletes a traffic distribution group. This API can be called only in the Region where the traffic
        distribution group is created. For more information about deleting traffic distribution groups, see Delete
        traffic distribution groups in the Connect Customer Administrator Guide.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_traffic_distribution_group_error_mapper,
            request_options=request_options,
        )

    async def describe_traffic_distribution_group(
        self, traffic_distribution_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeTrafficDistributionGroupResponse, DescribeTrafficDistributionGroupErrorBody]:
        """Gets details and status of a traffic distribution group.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeTrafficDistributionGroupResponse],
            error_mapper=describe_traffic_distribution_group_error_mapper,
            request_options=request_options,
        )

    async def list_traffic_distribution_groups2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrafficDistributionGroupsResponse, ListTrafficDistributionGroups2ErrorBody]:
        """Lists traffic distribution groups.

        Args:
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/traffic-distribution-groups"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("instanceId", instance_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrafficDistributionGroupsResponse],
            error_mapper=list_traffic_distribution_groups2_error_mapper,
            request_options=request_options,
        )
