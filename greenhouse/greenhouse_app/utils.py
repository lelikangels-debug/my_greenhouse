from django.db import models
from .models import Greenhouse, Crop, Fertilizer

def calculate_fertilizer_needs(crop_id):
    try:
        crop = Crop.objects.get(id=crop_id)
    except Crop.DoesNotExist:
        return {}
    greenhouses = Greenhouse.objects.filter(harvest__crop_id=crop_id).distinct()
    total_area = greenhouses.aggregate(total=models.Sum('area'))['total'] or 0
    if total_area == 0:
        return {}
    fertilizers = Fertilizer.objects.all()
    needs = {}
    for fert in fertilizers:
        kg_per_sqm = fert.rate_per_sqmeter / 1000.0
        total_kg = total_area * kg_per_sqm
        needs[fert.name] = round(total_kg, 2)
    return needs
