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
    from .advertising_program_enum import AdvertisingProgramEnum
    from .seller_eligibility_enum import SellerEligibilityEnum
    from .seller_ineligible_reason_enum import SellerIneligibleReasonEnum

@dataclass
class SellerEligibilityResponse(AdditionalDataHolder, Parsable):
    """
    A type that is used to provide the seller's eligibility status for an eBay advertising program.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An enumerated type that defines the eBay advertising program for which a seller may be eligible. | - **PROMOTED_LISTINGS_STANDARD**: This value indicates that the eBay advertising program is Promoted Listings general campaign strategy (formerly Promoted Listings Standard (PLS)). - **PROMOTED_LISTINGS_ADVANCED**: This value indicates that the eBay advertising program is Promoted listings priority campaign strategy (formerly Promoted Listings Advanced (PLA)). - **OFFSITE_ADS**: This value indicates that the eBay advertising program is Promoted Listings Promoted Offsite (formerly Offsite Ads).
    program_type: Optional[AdvertisingProgramEnum] = None
    # This enumerated type defines the reason why a seller is ineligible for an eBay advertising program. | - **NOT_ENOUGH_ACTIVITY**: This value indicates that the seller is ineligible for the eBay advertising program due to lack of activity.<br><br>New accounts take a few weeks to become eligible for eBay Promoted Listings. If the seller account is in good standing (Above Standard or Top Rated), the account should become eligible within a few weeks. - **NOT_IN_GOOD_STANDING**: This value indicates that the seller is ineligible for the eBay advertising program because their account is not currently in good standing.<br><br>Below Standard sellers cannot use eBay advertising programs to create new campaigns or edit their existing campaigns. Existing campaigns will be paused by the system. - **RESTRICTED**: This value indicates that the seller is currently restricted from using the corresponding eBay advertising program.
    reason: Optional[SellerIneligibleReasonEnum] = None
    # This enumerated type defines the seller eligibility status for a specified eBay advertising program. | - **ELIGIBLE**: This value indicates that the seller is eligible for the specified eBay advertising program. - **INELIGIBLE**: This value indicates that the seller is ineligible for the specified eBay advertising program.
    status: Optional[SellerEligibilityEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SellerEligibilityResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SellerEligibilityResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SellerEligibilityResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .advertising_program_enum import AdvertisingProgramEnum
        from .seller_eligibility_enum import SellerEligibilityEnum
        from .seller_ineligible_reason_enum import SellerIneligibleReasonEnum

        from .advertising_program_enum import AdvertisingProgramEnum
        from .seller_eligibility_enum import SellerEligibilityEnum
        from .seller_ineligible_reason_enum import SellerIneligibleReasonEnum

        fields: dict[str, Callable[[Any], None]] = {
            "programType": lambda n : setattr(self, 'program_type', n.get_enum_value(AdvertisingProgramEnum)),
            "reason": lambda n : setattr(self, 'reason', n.get_enum_value(SellerIneligibleReasonEnum)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(SellerEligibilityEnum)),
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
        writer.write_enum_value("programType", self.program_type)
        writer.write_enum_value("reason", self.reason)
        writer.write_enum_value("status", self.status)
        writer.write_additional_data_value(self.additional_data)
    

