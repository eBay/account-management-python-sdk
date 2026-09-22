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

@dataclass
class OrderEarningsSummary(AdditionalDataHolder, Parsable):
    """
    The base response type for the <b>getOrderEarningsSummary</b> method, which includes aggregate order earnings, expenses, gross amount, and order count for orders created within the date range and included in the summary.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The aggregate amount of expenses for all orders included in the summary.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Expenses are always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b>) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    expenses: Optional[Amount] = None
    # The aggregate gross amount for all orders included in the order earnings summary. This amount equals the item subtotal plus shipping and handling, and any seller-collected taxes paid by the buyer, minus any seller-offered discount.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Gross amount is always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b>) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    gross_amount: Optional[Amount] = None
    # The total number of orders included in the summary.
    order_count: Optional[int] = None
    # The aggregate earnings amount for all orders included in the summary, which includes the amount of order earnings after deducting expenses and any refunds from the gross amount.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Order earnings are always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b>) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    order_earnings: Optional[Amount] = None
    # The aggregate amount of all refunds issued for the orders included in the summary.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Refunds include gross refunds, gross claims, and gross payment disputes.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Refunds are always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b>) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    refunds: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderEarningsSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderEarningsSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderEarningsSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "expenses": lambda n : setattr(self, 'expenses', n.get_object_value(Amount)),
            "grossAmount": lambda n : setattr(self, 'gross_amount', n.get_object_value(Amount)),
            "orderCount": lambda n : setattr(self, 'order_count', n.get_int_value()),
            "orderEarnings": lambda n : setattr(self, 'order_earnings', n.get_object_value(Amount)),
            "refunds": lambda n : setattr(self, 'refunds', n.get_object_value(Amount)),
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
        writer.write_object_value("expenses", self.expenses)
        writer.write_object_value("grossAmount", self.gross_amount)
        writer.write_int_value("orderCount", self.order_count)
        writer.write_object_value("orderEarnings", self.order_earnings)
        writer.write_object_value("refunds", self.refunds)
        writer.write_additional_data_value(self.additional_data)
    

