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
    from .error_detail_v3 import ErrorDetailV3
    from .marketplace_id_enum import MarketplaceIdEnum
    from .payment_method import PaymentMethod
    from .time_duration import TimeDuration

@dataclass
class SetPaymentPolicyResponse(AdditionalDataHolder, Parsable):
    """
    Complex type that that gets populated with a response containing a payment policy.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container indicates whether the payment business policy applies to motor vehicle listings, or if it applies to non-motor vehicle listings.
    category_types: Optional[list[CategoryType]] = None
    # This container is only returned if the seller just created or updated a motor vehicles payment business policy and requires buyers to pay an initial deposit after they commit to buying a motor vehicle.
    deposit: Optional[Deposit] = None
    # A seller-defined description of the payment business policy. This description is only for the seller's use, and is not exposed on any eBay pages. This field is returned if set for the policy. <br><br><b>Max length</b>: 250
    description: Optional[str] = None
    # The number of days (after the buyer commits to buy) that a buyer has to pay the remaining balance of a motor vehicle transaction. Sellers can set this value to 3, 7, 10, or 14 days.<p class="tablenote"><b>Note:</b> This value is always returned if <b>categoryTypes</b> is set to <code>MOTORS_VEHICLES</code>.</p> 
    full_payment_due_in: Optional[TimeDuration] = None
    # The value returned in this field will reflect the value set by the seller in the <b>immediatePay</b> request field. A value of <code>true</code> indicates that immediate payment is required from the buyer for: <ul><li>A fixed-price item</li><li>An auction item where the buyer is using the 'Buy it Now' option</li><li>A deposit for a motor vehicle listing</li></ul>It is possible for the seller to set this field as <code>true</code> in the payment business policy, but it will not apply in some scenarios. For example, immediate payment is not applicable for auction listings that have a winning bidder, for buyer purchases that involve the Best Offer feature, or for transactions that happen offline between the buyer and seller.
    immediate_pay: Optional[bool] = None
    # The ID of the eBay marketplace to which this payment business policy applies.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # A seller-defined name for this payment business policy. Names must be unique for policies assigned to the same marketplace.<br><br><b>Max length:</b> 64
    name: Optional[str] = None
    # <p class="tablenote"><b>Note:</b> NO LONGER SUPPORTED. Although this field may be returned for some older payment business policies, payment instructions are no longer supported by payment business policies. If this field is returned, it can be ignored and these payment instructions will not appear in any listings that use the corresponding business policy.</p>A free-form string field that allows sellers to add detailed payment instructions to their listings.
    payment_instructions: Optional[str] = None
    # This array shows the available payment methods that the seller has set for the payment business policy.<br><br>Sellers do not have to specify any electronic payment methods for listings, so this array will often be returned empty unless the payment business policy is intended for motor vehicle listings or other items in categories where offline payments are required or supported.
    payment_methods: Optional[list[PaymentMethod]] = None
    # A unique eBay-assigned ID for a payment business policy. This ID is generated when the policy is created.
    payment_policy_id: Optional[str] = None
    # An array of one or more errors or warnings that were generated during the processing of the request. If there were no issues with the request, this array will return empty.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SetPaymentPolicyResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SetPaymentPolicyResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SetPaymentPolicyResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category_type import CategoryType
        from .deposit import Deposit
        from .error_detail_v3 import ErrorDetailV3
        from .marketplace_id_enum import MarketplaceIdEnum
        from .payment_method import PaymentMethod
        from .time_duration import TimeDuration

        from .category_type import CategoryType
        from .deposit import Deposit
        from .error_detail_v3 import ErrorDetailV3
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
            "paymentPolicyId": lambda n : setattr(self, 'payment_policy_id', n.get_str_value()),
            "warnings": lambda n : setattr(self, 'warnings', n.get_collection_of_object_values(ErrorDetailV3)),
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
        writer.write_str_value("paymentPolicyId", self.payment_policy_id)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

