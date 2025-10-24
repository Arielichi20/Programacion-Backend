from django.db import models


class Equipo(models.Model):
	"""Modelo que representa un equipo tecnológico del inventario escolar."""

	class Categoria(models.TextChoices):
		PROYECTOR = "Proyector", "Proyector"
		NOTEBOOK = "Notebook", "Notebook"
		IMPRESORA = "Impresora", "Impresora"

	class Estado(models.TextChoices):
		OPERATIVO = "Operativo", "Operativo"
		EN_REPARACION = "En reparación", "En reparación"
		DADO_DE_BAJA = "Dado de baja", "Dado de baja"

	nombre = models.CharField(max_length=100)
	categoria = models.CharField(
		max_length=20,
		choices=Categoria.choices,
	)
	estado = models.CharField(
		max_length=20,
		choices=Estado.choices,
		default=Estado.OPERATIVO,
	)
	fecha_ingreso = models.DateField()
	ubicacion = models.CharField(max_length=100)

	def __str__(self) -> str:  # pragma: no cover - simple display
		return f"{self.nombre} ({self.categoria}) - {self.estado}"

