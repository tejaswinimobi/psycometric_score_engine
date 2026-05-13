from pydantic import BaseModel
from typing import Dict


class AssessmentRequest(BaseModel):

    set_name: str

    user_responses: Dict[str, str]


    