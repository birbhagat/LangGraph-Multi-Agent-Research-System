from pydantic import BaseModel,Field

from typing import List

#creating our Object Analyst
class Analyst(BaseModel):
    affiliation: str = Field(description="Primary affiliation of the analyst.")
    name: str =Field(description="Name of the analyst")
    role: str=Field(description="Role of the analyst in the context of the topic")
    description: str =Field(description="Description of the analyst focus,concerns, and motives")

    @property
    def personal(self) -> str:
        return f"Name: {self.name}\nRole: {self.role}\nAffiliation: {self.affiliation}\nDescription: {self.description}"

class Perspectives(BaseModel):
    analysts : List[Analyst]=Field(description="Comprehensive list of analyst with their roles and affiliations")

class SearchQuery(BaseModel):
    search_query :str=Field(description='Search_query for the retreival')