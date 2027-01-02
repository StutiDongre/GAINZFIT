from django.contrib import admin
from .models import Member, MembershipEnquiry

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'joined_at')


@admin.register(MembershipEnquiry)
class MembershipEnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'membership_type', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('membership_type', 'created_at')
