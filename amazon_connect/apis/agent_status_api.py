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
from ..errors.create_agent_status_error import CreateAgentStatusErrorBody, create_agent_status_error_mapper
from ..errors.describe_agent_status_error import DescribeAgentStatusErrorBody, describe_agent_status_error_mapper
from ..errors.list_agent_statuses_error import ListAgentStatusesErrorBody, list_agent_statuses_error_mapper
from ..errors.update_agent_status_error import UpdateAgentStatusErrorBody, update_agent_status_error_mapper
from ..models.agent_status_request import AgentStatusRequest, AgentStatusRequestDict
from ..models.agent_status_request_update_agent_status import (
    AgentStatusRequestUpdateAgentStatus,
    AgentStatusRequestUpdateAgentStatusDict,
)
from ..models.create_agent_status_response import CreateAgentStatusResponse
from ..models.describe_agent_status_response import DescribeAgentStatusResponse
from ..models.enums.agent_status_type import AgentStatusTypeOrStr
from ..models.list_agent_status_response import ListAgentStatusResponse
from ..server.server import Server


class AgentStatusApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentStatusApiWithRawResponse(client, server, auth)

    def create_agent_status(
        self,
        instance_id: str,
        *,
        body: AgentStatusRequest | AgentStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAgentStatusResponse:
        """Creates an agent status for the specified Connect Customer instance.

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
            self._with_raw_response.create_agent_status(instance_id, body=body, request_options=request_options)
        )

    def describe_agent_status(
        self, instance_id: str, agent_status_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAgentStatusResponse:
        """Describes an agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier for the agent status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_agent_status(instance_id, agent_status_id, request_options=request_options)
        )

    def list_agent_statuses(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        agent_status_types: list[AgentStatusTypeOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentStatusResponse:
        """Lists agent statuses.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            agent_status_types: Available agent status types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_agent_statuses(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                agent_status_types=agent_status_types,
                request_options=request_options,
            ),
        )

    def update_agent_status(
        self,
        instance_id: str,
        agent_status_id: str,
        *,
        body: AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier of the agent status.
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
            self._with_raw_response.update_agent_status(
                instance_id, agent_status_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AgentStatusApiWithRawResponse:
        return self._with_raw_response


class AsyncAgentStatusApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentStatusApiWithRawResponse(client, server, auth)

    async def create_agent_status(
        self,
        instance_id: str,
        *,
        body: AgentStatusRequest | AgentStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAgentStatusResponse:
        """Creates an agent status for the specified Connect Customer instance.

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
            await self._with_raw_response.create_agent_status(instance_id, body=body, request_options=request_options)
        )

    async def describe_agent_status(
        self, instance_id: str, agent_status_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAgentStatusResponse:
        """Describes an agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier for the agent status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_agent_status(
                instance_id, agent_status_id, request_options=request_options
            ),
        )

    async def list_agent_statuses(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        agent_status_types: list[AgentStatusTypeOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentStatusResponse:
        """Lists agent statuses.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            agent_status_types: Available agent status types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_statuses(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                agent_status_types=agent_status_types,
                request_options=request_options,
            ),
        )

    async def update_agent_status(
        self,
        instance_id: str,
        agent_status_id: str,
        *,
        body: AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier of the agent status.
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
            await self._with_raw_response.update_agent_status(
                instance_id, agent_status_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAgentStatusApiWithRawResponse:
        return self._with_raw_response


class AgentStatusApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent_status(
        self,
        instance_id: str,
        *,
        body: AgentStatusRequest | AgentStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentStatusResponse, CreateAgentStatusErrorBody]:
        """Creates an agent status for the specified Connect Customer instance.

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
            url_template=self._server.default("/agent-status/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentStatusRequest | AgentStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAgentStatusResponse],
            error_mapper=create_agent_status_error_mapper,
            request_options=request_options,
        )

    def describe_agent_status(
        self, instance_id: str, agent_status_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAgentStatusResponse, DescribeAgentStatusErrorBody]:
        """Describes an agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier for the agent status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agent-status/{InstanceId}/{AgentStatusId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AgentStatusId", agent_status_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAgentStatusResponse],
            error_mapper=describe_agent_status_error_mapper,
            request_options=request_options,
        )

    def list_agent_statuses(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        agent_status_types: list[AgentStatusTypeOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentStatusResponse, ListAgentStatusesErrorBody]:
        """Lists agent statuses.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            agent_status_types: Available agent status types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agent-status/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[AgentStatusTypeOrStr] | None]("AgentStatusTypes", agent_status_types),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentStatusResponse],
            error_mapper=list_agent_statuses_error_mapper,
            request_options=request_options,
        )

    def update_agent_status(
        self,
        instance_id: str,
        agent_status_id: str,
        *,
        body: AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateAgentStatusErrorBody]:
        """Updates agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier of the agent status.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent-status/{InstanceId}/{AgentStatusId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AgentStatusId", agent_status_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_agent_status_error_mapper,
            request_options=request_options,
        )


class AsyncAgentStatusApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent_status(
        self,
        instance_id: str,
        *,
        body: AgentStatusRequest | AgentStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentStatusResponse, CreateAgentStatusErrorBody]:
        """Creates an agent status for the specified Connect Customer instance.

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
            url_template=self._server.default("/agent-status/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentStatusRequest | AgentStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAgentStatusResponse],
            error_mapper=create_agent_status_error_mapper,
            request_options=request_options,
        )

    async def describe_agent_status(
        self, instance_id: str, agent_status_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAgentStatusResponse, DescribeAgentStatusErrorBody]:
        """Describes an agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier for the agent status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agent-status/{InstanceId}/{AgentStatusId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AgentStatusId", agent_status_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAgentStatusResponse],
            error_mapper=describe_agent_status_error_mapper,
            request_options=request_options,
        )

    async def list_agent_statuses(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        agent_status_types: list[AgentStatusTypeOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentStatusResponse, ListAgentStatusesErrorBody]:
        """Lists agent statuses.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            agent_status_types: Available agent status types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/agent-status/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[AgentStatusTypeOrStr] | None]("AgentStatusTypes", agent_status_types),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentStatusResponse],
            error_mapper=list_agent_statuses_error_mapper,
            request_options=request_options,
        )

    async def update_agent_status(
        self,
        instance_id: str,
        agent_status_id: str,
        *,
        body: AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateAgentStatusErrorBody]:
        """Updates agent status.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            agent_status_id: The identifier of the agent status.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent-status/{InstanceId}/{AgentStatusId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AgentStatusId", agent_status_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_agent_status_error_mapper,
            request_options=request_options,
        )
