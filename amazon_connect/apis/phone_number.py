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
from ..errors.claim_phone_number_error import ClaimPhoneNumberErrorBody, claim_phone_number_error_mapper
from ..errors.describe_phone_number_error import DescribePhoneNumberErrorBody, describe_phone_number_error_mapper
from ..errors.import_phone_number_error import ImportPhoneNumberErrorBody, import_phone_number_error_mapper
from ..errors.list_phone_numbers_v2_error import ListPhoneNumbersV2ErrorBody, list_phone_numbers_v2_error_mapper
from ..errors.release_phone_number_error import ReleasePhoneNumberErrorBody, release_phone_number_error_mapper
from ..errors.search_available_phone_numbers_error import (
    SearchAvailablePhoneNumbersErrorBody,
    search_available_phone_numbers_error_mapper,
)
from ..errors.update_phone_number_error import UpdatePhoneNumberErrorBody, update_phone_number_error_mapper
from ..models.claim_phone_number_response import ClaimPhoneNumberResponse
from ..models.describe_phone_number_response import DescribePhoneNumberResponse
from ..models.import_phone_number_response import ImportPhoneNumberResponse
from ..models.list_phone_numbers_v2_response import ListPhoneNumbersV2Response
from ..models.phone_number_claim_request import PhoneNumberClaimRequest, PhoneNumberClaimRequestDict
from ..models.phone_number_import_request import PhoneNumberImportRequest, PhoneNumberImportRequestDict
from ..models.phone_number_list_request import PhoneNumberListRequest, PhoneNumberListRequestDict
from ..models.phone_number_request import PhoneNumberRequest, PhoneNumberRequestDict
from ..models.phone_number_search_available_request import (
    PhoneNumberSearchAvailableRequest,
    PhoneNumberSearchAvailableRequestDict,
)
from ..models.search_available_phone_numbers_response import SearchAvailablePhoneNumbersResponse
from ..models.update_phone_number_response import UpdatePhoneNumberResponse
from ..server.server import Server


