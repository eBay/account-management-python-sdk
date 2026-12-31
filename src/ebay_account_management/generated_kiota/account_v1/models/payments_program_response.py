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
    from .marketplace_id_enum import MarketplaceIdEnum
    from .payments_program_status import PaymentsProgramStatus
    from .payments_program_type import PaymentsProgramType

@dataclass
class PaymentsProgramResponse(AdditionalDataHolder, Parsable):
    """
    The response object containing the seller's status with regards to the specified payment program.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The ID of the eBay marketplace to which the payment program applies.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # This parameter specifies the payment program whose status is returned by the call.  <br><br>Currently the only supported payments program is <code>EBAY_PAYMENTS</code>.
    payments_program_type: Optional[PaymentsProgramType] = None
    # The enumeration value returned in this field indicates whether or not the seller's account is enabled for the payments program.
    status: Optional[PaymentsProgramStatus] = None
    # If returned as <code>true</code>, the seller was at one point opted-in to the associated payment program, but they later opted out of the program. A value of <code>false</code> indicates the seller never opted-in to the program or if they did opt-in to the program, they never opted-out of it.  <br><br>It's important to note that the setting of this field does not indicate the seller's current status regarding the payment program. It is possible for this field to return <code>true</code> while the <b>status</b> field returns <code>OPTED_IN</code>.
    was_previously_opted_in: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentsProgramResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentsProgramResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentsProgramResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .marketplace_id_enum import MarketplaceIdEnum
        from .payments_program_status import PaymentsProgramStatus
        from .payments_program_type import PaymentsProgramType

        from .marketplace_id_enum import MarketplaceIdEnum
        from .payments_program_status import PaymentsProgramStatus
        from .payments_program_type import PaymentsProgramType

        fields: dict[str, Callable[[Any], None]] = {
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "paymentsProgramType": lambda n : setattr(self, 'payments_program_type', n.get_enum_value(PaymentsProgramType)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(PaymentsProgramStatus)),
            "wasPreviouslyOptedIn": lambda n : setattr(self, 'was_previously_opted_in', n.get_bool_value()),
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
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_enum_value("paymentsProgramType", self.payments_program_type)
        writer.write_enum_value("status", self.status)
        writer.write_bool_value("wasPreviouslyOptedIn", self.was_previously_opted_in)
        writer.write_additional_data_value(self.additional_data)
    

