from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_agent_statuses2_error import ListAgentStatuses2ErrorBody, list_agent_statuses2_error_mapper
from ..models.enums.agent_status_type import AgentStatusTypeOrStr
from ..models.list_agent_status_response import ListAgentStatusResponse
from ..server.server import Server


class AgentStatuses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentStatusesWithRawResponse(client, server, auth)

    def list_agent_statuses2(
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
            self._with_raw_response.list_agent_statuses2(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                agent_status_types=agent_status_types,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AgentStatusesWithRawResponse:
        return self._with_raw_response


class AsyncAgentStatuses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentStatusesWithRawResponse(client, server, auth)

    async def list_agent_statuses2(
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
            await self._with_raw_response.list_agent_statuses2(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                agent_status_types=agent_status_types,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAgentStatusesWithRawResponse:
        return self._with_raw_response


class AgentStatusesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_agent_statuses2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        agent_status_types: list[AgentStatusTypeOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentStatusResponse, ListAgentStatuses2ErrorBody]:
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
            error_mapper=list_agent_statuses2_error_mapper,
            request_options=request_options,
        )


class AsyncAgentStatusesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_agent_statuses2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        agent_status_types: list[AgentStatusTypeOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentStatusResponse, ListAgentStatuses2ErrorBody]:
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
            error_mapper=list_agent_statuses2_error_mapper,
            request_options=request_options,
        )
