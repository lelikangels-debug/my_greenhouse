from django.contrib import admin
from .models import Employee, Greenhouse, Crop, Seed, Fertilizer, Insecticide, Contractor, Purchase, Sale, Harvest

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'hire_date', 'salary')
    search_fields = ('full_name',)

@admin.register(Greenhouse)
class GreenhouseAdmin(admin.ModelAdmin):
    list_display = ('number', 'area', 'cover_type', 'climate_zone')

@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('name', 'variety', 'vegetation_days', 'optimal_temp')

admin.site.register(Seed)
admin.site.register(Fertilizer)
admin.site.register(Insecticide)
admin.site.register(Contractor)
admin.site.register(Purchase)
admin.site.register(Sale)
admin.site.register(Harvest)
