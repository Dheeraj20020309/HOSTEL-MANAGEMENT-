from django.shortcuts import render,redirect, get_object_or_404
from django.utils import timezone
from .models import Student,Attendance,Room,MessBill,FeeStructure,FeePayment,Visitor,Expenditure
from .forms import StudentProfileForm
from django.db.models import Sum
import calendar
from django.db.models.functions import ExtractMonth


def home(request):
    return render(request,'home.html')

def studentinfo(request):
    students = Student.objects.all()
    return render(request,'studentinfo.html',{'students': students})

def profile(request):
    return render(request,'profile.html')

def attendance(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    records = Attendance.objects.filter(student=student)
    return render(request, "attendance/attendance_student.html", {
        "student": student,
        "records": records
    })
 

def attendance_all(request):
    students = Student.objects.all()
    attendance_records = Attendance.objects.all()
    return render(request, "attendance/attendance_all.html", {
        "students": students,
        "attendance_records": attendance_records
    })

def available_rooms(request):
    rooms =[room for room in Room.objects.all() if not room.is_full()]
    return render(request,'available_rooms.html', {'rooms': rooms})

def mess_bills(request):
    bills = MessBill.objects.all()
    return render(request, 'mess_bills.html', {'bills': bills})

def student_mess_bills(request, student_id):
    bills = MessBill.objects.filter(student_id=student_id)
    return render(request, 'mess_bills.html', {'bills': bills})

def fees_home(request):
    return render(request, 'fees/fees.html')

def fee_structures(request):
    fees = FeeStructure.objects.all()
    return render(request, 'fees/fee_structures.html', {'fees': fees})

def student_fee_list(request):
    students = Student.objects.all()
    return render(request, 'fees/student_fee_list.html', {'students': students})

def fee_payments(request):
    payments = FeePayment.objects.all()
    return render(request, 'fees/fee_payments.html', {'payments': payments})


def student_fee_details(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    payments = FeePayment.objects.filter(student=student)
    return render(request, 'fees/student_fee_details.html', {'student': student, 'payments': payments})

def editprofile(request, student_id):
    student=get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('profile', student_id=student.id)
    else:
        form = StudentProfileForm(instance=student)
    return render(request, 'profile.html', {'form': form}) 

def check_in(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    Attendance.objects.create(student=student)
    return redirect('student_attendance_log', student_id=student.id)

def check_out(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    attendance = Attendance.objects.filter(student=student, check_out__isnull=True).last()
    if attendance:
        attendance.check_out = timezone.now()
        attendance.save()
    return redirect('student_attendance_log', student_id=student.id)

def visitor_list(request):
    visitors = Visitor.objects.all().order_by('-in_time')
    return render(request, "attendance/visitor_list.html", {"visitors": visitors})

def add_visitor(request):
    if request.method == "POST":
        visitor_name = request.POST['visitor_name']
        purpose = request.POST['purpose']
        host_id = request.POST['host_student']
        host_student = Student.objects.get(id=host_id)
        Visitor.objects.create(visitor_name=visitor_name, purpose=purpose, host_student=host_student)
        return redirect("visitor_list")
    students = Student.objects.all()
    return render(request, "attendance/add_visitor.html", {"students": students})

def checkout_visitor(request, visitor_id):
    visitor = Visitor.objects.get(id=visitor_id)
    visitor.out_time = timezone.now()
    visitor.save()
    return redirect("visitor_list")

def student_report(request):
    students = Student.objects.select_related("room").all()
    return render(request, "reports/student_report.html", {"students": students})

def financial_report(request):
    
    total_collected = FeePayment.objects.aggregate(total=Sum("amount_paid"))["total"] or 0

    
    total_expense = Expenditure.objects.aggregate(total=Sum("amount"))["total"] or 0

    balance = total_collected - total_expense

    
    monthly_collection = (
        FeePayment.objects
        .annotate(month=ExtractMonth("payment_date"))
        .values("month")
        .annotate(total=Sum("amount_paid"))
        .order_by("month")
    )

    
    monthly_expense = (
        Expenditure.objects
        .annotate(month=ExtractMonth("date"))
        .values("month")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    
    for mc in monthly_collection:
        mc["month_name"] = calendar.month_name[mc["month"]] if mc["month"] else "Unknown"

    for me in monthly_expense:
        me["month_name"] = calendar.month_name[me["month"]] if me["month"] else "Unknown"

    return render(request, "reports/financial_report.html", {
        "total_collected": total_collected,
        "total_expense": total_expense,
        "balance": balance,
        "monthly_collection": monthly_collection,
        "monthly_expense": monthly_expense,
    })

def reports_home(request):
    return render(request, "reports/reports_home.html")