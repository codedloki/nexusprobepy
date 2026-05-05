from enum import Enum,auto

class outputformat(Enum):
         JSON = "json"
         CSV = "csv"

         def __str__(self):
             return self.value
