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
from ..errors.create_rule_error import CreateRuleErrorBody, create_rule_error_mapper
from ..errors.delete_rule_error import DeleteRuleErrorBody, delete_rule_error_mapper
from ..errors.describe_rule_error import DescribeRuleErrorBody, describe_rule_error_mapper
from ..errors.list_rules_error import ListRulesErrorBody, list_rules_error_mapper
from ..errors.update_rule_error import UpdateRuleErrorBody, update_rule_error_mapper
from ..models.create_rule_response import CreateRuleResponse
from ..models.describe_rule_response import DescribeRuleResponse
from ..models.enums.event_source_name_list_rules import EventSourceNameListRulesOrStr
from ..models.enums.publish_status_list_rules import PublishStatusListRulesOrStr
from ..models.list_rules_response import ListRulesResponse
from ..models.rules_request import RulesRequest, RulesRequestDict
from ..models.rules_request_update_rule import RulesRequestUpdateRule, RulesRequestUpdateRuleDict
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def create_rule(
        self,
        instance_id: str,
        *,
        body: RulesRequest | RulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRuleResponse:
        """Creates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.create_rule(instance_id, body=body, request_options=request_options))

    def delete_rule(
        self, instance_id: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.delete_rule(instance_id, rule_id, request_options=request_options))

    def describe_rule(
        self, instance_id: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeRuleResponse:
        """Describes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.describe_rule(instance_id, rule_id, request_options=request_options))

    def list_rules(
        self,
        instance_id: str,
        *,
        publish_status: PublishStatusListRulesOrStr | None = None,
        event_source_name: EventSourceNameListRulesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRulesResponse:
        """List all rules for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            publish_status: The publish status of the rule.
            event_source_name: The name of the event source.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_rules(
                instance_id,
                publish_status=publish_status,
                event_source_name=event_source_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_rule(
        self,
        rule_id: str,
        instance_id: str,
        *,
        body: RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            rule_id: A unique identifier for the rule.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_rule(rule_id, instance_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def create_rule(
        self,
        instance_id: str,
        *,
        body: RulesRequest | RulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRuleResponse:
        """Creates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_rule(instance_id, body=body, request_options=request_options)
        )

    async def delete_rule(
        self, instance_id: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.delete_rule(instance_id, rule_id, request_options=request_options))

    async def describe_rule(
        self, instance_id: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeRuleResponse:
        """Describes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_rule(instance_id, rule_id, request_options=request_options)
        )

    async def list_rules(
        self,
        instance_id: str,
        *,
        publish_status: PublishStatusListRulesOrStr | None = None,
        event_source_name: EventSourceNameListRulesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRulesResponse:
        """List all rules for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            publish_status: The publish status of the rule.
            event_source_name: The name of the event source.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_rules(
                instance_id,
                publish_status=publish_status,
                event_source_name=event_source_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_rule(
        self,
        rule_id: str,
        instance_id: str,
        *,
        body: RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            rule_id: A unique identifier for the rule.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_rule(rule_id, instance_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rule(
        self,
        instance_id: str,
        *,
        body: RulesRequest | RulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRuleResponse, CreateRuleErrorBody]:
        """Creates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RulesRequest | RulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRuleResponse],
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    def delete_rule(
        self, instance_id: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRuleErrorBody]:
        """Deletes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/rules/{InstanceId}/{RuleId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RuleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    def describe_rule(
        self, instance_id: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRuleResponse, DescribeRuleErrorBody]:
        """Describes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules/{InstanceId}/{RuleId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RuleId", rule_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRuleResponse],
            error_mapper=describe_rule_error_mapper,
            request_options=request_options,
        )

    def list_rules(
        self,
        instance_id: str,
        *,
        publish_status: PublishStatusListRulesOrStr | None = None,
        event_source_name: EventSourceNameListRulesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRulesResponse, ListRulesErrorBody]:
        """List all rules for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            publish_status: The publish status of the rule.
            event_source_name: The name of the event source.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[PublishStatusListRulesOrStr | None]("publishStatus", publish_status),
                param[EventSourceNameListRulesOrStr | None]("eventSourceName", event_source_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRulesResponse],
            error_mapper=list_rules_error_mapper,
            request_options=request_options,
        )

    def update_rule(
        self,
        rule_id: str,
        instance_id: str,
        *,
        body: RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRuleErrorBody]:
        """Updates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            rule_id: A unique identifier for the rule.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/rules/{InstanceId}/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rule(
        self,
        instance_id: str,
        *,
        body: RulesRequest | RulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRuleResponse, CreateRuleErrorBody]:
        """Creates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rules/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RulesRequest | RulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRuleResponse],
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_rule(
        self, instance_id: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRuleErrorBody]:
        """Deletes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/rules/{InstanceId}/{RuleId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RuleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    async def describe_rule(
        self, instance_id: str, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRuleResponse, DescribeRuleErrorBody]:
        """Describes a rule for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            rule_id: A unique identifier for the rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules/{InstanceId}/{RuleId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RuleId", rule_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRuleResponse],
            error_mapper=describe_rule_error_mapper,
            request_options=request_options,
        )

    async def list_rules(
        self,
        instance_id: str,
        *,
        publish_status: PublishStatusListRulesOrStr | None = None,
        event_source_name: EventSourceNameListRulesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRulesResponse, ListRulesErrorBody]:
        """List all rules for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            publish_status: The publish status of the rule.
            event_source_name: The name of the event source.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rules/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[PublishStatusListRulesOrStr | None]("publishStatus", publish_status),
                param[EventSourceNameListRulesOrStr | None]("eventSourceName", event_source_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRulesResponse],
            error_mapper=list_rules_error_mapper,
            request_options=request_options,
        )

    async def update_rule(
        self,
        rule_id: str,
        instance_id: str,
        *,
        body: RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRuleErrorBody]:
        """Updates a rule for the specified Connect Customer instance. Use the Rules Function language to code
        conditions for the rule.

        Args:
            rule_id: A unique identifier for the rule.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/rules/{InstanceId}/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_rule_error_mapper,
            request_options=request_options,
        )
