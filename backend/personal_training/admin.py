from django.contrib import admin
from .models import PersonalTrainingEnquiry

@admin.register(PersonalTrainingEnquiry)
class PersonalTrainingEnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('created_at',)
