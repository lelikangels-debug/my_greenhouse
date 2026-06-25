from django.urls import path
from . import views

urlpatterns = [
    path('report/profit/', views.profit_report, name='profit_report'),
    path('report/crop_sales/', views.crop_sales_report, name='crop_sales_report'),
    path('report/salary/', views.salary_report, name='salary_report'),
    path('report/revenue_by_crop_month/', views.revenue_by_crop_month, name='revenue_by_crop_month'),
    path('report/costs_by_type_supplier/', views.costs_by_product_type_supplier, name='costs_by_type_supplier'),
    path('report/harvest_by_greenhouse_crop/', views.harvest_by_greenhouse_crop, name='harvest_by_greenhouse_crop'),
    path('report/harvest_by_employee_crop/', views.harvest_by_employee_crop, name='harvest_by_employee_crop'),
]
