from django.db import models

class VaccineRegistry(models.Model):
	name = models.Charfield(max_lenght=128)
	applied_date = models.Datefield()
	next_dose = models.Datefield()

class Pet(models.Model):
	name = models.Charfield(max_lenght=128)
