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

from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.api_client_builder import enable_backing_store_for_serialization_writer_factory, register_default_deserializer, register_default_serializer
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.serialization import ParseNodeFactoryRegistry, SerializationWriterFactoryRegistry
from kiota_serialization_form.form_parse_node_factory import FormParseNodeFactory
from kiota_serialization_form.form_serialization_writer_factory import FormSerializationWriterFactory
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import JsonSerializationWriterFactory
from kiota_serialization_multipart.multipart_serialization_writer_factory import MultipartSerializationWriterFactory
from kiota_serialization_text.text_parse_node_factory import TextParseNodeFactory
from kiota_serialization_text.text_serialization_writer_factory import TextSerializationWriterFactory
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .advertising_eligibility.advertising_eligibility_request_builder import Advertising_eligibilityRequestBuilder
    from .bulk_create_or_replace_sales_tax.bulk_create_or_replace_sales_tax_request_builder import Bulk_create_or_replace_sales_taxRequestBuilder
    from .custom_policy.custom_policy_request_builder import Custom_policyRequestBuilder
    from .fulfillment_policy.fulfillment_policy_request_builder import Fulfillment_policyRequestBuilder
    from .kyc.kyc_request_builder import KycRequestBuilder
    from .payments_program.payments_program_request_builder import Payments_programRequestBuilder
    from .payment_policy.payment_policy_request_builder import Payment_policyRequestBuilder
    from .privilege.privilege_request_builder import PrivilegeRequestBuilder
    from .program.program_request_builder import ProgramRequestBuilder
    from .rate_table.rate_table_request_builder import Rate_tableRequestBuilder
    from .return_policy.return_policy_request_builder import Return_policyRequestBuilder
    from .sales_tax.sales_tax_request_builder import Sales_taxRequestBuilder
    from .subscription.subscription_request_builder import SubscriptionRequestBuilder

class AccountV1ApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new AccountV1ApiClient and sets the default values.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if request_adapter is None:
            raise TypeError("request_adapter cannot be null.")
        super().__init__(request_adapter, "{+baseurl}", None)
        register_default_serializer(JsonSerializationWriterFactory)
        register_default_serializer(TextSerializationWriterFactory)
        register_default_serializer(FormSerializationWriterFactory)
        register_default_serializer(MultipartSerializationWriterFactory)
        register_default_deserializer(JsonParseNodeFactory)
        register_default_deserializer(TextParseNodeFactory)
        register_default_deserializer(FormParseNodeFactory)
        if not self.request_adapter.base_url:
            self.request_adapter.base_url = "https://api.ebay.com{basePath}"
        self.path_parameters["base_url"] = self.request_adapter.base_url
    
    @property
    def advertising_eligibility(self) -> Advertising_eligibilityRequestBuilder:
        """
        The advertising_eligibility property
        """
        from .advertising_eligibility.advertising_eligibility_request_builder import Advertising_eligibilityRequestBuilder

        return Advertising_eligibilityRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_or_replace_sales_tax(self) -> Bulk_create_or_replace_sales_taxRequestBuilder:
        """
        The bulk_create_or_replace_sales_tax property
        """
        from .bulk_create_or_replace_sales_tax.bulk_create_or_replace_sales_tax_request_builder import Bulk_create_or_replace_sales_taxRequestBuilder

        return Bulk_create_or_replace_sales_taxRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def custom_policy(self) -> Custom_policyRequestBuilder:
        """
        The custom_policy property
        """
        from .custom_policy.custom_policy_request_builder import Custom_policyRequestBuilder

        return Custom_policyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def fulfillment_policy(self) -> Fulfillment_policyRequestBuilder:
        """
        The fulfillment_policy property
        """
        from .fulfillment_policy.fulfillment_policy_request_builder import Fulfillment_policyRequestBuilder

        return Fulfillment_policyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def kyc(self) -> KycRequestBuilder:
        """
        The kyc property
        """
        from .kyc.kyc_request_builder import KycRequestBuilder

        return KycRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def payment_policy(self) -> Payment_policyRequestBuilder:
        """
        The payment_policy property
        """
        from .payment_policy.payment_policy_request_builder import Payment_policyRequestBuilder

        return Payment_policyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def payments_program(self) -> Payments_programRequestBuilder:
        """
        The payments_program property
        """
        from .payments_program.payments_program_request_builder import Payments_programRequestBuilder

        return Payments_programRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def privilege(self) -> PrivilegeRequestBuilder:
        """
        The privilege property
        """
        from .privilege.privilege_request_builder import PrivilegeRequestBuilder

        return PrivilegeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def program(self) -> ProgramRequestBuilder:
        """
        The program property
        """
        from .program.program_request_builder import ProgramRequestBuilder

        return ProgramRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def rate_table(self) -> Rate_tableRequestBuilder:
        """
        The rate_table property
        """
        from .rate_table.rate_table_request_builder import Rate_tableRequestBuilder

        return Rate_tableRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def return_policy(self) -> Return_policyRequestBuilder:
        """
        The return_policy property
        """
        from .return_policy.return_policy_request_builder import Return_policyRequestBuilder

        return Return_policyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def sales_tax(self) -> Sales_taxRequestBuilder:
        """
        The sales_tax property
        """
        from .sales_tax.sales_tax_request_builder import Sales_taxRequestBuilder

        return Sales_taxRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def subscription(self) -> SubscriptionRequestBuilder:
        """
        The subscription property
        """
        from .subscription.subscription_request_builder import SubscriptionRequestBuilder

        return SubscriptionRequestBuilder(self.request_adapter, self.path_parameters)
    

