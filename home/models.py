from django.db import models
from datetime import date
from django.utils import timezone

class Student(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    emergency_contact = models.CharField(max_length=15)
    address = models.TextField()
    room = models.ForeignKey('Room', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

class Room(models.Model):
    room_number = models.CharField(max_length=10, unique=True)
    capacity = models.IntegerField(default=1)
    def __str__(self):
        return f"Room {self.room_number}"

    def is_full(self):
        return self.occupied_count() >= self.capacity

    def occupied_count(self):
        return self.student_set.count()
    
class MealPlan(models.Model):
    name = models.CharField(max_length=50)  
    price_per_day = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name    

class MessBill(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    days = models.PositiveIntegerField(default=30)
    meal_plan = models.ForeignKey(MealPlan, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    date_generated = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.student.name} - {self.month} - ₹{self.amount}"

class FeeStructure(models.Model):
    title = models.CharField(max_length=100)  
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    hostel_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    misc_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_fee(self):
        return self.tuition_fee + self.hostel_fee + self.misc_fee

    def __str__(self):
        return self.title


class FeeStructure(models.Model):
    title = models.CharField(max_length=100)  
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    hostel_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    misc_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_fee(self):
        return self.tuition_fee + self.hostel_fee + self.misc_fee

    def __str__(self):
        return self.title
    
class FeeStructure(models.Model):
    title = models.CharField(max_length=100)  
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    hostel_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    misc_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_fee(self):
        return self.tuition_fee + self.hostel_fee + self.misc_fee

    def __str__(self):
        return self.title



class FeePayment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.CASCADE)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    late_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    receipt_number = models.CharField(max_length=50, unique=True)

    def is_late(self):
        return self.payment_date > self.due_date

    def total_paid(self):
        return self.amount_paid + self.late_fee

    def __str__(self):
        return f"{self.student.name} - {self.fee_structure.title}"

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    check_in = models.DateTimeField(auto_now_add=True)
    check_out = models.DateTimeField(null=True, blank=True)
    date = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.student.name} - {self.date}"

class Visitor(models.Model):
    visitor_name = models.CharField(max_length=100)
    purpose = models.TextField()
    host_student = models.ForeignKey(Student, on_delete=models.CASCADE)
    in_time = models.DateTimeField(auto_now_add=True)
    out_time = models.DateTimeField(null=True, blank=True)

class Expenditure(models.Model):
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)