from django.contrib import admin
from .models import Appointment
from django.utils import timezone, timedelta



class DateAppointmentFilter(admin.SimpleListFilter):
    title="date du rdv"
    parameter_name="filter"


    def lookups(self,model_admin):
        return[('today','Today'),
               ('upcomin','Upcoming app'),
               ('week','this week')]


    def queryset(self,request,queryset):
        today=timezone.now()
        if self.value()=='today':
            return queryset.filter(appointment_date=today)
        if self.value()=='upcoming':
            return queryset.filter(appointment_date__gt=today)
        if self.value()=='week':
            start=today-timedelta(days=today.weekday())
            end=start+timedelta(days=7)
            return queryset.filter(appointment_date__range=(start,end))
        return queryset




@admin.action(description="make them, AppointmentAdminPers")
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')



@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions=[confirmed_appointment]
    list_display = ("reason", "status", "duration_minutes", "appointment_date")
    list_filter = ("status", "appointment_date")
    list_editable = ("status",)
    search_fields=("reason","status")
    ordering=("appointment_date",)
    fieldsets=(
        ('Description',{
            'fields':("reason","status","prescription")
        }),
        ("Date + Duration",{
            'fields':("appointment_date","duration_minutes")
        }),
        ("Planification",{
            'fields':("ceated_at","updated_at")
        }),
    )
    readonly_fields=("ceated_at","updated_at")


admin.site.register(Appointment, AppointmentAdminPers)