# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Typed Account V1 REST wrapper.

One method per operationId, delegating to the generated Kiota
`AccountV1ApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.account_management_configuration import (
    AccountManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.account_v1.account_v1_api_client import AccountV1ApiClient
from ...generated_kiota.account_v1.advertising_eligibility.advertising_eligibility_request_builder import (
    Advertising_eligibilityRequestBuilder,
)
from ...generated_kiota.account_v1.custom_policy.empty_path_segment_request_builder import (
    EmptyPathSegmentRequestBuilder,
)
from ...generated_kiota.account_v1.fulfillment_policy.fulfillment_policy_request_builder import (
    Fulfillment_policyRequestBuilder,
)
from ...generated_kiota.account_v1.fulfillment_policy.get_by_policy_name.get_by_policy_name_request_builder import (
    Get_by_policy_nameRequestBuilder as Get_by_policy_nameRequestBuilderGetByPolicyNameRequestBuilder,
)
from ...generated_kiota.account_v1.payment_policy.get_by_policy_name.get_by_policy_name_request_builder import (
    Get_by_policy_nameRequestBuilder as Get_by_policy_nameRequestBuilderGetByPolicyNameRequestBuilder2,
)
from ...generated_kiota.account_v1.payment_policy.payment_policy_request_builder import (
    Payment_policyRequestBuilder,
)
from ...generated_kiota.account_v1.rate_table.rate_table_request_builder import (
    Rate_tableRequestBuilder,
)
from ...generated_kiota.account_v1.return_policy.get_by_policy_name.get_by_policy_name_request_builder import (
    Get_by_policy_nameRequestBuilder as Get_by_policy_nameRequestBuilderGetByPolicyNameRequestBuilder3,
)
from ...generated_kiota.account_v1.return_policy.return_policy_request_builder import (
    Return_policyRequestBuilder,
)
from ...generated_kiota.account_v1.sales_tax.sales_tax_request_builder import (
    Sales_taxRequestBuilder,
)
from ...generated_kiota.account_v1.subscription.subscription_request_builder import (
    SubscriptionRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.account_v1.models.bulk_sales_tax_input import (
        BulkSalesTaxInput,
    )
    from ...generated_kiota.account_v1.models.custom_policy import CustomPolicy
    from ...generated_kiota.account_v1.models.custom_policy_create_request import (
        CustomPolicyCreateRequest,
    )
    from ...generated_kiota.account_v1.models.custom_policy_request import (
        CustomPolicyRequest,
    )
    from ...generated_kiota.account_v1.models.custom_policy_response import (
        CustomPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.fulfillment_policy import (
        FulfillmentPolicy,
    )
    from ...generated_kiota.account_v1.models.fulfillment_policy_request import (
        FulfillmentPolicyRequest,
    )
    from ...generated_kiota.account_v1.models.fulfillment_policy_response import (
        FulfillmentPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.kyc_response import KycResponse
    from ...generated_kiota.account_v1.models.payment_policy import PaymentPolicy
    from ...generated_kiota.account_v1.models.payment_policy_request import (
        PaymentPolicyRequest,
    )
    from ...generated_kiota.account_v1.models.payment_policy_response import (
        PaymentPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.payments_program_onboarding_response import (
        PaymentsProgramOnboardingResponse,
    )
    from ...generated_kiota.account_v1.models.payments_program_response import (
        PaymentsProgramResponse,
    )
    from ...generated_kiota.account_v1.models.program import Program
    from ...generated_kiota.account_v1.models.programs import Programs
    from ...generated_kiota.account_v1.models.rate_table_response import (
        RateTableResponse,
    )
    from ...generated_kiota.account_v1.models.return_policy import ReturnPolicy
    from ...generated_kiota.account_v1.models.return_policy_request import (
        ReturnPolicyRequest,
    )
    from ...generated_kiota.account_v1.models.return_policy_response import (
        ReturnPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.sales_tax import SalesTax
    from ...generated_kiota.account_v1.models.sales_tax_base import SalesTaxBase
    from ...generated_kiota.account_v1.models.sales_taxes import SalesTaxes
    from ...generated_kiota.account_v1.models.seller_eligibility_multi_program_response import (
        SellerEligibilityMultiProgramResponse,
    )
    from ...generated_kiota.account_v1.models.selling_privileges import (
        SellingPrivileges,
    )
    from ...generated_kiota.account_v1.models.set_fulfillment_policy_response import (
        SetFulfillmentPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.set_payment_policy_response import (
        SetPaymentPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.set_return_policy_response import (
        SetReturnPolicyResponse,
    )
    from ...generated_kiota.account_v1.models.subscription_response import (
        SubscriptionResponse,
    )
    from ...generated_kiota.account_v1.models.updated_sales_tax_response import (
        UpdatedSalesTaxResponse,
    )

class AccountV1Client(KiotaRestClient):
    def __init__(self, kiota: AccountV1ApiClient, config: AccountManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_custom_policies(
        self,
        *,
        policy_types: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CustomPolicyResponse"]:
        query_parameters = EmptyPathSegmentRequestBuilder.EmptyPathSegmentRequestBuilderGetQueryParameters(policy_types=policy_types)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.custom_policy.empty_path_segment.get(request_configuration=config),
        )

    async def create_custom_policy(
        self,
        body: "CustomPolicyCreateRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.custom_policy.empty_path_segment.post(body, request_configuration=config),
        )
        return None

    async def get_custom_policy(
        self,
        custom_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CustomPolicy"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.custom_policy.by_custom_policy_id(custom_policy_id).get(request_configuration=config),
        )

    async def update_custom_policy(
        self,
        custom_policy_id: str,
        body: "CustomPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.custom_policy.by_custom_policy_id(custom_policy_id).put(body, request_configuration=config),
        )
        return None

    async def create_fulfillment_policy(
        self,
        body: "FulfillmentPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SetFulfillmentPolicyResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.fulfillment_policy.empty_path_segment.post(body, request_configuration=config),
        )

    async def get_fulfillment_policy(
        self,
        fulfillment_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["FulfillmentPolicy"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.fulfillment_policy.by_fulfillment_policy_id(fulfillment_policy_id).get(request_configuration=config),
        )

    async def update_fulfillment_policy(
        self,
        fulfillment_policy_id: str,
        body: "FulfillmentPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SetFulfillmentPolicyResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.fulfillment_policy.by_fulfillment_policy_id(fulfillment_policy_id).put(body, request_configuration=config),
        )

    async def delete_fulfillment_policy(
        self,
        fulfillment_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.fulfillment_policy.by_fulfillment_policy_id(fulfillment_policy_id).delete(request_configuration=config),
        )
        return None

    async def get_fulfillment_policies(
        self,
        *,
        marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["FulfillmentPolicyResponse"]:
        query_parameters = Fulfillment_policyRequestBuilder.Fulfillment_policyRequestBuilderGetQueryParameters(marketplace_id=marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.fulfillment_policy.get(request_configuration=config),
        )

    async def get_fulfillment_policy_by_name(
        self,
        *,
        marketplace_id: Optional[str] = None,
        name: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["FulfillmentPolicy"]:
        query_parameters = Get_by_policy_nameRequestBuilderGetByPolicyNameRequestBuilder.Get_by_policy_nameRequestBuilderGetQueryParameters(marketplace_id=marketplace_id, name=name)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.fulfillment_policy.get_by_policy_name.get(request_configuration=config),
        )

    async def get_payment_policies(
        self,
        *,
        marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentPolicyResponse"]:
        query_parameters = Payment_policyRequestBuilder.Payment_policyRequestBuilderGetQueryParameters(marketplace_id=marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_policy.get(request_configuration=config),
        )

    async def create_payment_policy(
        self,
        body: "PaymentPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SetPaymentPolicyResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_policy.post(body, request_configuration=config),
        )

    async def get_payment_policy(
        self,
        payment_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentPolicy"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_policy.by_payment_policy_id(payment_policy_id).get(request_configuration=config),
        )

    async def update_payment_policy(
        self,
        payment_policy_id: str,
        body: "PaymentPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SetPaymentPolicyResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_policy.by_payment_policy_id(payment_policy_id).put(body, request_configuration=config),
        )

    async def delete_payment_policy(
        self,
        payment_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.payment_policy.by_payment_policy_id(payment_policy_id).delete(request_configuration=config),
        )
        return None

    async def get_payment_policy_by_name(
        self,
        *,
        marketplace_id: Optional[str] = None,
        name: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentPolicy"]:
        query_parameters = Get_by_policy_nameRequestBuilderGetByPolicyNameRequestBuilder2.Get_by_policy_nameRequestBuilderGetQueryParameters(marketplace_id=marketplace_id, name=name)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_policy.get_by_policy_name.get(request_configuration=config),
        )

    async def get_payments_program(
        self,
        marketplace_id: str,
        payments_program_type: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentsProgramResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payments_program.by_marketplace_id(marketplace_id).by_payments_program_type(payments_program_type).get(request_configuration=config),
        )

    async def get_payments_program_onboarding(
        self,
        marketplace_id: str,
        payments_program_type: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentsProgramOnboardingResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payments_program.by_marketplace_id(marketplace_id).by_payments_program_type(payments_program_type).onboarding.get(request_configuration=config),
        )

    async def get_privileges(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SellingPrivileges"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.privilege.get(request_configuration=config),
        )

    async def get_opted_in_programs(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Programs"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.program.get_opted_in_programs.get(request_configuration=config),
        )

    async def opt_in_to_program(
        self,
        body: "Program",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.program.opt_in.post(body, request_configuration=config),
        )
        return None

    async def opt_out_of_program(
        self,
        body: "Program",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.program.opt_out.post(body, request_configuration=config),
        )
        return None

    async def get_rate_tables(
        self,
        *,
        country_code: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["RateTableResponse"]:
        query_parameters = Rate_tableRequestBuilder.Rate_tableRequestBuilderGetQueryParameters(country_code=country_code)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.rate_table.get(request_configuration=config),
        )

    async def get_return_policies(
        self,
        *,
        marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReturnPolicyResponse"]:
        query_parameters = Return_policyRequestBuilder.Return_policyRequestBuilderGetQueryParameters(marketplace_id=marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.return_policy.get(request_configuration=config),
        )

    async def create_return_policy(
        self,
        body: "ReturnPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SetReturnPolicyResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.return_policy.post(body, request_configuration=config),
        )

    async def get_return_policy(
        self,
        return_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReturnPolicy"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.return_policy.by_return_policy_id(return_policy_id).get(request_configuration=config),
        )

    async def update_return_policy(
        self,
        return_policy_id: str,
        body: "ReturnPolicyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SetReturnPolicyResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.return_policy.by_return_policy_id(return_policy_id).put(body, request_configuration=config),
        )

    async def delete_return_policy(
        self,
        return_policy_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.return_policy.by_return_policy_id(return_policy_id).delete(request_configuration=config),
        )
        return None

    async def get_return_policy_by_name(
        self,
        *,
        marketplace_id: Optional[str] = None,
        name: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReturnPolicy"]:
        query_parameters = Get_by_policy_nameRequestBuilderGetByPolicyNameRequestBuilder3.Get_by_policy_nameRequestBuilderGetQueryParameters(marketplace_id=marketplace_id, name=name)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.return_policy.get_by_policy_name.get(request_configuration=config),
        )

    async def bulk_create_or_replace_sales_tax(
        self,
        body: "BulkSalesTaxInput",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UpdatedSalesTaxResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_create_or_replace_sales_tax.post(body, request_configuration=config),
        )

    async def get_sales_tax(
        self,
        country_code: str,
        jurisdiction_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SalesTax"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.sales_tax.by_country_code(country_code).by_jurisdiction_id(jurisdiction_id).get(request_configuration=config),
        )

    async def create_or_replace_sales_tax(
        self,
        country_code: str,
        jurisdiction_id: str,
        body: "SalesTaxBase",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.sales_tax.by_country_code(country_code).by_jurisdiction_id(jurisdiction_id).put(body, request_configuration=config),
        )
        return None

    async def delete_sales_tax(
        self,
        country_code: str,
        jurisdiction_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.sales_tax.by_country_code(country_code).by_jurisdiction_id(jurisdiction_id).delete(request_configuration=config),
        )
        return None

    async def get_sales_taxes(
        self,
        *,
        country_code: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SalesTaxes"]:
        query_parameters = Sales_taxRequestBuilder.Sales_taxRequestBuilderGetQueryParameters(country_code=country_code)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.sales_tax.get(request_configuration=config),
        )

    async def get_subscription(
        self,
        *,
        limit: Optional[str] = None,
        continuation_token: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SubscriptionResponse"]:
        query_parameters = SubscriptionRequestBuilder.SubscriptionRequestBuilderGetQueryParameters(limit=limit, continuation_token=continuation_token)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.subscription.get(request_configuration=config),
        )

    async def get_kyc(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["KycResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.kyc.get(request_configuration=config),
        )

    async def get_advertising_eligibility(
        self,
        *,
        program_types: Optional[str] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SellerEligibilityMultiProgramResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Advertising_eligibilityRequestBuilder.Advertising_eligibilityRequestBuilderGetQueryParameters(program_types=program_types)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.advertising_eligibility.get(request_configuration=config),
        )

