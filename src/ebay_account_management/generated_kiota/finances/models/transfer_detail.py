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
    from .balance_adjustment import BalanceAdjustment
    from .charge import Charge

@dataclass
class TransferDetail(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>transferDetail</b> container, which provides more details about the transfer and the charge(s) associated with the transfer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the seller payout balance that will be applied toward the charges outlined in the <b>charges</b> array.
    balance_adjustment: Optional[BalanceAdjustment] = None
    # This container is an array of one or more charges related to the transfer. Charges can be related to an order cancellation, order return, case, payment dispute, etc.
    charges: Optional[list[Charge]] = None
    # This container shows the total amount that the seller owes for all of the charges outlined in the <b>charges</b> array.
    total_charge_net_amount: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TransferDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TransferDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TransferDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .balance_adjustment import BalanceAdjustment
        from .charge import Charge

        from .amount import Amount
        from .balance_adjustment import BalanceAdjustment
        from .charge import Charge

        fields: dict[str, Callable[[Any], None]] = {
            "balanceAdjustment": lambda n : setattr(self, 'balance_adjustment', n.get_object_value(BalanceAdjustment)),
            "charges": lambda n : setattr(self, 'charges', n.get_collection_of_object_values(Charge)),
            "totalChargeNetAmount": lambda n : setattr(self, 'total_charge_net_amount', n.get_object_value(Amount)),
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
        writer.write_object_value("balanceAdjustment", self.balance_adjustment)
        writer.write_collection_of_object_values("charges", self.charges)
        writer.write_object_value("totalChargeNetAmount", self.total_charge_net_amount)
        writer.write_additional_data_value(self.additional_data)
    

