from typing import ClassVar, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import date



class To_DO_List(BaseModel):
   count:ClassVar[int] = 0

   model_config = ConfigDict(validate_assignment=True)

   id:str = Field(default_factory=lambda:f"{To_DO_List.count:03d}")
   title:str
   description:str
   date_created:date = Field(default_factory=lambda:date.today())
   due_date:date|str
   status:Literal['draft', 'pending', 'completed'] = 'draft'



   def model_post_init(self, context) -> None:
      To_DO_List.count +=1

   @field_validator('id')
   @classmethod
   def strip_id(cls, value):
      value.strip()
      return value




class To_Storage(BaseModel):
   tasks:list[To_DO_List] = Field(default_factory=list)
