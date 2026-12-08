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
from ..errors.create_hours_of_operation_error import (
    CreateHoursOfOperationErrorBody,
    create_hours_of_operation_error_mapper,
)
from ..errors.delete_hours_of_operation_error import (
    DeleteHoursOfOperationErrorBody,
    delete_hours_of_operation_error_mapper,
)
from ..errors.describe_hours_of_operation_error import (
    DescribeHoursOfOperationErrorBody,
    describe_hours_of_operation_error_mapper,
)
from ..errors.list_hours_of_operations_error import (
    ListHoursOfOperationsErrorBody,
    list_hours_of_operations_error_mapper,
)
from ..errors.update_hours_of_operation_error import (
    UpdateHoursOfOperationErrorBody,
    update_hours_of_operation_error_mapper,
)
from ..errors.update_queue_hours_of_operation_error import (
    UpdateQueueHoursOfOperationErrorBody,
    update_queue_hours_of_operation_error_mapper,
)
from ..models.create_hours_of_operation_response import CreateHoursOfOperationResponse
from ..models.describe_hours_of_operation_response import DescribeHoursOfOperationResponse
from ..models.hours_of_operations_request import HoursOfOperationsRequest, HoursOfOperationsRequestDict
from ..models.hours_of_operations_request_update_hours_of_operation import (
    HoursOfOperationsRequestUpdateHoursOfOperation,
    HoursOfOperationsRequestUpdateHoursOfOperationDict,
)
from ..models.list_hours_of_operations_response import ListHoursOfOperationsResponse
from ..models.queues_hours_of_operation_request import QueuesHoursOfOperationRequest, QueuesHoursOfOperationRequestDict
from ..server.server import Server


