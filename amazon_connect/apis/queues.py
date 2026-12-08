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
from ..errors.create_queue_error import CreateQueueErrorBody, create_queue_error_mapper
from ..errors.delete_queue_error import DeleteQueueErrorBody, delete_queue_error_mapper
from ..errors.describe_queue_error import DescribeQueueErrorBody, describe_queue_error_mapper
from ..errors.list_queues2_error import ListQueues2ErrorBody, list_queues2_error_mapper
from ..errors.list_routing_profile_queues_error import (
    ListRoutingProfileQueuesErrorBody,
    list_routing_profile_queues_error_mapper,
)
from ..errors.update_routing_profile_queues_error import (
    UpdateRoutingProfileQueuesErrorBody,
    update_routing_profile_queues_error_mapper,
)
from ..models.create_queue_response import CreateQueueResponse
from ..models.describe_queue_response import DescribeQueueResponse
from ..models.enums.queue_type_list_queues import QueueTypeListQueuesOrStr
from ..models.list_queues_response import ListQueuesResponse
from ..models.list_routing_profile_queues_response import ListRoutingProfileQueuesResponse
from ..models.queues_request import QueuesRequest, QueuesRequestDict
from ..models.routing_profiles_queues_request import RoutingProfilesQueuesRequest, RoutingProfilesQueuesRequestDict
from ..server.server import Server


