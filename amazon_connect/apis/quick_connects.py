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
from ..errors.create_quick_connect_error import CreateQuickConnectErrorBody, create_quick_connect_error_mapper
from ..errors.delete_quick_connect_error import DeleteQuickConnectErrorBody, delete_quick_connect_error_mapper
from ..errors.describe_quick_connect_error import DescribeQuickConnectErrorBody, describe_quick_connect_error_mapper
from ..errors.list_queue_quick_connects_error import (
    ListQueueQuickConnectsErrorBody,
    list_queue_quick_connects_error_mapper,
)
from ..errors.list_quick_connects_error import ListQuickConnectsErrorBody, list_quick_connects_error_mapper
from ..models.create_quick_connect_response import CreateQuickConnectResponse
from ..models.describe_quick_connect_response import DescribeQuickConnectResponse
from ..models.enums.quick_connect_type_list_quick_connects import QuickConnectTypeListQuickConnectsOrStr
from ..models.list_queue_quick_connects_response import ListQueueQuickConnectsResponse
from ..models.list_quick_connects_response import ListQuickConnectsResponse
from ..models.quick_connects_request import QuickConnectsRequest, QuickConnectsRequestDict
from ..server.server import Server


class QuickConnects:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QuickConnectsWithRawResponse(client, server, auth)

    def create_quick_connect(
        self,
        instance_id: str,
        *,
        body: QuickConnectsRequest | QuickConnectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateQuickConnectResponse:
        """Creates a quick connect for the specified Connect Customer instance.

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
            self._with_raw_response.create_quick_connect(instance_id, body=body, request_options=request_options)
        )

    def delete_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a quick connect. After calling DeleteUser, it's important to call DeleteQuickConnect to delete any
        records related to the deleted users. This will help you: Avoid dangling resources that impact your service
        quotas. Remove deleted users so they don't appear to agents as transfer options. Avoid the disruption of other
        Connect Customer processes, such as instance replication and syncing if you're using Connect Customer Global
        Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_quick_connect(instance_id, quick_connect_id, request_options=request_options)
        )

    def describe_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeQuickConnectResponse:
        """Describes the quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_quick_connect(
                instance_id, quick_connect_id, request_options=request_options
            ),
        )

    def list_queue_quick_connects(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueueQuickConnectsResponse:
        """Lists the quick connects associated with a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_queue_quick_connects(
                instance_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_quick_connects(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        quick_connect_types: list[QuickConnectTypeListQuickConnectsOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQuickConnectsResponse:
        """Provides information about the quick connects for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance. Both Instance ID and Instance ARN are supported input formats.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            quick_connect_types: The type of quick connect. In the Connect Customer admin website, when you create a
                quick connect, you are prompted to assign one of the following types: Agent (USER), External
                (PHONE_NUMBER), or Queue (QUEUE).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_quick_connects(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                quick_connect_types=quick_connect_types,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> QuickConnectsWithRawResponse:
        return self._with_raw_response


class AsyncQuickConnects:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQuickConnectsWithRawResponse(client, server, auth)

    async def create_quick_connect(
        self,
        instance_id: str,
        *,
        body: QuickConnectsRequest | QuickConnectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateQuickConnectResponse:
        """Creates a quick connect for the specified Connect Customer instance.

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
            await self._with_raw_response.create_quick_connect(instance_id, body=body, request_options=request_options)
        )

    async def delete_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a quick connect. After calling DeleteUser, it's important to call DeleteQuickConnect to delete any
        records related to the deleted users. This will help you: Avoid dangling resources that impact your service
        quotas. Remove deleted users so they don't appear to agents as transfer options. Avoid the disruption of other
        Connect Customer processes, such as instance replication and syncing if you're using Connect Customer Global
        Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_quick_connect(
                instance_id, quick_connect_id, request_options=request_options
            ),
        )

    async def describe_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeQuickConnectResponse:
        """Describes the quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_quick_connect(
                instance_id, quick_connect_id, request_options=request_options
            ),
        )

    async def list_queue_quick_connects(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueueQuickConnectsResponse:
        """Lists the quick connects associated with a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_queue_quick_connects(
                instance_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_quick_connects(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        quick_connect_types: list[QuickConnectTypeListQuickConnectsOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQuickConnectsResponse:
        """Provides information about the quick connects for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance. Both Instance ID and Instance ARN are supported input formats.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            quick_connect_types: The type of quick connect. In the Connect Customer admin website, when you create a
                quick connect, you are prompted to assign one of the following types: Agent (USER), External
                (PHONE_NUMBER), or Queue (QUEUE).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_quick_connects(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                quick_connect_types=quick_connect_types,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQuickConnectsWithRawResponse:
        return self._with_raw_response


class QuickConnectsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_quick_connect(
        self,
        instance_id: str,
        *,
        body: QuickConnectsRequest | QuickConnectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQuickConnectResponse, CreateQuickConnectErrorBody]:
        """Creates a quick connect for the specified Connect Customer instance.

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
            url_template=self._server.default("/quick-connects/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QuickConnectsRequest | QuickConnectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateQuickConnectResponse],
            error_mapper=create_quick_connect_error_mapper,
            request_options=request_options,
        )

    def delete_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteQuickConnectErrorBody]:
        """Deletes a quick connect. After calling DeleteUser, it's important to call DeleteQuickConnect to delete any
        records related to the deleted users. This will help you: Avoid dangling resources that impact your service
        quotas. Remove deleted users so they don't appear to agents as transfer options. Avoid the disruption of other
        Connect Customer processes, such as instance replication and syncing if you're using Connect Customer Global
        Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_quick_connect_error_mapper,
            request_options=request_options,
        )

    def describe_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeQuickConnectResponse, DescribeQuickConnectErrorBody]:
        """Describes the quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeQuickConnectResponse],
            error_mapper=describe_quick_connect_error_mapper,
            request_options=request_options,
        )

    def list_queue_quick_connects(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueQuickConnectsResponse, ListQueueQuickConnectsErrorBody]:
        """Lists the quick connects associated with a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/quick-connects"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueueQuickConnectsResponse],
            error_mapper=list_queue_quick_connects_error_mapper,
            request_options=request_options,
        )

    def list_quick_connects(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        quick_connect_types: list[QuickConnectTypeListQuickConnectsOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQuickConnectsResponse, ListQuickConnectsErrorBody]:
        """Provides information about the quick connects for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance. Both Instance ID and Instance ARN are supported input formats.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            quick_connect_types: The type of quick connect. In the Connect Customer admin website, when you create a
                quick connect, you are prompted to assign one of the following types: Agent (USER), External
                (PHONE_NUMBER), or Queue (QUEUE).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/quick-connects/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[QuickConnectTypeListQuickConnectsOrStr] | None]("QuickConnectTypes", quick_connect_types),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQuickConnectsResponse],
            error_mapper=list_quick_connects_error_mapper,
            request_options=request_options,
        )


class AsyncQuickConnectsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_quick_connect(
        self,
        instance_id: str,
        *,
        body: QuickConnectsRequest | QuickConnectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQuickConnectResponse, CreateQuickConnectErrorBody]:
        """Creates a quick connect for the specified Connect Customer instance.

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
            url_template=self._server.default("/quick-connects/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QuickConnectsRequest | QuickConnectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateQuickConnectResponse],
            error_mapper=create_quick_connect_error_mapper,
            request_options=request_options,
        )

    async def delete_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteQuickConnectErrorBody]:
        """Deletes a quick connect. After calling DeleteUser, it's important to call DeleteQuickConnect to delete any
        records related to the deleted users. This will help you: Avoid dangling resources that impact your service
        quotas. Remove deleted users so they don't appear to agents as transfer options. Avoid the disruption of other
        Connect Customer processes, such as instance replication and syncing if you're using Connect Customer Global
        Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_quick_connect_error_mapper,
            request_options=request_options,
        )

    async def describe_quick_connect(
        self, instance_id: str, quick_connect_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeQuickConnectResponse, DescribeQuickConnectErrorBody]:
        """Describes the quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeQuickConnectResponse],
            error_mapper=describe_quick_connect_error_mapper,
            request_options=request_options,
        )

    async def list_queue_quick_connects(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueQuickConnectsResponse, ListQueueQuickConnectsErrorBody]:
        """Lists the quick connects associated with a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/quick-connects"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueueQuickConnectsResponse],
            error_mapper=list_queue_quick_connects_error_mapper,
            request_options=request_options,
        )

    async def list_quick_connects(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        quick_connect_types: list[QuickConnectTypeListQuickConnectsOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQuickConnectsResponse, ListQuickConnectsErrorBody]:
        """Provides information about the quick connects for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance. Both Instance ID and Instance ARN are supported input formats.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            quick_connect_types: The type of quick connect. In the Connect Customer admin website, when you create a
                quick connect, you are prompted to assign one of the following types: Agent (USER), External
                (PHONE_NUMBER), or Queue (QUEUE).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/quick-connects/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[QuickConnectTypeListQuickConnectsOrStr] | None]("QuickConnectTypes", quick_connect_types),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQuickConnectsResponse],
            error_mapper=list_quick_connects_error_mapper,
            request_options=request_options,
        )
