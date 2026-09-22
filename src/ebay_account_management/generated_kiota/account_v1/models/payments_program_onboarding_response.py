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
    from .payments_program_onboarding_status import PaymentsProgramOnboardingStatus
    from .payments_program_onboarding_steps import PaymentsProgramOnboardingSteps

@dataclass
class PaymentsProgramOnboardingResponse(AdditionalDataHolder, Parsable):
    """
    Type used by the payments program onboarding response
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration value indicates the eligibility of payment onboarding for the registered site. | - **ELIGIBLE_TO_ONBOARD**: This enumeration value indicates that the seller can start or continue the onboarding process. When starting the onboarding process, the first step in the registration process is returned in the steps array with a <strong>status</strong> of <code>NOT_STARTED<code>. A link in the webUrl field opens a page for the seller to complete the first step. When the seller has completed all steps, the payments capability becomes available to the seller. - **NOT_ELIGIBLE**: This enumeration value indicates that the seller's marketplace supports eBay managed payments, but the seller is not yet eligible. Eligibility is determined by eBay daily. Check onboardingStatus regularly. - **PREBOARDED**: This enumeration value indicates that the seller has completed all the necessary onboarding steps for eBay managed payments. The seller must wait for eBay to activate eBay managed payments for their account. - **ONBOARDED**: This enumeration value indicates that the seller is fully onboarded and that eBay managed payments has been activated on the seller's account.
    onboarding_status: Optional[PaymentsProgramOnboardingStatus] = None
    # An array of the active process steps for payment onboarding and the status of each step. This array includes the step <strong>name</strong>, step <strong>status</strong>, and a <strong>webUrl</strong> to the <code>IN_PROGRESS</code> step. The step names are returned in sequential order. 
    steps: Optional[list[PaymentsProgramOnboardingSteps]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentsProgramOnboardingResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentsProgramOnboardingResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentsProgramOnboardingResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .payments_program_onboarding_status import PaymentsProgramOnboardingStatus
        from .payments_program_onboarding_steps import PaymentsProgramOnboardingSteps

        from .payments_program_onboarding_status import PaymentsProgramOnboardingStatus
        from .payments_program_onboarding_steps import PaymentsProgramOnboardingSteps

        fields: dict[str, Callable[[Any], None]] = {
            "onboardingStatus": lambda n : setattr(self, 'onboarding_status', n.get_enum_value(PaymentsProgramOnboardingStatus)),
            "steps": lambda n : setattr(self, 'steps', n.get_collection_of_object_values(PaymentsProgramOnboardingSteps)),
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
        writer.write_enum_value("onboardingStatus", self.onboarding_status)
        writer.write_collection_of_object_values("steps", self.steps)
        writer.write_additional_data_value(self.additional_data)
    

