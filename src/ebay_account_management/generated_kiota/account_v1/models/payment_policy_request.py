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
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .category_type import CategoryType
    from .deposit import Deposit
    from .marketplace_id_enum import MarketplaceIdEnum
    from .payment_method import PaymentMethod
    from .time_duration import TimeDuration

@dataclass
class PaymentPolicyRequest(AdditionalDataHolder, Parsable):
    """
    This root container defines a seller's payment business policy for a specific marketplace and category group. This type is used when creating or updating a payment business policy.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to specify whether the payment business policy applies to motor vehicle listings, or if it applies to non-motor vehicle listings.
    category_types: Optional[list[CategoryType]] = None
    # This type is used to specify/indicate that an initial deposit is required for a motor vehicle listing.
    deposit: Optional[Deposit] = None
    # A seller-defined description of the payment business policy. This description is only for the seller's use, and is not exposed on any eBay pages.  <br><br><b>Max length</b>: 250
    description: Optional[str] = None
    # A type used to specify a period of time using a specified time-measurement unit. Payment, return, and fulfillment business policies all use this type to specify time windows.<br><br>Whenever a container that uses this type is used in a request, both of these fields are required. Similarly, whenever a container that uses this type is returned in a response, both of these fields are always returned.
    full_payment_due_in: Optional[TimeDuration] = None
    # This field should be included and set to <code>true</code> if the seller wants to require immediate payment from the buyer for: <ul><li>A fixed-price item</li><li>An auction item where the buyer is using the 'Buy it Now' option</li><li>A deposit for a motor vehicle listing</li></ul><br><b>Default:</b> False
    immediate_pay: Optional[bool] = None
    # This enumerated type contains a list of the standard codes that represent each of the eBay marketplaces. | - **EBAY_AT**: eBay Austria (ebay.at) - **EBAY_AU**: eBay Australia (ebay.com/au) - **EBAY_BE**: eBay Belgium (ebay.com/sch/Belgium) - **EBAY_CA**: eBay Canada (English) (ebay.ca) - **EBAY_CH**: eBay Switzerland (ebay.ch) - **EBAY_CN**: eBay China (ebay.com/sch/China) - **EBAY_CZ**: eBay Czech Republic (ebay.com/sch/Czech-Republic) - **EBAY_DE**: eBay Germany (ebay.de) - **EBAY_DK**: eBay Denmark (ebay.com/sch/Denmark) - **EBAY_ES**: eBay Spain (ebay.es) - **EBAY_FI**: eBay Finland (ebay.com/sch/Finland) - **EBAY_FR**: eBay France (ebay.fr) - **EBAY_GB**: eBay UK (ebay.co.uk) - **EBAY_GR**: eBay Greece (ebay.com/sch/Greece) - **EBAY_HK**: eBay Hong Kong (ebay.com.hk) - **EBAY_HU**: eBay Hungary (ebay.com/sch/Hungary) - **EBAY_ID**: eBay Indonesia (id.ebay.com) - **EBAY_IE**: eBay Ireland (ebay.ie) - **EBAY_IL**: eBay Israel (ebay.com/sch/Israel) - **EBAY_IN**: eBay India (ebay.in)<br><span class="tablenote"><strong>Note:</strong> eBay India is no longer a functioning eBay marketplace.</span> - **EBAY_IT**: eBay Italy (ebay.it) - **EBAY_JP**: eBay Japan (ebay.co.jp) - **EBAY_MY**: eBay Malaysia (ebay.com/my) - **EBAY_NL**: eBay Netherlands (ebay.nl) - **EBAY_NO**: eBay Norway (ebay.com/sch/Norway) - **EBAY_NZ**: eBay New Zealand (ebay.com/sch/New-Zealand) - **EBAY_PE**: eBay Peru (ebay.com/sch/Peru) - **EBAY_PH**: eBay Philippines (ebay.ph) - **EBAY_PL**: eBay Poland (ebay.pl) - **EBAY_PR**: eBay Puerto Rico (ebay.com/sch/Puerto-Rico) - **EBAY_PT**: eBay Portugal (ebay.com/sch/Portugal) - **EBAY_RU**: eBay Russia (ebay.com/sch/Russia) - **EBAY_SE**: eBay Sweden (ebay.com/sch/Sweden) - **EBAY_SG**: eBay Singapore (ebay.com/sg) - **EBAY_TH**: eBay Thailand (export.ebay.co.th) - **EBAY_TW**: eBay Taiwan (ebay.com/tw) - **EBAY_US**: eBay US (ebay.com) - **EBAY_VN**: eBay Vietnam (ebay.vn) - **EBAY_ZA**: eBay South Africa (ebay.com/sch/South-Africa) - **EBAY_HALF_US**: This enumeration value is no longer applicable as the Half.com site no longer exists. - **EBAY_MOTORS_US**: eBay Motors US (ebay.com/motors)
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # A seller-defined name for this payment business policy. Names must be unique for policies assigned to the same marketplace.<br><br><b>Max length:</b> 64
    name: Optional[str] = None
    # <p class="tablenote"><b>Note:</b> DO NOT USE THIS FIELD. Payment instructions are no longer supported by payment business policies.</p>A free-form string field that allows sellers to add detailed payment instructions to their listings.
    payment_instructions: Optional[str] = None
    # <p class="tablenote"><b>Note:</b> This field applies only when the seller needs to specify one or more offline payment methods. eBay now manages the electronic payment options available to buyers to pay for the item.</p>This array is used to specify one or more offline payment methods that will be accepted for payment that occurs off of eBay's platform.
    payment_methods: Optional[list[PaymentMethod]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentPolicyRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentPolicyRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentPolicyRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category_type import CategoryType
        from .deposit import Deposit
        from .marketplace_id_enum import MarketplaceIdEnum
        from .payment_method import PaymentMethod
        from .time_duration import TimeDuration

        from .category_type import CategoryType
        from .deposit import Deposit
        from .marketplace_id_enum import MarketplaceIdEnum
        from .payment_method import PaymentMethod
        from .time_duration import TimeDuration

        fields: dict[str, Callable[[Any], None]] = {
            "categoryTypes": lambda n : setattr(self, 'category_types', n.get_collection_of_object_values(CategoryType)),
            "deposit": lambda n : setattr(self, 'deposit', n.get_object_value(Deposit)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "fullPaymentDueIn": lambda n : setattr(self, 'full_payment_due_in', n.get_object_value(TimeDuration)),
            "immediatePay": lambda n : setattr(self, 'immediate_pay', n.get_bool_value()),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "paymentInstructions": lambda n : setattr(self, 'payment_instructions', n.get_str_value()),
            "paymentMethods": lambda n : setattr(self, 'payment_methods', n.get_collection_of_object_values(PaymentMethod)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("categoryTypes", self.category_types)
        writer.write_object_value("deposit", self.deposit)
        writer.write_str_value("description", self.description)
        writer.write_object_value("fullPaymentDueIn", self.full_payment_due_in)
        writer.write_bool_value("immediatePay", self.immediate_pay)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("paymentInstructions", self.payment_instructions)
        writer.write_collection_of_object_values("paymentMethods", self.payment_methods)
        writer.write_additional_data_value(self.additional_data)
    

