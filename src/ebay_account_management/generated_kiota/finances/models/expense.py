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
    from .amount import Amount
    from .currency_code_enum import CurrencyCodeEnum
    from .order_earning_fee import OrderEarningFee

@dataclass
class Expense(AdditionalDataHolder, Parsable):
    """
    This type defines provides the total expenses associated with an order. Expenses represent cost components that reduce the seller's gross earnings and may include deductions such as marketplace fees, eBay shipping labels, and donations, applied during order processing.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field shows the three-letter currency code that represents the currency used for all of the order expenses.
    currency: Optional[CurrencyCodeEnum] = None
    # This array shows the amount(s) of one or more donations that are submitted to eBay charity organizations for one or more orders. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Donations are always tied to specific items. When an item is listed with a charity contribution (for example, 10%), the donation is calculated per item at the time of sale. Order earnings factor in only the items within the order that are eligible for donation.</span></p>
    donations: Optional[list[OrderEarningFee]] = None
    # This array shows the type and amount(s) of marketplace fees that were charged against one or more orders.
    marketplace_fees: Optional[list[OrderEarningFee]] = None
    # This container shows the total amount paid by the seller for eBay shipping labels for one or more orders.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Charges and credits for shipping labels purchased with non-eBay payment methods (for example, PayPal) are excluded from the order earnings calculation.</span></p>
    shipping_labels: Optional[Amount] = None
    # This field shows the total expenses including charges and credits associated for one or more orders based on the order creation time period chosen.
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Expense:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Expense
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Expense()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .currency_code_enum import CurrencyCodeEnum
        from .order_earning_fee import OrderEarningFee

        from .amount import Amount
        from .currency_code_enum import CurrencyCodeEnum
        from .order_earning_fee import OrderEarningFee

        fields: dict[str, Callable[[Any], None]] = {
            "currency": lambda n : setattr(self, 'currency', n.get_enum_value(CurrencyCodeEnum)),
            "donations": lambda n : setattr(self, 'donations', n.get_collection_of_object_values(OrderEarningFee)),
            "marketplaceFees": lambda n : setattr(self, 'marketplace_fees', n.get_collection_of_object_values(OrderEarningFee)),
            "shippingLabels": lambda n : setattr(self, 'shipping_labels', n.get_object_value(Amount)),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_enum_value("currency", self.currency)
        writer.write_collection_of_object_values("donations", self.donations)
        writer.write_collection_of_object_values("marketplaceFees", self.marketplace_fees)
        writer.write_object_value("shippingLabels", self.shipping_labels)
        writer.write_str_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

