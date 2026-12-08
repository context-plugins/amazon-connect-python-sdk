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
from ..errors.associate_phone_number_contact_flow_error import (
    AssociatePhoneNumberContactFlowErrorBody,
    associate_phone_number_contact_flow_error_mapper,
)
from ..errors.create_contact_flow_error import CreateContactFlowErrorBody, create_contact_flow_error_mapper
from ..errors.delete_contact_flow_error import DeleteContactFlowErrorBody, delete_contact_flow_error_mapper
from ..errors.describe_contact_flow_error import DescribeContactFlowErrorBody, describe_contact_flow_error_mapper
from ..errors.disassociate_phone_number_contact_flow_error import (
    DisassociatePhoneNumberContactFlowErrorBody,
    disassociate_phone_number_contact_flow_error_mapper,
)
from ..errors.list_contact_flows_error import ListContactFlowsErrorBody, list_contact_flows_error_mapper
from ..models.contact_flows_request import ContactFlowsRequest, ContactFlowsRequestDict
from ..models.create_contact_flow_response import CreateContactFlowResponse
from ..models.describe_contact_flow_response import DescribeContactFlowResponse
from ..models.enums.contact_flow_type_list_contact_flows import ContactFlowTypeListContactFlowsOrStr
from ..models.list_contact_flows_response import ListContactFlowsResponse
from ..models.phone_number_contact_flow_request import PhoneNumberContactFlowRequest, PhoneNumberContactFlowRequestDict
from ..server.server import Server


