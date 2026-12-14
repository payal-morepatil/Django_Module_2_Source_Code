from django.http import Http404, JsonResponse
from django.shortcuts import render

EMPLOYEES = [
    {"id": 101, "name": "Rahul", "department": "IT", "salary": 50000, "active": True},
    {"id": 102, "name": "Priya", "department": "HR", "salary": 45000, "active": True},
    {"id": 103, "name": "Amit", "department": "Finance", "salary": 55000, "active": False},
]

def home(request):
    return render(request, "employees/home.html", {
        "employees": EMPLOYEES, "title": "Employee Dashboard"
    })

def about(request):
    return render(request, "employees/info.html", {
        "title": "About", "message": "This application is developed using Django."
    })

def contact(request):
    return render(request, "employees/info.html", {
        "title": "Contact", "message": "Contact Tech Amplifiers."
    })

def employee_details(request, employee_id):
    employee = next((e for e in EMPLOYEES if e["id"] == employee_id), None)
    if employee is None:
        raise Http404("Employee not found")
    return render(request, "employees/detail.html", {"employee": employee})

def employee_json(request):
    return JsonResponse(EMPLOYEES[0])
