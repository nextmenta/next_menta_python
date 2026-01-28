from django.contrib import admin
from .models import Industry, ServiceOffering

class ServiceOfferingInline(admin.TabularInline):
    model = ServiceOffering
    extra = 1

@admin.register(Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'updated_at')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ServiceOfferingInline]
    search_fields = ('name', 'description')

@admin.register(ServiceOffering)
class ServiceOfferingAdmin(admin.ModelAdmin):
    list_display = ('title', 'industry', 'order')
    list_filter = ('industry',)
    search_fields = ('title', 'description')