class ContactFlows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactFlowsWithRawResponse(client, server, auth)

    def associate_phone_number_contact_flow(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Associates a flow with a phone number claimed to your Connect Customer instance. If the number is claimed to
        a traffic distribution group, and you are calling this API using an instance in the Amazon Web Services Region
        where the traffic distribution group was created, you can use either a full phone number ARN or UUID value for
        the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic distribution group and
        you are calling this API using an instance in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_phone_number_contact_flow(
                phone_number_id, body=body, request_options=request_options
            ),
        )

    def create_contact_flow(
        self,
        instance_id: str,
        *,
        body: ContactFlowsRequest | ContactFlowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactFlowResponse:
        """Creates a flow for the specified Connect Customer instance. You can also create and update flows using the
        Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidContactFlowException;
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidContactFlowException | ResourceNotFoundException |
                DuplicateResourceException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact_flow(instance_id, body=body, request_options=request_options)
        )

    def delete_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a flow for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_flow(instance_id, contact_flow_id, request_options=request_options)
        )

    def describe_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeContactFlowResponse:
        """Describes the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published. Use arn:aws:.../contact-flow/{id}:{version} to retrieve the content of a
        specific flow version. In the response, Status indicates the flow status as either SAVED or PUBLISHED. The
        PUBLISHED status will initiate validation on the content. SAVED does not initiate validation of the content.
        SAVED | PUBLISHED

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContactFlowNotPublishedException; ResourceNotFoundException InternalServiceException
                InvalidParameterException; InvalidRequestException ThrottlingException ``error`` is
                ``InvalidParameterException | ContactFlowNotPublishedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_contact_flow(instance_id, contact_flow_id, request_options=request_options)
        )

    def disassociate_phone_number_contact_flow(
        self, phone_number_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Removes the flow association from a phone number claimed to your Connect Customer instance. If the number is
        claimed to a traffic distribution group, and you are calling this API using an instance in the Amazon Web
        Services Region where the traffic distribution group was created, you can use either a full phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API using an instance in the alternate Amazon Web Services Region
        associated with the traffic distribution group, you must provide a full phone number ARN. If a UUID is provided
        in this scenario, you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_phone_number_contact_flow(
                phone_number_id, instance_id, request_options=request_options
            ),
        )

    def list_contact_flows(
        self,
        instance_id: str,
        *,
        contact_flow_types: list[ContactFlowTypeListContactFlowsOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactFlowsResponse:
        """Provides information about the flows for the specified Connect Customer instance. You can also create and
        update flows using the Connect Customer Flow language. For more information about flows, see Flows in the
        Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_types: The type of flow.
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
            self._with_raw_response.list_contact_flows(
                instance_id,
                contact_flow_types=contact_flow_types,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ContactFlowsWithRawResponse:
        return self._with_raw_response


class AsyncContactFlows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactFlowsWithRawResponse(client, server, auth)

    async def associate_phone_number_contact_flow(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Associates a flow with a phone number claimed to your Connect Customer instance. If the number is claimed to
        a traffic distribution group, and you are calling this API using an instance in the Amazon Web Services Region
        where the traffic distribution group was created, you can use either a full phone number ARN or UUID value for
        the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic distribution group and
        you are calling this API using an instance in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_phone_number_contact_flow(
                phone_number_id, body=body, request_options=request_options
            ),
        )

    async def create_contact_flow(
        self,
        instance_id: str,
        *,
        body: ContactFlowsRequest | ContactFlowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactFlowResponse:
        """Creates a flow for the specified Connect Customer instance. You can also create and update flows using the
        Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidContactFlowException;
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidContactFlowException | ResourceNotFoundException |
                DuplicateResourceException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_flow(instance_id, body=body, request_options=request_options)
        )

    async def delete_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a flow for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_flow(
                instance_id, contact_flow_id, request_options=request_options
            ),
        )

    async def describe_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeContactFlowResponse:
        """Describes the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published. Use arn:aws:.../contact-flow/{id}:{version} to retrieve the content of a
        specific flow version. In the response, Status indicates the flow status as either SAVED or PUBLISHED. The
        PUBLISHED status will initiate validation on the content. SAVED does not initiate validation of the content.
        SAVED | PUBLISHED

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContactFlowNotPublishedException; ResourceNotFoundException InternalServiceException
                InvalidParameterException; InvalidRequestException ThrottlingException ``error`` is
                ``InvalidParameterException | ContactFlowNotPublishedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_contact_flow(
                instance_id, contact_flow_id, request_options=request_options
            ),
        )

    async def disassociate_phone_number_contact_flow(
        self, phone_number_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes the flow association from a phone number claimed to your Connect Customer instance. If the number is
        claimed to a traffic distribution group, and you are calling this API using an instance in the Amazon Web
        Services Region where the traffic distribution group was created, you can use either a full phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API using an instance in the alternate Amazon Web Services Region
        associated with the traffic distribution group, you must provide a full phone number ARN. If a UUID is provided
        in this scenario, you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_phone_number_contact_flow(
                phone_number_id, instance_id, request_options=request_options
            ),
        )

    async def list_contact_flows(
        self,
        instance_id: str,
        *,
        contact_flow_types: list[ContactFlowTypeListContactFlowsOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactFlowsResponse:
        """Provides information about the flows for the specified Connect Customer instance. You can also create and
        update flows using the Connect Customer Flow language. For more information about flows, see Flows in the
        Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_types: The type of flow.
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
            await self._with_raw_response.list_contact_flows(
                instance_id,
                contact_flow_types=contact_flow_types,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactFlowsWithRawResponse:
        return self._with_raw_response


class ContactFlowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_phone_number_contact_flow(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AssociatePhoneNumberContactFlowErrorBody]:
        """Associates a flow with a phone number claimed to your Connect Customer instance. If the number is claimed to
        a traffic distribution group, and you are calling this API using an instance in the Amazon Web Services Region
        where the traffic distribution group was created, you can use either a full phone number ARN or UUID value for
        the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic distribution group and
        you are calling this API using an instance in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/phone-number/{PhoneNumberId}/contact-flow"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=associate_phone_number_contact_flow_error_mapper,
            request_options=request_options,
        )

    def create_contact_flow(
        self,
        instance_id: str,
        *,
        body: ContactFlowsRequest | ContactFlowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowResponse, CreateContactFlowErrorBody]:
        """Creates a flow for the specified Connect Customer instance. You can also create and update flows using the
        Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flows/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsRequest | ContactFlowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactFlowResponse],
            error_mapper=create_contact_flow_error_mapper,
            request_options=request_options,
        )

    def delete_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteContactFlowErrorBody]:
        """Deletes a flow for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_error_mapper,
            request_options=request_options,
        )

    def describe_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactFlowResponse, DescribeContactFlowErrorBody]:
        """Describes the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published. Use arn:aws:.../contact-flow/{id}:{version} to retrieve the content of a
        specific flow version. In the response, Status indicates the flow status as either SAVED or PUBLISHED. The
        PUBLISHED status will initiate validation on the content. SAVED does not initiate validation of the content.
        SAVED | PUBLISHED

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactFlowResponse],
            error_mapper=describe_contact_flow_error_mapper,
            request_options=request_options,
        )

    def disassociate_phone_number_contact_flow(
        self, phone_number_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisassociatePhoneNumberContactFlowErrorBody]:
        """Removes the flow association from a phone number claimed to your Connect Customer instance. If the number is
        claimed to a traffic distribution group, and you are calling this API using an instance in the Amazon Web
        Services Region where the traffic distribution group was created, you can use either a full phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API using an instance in the alternate Amazon Web Services Region
        associated with the traffic distribution group, you must provide a full phone number ARN. If a UUID is provided
        in this scenario, you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/phone-number/{PhoneNumberId}/contact-flow"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            query_params=[param[str]("instanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disassociate_phone_number_contact_flow_error_mapper,
            request_options=request_options,
        )

    def list_contact_flows(
        self,
        instance_id: str,
        *,
        contact_flow_types: list[ContactFlowTypeListContactFlowsOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactFlowsResponse, ListContactFlowsErrorBody]:
        """Provides information about the flows for the specified Connect Customer instance. You can also create and
        update flows using the Connect Customer Flow language. For more information about flows, see Flows in the
        Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_types: The type of flow.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[list[ContactFlowTypeListContactFlowsOrStr] | None]("contactFlowTypes", contact_flow_types),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactFlowsResponse],
            error_mapper=list_contact_flows_error_mapper,
            request_options=request_options,
        )


class AsyncContactFlowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_phone_number_contact_flow(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AssociatePhoneNumberContactFlowErrorBody]:
        """Associates a flow with a phone number claimed to your Connect Customer instance. If the number is claimed to
        a traffic distribution group, and you are calling this API using an instance in the Amazon Web Services Region
        where the traffic distribution group was created, you can use either a full phone number ARN or UUID value for
        the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic distribution group and
        you are calling this API using an instance in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/phone-number/{PhoneNumberId}/contact-flow"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=associate_phone_number_contact_flow_error_mapper,
            request_options=request_options,
        )

    async def create_contact_flow(
        self,
        instance_id: str,
        *,
        body: ContactFlowsRequest | ContactFlowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowResponse, CreateContactFlowErrorBody]:
        """Creates a flow for the specified Connect Customer instance. You can also create and update flows using the
        Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flows/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsRequest | ContactFlowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactFlowResponse],
            error_mapper=create_contact_flow_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteContactFlowErrorBody]:
        """Deletes a flow for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_error_mapper,
            request_options=request_options,
        )

    async def describe_contact_flow(
        self, instance_id: str, contact_flow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactFlowResponse, DescribeContactFlowErrorBody]:
        """Describes the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published. Use arn:aws:.../contact-flow/{id}:{version} to retrieve the content of a
        specific flow version. In the response, Status indicates the flow status as either SAVED or PUBLISHED. The
        PUBLISHED status will initiate validation on the content. SAVED does not initiate validation of the content.
        SAVED | PUBLISHED

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactFlowResponse],
            error_mapper=describe_contact_flow_error_mapper,
            request_options=request_options,
        )

    async def disassociate_phone_number_contact_flow(
        self, phone_number_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisassociatePhoneNumberContactFlowErrorBody]:
        """Removes the flow association from a phone number claimed to your Connect Customer instance. If the number is
        claimed to a traffic distribution group, and you are calling this API using an instance in the Amazon Web
        Services Region where the traffic distribution group was created, you can use either a full phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API using an instance in the alternate Amazon Web Services Region
        associated with the traffic distribution group, you must provide a full phone number ARN. If a UUID is provided
        in this scenario, you will receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/phone-number/{PhoneNumberId}/contact-flow"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            query_params=[param[str]("instanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disassociate_phone_number_contact_flow_error_mapper,
            request_options=request_options,
        )

    async def list_contact_flows(
        self,
        instance_id: str,
        *,
        contact_flow_types: list[ContactFlowTypeListContactFlowsOrStr] | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactFlowsResponse, ListContactFlowsErrorBody]:
        """Provides information about the flows for the specified Connect Customer instance. You can also create and
        update flows using the Connect Customer Flow language. For more information about flows, see Flows in the
        Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_types: The type of flow.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[list[ContactFlowTypeListContactFlowsOrStr] | None]("contactFlowTypes", contact_flow_types),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactFlowsResponse],
            error_mapper=list_contact_flows_error_mapper,
            request_options=request_options,
        )