class Queues:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueuesWithRawResponse(client, server, auth)

    def create_queue(
        self,
        instance_id: str,
        *,
        body: QueuesRequest | QueuesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateQueueResponse:
        """Creates a new queue for the specified Connect Customer instance. If the phone number is claimed to a traffic
        distribution group that was created in the same Region as the Connect Customer instance where you are calling
        this API, then you can use a full phone number ARN or a UUID for OutboundCallerIdNumberId. However, if the phone
        number is claimed to a traffic distribution group that is in one Region, and you are calling this API from an
        instance in another Amazon Web Services Region that is associated with the traffic distribution group, you must
        provide a full phone number ARN. If a UUID is provided in this scenario, you will receive a
        ResourceNotFoundException. Only use the phone number ARN format that doesn't contain instance in the path, for
        example, arn:aws:connect:us-east-1:1234567890:phone-number/uuid. This is the same ARN format that is returned
        when you call the ListPhoneNumbersV2 API. If you plan to use IAM policies to allow/deny access to this API for
        phone number resources claimed to a traffic distribution group, see Allow or Deny queue API actions for phone
        numbers in a replica Region.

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
        return unwrap(self._with_raw_response.create_queue(instance_id, body=body, request_options=request_options))

    def delete_queue(
        self, instance_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_queue(instance_id, queue_id, request_options=request_options))

    def describe_queue(
        self, instance_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeQueueResponse:
        """Describes the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.describe_queue(instance_id, queue_id, request_options=request_options))

    def list_queues2(
        self,
        instance_id: str,
        *,
        queue_types: list[QueueTypeListQueuesOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueuesResponse:
        """Provides information about the queues for the specified Connect Customer instance. If you do not specify a
        QueueTypes parameter, both standard and agent queues are returned. This might cause an unexpected truncation of
        results if you have more than 1000 agents and you limit the number of results of the API call in code. For more
        information about queues, see Queues: Standard and Agent in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_types: The type of queue.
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
            self._with_raw_response.list_queues2(
                instance_id,
                queue_types=queue_types,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRoutingProfileQueuesResponse:
        """Lists the queues associated with a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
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
            self._with_raw_response.list_routing_profile_queues(
                instance_id,
                routing_profile_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the properties associated with a set of queues for a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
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
            self._with_raw_response.update_routing_profile_queues(
                instance_id, routing_profile_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> QueuesWithRawResponse:
        return self._with_raw_response


class AsyncQueues:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueuesWithRawResponse(client, server, auth)

    async def create_queue(
        self,
        instance_id: str,
        *,
        body: QueuesRequest | QueuesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateQueueResponse:
        """Creates a new queue for the specified Connect Customer instance. If the phone number is claimed to a traffic
        distribution group that was created in the same Region as the Connect Customer instance where you are calling
        this API, then you can use a full phone number ARN or a UUID for OutboundCallerIdNumberId. However, if the phone
        number is claimed to a traffic distribution group that is in one Region, and you are calling this API from an
        instance in another Amazon Web Services Region that is associated with the traffic distribution group, you must
        provide a full phone number ARN. If a UUID is provided in this scenario, you will receive a
        ResourceNotFoundException. Only use the phone number ARN format that doesn't contain instance in the path, for
        example, arn:aws:connect:us-east-1:1234567890:phone-number/uuid. This is the same ARN format that is returned
        when you call the ListPhoneNumbersV2 API. If you plan to use IAM policies to allow/deny access to this API for
        phone number resources claimed to a traffic distribution group, see Allow or Deny queue API actions for phone
        numbers in a replica Region.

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
            await self._with_raw_response.create_queue(instance_id, body=body, request_options=request_options)
        )

    async def delete_queue(
        self, instance_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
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
            await self._with_raw_response.delete_queue(instance_id, queue_id, request_options=request_options)
        )

    async def describe_queue(
        self, instance_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeQueueResponse:
        """Describes the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_queue(instance_id, queue_id, request_options=request_options)
        )

    async def list_queues2(
        self,
        instance_id: str,
        *,
        queue_types: list[QueueTypeListQueuesOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueuesResponse:
        """Provides information about the queues for the specified Connect Customer instance. If you do not specify a
        QueueTypes parameter, both standard and agent queues are returned. This might cause an unexpected truncation of
        results if you have more than 1000 agents and you limit the number of results of the API call in code. For more
        information about queues, see Queues: Standard and Agent in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_types: The type of queue.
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
            await self._with_raw_response.list_queues2(
                instance_id,
                queue_types=queue_types,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRoutingProfileQueuesResponse:
        """Lists the queues associated with a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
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
            await self._with_raw_response.list_routing_profile_queues(
                instance_id,
                routing_profile_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the properties associated with a set of queues for a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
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
            await self._with_raw_response.update_routing_profile_queues(
                instance_id, routing_profile_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQueuesWithRawResponse:
        return self._with_raw_response


class QueuesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_queue(
        self,
        instance_id: str,
        *,
        body: QueuesRequest | QueuesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQueueResponse, CreateQueueErrorBody]:
        """Creates a new queue for the specified Connect Customer instance. If the phone number is claimed to a traffic
        distribution group that was created in the same Region as the Connect Customer instance where you are calling
        this API, then you can use a full phone number ARN or a UUID for OutboundCallerIdNumberId. However, if the phone
        number is claimed to a traffic distribution group that is in one Region, and you are calling this API from an
        instance in another Amazon Web Services Region that is associated with the traffic distribution group, you must
        provide a full phone number ARN. If a UUID is provided in this scenario, you will receive a
        ResourceNotFoundException. Only use the phone number ARN format that doesn't contain instance in the path, for
        example, arn:aws:connect:us-east-1:1234567890:phone-number/uuid. This is the same ARN format that is returned
        when you call the ListPhoneNumbersV2 API. If you plan to use IAM policies to allow/deny access to this API for
        phone number resources claimed to a traffic distribution group, see Allow or Deny queue API actions for phone
        numbers in a replica Region.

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
            url_template=self._server.default("/queues/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QueuesRequest | QueuesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateQueueResponse],
            error_mapper=create_queue_error_mapper,
            request_options=request_options,
        )

    def delete_queue(
        self, instance_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteQueueErrorBody]:
        """Deletes a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_queue_error_mapper,
            request_options=request_options,
        )

    def describe_queue(
        self, instance_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeQueueResponse, DescribeQueueErrorBody]:
        """Describes the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeQueueResponse],
            error_mapper=describe_queue_error_mapper,
            request_options=request_options,
        )

    def list_queues2(
        self,
        instance_id: str,
        *,
        queue_types: list[QueueTypeListQueuesOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueuesResponse, ListQueues2ErrorBody]:
        """Provides information about the queues for the specified Connect Customer instance. If you do not specify a
        QueueTypes parameter, both standard and agent queues are returned. This might cause an unexpected truncation of
        results if you have more than 1000 agents and you limit the number of results of the API call in code. For more
        information about queues, see Queues: Standard and Agent in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_types: The type of queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[list[QueueTypeListQueuesOrStr] | None]("queueTypes", queue_types),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueuesResponse],
            error_mapper=list_queues2_error_mapper,
            request_options=request_options,
        )

    def list_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoutingProfileQueuesResponse, ListRoutingProfileQueuesErrorBody]:
        """Lists the queues associated with a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}/queues"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRoutingProfileQueuesResponse],
            error_mapper=list_routing_profile_queues_error_mapper,
            request_options=request_options,
        )

    def update_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRoutingProfileQueuesErrorBody]:
        """Updates the properties associated with a set of queues for a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}/queues"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_routing_profile_queues_error_mapper,
            request_options=request_options,
        )


class AsyncQueuesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_queue(
        self,
        instance_id: str,
        *,
        body: QueuesRequest | QueuesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateQueueResponse, CreateQueueErrorBody]:
        """Creates a new queue for the specified Connect Customer instance. If the phone number is claimed to a traffic
        distribution group that was created in the same Region as the Connect Customer instance where you are calling
        this API, then you can use a full phone number ARN or a UUID for OutboundCallerIdNumberId. However, if the phone
        number is claimed to a traffic distribution group that is in one Region, and you are calling this API from an
        instance in another Amazon Web Services Region that is associated with the traffic distribution group, you must
        provide a full phone number ARN. If a UUID is provided in this scenario, you will receive a
        ResourceNotFoundException. Only use the phone number ARN format that doesn't contain instance in the path, for
        example, arn:aws:connect:us-east-1:1234567890:phone-number/uuid. This is the same ARN format that is returned
        when you call the ListPhoneNumbersV2 API. If you plan to use IAM policies to allow/deny access to this API for
        phone number resources claimed to a traffic distribution group, see Allow or Deny queue API actions for phone
        numbers in a replica Region.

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
            url_template=self._server.default("/queues/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QueuesRequest | QueuesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateQueueResponse],
            error_mapper=create_queue_error_mapper,
            request_options=request_options,
        )

    async def delete_queue(
        self, instance_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteQueueErrorBody]:
        """Deletes a queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_queue_error_mapper,
            request_options=request_options,
        )

    async def describe_queue(
        self, instance_id: str, queue_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeQueueResponse, DescribeQueueErrorBody]:
        """Describes the specified queue.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeQueueResponse],
            error_mapper=describe_queue_error_mapper,
            request_options=request_options,
        )

    async def list_queues2(
        self,
        instance_id: str,
        *,
        queue_types: list[QueueTypeListQueuesOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueuesResponse, ListQueues2ErrorBody]:
        """Provides information about the queues for the specified Connect Customer instance. If you do not specify a
        QueueTypes parameter, both standard and agent queues are returned. This might cause an unexpected truncation of
        results if you have more than 1000 agents and you limit the number of results of the API call in code. For more
        information about queues, see Queues: Standard and Agent in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_types: The type of queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[list[QueueTypeListQueuesOrStr] | None]("queueTypes", queue_types),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueuesResponse],
            error_mapper=list_queues2_error_mapper,
            request_options=request_options,
        )

    async def list_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoutingProfileQueuesResponse, ListRoutingProfileQueuesErrorBody]:
        """Lists the queues associated with a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}/queues"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRoutingProfileQueuesResponse],
            error_mapper=list_routing_profile_queues_error_mapper,
            request_options=request_options,
        )

    async def update_routing_profile_queues(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRoutingProfileQueuesErrorBody]:
        """Updates the properties associated with a set of queues for a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}/queues"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_routing_profile_queues_error_mapper,
            request_options=request_options,
        )
