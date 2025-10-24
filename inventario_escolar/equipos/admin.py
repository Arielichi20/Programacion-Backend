from django.contrib import admin
from .models import Equipo


@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
	list_display = (
		"id",
		"nombre",
		"categoria",
		"estado",
		"fecha_ingreso",
		"ubicacion",
	)
	search_fields = ("nombre", "ubicacion")
	list_filter = ("categoria", "estado")

