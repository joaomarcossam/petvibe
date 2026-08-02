from dataclass import dataclass
from datetime import date

@dataclass
class VaccineRegistry:
	name: str
	applied_date: date
	next_dose: date

@dataclass
class Pet:
	name: str
	vaccine_reg