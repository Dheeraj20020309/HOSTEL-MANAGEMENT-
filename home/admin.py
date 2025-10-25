from django.contrib import admin
from .models import Student,Attendance,Room,MealPlan,MessBill,FeePayment,FeeStructure

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name','contact','address','emergency_contact', 'room']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display=['student', 'date', 'check_in', 'check_out']
    list_filter = ['date', 'student']

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['room_number', 'capacity']

@admin.register(MealPlan)
class MessBillAdmin(admin.ModelAdmin):
    list_display=['name','price_per_day']

@admin.register(MessBill)
class MessBillAdmin(admin.ModelAdmin):
    list_display=('student','month', 'meal_plan', 'days', 'amount', 'is_paid')
    list_filter = ('month', 'is_paid', 'meal_plan')

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ('title', 'tuition_fee', 'hostel_fee', 'misc_fee', 'total_fee', 'created_at')

@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = ('student', 'fee_structure', 'amount_paid', 'payment_date', 'due_date', 'late_fee', 'receipt_number')
    search_fields = ('student__name', 'receipt_number')
    list_filter = ('fee_structure', 'payment_date')