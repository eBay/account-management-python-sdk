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
    from .payment_instrument_brand_enum import PaymentInstrumentBrandEnum
    from .payment_method_type_enum import PaymentMethodTypeEnum
    from .recipient_account_reference import RecipientAccountReference

@dataclass
class PaymentMethod(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>paymentMethods</b> container, which is used by the seller to specify one or more offline payment methods. <br><br> <span class="tablenote"><b>Note</b>: eBay now controls all electronic payment methods available for a marketplace, so a seller will no longer use this type to specify any electronic payment methods.</span>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # <span class="tablenote"><b>Note</b>: This array is no longer applicable and should not be used. eBay now controls all electronic payment methods available for a marketplace, and a seller never has to specify any electronic payment methods, including any credit card brands accepted. </span>
    brands: Optional[list[PaymentInstrumentBrandEnum]] = None
    # An enumeration type that defines the supported payment methods.<br><br> <span class="tablenote"><b>Note</b>: eBay manages all electronic payment methods that are available to buyers, so sellers only need to specify one or more offline payment methods for listings that support or require payment that occurs off of the eBay platform. All electronic payment method enum values are no longer applicable, and are marked as such. </span> | - **CASH_IN_PERSON**: This enumeration value indicates that the payment method will be cash, and the transaction will occur in-person. - **CASH_ON_DELIVERY**: This enumeration value indicates that the payment method will be cash, and the transaction will occur after the item is delivered to the buyer. - **CASH_ON_PICKUP**: This enumeration value indicates that the payment method will be cash, and the transaction will occur when the buyer picks up the item. - **CASHIER_CHECK**: This enumeration value indicates that the payment method will be a Cashier Check. - **CREDIT_CARD**: This payment method is no longer valid. - **ESCROW**: This enumeration value indicates that escrow was used as the payment method to pay for the order. This form of payment is used for high-value orders. - **INTEGRATED_MERCHANT_CREDIT_CARD**: This payment method is no longer valid. - **LOAN_CHECK**: This payment method is no longer valid. - **MONEY_ORDER**: This enumeration value indicates that the payment method will be by a Money Order. - **PAISA_PAY**: This payment method is no longer valid. - **PAISA_PAY_ESCROW**: This payment method is no longer valid. - **PAISA_PAY_ESCROW_EMI**: This payment method is no longer valid. - **PAYPAL**: This payment method is no longer valid. - **PERSONAL_CHECK**: This enumeration value indicates that the payment method will be a Personal check. - **OTHER**: This enumeration value indicates that the seller is offering an offline payment method not otherwise covered.
    payment_method_type: Optional[PaymentMethodTypeEnum] = None
    # <span class="tablenote"><b>Note</b>: This type is no longer applicable. eBay now controls all electronic payment methods available for a marketplace, and a seller never has to specify any electronic payment methods.</span>
    recipient_account_reference: Optional[RecipientAccountReference] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentMethod:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentMethod
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentMethod()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .payment_instrument_brand_enum import PaymentInstrumentBrandEnum
        from .payment_method_type_enum import PaymentMethodTypeEnum
        from .recipient_account_reference import RecipientAccountReference

        from .payment_instrument_brand_enum import PaymentInstrumentBrandEnum
        from .payment_method_type_enum import PaymentMethodTypeEnum
        from .recipient_account_reference import RecipientAccountReference

        fields: dict[str, Callable[[Any], None]] = {
            "brands": lambda n : setattr(self, 'brands', n.get_collection_of_enum_values(PaymentInstrumentBrandEnum)),
            "paymentMethodType": lambda n : setattr(self, 'payment_method_type', n.get_enum_value(PaymentMethodTypeEnum)),
            "recipientAccountReference": lambda n : setattr(self, 'recipient_account_reference', n.get_object_value(RecipientAccountReference)),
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
        writer.write_collection_of_enum_values("brands", self.brands)
        writer.write_enum_value("paymentMethodType", self.payment_method_type)
        writer.write_object_value("recipientAccountReference", self.recipient_account_reference)
        writer.write_additional_data_value(self.additional_data)
    