class HoursOfOperations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HoursOfOperationsWithRawResponse(client, server, auth)

    def create_hours_of_operation(
        self,
        instance_id: str,
        *,
        body: HoursOfOperationsRequest | HoursOfOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateHoursOfOperationResponse:
        """Creates hours of operation.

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
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``InvalidParameterException | ServiceQuotaExceededException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_hours_of_operation(instance_id, body=body, request_options=request_options)
        )

    def delete_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_hours_of_operation(
                instance_id, hours_of_operation_id, request_options=request_options
            ),
        )

    def describe_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeHoursOfOperationResponse:
        """Describes the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_hours_of_operation(
                instance_id, hours_of_operation_id, request_options=request_options
            ),
        )

    def list_hours_of_operations(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListHoursOfOperationsResponse:
        """Provides information about the hours of operation for the specified Connect Customer instance. For more
        information about hours of operation, see Set the Hours of Operation for a Queue in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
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
            self._with_raw_response.list_hours_of_operations(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_hours_of_operation(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: (
            HoursOfOperationsRequestUpdateHoursOfOperation | HoursOfOperationsRequestUpdateHoursOfOperationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier of the hours of operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_hours_of_operation(
                instance_id, hours_of_operation_id, body=body, request_options=request_options
            ),
        )

    def update_queue_hours_of_operation(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the hours of operation for the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_queue_hours_of_operation(
                instance_id, queue_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> HoursOfOperationsWithRawResponse:
        return self._with_raw_response


class AsyncHoursOfOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHoursOfOperationsWithRawResponse(client, server, auth)

    async def create_hours_of_operation(
        self,
        instance_id: str,
        *,
        body: HoursOfOperationsRequest | HoursOfOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateHoursOfOperationResponse:
        """Creates hours of operation.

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
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``InvalidParameterException | ServiceQuotaExceededException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_hours_of_operation(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_hours_of_operation(
                instance_id, hours_of_operation_id, request_options=request_options
            ),
        )

    async def describe_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeHoursOfOperationResponse:
        """Describes the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_hours_of_operation(
                instance_id, hours_of_operation_id, request_options=request_options
            ),
        )

    async def list_hours_of_operations(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListHoursOfOperationsResponse:
        """Provides information about the hours of operation for the specified Connect Customer instance. For more
        information about hours of operation, see Set the Hours of Operation for a Queue in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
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
            await self._with_raw_response.list_hours_of_operations(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_hours_of_operation(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: (
            HoursOfOperationsRequestUpdateHoursOfOperation | HoursOfOperationsRequestUpdateHoursOfOperationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier of the hours of operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_hours_of_operation(
                instance_id, hours_of_operation_id, body=body, request_options=request_options
            ),
        )

    async def update_queue_hours_of_operation(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the hours of operation for the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_queue_hours_of_operation(
                instance_id, queue_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHoursOfOperationsWithRawResponse:
        return self._with_raw_response


class HoursOfOperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_hours_of_operation(
        self,
        instance_id: str,
        *,
        body: HoursOfOperationsRequest | HoursOfOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHoursOfOperationResponse, CreateHoursOfOperationErrorBody]:
        """Creates hours of operation.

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
            url_template=self._server.default("/hours-of-operations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HoursOfOperationsRequest | HoursOfOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateHoursOfOperationResponse],
            error_mapper=create_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    def delete_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteHoursOfOperationErrorBody]:
        """Deletes an hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    def describe_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeHoursOfOperationResponse, DescribeHoursOfOperationErrorBody]:
        """Describes the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeHoursOfOperationResponse],
            error_mapper=describe_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    def list_hours_of_operations(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHoursOfOperationsResponse, ListHoursOfOperationsErrorBody]:
        """Provides information about the hours of operation for the specified Connect Customer instance. For more
        information about hours of operation, see Set the Hours of Operation for a Queue in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/hours-of-operations-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListHoursOfOperationsResponse],
            error_mapper=list_hours_of_operations_error_mapper,
            request_options=request_options,
        )

    def update_hours_of_operation(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: (
            HoursOfOperationsRequestUpdateHoursOfOperation | HoursOfOperationsRequestUpdateHoursOfOperationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateHoursOfOperationErrorBody]:
        """Updates the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier of the hours of operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    HoursOfOperationsRequestUpdateHoursOfOperation
                    | HoursOfOperationsRequestUpdateHoursOfOperationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    def update_queue_hours_of_operation(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQueueHoursOfOperationErrorBody]:
        """Updates the hours of operation for the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/hours-of-operation"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_queue_hours_of_operation_error_mapper,
            request_options=request_options,
        )


class AsyncHoursOfOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_hours_of_operation(
        self,
        instance_id: str,
        *,
        body: HoursOfOperationsRequest | HoursOfOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHoursOfOperationResponse, CreateHoursOfOperationErrorBody]:
        """Creates hours of operation.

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
            url_template=self._server.default("/hours-of-operations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HoursOfOperationsRequest | HoursOfOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateHoursOfOperationResponse],
            error_mapper=create_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    async def delete_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteHoursOfOperationErrorBody]:
        """Deletes an hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    async def describe_hours_of_operation(
        self, instance_id: str, hours_of_operation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeHoursOfOperationResponse, DescribeHoursOfOperationErrorBody]:
        """Describes the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier for the hours of operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeHoursOfOperationResponse],
            error_mapper=describe_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    async def list_hours_of_operations(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHoursOfOperationsResponse, ListHoursOfOperationsErrorBody]:
        """Provides information about the hours of operation for the specified Connect Customer instance. For more
        information about hours of operation, see Set the Hours of Operation for a Queue in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/hours-of-operations-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListHoursOfOperationsResponse],
            error_mapper=list_hours_of_operations_error_mapper,
            request_options=request_options,
        )

    async def update_hours_of_operation(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: (
            HoursOfOperationsRequestUpdateHoursOfOperation | HoursOfOperationsRequestUpdateHoursOfOperationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateHoursOfOperationErrorBody]:
        """Updates the hours of operation.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            hours_of_operation_id: The identifier of the hours of operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    HoursOfOperationsRequestUpdateHoursOfOperation
                    | HoursOfOperationsRequestUpdateHoursOfOperationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_hours_of_operation_error_mapper,
            request_options=request_options,
        )

    async def update_queue_hours_of_operation(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQueueHoursOfOperationErrorBody]:
        """Updates the hours of operation for the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/hours-of-operation"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_queue_hours_of_operation_error_mapper,
            request_options=request_options,
        )