class PhoneNumber:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PhoneNumberWithRawResponse(client, server, auth)

    def claim_phone_number(
        self,
        *,
        body: PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClaimPhoneNumberResponse:
        """Claims an available phone number to your Connect Customer instance or traffic distribution group. You can
        call this API only in the same Amazon Web Services Region where the Connect Customer instance or traffic
        distribution group was created. For more information about how to use this operation, see Claim a phone number
        in your country and Claim phone numbers to traffic distribution groups in the Connect Customer Administrator
        Guide. You can call the SearchAvailablePhoneNumbers API for available phone numbers that you can claim. Call the
        DescribePhoneNumber API to verify the status of a previous ClaimPhoneNumber operation. If you plan to claim and
        release numbers frequently, contact us for a service quota exception. Otherwise, it is possible you will be
        blocked from claiming and releasing any more numbers until up to 180 days past the oldest number released has
        expired. By default you can claim and release up to 200% of your maximum number of active phone numbers. If you
        claim and release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your
        phone number service level quota, you will be blocked from claiming any more numbers until 180 days past

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidParameterException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.claim_phone_number(body=body, request_options=request_options))

    def describe_phone_number(
        self, phone_number_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribePhoneNumberResponse:
        """Gets details and status of a phone number that’s claimed to your Connect Customer instance or traffic
        distribution group. If the number is claimed to a traffic distribution group, and you are calling in the Amazon
        Web Services Region where the traffic distribution group was created, you can use either a phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.describe_phone_number(phone_number_id, request_options=request_options))

    def import_phone_number(
        self,
        *,
        body: PhoneNumberImportRequest | PhoneNumberImportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportPhoneNumberResponse:
        """Imports a claimed phone number from an external service, such as Amazon Web Services End User Messaging, into
        an Connect Customer instance. You can call this API only in the same Amazon Web Services Region where the
        Connect Customer instance was created. Call the DescribePhoneNumber API to verify the status of a previous
        ImportPhoneNumber operation. If you plan to claim or import numbers and then release numbers frequently, contact
        us for a service quota exception. Otherwise, it is possible you will be blocked from claiming and releasing any
        more numbers until up to 180 days past the oldest number released has expired. By default you can claim or
        import and then release up to 200% of your maximum number of active phone numbers. If you claim or import and
        then release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your phone
        number service level quota, you will be blocked from claiming or importing any more numbers until 180 days past
        the oldest number released has expired. For example, if you already have 99 claimed or imported numbers and a
        service level quota of 99 phone numbers, and in any 180 day period you release 99, claim 99, and then r

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidParameterException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.import_phone_number(body=body, request_options=request_options))

    def list_phone_numbers_v2(
        self,
        *,
        body: PhoneNumberListRequest | PhoneNumberListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPhoneNumbersV2Response:
        """Lists phone numbers claimed to your Connect Customer instance or traffic distribution group. If the provided
        TargetArn is a traffic distribution group, you can call this API in both Amazon Web Services Regions associated
        with traffic distribution group. For more information about phone numbers, see Set Up Phone Numbers for Your
        Contact Center in the Connect Customer Administrator Guide. When given an instance ARN, ListPhoneNumbersV2
        returns only the phone numbers claimed to the instance. When given a traffic distribution group ARN
        ListPhoneNumbersV2 returns only the phone numbers claimed to the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.list_phone_numbers_v2(body=body, request_options=request_options))

    def release_phone_number(
        self,
        phone_number_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Releases a phone number previously claimed to an Connect Customer instance or traffic distribution group. You
        can call this API only in the Amazon Web Services Region where the number was claimed. To release phone numbers
        from a traffic distribution group, use the ReleasePhoneNumber API, not the Connect Customer admin website. After
        releasing a phone number, the phone number enters into a cooldown period for up to 180 days. It cannot be
        searched for or claimed again until the period has ended. If you accidentally release a phone number, contact
        Amazon Web Services Support. If you plan to claim and release numbers frequently, contact us for a service quota
        exception. Otherwise, it is possible you will be blocked from claiming and releasing any more numbers until up
        to 180 days past the oldest number released has expired. By default you can claim and release up to 200% of your
        maximum number of active phone numbers. If you claim and release phone numbers using the UI or API during a
        rolling 180 day cycle that exceeds 200% of your phone number service level quota, you will be blocked from
        claiming any more numbers until 180 days past the oldest number released has expired. For example

        Args:
            phone_number_id: A unique identifier for the phone number.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException; ResourceInUseException InternalServiceException
                InvalidParameterException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | IdempotencyException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.release_phone_number(
                phone_number_id, client_token=client_token, request_options=request_options
            ),
        )

    def search_available_phone_numbers(
        self,
        *,
        body: PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchAvailablePhoneNumbersResponse:
        """Searches for available phone numbers that you can claim to your Connect Customer instance or traffic
        distribution group. If the provided TargetArn is a traffic distribution group, you can call this API in both
        Amazon Web Services Regions associated with the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.search_available_phone_numbers(body=body, request_options=request_options)
        )

    def update_phone_number(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberRequest | PhoneNumberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePhoneNumberResponse:
        """Updates your claimed phone number from its current Connect Customer instance or traffic distribution group to
        another Connect Customer instance or traffic distribution group in the same Amazon Web Services Region. After
        using this API, you must verify that the phone number is attached to the correct flow in the target instance or
        traffic distribution group. You need to do this because the API switches only the phone number to a new instance
        or traffic distribution group. It doesn't migrate the flow configuration of the phone number, too. You can call
        DescribePhoneNumber API to verify the status of a previous UpdatePhoneNumber operation.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException; ResourceInUseException InternalServiceException
                InvalidParameterException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | IdempotencyException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_phone_number(phone_number_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PhoneNumberWithRawResponse:
        return self._with_raw_response


class AsyncPhoneNumber:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPhoneNumberWithRawResponse(client, server, auth)

    async def claim_phone_number(
        self,
        *,
        body: PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClaimPhoneNumberResponse:
        """Claims an available phone number to your Connect Customer instance or traffic distribution group. You can
        call this API only in the same Amazon Web Services Region where the Connect Customer instance or traffic
        distribution group was created. For more information about how to use this operation, see Claim a phone number
        in your country and Claim phone numbers to traffic distribution groups in the Connect Customer Administrator
        Guide. You can call the SearchAvailablePhoneNumbers API for available phone numbers that you can claim. Call the
        DescribePhoneNumber API to verify the status of a previous ClaimPhoneNumber operation. If you plan to claim and
        release numbers frequently, contact us for a service quota exception. Otherwise, it is possible you will be
        blocked from claiming and releasing any more numbers until up to 180 days past the oldest number released has
        expired. By default you can claim and release up to 200% of your maximum number of active phone numbers. If you
        claim and release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your
        phone number service level quota, you will be blocked from claiming any more numbers until 180 days past

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidParameterException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.claim_phone_number(body=body, request_options=request_options))

    async def describe_phone_number(
        self, phone_number_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePhoneNumberResponse:
        """Gets details and status of a phone number that’s claimed to your Connect Customer instance or traffic
        distribution group. If the number is claimed to a traffic distribution group, and you are calling in the Amazon
        Web Services Region where the traffic distribution group was created, you can use either a phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_phone_number(phone_number_id, request_options=request_options)
        )

    async def import_phone_number(
        self,
        *,
        body: PhoneNumberImportRequest | PhoneNumberImportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportPhoneNumberResponse:
        """Imports a claimed phone number from an external service, such as Amazon Web Services End User Messaging, into
        an Connect Customer instance. You can call this API only in the same Amazon Web Services Region where the
        Connect Customer instance was created. Call the DescribePhoneNumber API to verify the status of a previous
        ImportPhoneNumber operation. If you plan to claim or import numbers and then release numbers frequently, contact
        us for a service quota exception. Otherwise, it is possible you will be blocked from claiming and releasing any
        more numbers until up to 180 days past the oldest number released has expired. By default you can claim or
        import and then release up to 200% of your maximum number of active phone numbers. If you claim or import and
        then release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your phone
        number service level quota, you will be blocked from claiming or importing any more numbers until 180 days past
        the oldest number released has expired. For example, if you already have 99 claimed or imported numbers and a
        service level quota of 99 phone numbers, and in any 180 day period you release 99, claim 99, and then r

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidParameterException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.import_phone_number(body=body, request_options=request_options))

    async def list_phone_numbers_v2(
        self,
        *,
        body: PhoneNumberListRequest | PhoneNumberListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPhoneNumbersV2Response:
        """Lists phone numbers claimed to your Connect Customer instance or traffic distribution group. If the provided
        TargetArn is a traffic distribution group, you can call this API in both Amazon Web Services Regions associated
        with traffic distribution group. For more information about phone numbers, see Set Up Phone Numbers for Your
        Contact Center in the Connect Customer Administrator Guide. When given an instance ARN, ListPhoneNumbersV2
        returns only the phone numbers claimed to the instance. When given a traffic distribution group ARN
        ListPhoneNumbersV2 returns only the phone numbers claimed to the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.list_phone_numbers_v2(body=body, request_options=request_options))

    async def release_phone_number(
        self,
        phone_number_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Releases a phone number previously claimed to an Connect Customer instance or traffic distribution group. You
        can call this API only in the Amazon Web Services Region where the number was claimed. To release phone numbers
        from a traffic distribution group, use the ReleasePhoneNumber API, not the Connect Customer admin website. After
        releasing a phone number, the phone number enters into a cooldown period for up to 180 days. It cannot be
        searched for or claimed again until the period has ended. If you accidentally release a phone number, contact
        Amazon Web Services Support. If you plan to claim and release numbers frequently, contact us for a service quota
        exception. Otherwise, it is possible you will be blocked from claiming and releasing any more numbers until up
        to 180 days past the oldest number released has expired. By default you can claim and release up to 200% of your
        maximum number of active phone numbers. If you claim and release phone numbers using the UI or API during a
        rolling 180 day cycle that exceeds 200% of your phone number service level quota, you will be blocked from
        claiming any more numbers until 180 days past the oldest number released has expired. For example

        Args:
            phone_number_id: A unique identifier for the phone number.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException; ResourceInUseException InternalServiceException
                InvalidParameterException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | IdempotencyException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.release_phone_number(
                phone_number_id, client_token=client_token, request_options=request_options
            ),
        )

    async def search_available_phone_numbers(
        self,
        *,
        body: PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchAvailablePhoneNumbersResponse:
        """Searches for available phone numbers that you can claim to your Connect Customer instance or traffic
        distribution group. If the provided TargetArn is a traffic distribution group, you can call this API in both
        Amazon Web Services Regions associated with the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.search_available_phone_numbers(body=body, request_options=request_options)
        )

    async def update_phone_number(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberRequest | PhoneNumberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePhoneNumberResponse:
        """Updates your claimed phone number from its current Connect Customer instance or traffic distribution group to
        another Connect Customer instance or traffic distribution group in the same Amazon Web Services Region. After
        using this API, you must verify that the phone number is attached to the correct flow in the target instance or
        traffic distribution group. You need to do this because the API switches only the phone number to a new instance
        or traffic distribution group. It doesn't migrate the flow configuration of the phone number, too. You can call
        DescribePhoneNumber API to verify the status of a previous UpdatePhoneNumber operation.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException; ResourceInUseException InternalServiceException
                InvalidParameterException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | IdempotencyException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_phone_number(
                phone_number_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPhoneNumberWithRawResponse:
        return self._with_raw_response


class PhoneNumberWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def claim_phone_number(
        self,
        *,
        body: PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClaimPhoneNumberResponse, ClaimPhoneNumberErrorBody]:
        """Claims an available phone number to your Connect Customer instance or traffic distribution group. You can
        call this API only in the same Amazon Web Services Region where the Connect Customer instance or traffic
        distribution group was created. For more information about how to use this operation, see Claim a phone number
        in your country and Claim phone numbers to traffic distribution groups in the Connect Customer Administrator
        Guide. You can call the SearchAvailablePhoneNumbers API for available phone numbers that you can claim. Call the
        DescribePhoneNumber API to verify the status of a previous ClaimPhoneNumber operation. If you plan to claim and
        release numbers frequently, contact us for a service quota exception. Otherwise, it is possible you will be
        blocked from claiming and releasing any more numbers until up to 180 days past the oldest number released has
        expired. By default you can claim and release up to 200% of your maximum number of active phone numbers. If you
        claim and release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your
        phone number service level quota, you will be blocked from claiming any more numbers until 180 days past

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/claim"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ClaimPhoneNumberResponse],
            error_mapper=claim_phone_number_error_mapper,
            request_options=request_options,
        )

    def describe_phone_number(
        self, phone_number_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePhoneNumberResponse, DescribePhoneNumberErrorBody]:
        """Gets details and status of a phone number that’s claimed to your Connect Customer instance or traffic
        distribution group. If the number is claimed to a traffic distribution group, and you are calling in the Amazon
        Web Services Region where the traffic distribution group was created, you can use either a phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/phone-number/{PhoneNumberId}"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePhoneNumberResponse],
            error_mapper=describe_phone_number_error_mapper,
            request_options=request_options,
        )

    def import_phone_number(
        self,
        *,
        body: PhoneNumberImportRequest | PhoneNumberImportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportPhoneNumberResponse, ImportPhoneNumberErrorBody]:
        """Imports a claimed phone number from an external service, such as Amazon Web Services End User Messaging, into
        an Connect Customer instance. You can call this API only in the same Amazon Web Services Region where the
        Connect Customer instance was created. Call the DescribePhoneNumber API to verify the status of a previous
        ImportPhoneNumber operation. If you plan to claim or import numbers and then release numbers frequently, contact
        us for a service quota exception. Otherwise, it is possible you will be blocked from claiming and releasing any
        more numbers until up to 180 days past the oldest number released has expired. By default you can claim or
        import and then release up to 200% of your maximum number of active phone numbers. If you claim or import and
        then release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your phone
        number service level quota, you will be blocked from claiming or importing any more numbers until 180 days past
        the oldest number released has expired. For example, if you already have 99 claimed or imported numbers and a
        service level quota of 99 phone numbers, and in any 180 day period you release 99, claim 99, and then r

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/import"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberImportRequest | PhoneNumberImportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportPhoneNumberResponse],
            error_mapper=import_phone_number_error_mapper,
            request_options=request_options,
        )

    def list_phone_numbers_v2(
        self,
        *,
        body: PhoneNumberListRequest | PhoneNumberListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPhoneNumbersV2Response, ListPhoneNumbersV2ErrorBody]:
        """Lists phone numbers claimed to your Connect Customer instance or traffic distribution group. If the provided
        TargetArn is a traffic distribution group, you can call this API in both Amazon Web Services Regions associated
        with traffic distribution group. For more information about phone numbers, see Set Up Phone Numbers for Your
        Contact Center in the Connect Customer Administrator Guide. When given an instance ARN, ListPhoneNumbersV2
        returns only the phone numbers claimed to the instance. When given a traffic distribution group ARN
        ListPhoneNumbersV2 returns only the phone numbers claimed to the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberListRequest | PhoneNumberListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPhoneNumbersV2Response],
            error_mapper=list_phone_numbers_v2_error_mapper,
            request_options=request_options,
        )

    def release_phone_number(
        self,
        phone_number_id: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ReleasePhoneNumberErrorBody]:
        """Releases a phone number previously claimed to an Connect Customer instance or traffic distribution group. You
        can call this API only in the Amazon Web Services Region where the number was claimed. To release phone numbers
        from a traffic distribution group, use the ReleasePhoneNumber API, not the Connect Customer admin website. After
        releasing a phone number, the phone number enters into a cooldown period for up to 180 days. It cannot be
        searched for or claimed again until the period has ended. If you accidentally release a phone number, contact
        Amazon Web Services Support. If you plan to claim and release numbers frequently, contact us for a service quota
        exception. Otherwise, it is possible you will be blocked from claiming and releasing any more numbers until up
        to 180 days past the oldest number released has expired. By default you can claim and release up to 200% of your
        maximum number of active phone numbers. If you claim and release phone numbers using the UI or API during a
        rolling 180 day cycle that exceeds 200% of your phone number service level quota, you will be blocked from
        claiming any more numbers until 180 days past the oldest number released has expired. For example

        Args:
            phone_number_id: A unique identifier for the phone number.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/phone-number/{PhoneNumberId}"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=release_phone_number_error_mapper,
            request_options=request_options,
        )

    def search_available_phone_numbers(
        self,
        *,
        body: PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchAvailablePhoneNumbersResponse, SearchAvailablePhoneNumbersErrorBody]:
        """Searches for available phone numbers that you can claim to your Connect Customer instance or traffic
        distribution group. If the provided TargetArn is a traffic distribution group, you can call this API in both
        Amazon Web Services Regions associated with the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/search-available"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchAvailablePhoneNumbersResponse],
            error_mapper=search_available_phone_numbers_error_mapper,
            request_options=request_options,
        )

    def update_phone_number(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberRequest | PhoneNumberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePhoneNumberResponse, UpdatePhoneNumberErrorBody]:
        """Updates your claimed phone number from its current Connect Customer instance or traffic distribution group to
        another Connect Customer instance or traffic distribution group in the same Amazon Web Services Region. After
        using this API, you must verify that the phone number is attached to the correct flow in the target instance or
        traffic distribution group. You need to do this because the API switches only the phone number to a new instance
        or traffic distribution group. It doesn't migrate the flow configuration of the phone number, too. You can call
        DescribePhoneNumber API to verify the status of a previous UpdatePhoneNumber operation.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/phone-number/{PhoneNumberId}"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberRequest | PhoneNumberRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePhoneNumberResponse],
            error_mapper=update_phone_number_error_mapper,
            request_options=request_options,
        )


class AsyncPhoneNumberWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def claim_phone_number(
        self,
        *,
        body: PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClaimPhoneNumberResponse, ClaimPhoneNumberErrorBody]:
        """Claims an available phone number to your Connect Customer instance or traffic distribution group. You can
        call this API only in the same Amazon Web Services Region where the Connect Customer instance or traffic
        distribution group was created. For more information about how to use this operation, see Claim a phone number
        in your country and Claim phone numbers to traffic distribution groups in the Connect Customer Administrator
        Guide. You can call the SearchAvailablePhoneNumbers API for available phone numbers that you can claim. Call the
        DescribePhoneNumber API to verify the status of a previous ClaimPhoneNumber operation. If you plan to claim and
        release numbers frequently, contact us for a service quota exception. Otherwise, it is possible you will be
        blocked from claiming and releasing any more numbers until up to 180 days past the oldest number released has
        expired. By default you can claim and release up to 200% of your maximum number of active phone numbers. If you
        claim and release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your
        phone number service level quota, you will be blocked from claiming any more numbers until 180 days past

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/claim"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ClaimPhoneNumberResponse],
            error_mapper=claim_phone_number_error_mapper,
            request_options=request_options,
        )

    async def describe_phone_number(
        self, phone_number_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePhoneNumberResponse, DescribePhoneNumberErrorBody]:
        """Gets details and status of a phone number that’s claimed to your Connect Customer instance or traffic
        distribution group. If the number is claimed to a traffic distribution group, and you are calling in the Amazon
        Web Services Region where the traffic distribution group was created, you can use either a phone number ARN or
        UUID value for the PhoneNumberId URI request parameter. However, if the number is claimed to a traffic
        distribution group and you are calling this API in the alternate Amazon Web Services Region associated with the
        traffic distribution group, you must provide a full phone number ARN. If a UUID is provided in this scenario,
        you receive a ResourceNotFoundException.

        Args:
            phone_number_id: A unique identifier for the phone number.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/phone-number/{PhoneNumberId}"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePhoneNumberResponse],
            error_mapper=describe_phone_number_error_mapper,
            request_options=request_options,
        )

    async def import_phone_number(
        self,
        *,
        body: PhoneNumberImportRequest | PhoneNumberImportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportPhoneNumberResponse, ImportPhoneNumberErrorBody]:
        """Imports a claimed phone number from an external service, such as Amazon Web Services End User Messaging, into
        an Connect Customer instance. You can call this API only in the same Amazon Web Services Region where the
        Connect Customer instance was created. Call the DescribePhoneNumber API to verify the status of a previous
        ImportPhoneNumber operation. If you plan to claim or import numbers and then release numbers frequently, contact
        us for a service quota exception. Otherwise, it is possible you will be blocked from claiming and releasing any
        more numbers until up to 180 days past the oldest number released has expired. By default you can claim or
        import and then release up to 200% of your maximum number of active phone numbers. If you claim or import and
        then release phone numbers using the UI or API during a rolling 180 day cycle that exceeds 200% of your phone
        number service level quota, you will be blocked from claiming or importing any more numbers until 180 days past
        the oldest number released has expired. For example, if you already have 99 claimed or imported numbers and a
        service level quota of 99 phone numbers, and in any 180 day period you release 99, claim 99, and then r

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/import"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberImportRequest | PhoneNumberImportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportPhoneNumberResponse],
            error_mapper=import_phone_number_error_mapper,
            request_options=request_options,
        )

    async def list_phone_numbers_v2(
        self,
        *,
        body: PhoneNumberListRequest | PhoneNumberListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPhoneNumbersV2Response, ListPhoneNumbersV2ErrorBody]:
        """Lists phone numbers claimed to your Connect Customer instance or traffic distribution group. If the provided
        TargetArn is a traffic distribution group, you can call this API in both Amazon Web Services Regions associated
        with traffic distribution group. For more information about phone numbers, see Set Up Phone Numbers for Your
        Contact Center in the Connect Customer Administrator Guide. When given an instance ARN, ListPhoneNumbersV2
        returns only the phone numbers claimed to the instance. When given a traffic distribution group ARN
        ListPhoneNumbersV2 returns only the phone numbers claimed to the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberListRequest | PhoneNumberListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPhoneNumbersV2Response],
            error_mapper=list_phone_numbers_v2_error_mapper,
            request_options=request_options,
        )

    async def release_phone_number(
        self,
        phone_number_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ReleasePhoneNumberErrorBody]:
        """Releases a phone number previously claimed to an Connect Customer instance or traffic distribution group. You
        can call this API only in the Amazon Web Services Region where the number was claimed. To release phone numbers
        from a traffic distribution group, use the ReleasePhoneNumber API, not the Connect Customer admin website. After
        releasing a phone number, the phone number enters into a cooldown period for up to 180 days. It cannot be
        searched for or claimed again until the period has ended. If you accidentally release a phone number, contact
        Amazon Web Services Support. If you plan to claim and release numbers frequently, contact us for a service quota
        exception. Otherwise, it is possible you will be blocked from claiming and releasing any more numbers until up
        to 180 days past the oldest number released has expired. By default you can claim and release up to 200% of your
        maximum number of active phone numbers. If you claim and release phone numbers using the UI or API during a
        rolling 180 day cycle that exceeds 200% of your phone number service level quota, you will be blocked from
        claiming any more numbers until 180 days past the oldest number released has expired. For example

        Args:
            phone_number_id: A unique identifier for the phone number.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/phone-number/{PhoneNumberId}"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=release_phone_number_error_mapper,
            request_options=request_options,
        )

    async def search_available_phone_numbers(
        self,
        *,
        body: PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchAvailablePhoneNumbersResponse, SearchAvailablePhoneNumbersErrorBody]:
        """Searches for available phone numbers that you can claim to your Connect Customer instance or traffic
        distribution group. If the provided TargetArn is a traffic distribution group, you can call this API in both
        Amazon Web Services Regions associated with the traffic distribution group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/phone-number/search-available"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchAvailablePhoneNumbersResponse],
            error_mapper=search_available_phone_numbers_error_mapper,
            request_options=request_options,
        )

    async def update_phone_number(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberRequest | PhoneNumberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePhoneNumberResponse, UpdatePhoneNumberErrorBody]:
        """Updates your claimed phone number from its current Connect Customer instance or traffic distribution group to
        another Connect Customer instance or traffic distribution group in the same Amazon Web Services Region. After
        using this API, you must verify that the phone number is attached to the correct flow in the target instance or
        traffic distribution group. You need to do this because the API switches only the phone number to a new instance
        or traffic distribution group. It doesn't migrate the flow configuration of the phone number, too. You can call
        DescribePhoneNumber API to verify the status of a previous UpdatePhoneNumber operation.

        Args:
            phone_number_id: A unique identifier for the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/phone-number/{PhoneNumberId}"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberRequest | PhoneNumberRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePhoneNumberResponse],
            error_mapper=update_phone_number_error_mapper,
            request_options=request_options,
        )
