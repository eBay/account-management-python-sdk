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
    from .billing_activity.billing_activity_request_builder import Billing_activityRequestBuilder
    from .order_earnings.order_earnings_request_builder import Order_earningsRequestBuilder
    from .order_earnings_summary.order_earnings_summary_request_builder import Order_earnings_summaryRequestBuilder
    from .payout.payout_request_builder import PayoutRequestBuilder
    from .payout_summary.payout_summary_request_builder import Payout_summaryRequestBuilder
    from .seller_funds_summary.seller_funds_summary_request_builder import Seller_funds_summaryRequestBuilder
    from .transaction.transaction_request_builder import TransactionRequestBuilder
    from .transaction_summary.transaction_summary_request_builder import Transaction_summaryRequestBuilder
    from .transfer.transfer_request_builder import TransferRequestBuilder

class FinancesApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new FinancesApiClient and sets the default values.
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
            self.request_adapter.base_url = "https://apiz.ebay.com{basePath}"
        self.path_parameters["base_url"] = self.request_adapter.base_url
    
    @property
    def billing_activity(self) -> Billing_activityRequestBuilder:
        """
        The billing_activity property
        """
        from .billing_activity.billing_activity_request_builder import Billing_activityRequestBuilder

        return Billing_activityRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def order_earnings(self) -> Order_earningsRequestBuilder:
        """
        The order_earnings property
        """
        from .order_earnings.order_earnings_request_builder import Order_earningsRequestBuilder

        return Order_earningsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def order_earnings_summary(self) -> Order_earnings_summaryRequestBuilder:
        """
        The order_earnings_summary property
        """
        from .order_earnings_summary.order_earnings_summary_request_builder import Order_earnings_summaryRequestBuilder

        return Order_earnings_summaryRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def payout(self) -> PayoutRequestBuilder:
        """
        The payout property
        """
        from .payout.payout_request_builder import PayoutRequestBuilder

        return PayoutRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def payout_summary(self) -> Payout_summaryRequestBuilder:
        """
        The payout_summary property
        """
        from .payout_summary.payout_summary_request_builder import Payout_summaryRequestBuilder

        return Payout_summaryRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def seller_funds_summary(self) -> Seller_funds_summaryRequestBuilder:
        """
        The seller_funds_summary property
        """
        from .seller_funds_summary.seller_funds_summary_request_builder import Seller_funds_summaryRequestBuilder

        return Seller_funds_summaryRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def transaction(self) -> TransactionRequestBuilder:
        """
        The transaction property
        """
        from .transaction.transaction_request_builder import TransactionRequestBuilder

        return TransactionRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def transaction_summary(self) -> Transaction_summaryRequestBuilder:
        """
        The transaction_summary property
        """
        from .transaction_summary.transaction_summary_request_builder import Transaction_summaryRequestBuilder

        return Transaction_summaryRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def transfer(self) -> TransferRequestBuilder:
        """
        The transfer property
        """
        from .transfer.transfer_request_builder import TransferRequestBuilder

        return TransferRequestBuilder(self.request_adapter, self.path_parameters)
    

