from django.shortcuts import render
from .models import *
from django.urls import get_resolver
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from datetime import datetime, date
from django.shortcuts import render, redirect
import requests
from .models import Assignloan
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import ThreadPoolExecutor, as_completed
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from django.http import JsonResponse
from datetime import datetime, timedelta
from .models import AttenadanceWeekly, Employee
from django.db.models import Max
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.db.models import Max
from datetime import datetime as dt
from .models import Employee, AttenadanceWeekly
from django.views.decorators.csrf import csrf_exempt
import logging
from calendar import monthrange, SUNDAY
from django.db.models import Q, Sum
from django.utils.timezone import now as tz_now
import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from main.models import Taskmanager
from main.serializers import TaskmanagerSerializer
from io import BytesIO
from num2words import num2words
# import pdfkit
from django.db.models import Count, Q
from calendar import month_name
import io
from django.views.decorators.http import require_POST
from django.utils.timezone import is_aware
import pandas as pd
from openpyxl import load_workbook
# from zk import ZK
import calendar
from collections import defaultdict 
from django.core.paginator import Paginator

def get_domain():
    domain_setting = Settings.objects.filter(setting_name='domain').first()
    return domain_setting.setting_value if domain_setting else 'default.com'

def fetch_data():
    # Define all the API URLs
    urls = {
        "employee": f"{domain}api/employee/",
        "department": f"{domain}api/department/",
        "division": f"{domain}api/division/",  # corrected missing api/
        "designation": f"{domain}api/designation/",
        "company": f"{domain}api/companies/",
        "financialyear": f"{domain}api/financialyears/",
        "user_types": f"{domain}api/usertype/",
        "addloans": f"{domain}api/addloans/",
        "loantype": f"{domain}api/loantype/",
        "countries":f"{domain}api/countries/",
        "timezones":f"{domain}api/timezones/",
        "currency":f"{domain}api/currency/",
        "states":f"{domain}api/states/",
        "eventtype":f"{domain}api/eventtype/",
        "weeklyoff":f"{domain}api/weeklyoff/",
    }

    results = {}

    def get_data(key, url):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return key, response.json()
            else:
                return key, []
        except Exception:
            return key, []

    with ThreadPoolExecutor(max_workers=7) as executor:
        future_to_key = {executor.submit(get_data, key, url): key for key, url in urls.items()}

        for future in as_completed(future_to_key):
            key, data = future.result()
            results[key] = data

    return results


# Create your views here.


def home (request):    
    employee_code = request.session.get('EmployeeCode')
    employee = None
    employee_tasks = []
    show_task_popup = False
 
    # Check if employee is logged in
    if not employee_code:
        # messages.error(request, "Unauthorized access.")
        return redirect('login')
 
    try:
        # Get employee details
        employee = Employee.objects.get(employee_code=employee_code)
 
        # Filter relevant tasks (excluding task_status = 0)
        tasks_queryset = Taskmanager.objects.filter(
            assigned_to=employee.employee_code
        ).exclude(task_status=0)
 
        # Find latest task for each task_id
        latest_task_ids = tasks_queryset.values('task_id').annotate(
            latest_id=Max('id')
        ).values_list('latest_id', flat=True)
 
        # Fetch actual Taskmanager entries
        latest_tasks = Taskmanager.objects.filter(id__in=latest_task_ids)
 
        # Exclude 'completed' and 'closed' tasks
        employee_tasks = latest_tasks.exclude(
            status__iexact='completed'
        ).exclude(
            status__iexact='closed'
        )
 
        # Map task_status to status name from Taskstatusmanager
        status_mapping = {
            s.status_id: s.status_name
            for s in Taskstatusmanager.objects.all()
        }
 
        # Attach readable status to each task object
        for task in employee_tasks:
            task.task_status_display = status_mapping.get(task.task_status, "Open")
 
        # Trigger popup if tasks exist
        show_task_popup = employee_tasks.exists()
 
    except Employee.DoesNotExist:
        messages.error(request, "Employee not found.")
        return redirect('login')
 
    # Dashboard icons and navigation
    dashboard_items = [
        {"name": "Attendance", "icon": "icons/attendance.png", "url": "add-employee"},
        {"name": "Payslip ", "icon": "icons/payslip.png", "url": "/salaryReports/"},
        {"name": "Payroll", "icon": "icons/payroll.png", "url": "/payrollProcessing/"},
        {"name": "Leave", "icon": "icons/leave.png", "url": "/leaveapplications/"},
        {"name": "My Profile", "icon": "icons/myprofile.png", "url": "#"},
        {"name": "Calendar", "icon": "icons/calender.png", "url": "#"},
        {"name": "Support", "icon": "icons/support.png", "url": "#"},
        {"name": "Settings", "icon": "icons/settings.png", "url": "/settings/"},
    ]

    if usertype in ['superadmin', 'Admin', 'Manager', 'HR']:
        # These items will be shown only to users with the roles: Superadmin, Admin, Manager, HRM
        admin_only_items = [
            {"name": "Attendance", "icon": "icons/attendance.png", "url": "add-employee"},
            {"name": "Payslip ", "icon": "icons/payslip.png", "url": "/salaryReports/"},
            {"name": "Payroll", "icon": "icons/payroll.png", "url": "/payrollProcessing/"}
        ]
        dashboard_items = admin_only_items + dashboard_items 
    return render (request,"home.html" ,{
        'employee': employee,
        'dashboard_items': dashboard_items,
        'tasks': employee_tasks,
        'show_task_popup': show_task_popup,
    } )
 
def jobDetails(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    jobcategories = Jobcategory.objects.all()
    workshifts = fetch_api_data(f"{domain}api/workshift/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")
    companies = fetch_api_data(f"{domain}api/companies/")
    statuses = fetch_api_data(f"{domain}api/employementstatus/")
    employees = fetch_api_data(f"{domain}api/employee/")
    jobtitles = Jobtitle.objects.all()
    jobdetails = fetch_api_data(f"{domain}api/jobdetails/")

    context = {
        'jobcategories': jobcategories,
        'financialyear': financialyears,
        'company': companies,
        'workshift': workshifts,
        'employee': employees,
        'jobtitle': jobtitles,
        'jobdetails': jobdetails,
        'status': statuses,
    }


    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            # Validate form data
            data = {
                "jobcategory_id": request.POST.get("jobcategory_id"),
                "company_code": request.POST.get("company_code"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "workshift_id": request.POST.get("workshift_id"),
                "employee_code": request.POST.get("employee_code"),
                "jobtitle_id": request.POST.get("jobtitle_id"),
                "job_specification": request.POST.get("job_specification"),
                "contract_startdate": request.POST.get("contract_startdate"),
                "contract_enddate": request.POST.get("contract_enddate"),
                "employementstatus_id": request.POST.get("employementstatus_id"),
                "jobdetails_subunit": request.POST.get("jobdetails_subunit"),
                "jobdetails_location": request.POST.get("jobdetails_location"),
            }

            # Debugging step: Print the data you're sending to the API
            print("Sending data to API:", data)

            # API URL
            api_url = f"{domain}api/jobdetails/create/"

            try:
                response = requests.post(api_url, json=data)
                response.raise_for_status()  # Raise an error for 4xx/5xx responses
            except requests.exceptions.RequestException as e:
                messages.error(request, f"API error: {str(e)}")
                return render(request, 'Recruitment/jobdetails.html', context)

            # Debugging step: Check the response status and body
            print("Response Status Code:", response.status_code)
            print("Response Body:", response.text)

            if response.status_code == 201:
                messages.success(request, "Job details added successfully")
                return redirect('/jobdetails/')
            else:
                try:
                    error_message = response.json()  # Try parsing JSON
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"  # Handle empty/invalid JSON
                
                messages.error(request, error_message)

    return render(request, 'Recruitment/jobdetails.html', context)
 
def to_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None
 
 
def jobdetailedit(request, jobdetails_id):
    jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
 
    jobcategory = Jobcategory.objects.all()
    workshift = Workshift.objects.all()
    financialyear = Financialyear.objects.all()
    company = Company.objects.all()
    employee = Employee.objects.all()
    jobtitle = Jobtitle.objects.all()
    status = Employementstatus.objects.all()
 
    context = {
        'jobcategory': jobcategory,
        'financialyear': financialyear,
        'company': company,
        'workshift': workshift,
        'employee': employee,
        'jobtitle': jobtitle,
        'jobdetails': jobdetails,
        'status':status
    }
 
    if request.method == "POST":
        company_code = request.POST.get("company_code")
 
        # Validate company foreign key
        if not company_code or not Company.objects.filter(company_code=company_code).exists():
            messages.error(request, "Invalid company code selected.")
            return render(request, 'Recruitment/jobdetailsedit.html', context)
 
        data = {
            "jobcategory_id": to_int(request.POST.get("jobcategory_id")),
            "company_code": company_code,
            "financialyear_id": to_int(request.POST.get("financialyear_id")),
            "workshift_id": to_int(request.POST.get("workshift_id")),
            "employee_code": request.POST.get("employee_code"),
            "jobtitle_id": to_int(request.POST.get("jobtitle_id")),
            "job_specification": request.POST.get("job_specification"),
            "employee_status": request.POST.get("employee_status"),
            "contract_startdate": request.POST.get("contract_startdate"),
            "contract_enddate": request.POST.get("contract_enddate"),
            "employementstatus_id": to_int(request.POST.get("employementstatus_id")),
            "jobdetails_subunit": request.POST.get("jobdetails_subunit"),
            "jobdetails_location": request.POST.get("jobdetails_location"),
        }
 
        api_url = f"{domain}api/jobdetails/update/{jobdetails_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "Job Details updated successfully")
            return redirect('/jobdetails/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
            messages.error(request, error_message)
           
 
    return render(request, 'Recruitment/jobdetailsedit.html', context)


def jobdetailsdelete(request, jobdetails_id):
    api_url = f"{domain}api/jobdetails/delete/{jobdetails_id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "Job details deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/jobdetails/')

def modulesMst(request):
    module = EngineModule.objects.all().order_by("modulename")
    userType = Usertype.objects.all()
    url_patterns = get_resolver().reverse_dict.keys()
    context = {
        'module': module,
        'usertype': userType,
        'url_patterns': url_patterns,
    }

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        # ============================Add New (Save) ==============================
        if submitType == "Save":
            moduleName = data.get('moduleName')
            url = data.get('url')
            icon = data.get('icon')
            status = data.get('status')

            # Check if the module already exists
            if EngineModule.objects.filter(modulename=moduleName).exists():
                messages.error(request, "Module already exists")
                return redirect('/modulesMst/')

            # Create the new module
            EngineModule.objects.create(
                modulename=moduleName,
                url=url,
                icon=icon,
                status=status,
            )
            
            # Add permissions for each user type
            for utype in userType:
                read_permissions = data.get(f'readPermission{utype.id}', 'No')
                write_permissions = data.get(f'writePermission{utype.id}', 'No')
                update_permissions = data.get(f'updatePermission{utype.id}', 'No')

                Permissions.objects.create(
                    usertype_id=utype.id,
                    module_id=EngineModule.objects.get(modulename=moduleName).id,
                    e_read=read_permissions,
                    e_write=write_permissions,
                    e_update=update_permissions,
                )
            
            messages.success(request, "Module added successfully")
            return redirect('/modulesMst/')

    return render(request, 'Master/modulesMst.html', context)

def moduleedit(request, id):
    module = EngineModule.objects.get(id=id)
    userType = Usertype.objects.all()
    url_patterns = get_resolver().reverse_dict.keys()
    
    context = {
        'selectedModule': module,
        'usertype': userType,
        'url_patterns': url_patterns
    }

    if request.method == "POST":
        data = request.POST
        
        moduleName = data.get('moduleName')
        url = data.get('url')
        icon = data.get('icon')
        status = data.get('status')

        # Update the module details
        module.modulename = moduleName
        module.url = url
        module.icon = icon
        module.status = status
        module.save()

        # Update permissions if needed
        userType = Usertype.objects.all()
        for utype in userType:
            read_permissions = data.get(f'readPermission{utype.id}', 'No')
            write_permissions = data.get(f'writePermission{utype.id}', 'No')
            update_permissions = data.get(f'updatePermission{utype.id}', 'No')

            # Update the permissions for the module
            Permissions.objects.filter(module_id=id, usertype_id=utype.id).update(
                e_read=read_permissions,
                e_write=write_permissions,
                e_update=update_permissions,
            )

        messages.success(request, "Module and permissions updated successfully")
        return redirect('/modulesMst/')
        
    return render(request, 'Master/moduleedit.html', context)

def moduledelete(request, id):
    try:
        # Get the module by ID
        module = EngineModule.objects.get(id=id)
        
        # Delete associated permissions for this module
        permissions = Permissions.objects.filter(module_id=id)
        if permissions.exists():
            permissions.delete()  # Delete all associated permissions

        # Delete the module itself
        module.delete()

        messages.success(request, "Module and its associated permissions deleted successfully")
    
    except EngineModule.DoesNotExist:
        messages.error(request, "Module not found")
    except Exception as e:
        messages.error(request, f"Error occurred while deleting module: {str(e)}")
    
    # Redirect to the modulesMst view after deletion
    return redirect('modulesMst')

def subModuleMst(request):
    submodules = EngineSubmodule.objects.all().order_by("submodulename")
    modules = EngineModule.objects.all()
    userTypes = Usertype.objects.all()
    url_patterns = get_resolver().reverse_dict.keys()
    
    context = {
        'submodules': submodules,
        'modules': modules,
        'usertypes': userTypes,
        'url_patterns': url_patterns,
    }

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "Save":
            subModuleName = data.get('subModuleName')
            moduleId = data.get('moduleId')
            url = data.get('url')
            icon = data.get('icon')
            status = data.get('status')

            if EngineSubmodule.objects.filter(submodulename=subModuleName, module_id=moduleId).exists():
                messages.error(request, "Submodule already exists")
                return redirect('/subModulesMst/')

            submodule = EngineSubmodule.objects.create(
                submodulename=subModuleName,
                module_id=moduleId,
                url=url,
                icon=icon,
                status=status,
            )

            for utype in userTypes:
                read_permissions = data.get(f'readPermission{utype.id}', 'No')
                write_permissions = data.get(f'writePermission{utype.id}', 'No')
                update_permissions = data.get(f'updatePermission{utype.id}', 'No')

                Permissions.objects.create(
                    usertype_id=utype.id,
                    submodule_id=submodule.id,
                    e_read=read_permissions,
                    e_write=write_permissions,
                    e_update=update_permissions,
                )

            messages.success(request, "Submodule added successfully")
            return redirect('/subModulesMst/')
    
    return render(request, 'Master/subModulesMst.html', context)

def subModuleEdit(request, id):
    submodule = EngineSubmodule.objects.get(id=id)
    userTypes = Usertype.objects.all()
    url_patterns = get_resolver().reverse_dict.keys()
    
    context = {
        'selectedSubModule': submodule,
        'usertype': userTypes,
        'url_patterns': url_patterns,
    }

    if request.method == "POST":
        data = request.POST

        subModuleName = data.get('subModuleName')
        moduleId = data.get('moduleId')
        url = data.get('url')
        icon = data.get('icon')
        status = data.get('status')

        submodule.submodulename = subModuleName
        submodule.module_id = moduleId
        submodule.url = url
        submodule.icon = icon
        submodule.status = status
        submodule.save()

        for utype in userTypes:
            read_permissions = data.get(f'readPermission{utype.id}', 'No')
            write_permissions = data.get(f'writePermission{utype.id}', 'No')
            update_permissions = data.get(f'updatePermission{utype.id}', 'No')

            Permissions.objects.filter(submodule_id=id, usertype_id=utype.id).update(
                e_read=read_permissions,
                e_write=write_permissions,
                e_update=update_permissions,
            )

        messages.success(request, "Submodule and permissions updated successfully")
        return redirect('/subModulesMst/')
    
    return render(request, 'Master/subModuleedit.html', context)

def subModuleDelete(request, id):
    try:
        submodule = EngineSubmodule.objects.get(id=id)
        
        permissions = Permissions.objects.filter(submodule_id=id)
        if permissions.exists():
            permissions.delete()
        
        submodule.delete()

        messages.success(request, "Submodule and its associated permissions deleted successfully")
    except EngineSubmodule.DoesNotExist:
        messages.error(request, "Submodule not found")
    except Exception as e:
        messages.error(request, f"Error occurred while deleting submodule: {str(e)}")
    
    return redirect('/subModulesMst/')

def activityMst(request):
    activities = EngineActivity.objects.all().order_by("activityname")
    submodules = EngineSubmodule.objects.all()
    modules = EngineModule.objects.all()
    userTypes = Usertype.objects.all()
    url_patterns = get_resolver().reverse_dict.keys()

    context = {
        'activity': activities,
        'submodule': submodules,
        'module': modules,
        'usertype': userTypes,
        'url_patterns': url_patterns,
    }

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "Save":
            activityName = data.get('activityName')
            moduleId = data.get('moduleId')
            subModuleId = data.get('subModuleId')
            url = data.get('url')
            icon = data.get('icon')
            status = data.get('status')

            if EngineActivity.objects.filter(activityname=activityName, submodule_id=subModuleId, module_id=moduleId).exists():
                messages.error(request, "Activity already exists")
                return redirect('/activityMst/')

            activity = EngineActivity.objects.create(
                activityname=activityName,
                submodule_id=subModuleId,
                module_id=moduleId,
                url=url,
                icon=icon,
                status=status,
            )

            for utype in userTypes:
                read_permissions = data.get(f'readPermission{utype.id}', 'No')
                write_permissions = data.get(f'writePermission{utype.id}', 'No')
                update_permissions = data.get(f'updatePermission{utype.id}', 'No')

                Permissions.objects.create(
                    usertype_id=utype.id,
                    activity_id=activity.id,
                    e_read=read_permissions,
                    e_write=write_permissions,
                    e_update=update_permissions,
                )

            messages.success(request, "Activity added successfully")
            return redirect('/activityMst/')

    return render(request, 'Master/activityMst.html', context)

def activityEdit(request, id):
    activity = EngineActivity.objects.get( id=id)
    userTypes = Usertype.objects.all()
    url_patterns = get_resolver().reverse_dict.keys()
    submodules = EngineSubmodule.objects.all()
    modules = EngineModule.objects.all()

    context = {
        'selectedActivity': activity,
        'usertype': userTypes,
        'url_patterns': url_patterns,
        'submodule': submodules,
        'module': modules,
    }

    if request.method == "POST":
        data = request.POST

        activityName = data.get('activityName')
        moduleId = data.get('moduleId')
        subModuleId = data.get('subModuleId')
        url = data.get('url')
        icon = data.get('icon')
        status = data.get('status')

        activity.activityname = activityName
        activity.submodule_id = subModuleId
        activity.module_id = moduleId
        activity.url = url
        activity.icon = icon
        activity.status = status
        activity.save()

        for utype in userTypes:
            read_permissions = data.get(f'readPermission{utype.id}', 'No')
            write_permissions = data.get(f'writePermission{utype.id}', 'No')
            update_permissions = data.get(f'updatePermission{utype.id}', 'No')

            Permissions.objects.filter(activity_id=id, usertype_id=utype.id).update(
                e_read=read_permissions,
                e_write=write_permissions,
                e_update=update_permissions,
            )

        messages.success(request, "Activity and permissions updated successfully")
        return redirect('/activityMst/')
    
    return render(request, 'Master/activityedit.html', context)

def activityDelete(request, id):
    try:
        activity = EngineActivity.objects.get(id=id)
        
        permissions = Permissions.objects.filter(activity_id=id)
        if permissions.exists():
            permissions.delete()
        
        activity.delete()

        messages.success(request, "Activity and its associated permissions deleted successfully")
    except EngineActivity.DoesNotExist:
        messages.error(request, "Activity not found")
    except Exception as e:
        messages.error(request, f"Error occurred while deleting activity: {str(e)}")
    
    return redirect('/activityMst/')


def login_page(request):
    if request.method == "POST":
        data = request.POST
        username = data.get('username')
        password = data.get('password')

        if Users.objects.filter(username=username).exists():
            user = Users.objects.get(username=username)
            userType = Usertype.objects.get(id=user.usertype_id).usertype_name

            # ✅ Password verification
            if check_password(password, user.password):
                
                
                if user.first_login and user.first_login.lower() == "true":
                    request.session['UserId'] = user.user_id
                    messages.info(request, '🔐 This is your first login. Please change your password.')
                    return redirect('change_password')

                # ✅ STEP 1: Check company subscription if company_code exists
                if user.company_code:  
                    licence = LicenceCompanies.objects.using('second_db').filter(company_id=user.company_code).first()
                    if licence:
                        today = now().date()
                        if licence.date_of_expiry and licence.date_of_expiry <= today:
                            messages.error(request, "🚫 Your company subscription has ended. Please contact admin to renew it.")
                            return redirect('login')  # stop login here

                # ✅ STEP 2: Password reset policy
                if user.password_changed_at:
                    try:
                        password_reset_setting = Settings.objects.get(setting_name='password_reset', used_for='hrms')
                        reset_days = int(password_reset_setting.setting_value)
                    except (Settings.DoesNotExist, ValueError):
                        reset_days = 90  # fallback default if setting is missing

                    if now().date() > (user.password_changed_at.date() + timedelta(days=reset_days)):
                        messages.warning(request, f'It has been over {reset_days} days since you last changed your password. Please update it for security.')
                        return redirect('change_password')

                # ✅ STEP 3: Set session data based on user type
                if userType == "Candidate":
                    candidate = Candidate.objects.get(id=user.candidate_id)
                    contact = Contact.objects.get(contact_id=candidate.contact_id)

                    request.session['UserType'] = userType
                    request.session['Username'] = username
                    request.session['CandidateId'] = candidate.candidate_id
                    request.session['Name'] = candidate.first_name + " " + candidate.last_name
                    request.session['FullName'] = candidate.first_name + " " + (candidate.middle_name or "") + " " + candidate.last_name
                    request.session['Email'] = contact.email
                    request.session['UserId'] = user.user_id
                    request.session['MobileNo'] = contact.mobile_no
                    request.session['CompanyCode'] = 'CMP0000001'

                else:
                    employee = Employee.objects.get(employee_code=user.employee_code)

                    request.session['UserType'] = userType
                    request.session['Username'] = username
                    request.session['Name'] = employee.employee_firstname + " " + employee.employee_lastname
                    request.session['FullName'] = employee.employee_firstname + " " + (employee.employee_middlename or "") + " " + employee.employee_lastname
                    request.session['UserId'] = user.user_id
                    request.session['EmployeeCode'] = employee.employee_code
                    request.session['CompanyCode'] = employee.company_code

                # ✅ STEP 4: Update last login time
                user.lastvisiton = now()
                user.save()

                messages.success(request, '✅ Successfully Logged in')
                return redirect('dashboard')

            else:
                messages.error(request, '❌ Password doesn\'t match')
                return redirect('login')

        else:
            messages.error(request, '❌ User not found')
            return redirect('login')

    return render(request, 'Authentication/login.html')



def logout(request):
    request.session.flush()
    return render(request, 'Authentication/logout.html')

def userProfile(request):
    return render(request, 'user_profile.html')
 
def privilegeMst(request):
    return render(request, 'privilegeMst.html')
 
def patientDetails(request):
    return render(request, 'patientDetails.html')
 
def hrms(request):
    return render(request, 'hrms.html')
 
 
def financialyear(request):
    financial_years = Financialyear.objects.all()
   
    context = {
        'financial_years': financial_years
    }
   
    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            data = {
                "financialyear_startyear": request.POST.get("financialyear_startyear"),
                "financialyear_endyear": request.POST.get("financialyear_endyear"),
                "status": request.POST.get("status"),
            }
            print("data",data)
 
            api_url = f"{domain}api/financialyears/create/"
            response = requests.post(api_url, json=data)
 
            if response.status_code == 201:
                messages.success(request, "Financial Year added successfully")
                return redirect('/financialyeasview/')
            else:
                messages.error(request, response.json())
   
    return render(request, 'Admin/financialyear.html', context)
 
def financialyear_edit(request, financialyear_id):
    financial_years = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
   
    context = {
        'financial_years': financial_years
    }
   
    if request.method == "POST":
        data = {
            "financialyear_startyear": request.POST.get("financialyear_startyear"),
            "financialyear_endyear": request.POST.get("financialyear_endyear"),
            "status": request.POST.get("status"),
 
        }
 
        api_url = f"{domain}api/financialyears/edit/{financialyear_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "Financial Year updated successfully")
            return redirect('/financialyeasview/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
 
            messages.error(request, error_message)
 
    return render(request, 'Admin/financialyearedit.html', context)
 
def financialyear_delete(request, financialyear_id):
    financial_years = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
 
     
    context = {
        'financial_years': financial_years
    }
   
    api_url = f"{domain}api/financialyears/delete/{financialyear_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "Financial Year deleted successfully")
    else:
        try:
            error_message = response.json().get("error", response.text.strip())
        except ValueError:
            error_message = response.text.strip()
        messages.error(request, error_message)
 
def get_date_range(from_date_str, to_date_str):
    from_date = dt.strptime(from_date_str, '%Y-%m-%d').date()
    to_date = dt.strptime(to_date_str, '%Y-%m-%d').date()
    return [(from_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range((to_date - from_date).days + 1)]
 
def weeklyattendance(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
    employees = fetch_api_data(f"{domain}api/employee/")
    week_dates = []
    selected_employee = request.GET.get("employee")
    from_date = request.GET.get("from_date")
    to_date = request.GET.get("to_date")
    saved_attendance = []
 
    if selected_employee and from_date and to_date:
        week_dates = get_date_range(from_date, to_date)
        api_url = f"{domain}api/weekly-attendance/?employee_code={selected_employee}&from_date={from_date}&to_date={to_date}"
        saved_attendance = fetch_api_data(api_url)
 
    context = {
        "employees": employees,
        "selected_employee": selected_employee,
        "from_date": from_date,
        "to_date": to_date,
        "week_dates": week_dates,
        "saved_attendance": saved_attendance,
    }
    return render(request, 'Attendance/attendanceweekly.html', context)
 
def save_attendance(request):
    if request.method != "POST":
        return JsonResponse({"message": "Invalid request method"}, status=405)
 
    emp_code = request.POST.get("employee_code")
    from_date = request.POST.get("from_date")
    to_date = request.POST.get("to_date")
 
    if not emp_code or not from_date or not to_date:
        return JsonResponse({"message": "Missing required fields"}, status=400)
 
    try:
        employee = Employee.objects.get(employee_code=emp_code)
        company_code = employee.company_code
    except Employee.DoesNotExist:
        return JsonResponse({"message": "Employee not found"}, status=404)
 
    max_id = AttenadanceWeekly.objects.aggregate(max_id=Max('attendance_id'))['max_id'] or 0
 
    saved_count = 0
    messages_list = []
 
    for key in request.POST:
        if key.startswith("status_"):
            date = key.split("_")[1]
            status = "Pending"
 
            intime_str = request.POST.get(f"intime_{date}", "").strip()
            outtime_str = request.POST.get(f"outtime_{date}", "").strip()
 
            intime_obj = dt.strptime(intime_str, "%H:%M").time() if intime_str else None
            outtime_obj = dt.strptime(outtime_str, "%H:%M").time() if outtime_str else None
 
            work_hours = None
            if intime_obj and outtime_obj:
                in_dt = dt.combine(dt.today(), intime_obj)
                out_dt = dt.combine(dt.today(), outtime_obj)
                work_hours = round((out_dt - in_dt).total_seconds() / 3600, 2)
 
            if AttenadanceWeekly.objects.filter(employee_code=emp_code, attendance_date=date).exists():
                messages_list.append(f"❌ Cannot save for {date} — already exists")
                continue
 
            try:
                max_id += 1
                AttenadanceWeekly.objects.create(
                    attendance_id=max_id,
                    employee_code=emp_code,
                    company_code=company_code,
                    attendance_date=date,
                    status=status,
                    intime=intime_str if intime_str else None,
                    outtime=outtime_str if outtime_str else None,
                    actual_intime=intime_obj,
                    actual_outtime=outtime_obj,
                    work_hours=work_hours,
                    actual_hours=work_hours,
                    day_name=dt.strptime(date, "%Y-%m-%d").strftime("%A"),
                )
                messages_list.append(f"✅ Attendance saved for {date}")
                saved_count += 1
            except Exception as e:
                messages_list.append(f"⚠️ Error saving for {date}: {str(e)}")
 
    return JsonResponse({
        "saved": saved_count,
        "messages": messages_list
    })
 

def workshift(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    workshifts = fetch_api_data(f"{domain}api/workshift/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "workshift_name": request.POST.get("workshift_name", ""),
            "workshift_starttime": request.POST.get("workshift_starttime", ""),
            "workshift_endtime": request.POST.get("workshift_endtime", ""),
            "workshift_hoursperday": request.POST.get("workshift_hoursperday", ""),
            "financialyear_id": request.POST.get("financialyear_id", ""),
            "company_code": request.POST.get("company_code", ""),
        }
        try:
            response = requests.post(
                f"{domain}api/workshift/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Workshift added successfully.")
                return redirect("/workshift/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/workshift.html", {
        "workshifts": workshifts,
        "company": companies,
        "financialyear": financialyear,
    })

def workshiftedit(request, workshift_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch dropdown data
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")

    # Fetch specific workshift record
    workshift = {}
    try:
        resp = requests.get(f"{domain}api/workshift/{workshift_id}/")
        if resp.status_code == 200:
            workshift = resp.json()
        else:
            messages.error(request, f"Failed to fetch workshift data: {resp.status_code}")
    except requests.exceptions.RequestException as e:
        messages.error(request, f"API fetch error: {e}")

    # Handle POST
    if request.method == "POST":
        data = {
            "workshift_name": request.POST.get("workshift_name"),
            "workshift_starttime": request.POST.get("workshift_starttime"),
            "workshift_endtime": request.POST.get("workshift_endtime"),
            "workshift_hoursperday": request.POST.get("workshift_hoursperday"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
        }

        api_url = f"{domain}api/workshift/update/{workshift_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Workshift updated successfully.")
                return redirect("/workshift/")
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating workshift: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'workshift': workshift,
        'company': companies,
        'financialyear': financialyears,
    }

    return render(request, 'Admin/workshiftedit.html', context)

def workshiftdelete(request, workshift_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect('/workshift/')

    api_url = f"{domain}api/workshift/delete/{workshift_id}/"
    try:
        response = requests.delete(api_url)
        if response.status_code == 204:
            messages.success(request, "✅ Workshift deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error occurred while deleting: {error_message}")
    except requests.exceptions.RequestException as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect('/workshift/')



@api_view(["GET"])
def task_history_view(request, task_id):
    history = Taskmanager.objects.filter(task_id=task_id).order_by("-updatedon")
    serializer = TaskmanagerSerializer(history, many=True)
    data = serializer.data

    # Inject full names manually
    for item in data:
        # Assigned To Name
        assigned_to = item.get("assigned_to")
        if assigned_to:
            employee = Employee.objects.filter(employee_code=assigned_to).first()
            item["assigned_to_name"] = f"{employee.employee_firstname} {employee.employee_lastname}" if employee else ""

        # Updated By Name
        updatedby = item.get("updatedby")
        if updatedby:
            employee = Employee.objects.filter(id=updatedby).first()
            item["updatedby_name"] = f"{employee.employee_firstname} {employee.employee_lastname}" if employee else ""

    return Response(data)

from django.views.decorators.clickjacking import xframe_options_exempt

@xframe_options_exempt
def task_history_page(request, task_id):
    history = Taskmanager.objects.filter(task_id=task_id).order_by("-updatedon")

    for record in history:
        if record.updatedby:
            emp = Employee.objects.filter(id=record.updatedby).first()
            record.updatedby_name = f"{emp.employee_firstname} {emp.employee_lastname}" if emp else ""
        else:
            record.updatedby_name = ""

        if record.assigned_to:
            emp = Employee.objects.filter(employee_code=record.assigned_to).first()
            record.assigned_to_name = f"{emp.employee_firstname} {emp.employee_lastname}" if emp else ""
        else:
            record.assigned_to_name = ""

        if record.task_status:
            status = Taskstatusmanager.objects.filter(status_id=record.task_status).first()
            record.task_status_name = status.status_name if status else ""
        else:
            record.task_status_name = ""

    return render(request, "task_history_page.html", {"history": history, "task_id": task_id})

from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from django.db.models import Max
import requests
from .models import Taskmanager, Employee, Taskstatusmanager

def taskmanager(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()  # Assuming this function is defined elsewhere.
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    if request.method == "POST" and request.POST.get("submitType") == "Save":
        try:
            # Extract form data
            task_description = request.POST.get("task_description", "")
            assigned_to_code = request.session.get('EmployeeCode')
            status_id = request.POST.get("task_status", "")
            date_timestap = request.POST.get("date_timestap", None)
            deadline_date = request.POST.get("deadline_date", None)
            notes = request.POST.get("notes", "")
            latitude = request.POST.get("latitude", None)
            longitude = request.POST.get("longitude", None)
            address = request.POST.get("address1", "")
            taskpriority = request.POST.get("taskpriority", "")
            createdby = request.session.get("UserId")
            sender_emp_code = request.session.get("EmployeeCode")

            # Ensure that EmployeeCode exists in the session
            if not assigned_to_code or not createdby:
                messages.error(request, "⚠️ Missing required session data.")
                return redirect("/taskmanager/")

            # Convert lat/lng to float if valid, else None
            try:
                latitude = float(latitude) if latitude not in [None, '', 'null'] else None
            except ValueError:
                latitude = None
            try:
                longitude = float(longitude) if longitude not in [None, '', 'null'] else None
            except ValueError:
                longitude = None

            # Prepare data to send to API
            data = {
                "task_description": task_description,
                "assigned_to": assigned_to_code,
                "task_status": status_id,
                "date_timestap": date_timestap,
                "deadline_date": deadline_date,
                "notes": notes,
                "latitude": latitude,
                "longitude": longitude,
                "address": address,
                "taskpriority": taskpriority,
                "createdon": str(timezone.now()),
                "createdby": createdby,
                "status": "Open"
            }

            # Post data to API
            api_url = f"{domain}api/task/create/"
            response = requests.post(api_url, json=data)

            if response.status_code == 201:
                messages.success(request, "✅ Task created successfully.")
                try:
                    # Fetch the assigned employee and send an email
                    assigned_employee = Employee.objects.get(employee_code=assigned_to_code)
                    to_email = assigned_employee.employee_email
                    if to_email:
                        subject = "📌 New Task Assigned"
                        message = (
                            f"Dear {assigned_employee.employee_firstname},\n\n"
                            f"You have been assigned a new task:\n\n"
                            f"Description: {task_description}\n"
                            f"Deadline: {deadline_date or 'N/A'}\n"
                            f"Notes: {notes or 'None'}\n\n"
                            f"Please log in to the system to view more details.\n\n"
                            f"Regards,\nYour Team"
                        )
                        send_custom_email(
                            subject=subject,
                            message=message,
                            to_email=to_email,
                            sender_user_id=createdby,
                            sender_emp_code=sender_emp_code,
                            receiver_user_id=getattr(assigned_employee, "user_id", None),
                            receiver_emp_code=assigned_to_code
                        )
                    else:
                        print("⚠️ No email found for assigned employee.")
                except Employee.DoesNotExist:
                    print("⚠️ Assigned employee not found.")
            else:
                try:
                    error_data = response.json()
                except Exception:
                    error_data = response.text
                messages.error(request, f"❌ API Error: {error_data}")

            return redirect("/taskmanager/")

        except Exception as e:
            messages.error(request, f"❌ Error creating task: {e}")
            return redirect("/taskmanager/")

    # Now we assume the user is logged in, no need to check usertype or authentication.
    task_list = Taskmanager.objects.all().order_by("-id")

    # Fetch latest task ids
    latest_ids = (
        Taskmanager.objects
        .values('task_id')
        .annotate(latest_id=Max('id'))
        .values_list('latest_id', flat=True)
    )
    
    task_list = task_list.filter(id__in=latest_ids)

    user_list = Employee.objects.all()
    user_dict = {
        str(user.employee_code): f"{user.employee_firstname} {user.employee_lastname}".strip()
        for user in user_list
    }
    status_dict = {
        str(status.status_id): status.status_name for status in Taskstatusmanager.objects.all()
    }

    # Annotate task data
    for task in task_list:
        task.assigned_to_name = user_dict.get(task.assigned_to, "Unknown")
        task.task_status_name = status_dict.get(str(task.task_status) if task.task_status else "", "Not Set")

    return render(request, "Admin/taskmanager.html", {
        "taskmanager": task_list,
        "users": user_list,
        "status_list": Taskstatusmanager.objects.all().order_by("sequence"),
    })


def taskmanageredit(request, task_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    old_task = get_object_or_404(Taskmanager, id=task_id)

    users = Users.objects.all()
    user_list = fetch_api_data(f"{domain}api/employee/")
    status_list = Taskstatusmanager.objects.all()
    financialyear = fetch_api_data(f"{domain}api/financialyears/")
    company = fetch_api_data(f"{domain}api/companies/")
    usertypes = fetch_api_data(f"{domain}api/usertype/")

    if request.method == "POST":
        try:
            address = request.POST.get("address1", "")
            latitude = request.POST.get("latitude")
            longitude = request.POST.get("longitude")

            try:
                latitude = float(latitude) if latitude not in [None, '', 'null'] else None
            except ValueError:
                latitude = None
            try:
                longitude = float(longitude) if longitude not in [None, '', 'null'] else None
            except ValueError:
                longitude = None

            assigned_to_code = request.POST.get("assigned_to")
            createdby = request.session.get("UserId")
            sender_emp_code = request.session.get("EmployeeCode")
            task_description = request.POST.get("task_description")
            deadline_date = request.POST.get("deadline_date", None)
            notes = request.POST.get("notes", "")

            data = {
                "task_description": task_description,
                "assigned_to": assigned_to_code,
                "task_status": request.POST.get("task_status"),
                "date_timestap": request.POST.get("date_timestap"),
                "deadline_date": deadline_date,
                "notes": notes,
                "address": address,
                "latitude": latitude,
                "longitude": longitude,
                "taskpriority": request.POST.get("taskpriority"),
                "updatedby": createdby,
            }

            api_url = f"{domain}api/task/update/{task_id}/"
            response = requests.put(api_url, json=data)

            if response.status_code == 201:
                messages.success(request, "✅ Task updated by creating new version.")

                # ✅ Fetch assigned employee's email
                try:
                    assigned_employee = Employee.objects.get(employee_code=assigned_to_code)
                    to_email = assigned_employee.employee_email

                    if to_email:
                        subject = "📌 Task Updated"
                        message = (
                            f"Dear {assigned_employee.employee_firstname},\n\n"
                            f"An existing task assigned to you has been updated:\n\n"
                            f"Description: {task_description}\n"
                            f"Deadline: {deadline_date or 'N/A'}\n"
                            f"Notes: {notes or 'None'}\n\n"
                            f"Please log in to the system to review the updated details.\n\n"
                            f"Regards,\nYour Team"
                        )

                        send_custom_email(
                            subject=subject,
                            message=message,
                            to_email=to_email,
                            sender_user_id=createdby,
                            sender_emp_code=sender_emp_code,
                            receiver_user_id=getattr(assigned_employee, "user_id", None),
                            receiver_emp_code=assigned_to_code
                        )
                    else:
                        print("⚠️ No email found for assigned employee.")
                except Employee.DoesNotExist:
                    print("⚠️ Assigned employee not found.")

                return redirect("/taskmanager/")
            else:
                try:
                    error_data = response.json()
                except:
                    error_data = response.text
                messages.error(request, f"❌ API Error: {error_data}")
                return redirect(f"/taskmanageredit/{task_id}/")

        except Exception as e:
            messages.error(request, f"❌ Failed to update task: {e}")
            return redirect(f"/taskmanageredit/{task_id}/")

    context = {
        'task': old_task,
        'users': users,
        'user_list': user_list,
        'status_list': status_list,
        'financialyear': financialyear,
        'company': company,
        'usertypes': usertypes,
    }

    return render(request, 'Admin/taskmanageredit.html', context)

def taskmanagerdelete(request, task_id):
    try:
        task = get_object_or_404(Taskmanager, task_id=task_id)
        task.delete()
        messages.success(request, "✅ Task deleted successfully.")
    except Exception as e:
        messages.error(request, f"❌ Error deleting task: {str(e)}")
   
    return redirect('/taskmanager/')

@csrf_exempt
def get_address_from_coords(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            lat = data.get('latitude')
            lng = data.get('longitude')

            if lat is None or lng is None:
                return JsonResponse({'error': 'Invalid coordinates'}, status=400)

            url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lng}"
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers)

            if response.status_code == 200:
                address_data = response.json()
                address = address_data.get('display_name', '')
                return JsonResponse({'address': address})
            else:
                return JsonResponse({'error': 'Failed to get address from API'}, status=500)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
        
    address = address_data.get('display_name') or address_data.get('address', {}).get('city', 'Unknown')



    return JsonResponse({'error': 'Invalid request method'}, status=405)


def reverse_geocode(latitude, longitude):
    api_key = 'd6cb1f839ce5471cba0379680d32aa56'
    url = f'https://api.opencagedata.com/geocode/v1/json?q={latitude},{longitude}&key={api_key}'

    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if data['results']:
                return data['results'][0]['formatted']
    except Exception as e:
        print("Geocoding failed:", e)

    return None

def loantype(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    loantypes = fetch_api_data(f"{domain}api/loantype/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "submitType": "Save",
            "loantype_name": request.POST.get("loantype_name", ""),
            "company_code": request.POST.get("company_code", ""),
            "financialyear_id": request.POST.get("financialyear_id", "")
        }
        try:
            response = requests.post(
                f"{domain}api/loantype/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Loan type added successfully.")
                return redirect("/loantype/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/loantype.html", {
        "loans": loantypes,
        "company": companies,
        "financialyear": financialyears,
    })

def loantypeedit(request, loantype_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch dropdown data
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")

    # Fetch specific loantype record
    selectedloantype = {}
    try:
        response = requests.get(f"{domain}api/loantype/{loantype_id}/")
        if response.status_code == 200:
            selectedloantype = response.json()
        else:
            messages.error(request, f"Failed to fetch loan type data: {response.status_code}")
    except Exception as e:
        messages.error(request, f"API fetch error: {e}")

    # Handle POST
    if request.method == "POST":
        data = {
            "loantype_name": request.POST.get("loantype_name"),
            "company_code": request.POST.get("company_code"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "status": request.POST.get("status"),
        }

        try:
            update_url = f"{domain}api/loantype/update/{loantype_id}/"
            response = requests.put(update_url, json=data, headers={'Content-Type': 'application/json'})

            if response.status_code == 200:
                messages.success(request, "✅ Loan Type updated successfully.")
                return redirect("/loantype/")
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Loan Type: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, 'Admin/loantypeedit.html', {
        'selectedloantype': selectedloantype,
        'company': companies,
        'financialyear': financialyears,
    })


def loantypedelete(request, loantype_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect('/loantype/')

    api_url = f"{domain}api/loantype/delete/{loantype_id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "✅ Loan type deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"❌ Error occurred while deleting: {error_message}")

    return redirect('/loantype/')


def todo(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    todos = fetch_api_data(f"{domain}api/todo/")
    usertypes = fetch_api_data(f"{domain}api/usertype/")
    users = fetch_api_data(f"{domain}api/users/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "todo_subject": request.POST.get("todo_subject", ""),
            "todo_content": request.POST.get("todo_content", ""),
            "todo_date": request.POST.get("todo_date", ""),
            "usertype_id": request.POST.get("usertypeid", ""),
            "user_id": request.POST.get("userid", ""),
            "financialyear_id": request.POST.get("financialyearid", ""),
            "company_code": request.POST.get("company_code", ""),
            "createdby": request.user.id if request.user.is_authenticated else None,
        }

        try:
            response = requests.post(
                f"{domain}api/todo/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ To-Do item added successfully.")
                return redirect("/todo/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/todo.html", {
        "todos": todos,
        "usertypes": usertypes,
        "users": users,
        "company": companies,
        "financialyear": financialyears,
    })

def todoedit(request, todo_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/todo/")

    # Fetch dropdown data
    financialyear = fetch_api_data(f"{domain}api/financialyears/")
    company = fetch_api_data(f"{domain}api/companies/")
    usertypes = fetch_api_data(f"{domain}api/usertype/")
    users = fetch_api_data(f"{domain}api/users/")

    # Fetch existing To-Do item
    todo_data = {}
    try:
        todo_resp = requests.get(f"{domain}api/todo/{todo_id}/")
        if todo_resp.status_code == 200:
            todo_data = todo_resp.json()
        else:
            messages.error(request, f"Failed to fetch To-Do item: {todo_resp.status_code}")
            return redirect("/todo/")
    except requests.exceptions.RequestException as e:
        messages.error(request, f"API fetch error: {e}")
        return redirect("/todo/")

    # Handle POST for update
    if request.method == "POST":
        data = {
            "todo_subject": request.POST.get("todo_subject"),
            "todo_content": request.POST.get("todo_content"),
            "todo_date": request.POST.get("todo_date"),
            "usertype_id": request.POST.get("usertypeid"),
            "user_id": request.POST.get("userid"),
            "financialyear_id": request.POST.get("financialyearid"),
            "company_code": request.POST.get("company_code"),
            "createdby": request.user.id if request.user.is_authenticated else None,
        }

        api_url = f"{domain}api/todo/update/{todo_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ To-Do item updated successfully.")
                return redirect("/todo/")
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating To-Do item: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'todo': todo_data,
        'financialyear': financialyear,
        'company': company,
        'usertypes': usertypes,
        'users': users,
    }

    return render(request, 'Admin/todoedit.html', context)

def tododelete(request, todo_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect('/todo/')

    api_url = f"{domain}api/todo/delete/{todo_id}/"
    try:
        response = requests.delete(api_url)

        if response.status_code == 204:
            messages.success(request, "✅ To-Do item deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error occurred while deleting: {error_message}")

    except requests.exceptions.RequestException as e:
        messages.error(request, f"API request error: {e}")

    return redirect('/todo/')

def usertype(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    usertypes_list = fetch_api_data(f"{domain}api/usertype/")
    usertypes_list = [ut for ut in usertypes_list if ut.get("usertype_name", "").lower() != "superadmin"]
    financialyear_list = fetch_api_data(f"{domain}api/financialyears/")
    company_list = fetch_api_data(f"{domain}api/companies/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "usertype_name": request.POST.get("usertype_name", ""),
            "financialyear_id": request.POST.get("financialyear_id", ""),
            "company_code": request.POST.get("company_code", ""),
            "createdby": request.user.id if request.user.is_authenticated else None,
        }
        try:
            response = requests.post(
                f"{domain}api/usertype/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Usertype added successfully.")
                return redirect("/usertype/")
            else:
                messages.error(request, f"❌ API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/usertype.html", {
        "usertypes": usertypes_list,
        "financialyear": financialyear_list,
        "company": company_list,
    })

def usertypeedit(request, usertype_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch dropdown data
    financialyear = fetch_api_data(f"{domain}api/financialyears/")
    company = fetch_api_data(f"{domain}api/companies/")

    # Fetch specific usertype record
    usertype = {}
    try:
        response = requests.get(f"{domain}api/usertype/{usertype_id}/")
        if response.status_code == 200:
            usertype = response.json()
        else:
            messages.error(request, f"Usertype with ID {usertype_id} not found.")
            return redirect("/usertype/")
    except requests.exceptions.RequestException as e:
        messages.error(request, f"API fetch error: {e}")
        return redirect("/usertype/")

    # Handle POST (Update)
    if request.method == "POST":
        data = {
            "usertype_name": request.POST.get("usertype_name"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
            "createdby": request.user.id if request.user.is_authenticated else None,
        }

        try:
            update_url = f"{domain}api/usertype/update/{usertype_id}/"
            response = requests.put(update_url, json=data, headers={"Content-Type": "application/json"})
            if response.status_code == 200:
                messages.success(request, "✅ Usertype updated successfully.")
                return redirect("/usertype/")
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Usertype: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        "usertype": usertype,
        "financialyear": financialyear,
        "company": company,
    }

    return render(request, "Admin/usertypeedit.html", context)

def usertypedelete(request, usertype_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect('/usertype/')

    api_url = f"{domain}api/usertype/delete/{usertype_id}/"

    try:
        response = requests.delete(api_url)

        if response.status_code == 204:
            messages.success(request, "✅ Usertype deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error occurred while deleting: {error_message}")

    except requests.exceptions.RequestException as e:
        messages.error(request, f"API request error: {str(e)}")

    return redirect('/usertype/')
 

def eventtype(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    events = fetch_api_data(f"{domain}api/eventtype/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financial_years = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "eventtype_name": request.POST.get("eventtype_name", ""),
            "company_code": request.POST.get("company_code", ""),
            "financialyear_id": request.POST.get("financialyear_id", ""),
            "createdby": request.session.get("UserId", "")
        }
        try:
            response = requests.post(
                f"{domain}api/eventtype/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Event Type saved successfully.")
                return redirect("/eventtype/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/eventtype.html", {
        "events": events,
        "companies": companies,
        "financial_years": financial_years,
    })

 
def eventtypeedit(request, eventtype_id):
    selectedEvent = get_object_or_404(Eventtype, eventtype_id=eventtype_id)

    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    companies = fetch_api_data(f"{domain}api/companies/")
    financial_years = fetch_api_data(f"{domain}api/financialyears/")

    if request.method == "POST":
        eventtype_name = request.POST.get("eventtype_name")
        company_code = request.POST.get("company_code")
        financialyear_id = request.POST.get("financialyear_id")

        data = {
            "eventtype_name": eventtype_name,
            "company_code": company_code,
            "financialyear_id": financialyear_id,
        }

        api_url = f"{domain}api/eventtype/update/{eventtype_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Event Type updated successfully.")
                return redirect('/eventtype/')
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Event Type: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'companies': companies,
        'financial_years': financial_years,
        'selectedEvent': selectedEvent,
    }

    return render(request, 'Admin/eventtypeedit.html', context)

def eventtypedelete(request, eventtype_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/eventtype/")

    api_url = f"{domain}api/eventtype/delete/{eventtype_id}/"
    try:
        response = requests.delete(api_url)
        if response.status_code == 204:
            messages.success(request, "✅ Event Type deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error deleting Event Type: {error_message}")
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect('/eventtype/')

def companies(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch dropdown and list data
    companies_list = fetch_api_data(f"{domain}api/companies/")
    countries = fetch_api_data(f"{domain}api/countries/")
    states = fetch_api_data(f"{domain}api/states/")

    currency = Currency.objects.all()
    timezones = Timezones.objects.all()

    # Handle POST request
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "company_name": request.POST.get("company_name", ""),
            "company_address": request.POST.get("company_address", ""),
            "company_email": request.POST.get("company_email", ""),
            "company_phone": request.POST.get("company_phone", ""),
            "company_mobile": request.POST.get("company_mobile", ""),
            "company_fax": request.POST.get("company_fax", ""),
            "company_contactperson": request.POST.get("company_contactperson", ""),
            "company_country": request.POST.get("company_country", ""),
            "company_state": request.POST.get("company_state", ""),
            "company_currency": request.POST.get("company_currency", ""),
            "company_registrationNumber": request.POST.get("company_registrationNumber", ""),
            "company_gstnumber": request.POST.get("company_gstnumber", ""),
            "company_timezone": request.POST.get("company_timezone", ""),
            "company_logo": request.POST.get("company_logo", ""),
        }

        api_url = f"{domain}api/companies/create/"
        try:
            response = requests.post(api_url, json=data, headers={"Content-Type": "application/json"})
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Company added successfully.")
                return redirect("/companies/")
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error adding Company: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        "company": companies_list,
        "countries": countries,
        "states": states,
        "currency": currency,
        "timezones": timezones,
    }

    return render(request, "Admin/companies.html", context)

def companiesedit(request, company_code):
    company = get_object_or_404(Company, company_code=company_code)

    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    countries = fetch_api_data(f"{domain}api/countries/")
    states = fetch_api_data(f"{domain}api/states/")
    timezones = Timezones.objects.all()
    currency = Currency.objects.all()

    if request.method == "POST":
        data = {
            "company_name": request.POST.get("company_name"),
            "company_address": request.POST.get("company_address"),
            "company_email": request.POST.get("company_email"),
            "company_phone": request.POST.get("company_phone"),
            "company_mobile": request.POST.get("company_mobile"),
            "company_fax": request.POST.get("company_fax"),
            "company_contactperson": request.POST.get("company_contactperson"),
            "company_country": request.POST.get("company_country"),
            "company_state": request.POST.get("company_state"),
            "company_currency": request.POST.get("company_currency"),
            "company_registrationNumber": request.POST.get("company_registrationNumber"),
            "company_gstnumber": request.POST.get("company_gstnumber"),
            "company_timezone": request.POST.get("company_timezone"),
            "company_logo": request.POST.get("company_logo"),
        }

        api_url = f"{domain}api/companies/edit/{company_code}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Company updated successfully.")
                return redirect('/companies/')
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Company: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'company': company,
        'countries': countries,
        'states': states,
        'timezones': timezones,
        'currency': currency,
    }

    return render(request, 'Admin/companiesedit.html', context)

def companiesdelete(request, company_code):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/companies/")

    api_url = f"{domain}api/companies/delete/{company_code}/"
    try:
        response = requests.delete(api_url)

        if response.status_code == 204:
            messages.success(request, "✅ Company deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error occurred while deleting: {error_message}")

    except Exception as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect('/companies/')


def payheadmaster(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    payheadmaster_list = fetch_api_data(f"{domain}api/payheadmaster/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST request
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "payheadname": request.POST.get("payheadname", ""),
            "description": request.POST.get("description", ""),
            "isadditionordeduction": request.POST.get("isadditionordeduction", ""),
            "financialyear_id": request.POST.get("financialyear_id", ""),
            "company_code": request.POST.get("company_code", ""),
        }
        try:
            response = requests.post(
                f"{domain}api/payheadmaster/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Pay Head Master added successfully.")
                return redirect("/payheadmaster/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/payheadmaster.html", {
        "payheadmaster": payheadmaster_list,
        "companies": companies,
        "financialyear": financialyear,
    })


def payheadmasteredit(request, payheadmaster_id):
    payheadmaster = Payheadmaster.objects.get(payheadmaster_id=payheadmaster_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
   
    context = {
        'payheadmaster': payheadmaster,
        'financialyear': financialyear,
        'company': company
    }
    
    if request.method == "POST":
        data = {
                "payheadname": request.POST.get("payheadname"),
                "description": request.POST.get("description"),
                "isadditionordeduction": request.POST.get("isadditionordeduction"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
            }
 
        api_url = f"{domain}api/payheadmaster/update/{payheadmaster_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "payheadmaster updated successfully")
            return redirect('/payheadmaster/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
           
            messages.error(request, error_message)
 
    return render(request, 'Admin/payheadmasteredit.html', context)

def payheadmasterdelete(request, payheadmaster_id):
    payheadmaster = Payheadmaster.objects.get(payheadmaster_id=payheadmaster_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
   
    context = {
        'payheadmaster': payheadmaster,
        'financialyear': financialyear,
        'company': company
    }
    
    
    api_url = f"{domain}api/payheadmaster/delete/{payheadmaster_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "payheadmaster deleted successfully")
    else:
        try:
            error_message = response.json().get("error", response.text.strip())
        except ValueError:
            error_message = response.text.strip()
        messages.error(request, error_message)
 
    return redirect('/payheadmaster/')

def designation(request):
    designation = Designation.objects.all()
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    division = Division.objects.all()
    department = Department.objects.all()
    jobcategory  = Jobcategory.objects.all()

    context = {
        'designation': designation,
        'financialyear': financialyear,
        'company': company,
        'division': division,
        'department': department,
        'jobcategory': jobcategory
    }
    
    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            data = {
                "designation_name": request.POST.get("designation_name"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
                "department_code": request.POST.get("department_code"),
                "division_code": request.POST.get("division_code"),
                "jobcategory_id": request.POST.get("jobcategory_id"),
            }
            
            api_url = f"{domain}api/designation/create/"
            response = requests.post(api_url, json=data)
            
            
            if response.status_code == 201:
                messages.success(request, "designation added successfully")
                return redirect('/designation/')
            else:
                try:
                    error_message = response.json()  # Try parsing JSON
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"  # Handle empty/invalid JSON

                messages.error(request, error_message)

    
    return render(request, 'Admin/designation.html', context)

def designationedit(request, designation_id):
    designation = Designation.objects.get(designation_id=designation_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    division = Division.objects.all()
    department = Department.objects.all()
    jobcategory  = Jobcategory.objects.all()

    context = {
        'designation': designation,
        'financialyear': financialyear,
        'company': company,
        'division': division,
        'department': department,
        'jobcategory': jobcategory
    }
 
    if request.method == "POST":
        data = {
                "designation_name": request.POST.get("designation_name"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
                "department_code": request.POST.get("department_code"),
                "division_code": request.POST.get("division_code"),
                "jobcategory_id": request.POST.get("jobcategory_id"),
            }
            
 
        api_url = f"{domain}api/designation/update/{designation_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "designation updated successfully")
            return redirect('/designation/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
           
            messages.error(request, error_message)
 
    return render(request, 'Admin/designationedit.html', context)

 
def designationdelete(request, designation_id):
    designation = Designation.objects.get(designation_id=designation_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    division = Division.objects.all()
    department = Department.objects.all()
    jobcategory  = Jobcategory.objects.all()

    context = {
        'designation': designation,
        'financialyear': financialyear,
        'company': company,
        'division': division,
        'department': department,
        'jobcategory': jobcategory
    }
    
    api_url = f"{domain}api/designation/delete/{designation_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "designation deleted successfully")
    else:
        try:
            error_message = response.json().get("error", response.text.strip())
        except ValueError:
            error_message = response.text.strip()
        messages.error(request, error_message)
 
    return redirect('/designation/')

def bankdetails(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/bankdetails/")

    # Fetch data
    bank_list = fetch_api_data(f"{domain}api/bankdetails/")
    financialyear_list = fetch_api_data(f"{domain}api/financialyears/")
    company_list = fetch_api_data(f"{domain}api/companies/")
    employee_list = fetch_api_data(f"{domain}api/employee/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "bank_name": request.POST.get("bank_name"),
            "employee_code": request.POST.get("employee_code"),
            "bank_address": request.POST.get("bank_address"),
            "bank_phone": request.POST.get("bank_phone"),
            "bank_branch": request.POST.get("bank_branch"),
            "bank_ifsc": request.POST.get("bank_ifsc"),
            "bank_accountno": request.POST.get("bank_accountno"),
            "bank_ddpayableaddress": request.POST.get("bank_ddpayableaddress"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
        }
        try:
            response = requests.post(
                f"{domain}api/bankdetails/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Bank details added successfully.")
                return redirect("/bankdetails/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Payroll/bankdetails.html", {
        "bankdetails": bank_list,
        "financialyear": financialyear_list,
        "company": company_list,
        "employee": employee_list,
    })

def bankdetailsedit(request, bankdetails_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return {}

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/bankdetails/")

    # Fetch data
    bankdetail = fetch_api_data(f"{domain}api/bankdetails/{bankdetails_id}/")
    financialyear_list = fetch_api_data(f"{domain}api/financialyears/")
    company_list = fetch_api_data(f"{domain}api/companies/")
    employee_list = fetch_api_data(f"{domain}api/employee/")

    # Handle POST
    if request.method == "POST":
        data = {
            "bank_name": request.POST.get("bank_name"),
            "employee_code": request.POST.get("employee_code"),
            "bank_address": request.POST.get("bank_address"),
            "bank_phone": request.POST.get("bank_phone"),
            "bank_branch": request.POST.get("bank_branch"),
            "bank_ifsc": request.POST.get("bank_ifsc"),
            "bank_accountno": request.POST.get("bank_accountno"),
            "bank_ddpayableaddress": request.POST.get("bank_ddpayableaddress"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
        }
        try:
            response = requests.put(
                f"{domain}api/bankdetails/update/{bankdetails_id}/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                messages.success(request, "✅ Bank details updated successfully.")
                return redirect("/bankdetails/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Payroll/bankdetailsedit.html", {
        "bankdetails": bankdetail,
        "financialyear": financialyear_list,
        "company": company_list,
        "employee": employee_list,
    })

def bankdetailsdelete(request, bankdetails_id):
    bankdetail = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
    print("bankdetails_id", bankdetails_id)

    api_url = f"{domain}api/bankdetails/delete/{bankdetails_id}/"
    print("api_url", api_url)

    response = requests.delete(api_url)
    bankdetail.delete()
    if response.status_code == 204:
        messages.success(request, "Bank details deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/bankdetails/')

def assignloan(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain_setting = Settings.objects.filter(setting_name='domain').first()
        domain = domain_setting.setting_value
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    assignloan_list = fetch_api_data(f"{domain}api/assignloan/")
    financialyear_list = fetch_api_data(f"{domain}api/financialyears/")
    company_list = fetch_api_data(f"{domain}api/companies/")
    employee_list = fetch_api_data(f"{domain}api/employee/")
    designation_list = fetch_api_data(f"{domain}api/designation/")
    addloans_list = fetch_api_data(f"{domain}api/addloans/")

    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "addloans_id": request.POST.get("addloans_id"),
            "employee_code": request.POST.get("employee_code"),
            "designation_id": request.POST.get("designation_id"),
            "interest_rate": request.POST.get("interest_rate"),
            "duration": request.POST.get("duration"),
            "amount": request.POST.get("amount"),
            "company_code": request.POST.get("company_code"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "deduction_period": request.POST.get("deduction_period"),
        }

        try:
            response = requests.post(
                f"{domain}api/assignloan/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Loan assigned successfully.")
                return redirect("/assignloan/")
            else:
                try:
                    error = response.json()
                except ValueError:
                    error = response.text
                messages.error(request, f"API Error: {error}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Payroll/Assignloan.html", {
        "assignloan": assignloan_list,
        "financialyear": financialyear_list,
        "company": company_list,
        "employee": employee_list,
        "designation": designation_list,
        "addloans": addloans_list,
        "settings": Settings.objects.all(),  # Optional, if needed in template
    })


def assignloanedit(request, assignloan_id):
    assignloan = Assignloan.objects.get(assignloan_id=assignloan_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    employee = Employee.objects.all()
    designation = Designation.objects.all()         
    addloans = Addloans.objects.all()     
    context = {
        'assignloan': assignloan,
        'financialyear': financialyear,
        'company': company,
        'employee':employee,
        'designation':designation,
        'addloans':addloans
    }
   
 
    if request.method == "POST":
        data = {
                "addloans_id": request.POST.get("addloans_id"),
                "employee_code": request.POST.get("employee_code"),
                "designation_id": request.POST.get("designation_id"),
                "interest_rate": request.POST.get("interest_rate"),
                "duration": request.POST.get("duration"),
                "amount": request.POST.get("amount"),
                "company_code": request.POST.get("company_code"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "deduction_period": request.POST.get("deduction_period"),
            }
 
        api_url = f"{domain}api/assignloan/update/{assignloan_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "assignloan updated successfully")
            return redirect('/assignloan/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
           
            messages.error(request, error_message)
 
    return render(request, 'Payroll/Assignloanedit.html', context)

def assignloandelete(request, assignloan_id):
    try:
        domain_setting = Settings.objects.filter(setting_name='domain').first()
        domain = domain_setting.setting_value
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/assignloan/")

    api_url = f"{domain}api/assignloan/delete/{assignloan_id}/"
    try:
        response = requests.delete(api_url)
        if response.status_code == 204:
            messages.success(request, "✅ Assign Loan deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error occurred while deleting: {error_message}")
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect("/assignloan/")

def jobtitle(request):
    jobtitle = Jobtitle.objects.all()
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()

    context = {
        'jobtitle': jobtitle,
        'financialyear': financialyear,
        'company': company
    }

    if request.method == "POST":
        submitType = request.POST.get("submitType")

        if submitType == "Save":
            data = {
                "jobtitle_title": request.POST.get("jobtitle_title"),
                "jobtitle_description": request.POST.get("jobtitle_description"),
                "jobtitle_specification": request.POST.get("jobtitle_specification"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
                "employee_code": request.POST.get("employee_code"),  # ✅ Required field
            }
            print("data", data)
            api_url = f"{domain}api/jobtitles/create/"
            response = requests.post(api_url, json=data)

            if response.status_code == 201:
                messages.success(request, "Jobtitle added successfully")
                return redirect('/jobtitle/')
            else:
                messages.error(request, f"Error: {response.json()}")

    return render(request, 'Recruitment/jobtitle.html', context)

def jobtitleedit(request, jobtitle_id):
    jobtitle = Jobtitle.objects.get(jobtitle_id=jobtitle_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
           
    context = {
        'jobtitle': jobtitle,
        'financialyear': financialyear,
        'company': company
    }
   
    if request.method == "POST":
        data = {
                "jobtitle_title": request.POST.get("jobtitle_title"),
                "jobtitle_description": request.POST.get("jobtitle_description"),
                "jobtitle_specification": request.POST.get("jobtitle_specification"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code")
                
            }
 
        api_url = f"{domain}api/jobtitles/update/{jobtitle_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "jobtitle updated successfully")
            return redirect('/jobtitle/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
           
            messages.error(request, error_message)
 
    return render(request, 'Recruitment/jobtitleedit.html', context)

def jobtitledelete(request, jobtitle_id):
    api_url = f"{domain}api/jobtitles/delete/{jobtitle_id}/"
    response = requests.delete(api_url)
    print("Delete view called for jobtitle_id:", jobtitle_id)


    if response.status_code == 204:
        messages.success(request, "Jobtitle deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/jobtitle/')

def employee_salary(request):
    # ✅ Utility to fetch API data
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"API Exception: {e}")
        return []

    # ✅ Get domain
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # ✅ Fetch dropdown and list data from APIs
    employeesalary_list = fetch_api_data(f"{domain}api/employeesalary/")
    designation_list = fetch_api_data(f"{domain}api/designation/")
    employee_list = fetch_api_data(f"{domain}api/employee/")
    financialyear_list = fetch_api_data(f"{domain}api/financialyears/")
    company_list = fetch_api_data(f"{domain}api/companies/")

    # ✅ Month list
    months = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]

    # ✅ Handle POST - Create new Employee Salary
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "designation_id": request.POST.get("designation_id", "").strip(),
            "employee_code": request.POST.get("employee_code", "").strip(),
            "month": request.POST.get("month", "").strip(),
            "date": request.POST.get("date", "").strip(),
            "year": request.POST.get("year", "").strip(),
            "financialyear_id": request.POST.get("financialyear_id", "").strip(),
            "company_code": request.POST.get("company_code", "").strip(),
        }

        try:
            response = requests.post(
                f"{domain}api/employeesalary/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Employee salary saved successfully.")
                return redirect("/employee_salary/")
            else:
                try:
                    error_message = response.json().get("error", response.text.strip())
                except Exception:
                    error_message = response.text.strip()
                messages.error(request, f"❌ API Error: {error_message}")
        except Exception as e:
            messages.error(request, f"🚨 Connection Error: {e}")

    # ✅ Render the page
    return render(request, "Payroll/employee_salary.html", {
        "employeesalary": employeesalary_list,
        "designation": designation_list,
        "employee": employee_list,
        "financialyear": financialyear_list,
        "company": company_list,
        "month": months,
    })

def employee_salaryedit(request, employeesalary_id):
    selectedSalary = get_object_or_404(Employeesalary, employeesalary_id=employeesalary_id)

    designation = Designation.objects.all()
    employee = Employee.objects.all()
    financialyear = Financialyear.objects.all()
    company = Company.objects.all()

    months = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    years = [str(y) for y in range(2020, dt.now().year + 5)]

    if request.method == "POST":
        data = {
            "designation_id": request.POST.get("designation_id"),
            "employee_code": request.POST.get("employee_code"),
            "month": request.POST.get("month"),
            "date": request.POST.get("date"),
            "year": request.POST.get("year"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
        }

        api_url = f"{domain}api/employeesalary/update/{employeesalary_id}/"
        response = requests.put(api_url, json=data)

        if response.status_code == 200:
            messages.success(request, "Employee salary updated successfully.")
            return redirect('/employee_salary/')
        else:
            try:
                error_message = response.json()
            except ValueError:
                error_message = f"Unexpected API response: {response.text.strip()}"
            messages.error(request, error_message)

    context = {
        'selectedSalary': selectedSalary,
        'designation': designation,
        'employee': employee,
        'financialyear': financialyear,
        'company': company,
        'months': months,
        'years': years,
    }

    return render(request, 'Payroll/employee_salaryedit.html', context)

def employee_salarydelete(request, employeesalary_id):
    api_url = f"{domain}api/employeesalary/delete/{employeesalary_id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "Employee salary deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."

        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/employee_salary/')

def vacancies(request):
    vacancy = Vacancy.objects.all()
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    employee = Employee.objects.all()
    jobcategory = Jobcategory.objects.all()         
    context = {
        'vacancy': vacancy,
        'financialyear': financialyear,
        'company': company,
        'employee':employee,
        'jobcategory':jobcategory
    }
   
    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            data = {
                "jobcategory_id": request.POST.get("jobcategory_id"),
                "vacancy_name": request.POST.get("vacancy_name"),
                "vacancy_description": request.POST.get("vacancy_description"),
                "employee_code": request.POST.get("employee_code"),
                "status": request.POST.get("status"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
                
            }
            
           
            api_url = f"{domain}api/vacancies/create/"
            response = requests.post(api_url, json=data)

            if response.status_code == 201:
                messages.success(request, "vacancies added successfully")
                return redirect('/vacancies/')
            else:
                try:
                    error_message = response.json()  # Try parsing JSON
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"  # Handle empty/invalid JSON

                messages.error(request, error_message)
    return render(request, 'Recruitment/vacancies.html',context)

def vacanciesedit(request, vacancy_id):
    vacancy = Vacancy.objects.get(vacancy_id=vacancy_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    employee = Employee.objects.all()
    jobcategory = Jobcategory.objects.all()         
    context = {
        'vacancy': vacancy,
        'financialyear': financialyear,
        'company': company,
        'employee':employee,
        'jobcategory':jobcategory
    }
   
 
    if request.method == "POST":
        data = {
                "jobcategory_id": request.POST.get("jobcategory_id"),
                "vacancy_name": request.POST.get("vacancy_name"),
                "vacancy_description": request.POST.get("vacancy_description"),
                "employee_code": request.POST.get("employee_code"),
                "status": request.POST.get("status"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
                
            }
 
        api_url = f"{domain}api/vacancies/update/{vacancy_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "vacancies updated successfully")
            return redirect('/vacancies/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
           
            messages.error(request, error_message)
 
    return render(request, 'Recruitment/vacanciesedit.html',context)

def vacanciesdelete(request, vacancy_id):
    vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
    vacancy.delete()
    messages.success(request, "Vacancy deleted successfully.")
    return redirect('vacancies')  # or use '/jobcategory/' if not using named URLs

def leaveapplications(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []
 
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
 
    leavecategory = Leavecategory.objects.all()
    financial_years = fetch_api_data(f"{domain}api/financialyears/")
    companies = fetch_api_data(f"{domain}api/companies/")
    leavedetails = fetch_api_data(f"{domain}api/leavedetails/")
    all_employees = fetch_api_data(f"{domain}api/employee/")
    user_id = request.session.get("UserId")
    if not user_id:
        messages.error(request, "Session expired or not logged in.")
        return redirect('/login/')
 
    try:
        user = Users.objects.get(user_id=user_id)
        employee_code = user.employee_code
    except Users.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('/login/')
 
    try:
        employee = Employee.objects.get(employee_code=employee_code)
        company_code = employee.company_code
    except Employee.DoesNotExist:
        messages.error(request, "Employee not found.")
        return redirect('/login/')
 
    selectedApplication = Leaveapplication.objects.filter(employee_code=employee_code)
 
    # Only approved applications - to calculate used leave
    approved_applications = selectedApplication.filter(status="Approved")
 
    leave_used_map = {}
    for app in approved_applications:
        if app.fromdate and app.todate:
            days = (app.todate - app.fromdate).days + 1
            leave_used_map[app.leavecategory_id] = leave_used_map.get(app.leavecategory_id, 0) + days
 
    leave_remaining = {}
    for cat in leavecategory:
        used = leave_used_map.get(cat.leavecategory_id, 0)
        total = cat.total_leaves or 0
        remaining = total - used
        leave_remaining[str(cat.leavecategory_id)] = {
            "name": cat.leavecategory_name,
            "remaining": remaining
        }
 
 
    # ✅ POST: Save leave application
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        try:
            from_date = request.POST.get("fromDate")
            to_date = request.POST.get("toDate")
            reason = request.POST.get("reason")
            leavecategory_id = request.POST.get("leavecategory_id")
            financialyear_id = request.POST.get("financialyear_id")
 
            if not (from_date and to_date and leavecategory_id and financialyear_id and reason):
                messages.error(request, "Please fill out all required fields.")
                return redirect('/leaveapplications/')
 
            leave_days_count = (
                dt.strptime(to_date, "%Y-%m-%d") - dt.strptime(from_date, "%Y-%m-%d")
            ).days + 1
 
            remaining = leave_remaining.get(str(leavecategory_id), {}).get("remaining", 0)
            if remaining <= 0:
                messages.error(request, "You cannot apply for this leave. No remaining leaves in this category.")
                return redirect('/leaveapplications/')
 
            data = {
                "submitType": "Save",
                "employeeCode": employee_code,
                "leavecategoryId": leavecategory_id,
                "fromDate": from_date,
                "toDate": to_date,
                "financialyear_id": financialyear_id,
                "companyCode": company_code,
                "reason": reason,
                "status": "Pending",
                "leave_days_count": leave_days_count,
                "createdby": user_id,
            }
 
            api_url = f"{domain}api/leaveapplications/create/"
            response = requests.post(api_url, json=data, headers={'Content-Type': 'application/json'})
 
            try:
                response_json = response.json()
            except requests.JSONDecodeError:
                response_json = {"error": response.text.strip()}
 
            if response.status_code == 201:
                messages.success(request, "Leave application added successfully!")
                return redirect('/leaveapplications/')
            else:
                messages.error(request, response_json.get("error", "Something went wrong while submitting."))
 
        except Exception as e:
            messages.error(request, f"Unexpected error: {str(e)}")
 
    context = {
        'leavecategory': leavecategory,
        'applications': selectedApplication,
        'company': companies,
        'financialyear': financial_years,
        'leavedetails': leavedetails,
        'leave_remaining': leave_remaining,
        "employee": all_employees
    }
 
    return render(request, "Leave Management/leaveapplication.html", context)
 

def leaveapplicationsedit(request, leaveapplication_id):
    selectedApplication = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
    leavecategory = Leavecategory.objects.all()
    financialyear = Financialyear.objects.all()
 
    if request.method == "POST":
        from_date = request.POST.get("fromDate")
        to_date = request.POST.get("toDate")
        leavecategory_id = request.POST.get("leavecategory_id")
        financialyear_id = request.POST.get("financialyear_id")
        reason = request.POST.get("reason")
        duration = request.POST.get("duration")
 
        # Validate inputs
        if not from_date or not to_date:
            messages.error(request, "From Date and To Date are required.")
        else:
            try:
                from_date_obj = dt.strptime(from_date, "%Y-%m-%d")
                to_date_obj = dt.strptime(to_date, "%Y-%m-%d")
                leave_days_count = (to_date_obj - from_date_obj).days + 1
 
                # Match keys with API expectations!
                data = {
                    "leavecategoryId": leavecategory_id,
                    "financialyearId": financialyear_id,
                    "fromDate": from_date,
                    "toDate": to_date,
                    "reason": reason,
                    "reason": reason,
                    "duration": duration,
                }
                print("data", data)
 
                api_url = f"{domain}api/leaveapplications/edit/{leaveapplication_id}/"
                response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
 
                if response.status_code == 200:
                    messages.success(request, "Leave Application updated successfully")
                    return redirect('/leaveapplications/')
                else:
                    try:
                        error_message = response.json().get("error", response.text.strip())
                    except ValueError:
                        error_message = response.text.strip()
                    messages.error(request, error_message)
 
            except ValueError as ve:
                messages.error(request, "Invalid date format. Please use YYYY-MM-DD.")
 
    context = {
        'selectedApplication': selectedApplication,
        'leavecategory': leavecategory,
        'financialyear': financialyear,
    }
    return render(request, 'Leave Management/leaveapplicationedit.html', context)
 
def leaveapplicationsdelete(request, leaveapplication_id):
    api_url = f"{domain}api/leaveapplications/delete/{leaveapplication_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "Leave application deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
 
        messages.error(request, f"Error occurred while deleting: {error_message}")
 
    return redirect('/leaveapplications/')
 
def states(request):
    return render(request, 'employee/states.html')


def employee_shift(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/employeeshift/")


    # Fetch data from APIs or DB
    shifts = fetch_api_data(f"{domain}api/employeeshifts/")
    company = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")
    employee = fetch_api_data(f"{domain}api/employee/")
    department = fetch_api_data(f"{domain}api/department/")
    workshifts = Workshift.objects.all()  # From DB

    # Handle POST request
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        employee_code_raw = request.POST.get("employee_code")
        if not employee_code_raw:
            messages.error(request, "Employee code is required.")
        else:
            data = {
                "employee_code": [employee_code_raw],
                "workshiftId": request.POST.get("workshift_id"),
                "startDate": request.POST.get("startdate"),
                "endDate": request.POST.get("enddate")
            }

            try:
                response = requests.post(
                    f"{domain}api/employeeshifts/assign/",
                    json=data,
                    headers={"Content-Type": "application/json"}
                )
                if response.status_code in [200, 201]:
                    messages.success(request, "✅ Employee shift assigned successfully.")
                    return redirect("/employeeshift/")
                else:
                    try:
                        error_message = response.json()
                    except ValueError:
                        error_message = f"Unexpected API response: {response.text.strip()}"
                    messages.error(request, error_message)
            except requests.exceptions.RequestException as e:
                messages.error(request, f"Connection Error: {str(e)}")

    context = {
        'shifts': shifts,
        'company': company,
        'financialyear': financialyear,
        'employee': employee,
        'department': department,
        'workshifts': workshifts,
    }

    return render(request, 'Employee/employee_shift.html', context)


def assignshift(request, employee_code):
    try:
        selected_shift = EmployeeShift.objects.filter(employee_code=employee_code).first()
    except EmployeeShift.DoesNotExist:
        selected_shift = None

    workshifts = Workshift.objects.all()
    financialyear = Financialyear.objects.all()
    company = Company.objects.all()
    employee = Employee.objects.all()
    department = Department.objects.all()
    emp = Employee.objects.filter(employee_code=employee_code).first()

    if request.method == "POST":
        workshift_id = request.POST.get("workshiftId")
        start_date = request.POST.get("startDate")
        end_date = request.POST.get("endDate")

        if not workshift_id or not start_date or not end_date:
            messages.error(request, "All fields are required.")
        else:
            try:
                start_date_obj = dt.strptime(start_date, "%Y-%m-%d").date()
                end_date_obj = dt.strptime(end_date, "%Y-%m-%d").date()

                # Save directly using Django ORM
                shift_obj, created = EmployeeShift.objects.update_or_create(
                    employee_code=employee_code,
                    defaults={
                        'workshift_id': workshift_id,
                        'startdate': start_date_obj,
                        'enddate': end_date_obj,
                        'company_code': emp.company_code if emp else None,
                        'department_code': emp.department_code if emp else None,
                        'createdon': dt.now(),
                        'createdby': request.user.id if request.user.is_authenticated else None
                    }
                )

                messages.success(request, "Employee shift saved successfully.")
                return redirect('/employeeshift/')

            except ValueError:
                messages.error(request, "Invalid date format. Please use YYYY-MM-DD.")

    context = {
        'selectedEmployeeShift': selected_shift,
        'workshifts': workshifts,
        'company': company,
        'financialyear': financialyear,
        'employee': employee,
        'department': department,
        'emp': emp
    }
    return render(request, 'Employee/assign_shift.html', context)

 
def fetch_api_data(request, url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            messages.error(request, f"API Error {response.status_code} at {url}")
    except Exception as e:
        messages.error(request, f"API Error: {e}")
    return []

 
def payrollProcessing(request):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
 
    # Fetch data from APIs
    salrydetail = fetch_api_data(request, f"{domain}api/salarydetail/")
    employee = fetch_api_data(request, f"{domain}api/employee/")
    company = fetch_api_data(request, f"{domain}api/companies/")
    months = Months.objects.all()  
    payhead = fetch_api_data(request, f"{domain}api/payheadmaster/")
 
    context = {
        'salrydetail': salrydetail,
        'employee': employee,
        'company': company,
        'months': months,
        'payhead': payhead
    }
 
    if request.method == "POST":
        month = request.POST.get("month")
        year = request.POST.get("year")
 
        if Salarydetail.objects.filter(month=month, year=year).exists():
            messages.error(request, f"Payroll for {month}/{year} has already been processed. Duplicate entries are not allowed.")
            return render(request, "Payroll/payrollProcessing.html", context)
 
        try:
            employees = Employee.objects.all()
            with connection.cursor() as cursor:
                for employee in employees:
                    employee_code = employee.employee_code
                    sql_call = 'CALL CalculateAndInsertNew_2(%s, %s, %s)'
                    cursor.execute(sql_call, (employee_code, month, year))
 
            messages.success(request, f"Payroll processing completed successfully for {month}/{year}.")
 
        except IntegrityError as e:
            messages.error(request, f"Process terminated due to integrity error: {e}")
 
        except DatabaseError as e:
            messages.error(request, f"Process terminated due to database error: {e}")
 
    return render(request, "Payroll/payrollProcessing.html", context)
 
def salarydetails(request):
    salarydetails_list = Salarydetails.objects.all()
    designations = Designation.objects.all()
    payheads = Payheadmaster.objects.all()
    companies = Company.objects.all()
    employees = Employee.objects.all()
    financial_years = Financialyear.objects.all()
 
    context = {
        'salarydetails': salarydetails_list,
        'designations': designations,
        'payheads': payheads,
        'companies': companies,
        'employees': employees,
        'financial_years': financial_years,
        'payheadmasters': payheads
    }
 
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "designation_id": int(request.POST.get("designation_id")),
            "payheadmaster_id": int(request.POST.get("payheadmaster_id")),
            "company_code": request.POST.get("company_code"),
            "employee_code": request.POST.get("employee_code"),
            "applicable_from": request.POST.get("applicable_from"),
            "applicable_to": request.POST.get("applicable_to"),
            "branch": request.POST.get("branch"),
            "bank_name": request.POST.get("bank_name"),
            "payment_mode": request.POST.get("payment_mode"),
            "financialyear_id": int(request.POST.get("financialyear_id")),
            "unit": request.POST.get("unit"),
            "type": request.POST.get("fix"),
        }
 
        user_id = request.session.get("UserId")
        if user_id:
            data["createdby"] = user_id
 
        print("Sending data to API:", data)
 
        api_url = f"{domain}api/salarydetails/create/"
        print ("api_url", api_url)
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }
 
        try:
            response = requests.post(api_url, json=data, headers=headers)
 
            if response.status_code in [200, 201]:
                messages.success(request, "Salary details added successfully.")
                return redirect("salarydetails")
            else:
                try:
                    error_message = response.json().get("error", "Creation failed.")
                except requests.exceptions.JSONDecodeError:
                    error_message = "Invalid response from server."
                messages.error(request, f"Error: {error_message}")
 
        except Exception as e:
            messages.error(request, f"API request failed: {str(e)}")
 
    return render(request, 'Payroll/salarydetails.html', context)
 
def salarydetailsedit(request, salarydetails_id):
    selectedSalary = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
    designations = Designation.objects.all()
    payheads = Payheadmaster.objects.all()
    companies = Company.objects.all()
    employees = Employee.objects.all()
    financial_years = Financialyear.objects.all()
 
    if request.method == "POST":
        data = {
            "designation_id": int(request.POST.get("designation_id")),
            "payheadmaster_id": int(request.POST.get("payheadmaster_id")),
            "company_code": request.POST.get("company_code"),
            "employee_code": request.POST.get("employee_code"),
            "applicable_from": request.POST.get("applicable_from"),
            "applicable_to": request.POST.get("applicable_to"),
            "branch": request.POST.get("branch"),
            "bank_name": request.POST.get("bank_name"),
            "payment_mode": request.POST.get("payment_mode"),
            "financialyear_id": int(request.POST.get("financialyear_id")),
            "unit": request.POST.get("unit"),
            "type": request.POST.get("fix"),
        }
 
        user_id = request.session.get("UserId")
        if user_id:
            data["modifiedby"] = user_id
 
        api_url = f"{domain}api/salarydetails/update/{salarydetails_id}/"
        response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
 
        if response.status_code == 200:
            messages.success(request, "Salary Details updated successfully.")
            return redirect('/salarydetails/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
            messages.error(request, error_message)
 
    context = {
        'selectedSalary': selectedSalary,
        'designations': designations,
        'payheads': payheads,
        'companies': companies,
        'employees': employees,
        'financial_years': financial_years,
    }
 
    return render(request, 'Payroll/salarydetailsedit.html', context)
 
 
def salarydetailsdelete(request, salarydetails_id):
    salary = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
 
    try:
        api_url = f"{domain}api/salarydetails/delete/{salarydetails_id}/"
        response = requests.delete(api_url)
 
        if response.status_code == 204:
            messages.success(request, "Salary Details deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Failed to delete.")
            except Exception:
                error_message = "Unexpected error occurred."
            messages.error(request, f"Error: {error_message}")
 
    except Exception as e:
        messages.error(request, f"API request failed: {str(e)}")
 
    return redirect('salarydetails')
 
def pfdetails(request):
    pfdetails = Pfdetails.objects.all()
    employee = Employee.objects.all()
    branches = PfDivisionalOffice.objects.all()
    states = States.objects.all()
 
    context = {
        'pfdetails': pfdetails,
        'employee': employee,
        'branches': branches,
        'states': states,
    }
 
    if request.method == "POST":
        data = {
            "employee_code": request.POST.get("employee_code"),
            "pf_number": request.POST.get("pf_number"),
            "u_a_n": request.POST.get("u_a_n"),
            "division_code": request.POST.get("division_code"),
            "state_code": request.POST.get("state_code"),
            "createdby": request.user.id if request.user.is_authenticated else None,
        }
 
        api_post_url = f"{domain}api/pfdetails/create/"
        response = requests.post(api_post_url, json=data)
 
        if response.status_code == 201:
            messages.success(request, "PF Detail added successfully!")
            return redirect('/pfdetails/')
        else:
            try:
                error_msg = response.json()
            except ValueError:
                error_msg = response.text
            messages.error(request, f"Error: {error_msg}")
 
    return render(request, 'Payroll/pfdetails.html', context)
  
def pfdetailsedit(request, pfdetails_id):
    pf_instance = get_object_or_404(Pfdetails, pfdetails_id = pfdetails_id)
    employee = Employee.objects.all()
    branches = PfDivisionalOffice.objects.all()
    states = States.objects.all()
 
    if request.method == "POST":
        data = {
            "pfdetails_id": pfdetails_id,
            "employee_code": request.POST.get("employee_code"),
            "pf_number": request.POST.get("pf_number"),
            "u_a_n": request.POST.get("u_a_n"),
            "branch_code": request.POST.get("branch_code"),
            "state_code": request.POST.get("state_code"),
            "createdby": request.user.id if request.user.is_authenticated else None,
        }
 
        api_url = f"{domain}api/pfdetails/update/{pfdetails_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "PF Detail updated successfully!")
            return redirect('/pfdetails/')
        else:
            try:
                error_msg = response.json()
            except ValueError:
                error_msg = response.text
            messages.error(request, f"Error: {error_msg}")
 
    context = {
        'pf': pf_instance,
        'employee': employee,
        'branches': branches,
        'states': states,
    }
    return render(request, 'Payroll/pfdetailsedit.html', context)
 
def pfdetailsdelete(request, pfdetails_id):
    pf_instance = get_object_or_404(Pfdetails, pfdetails_id=pfdetails_id)
    pf_instance.delete()
    messages.success(request, "pfdetails deleted successfully.")
    return redirect('pfdetails')  # or use '/jobcategory/' if not using named URLs
 
def employementstatus(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()  # Assuming list response
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    employement_status_list = fetch_api_data(f"{domain}api/employementstatus/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "employementstatus_name": request.POST.get("employementstatus_name", ""),
            "company_code": request.POST.get("company_code", ""),
            "financialyear_id": request.POST.get("financialyear_id", ""),
        }
        try:
            response = requests.post(
                f"{domain}api/employementstatus/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Employment Status saved successfully.")
                return redirect("/employementstatus/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Employee/employmentstatus.html", {
        "employement_status_list": employement_status_list,
        "companies": companies,
        "financialyear": financialyear,
    })

def employementstatusedit(request, employementstatus_id):
    employestatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)

    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    companies = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")

    if request.method == "POST":
        employementstatus_name = request.POST.get("employementstatus_name")
        company_code = request.POST.get("company_code")
        financialyear_id = request.POST.get("financialyear_id")

        data = {
            "employementstatus_name": employementstatus_name,
            "company_code": company_code,
            "financialyear_id": financialyear_id,
        }

        api_url = f"{domain}api/employementstatus/update/{employementstatus_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Employment Status updated successfully.")
                return redirect('/employementstatus/')
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Employment Status: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'companies': companies,
        'financialyear': financialyear,
        'employestatus': employestatus,
    }

    return render(request, 'Employee/employmentstatusedit.html', context)

def employementstatusdelete(request, employementstatus_id):
    api_url = f"{domain}api/employementstatus/delete/{employementstatus_id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "Employment status deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/employementstatus/')

def get_setting(setting_name, default=None):
    try:
        setting = Settings.objects.filter(setting_name=setting_name).first()
        if setting and setting.setting_value:
            return setting.setting_value.strip()  
        return default
    except Exception as e:
        print(f"⚠️ Error fetching setting '{setting_name}': {e}")
        return default

from django.core.mail import get_connection, EmailMessage

def send_custom_email(subject, message, to_email, company_code=None,
                      sender_user_id=None, sender_emp_code=None,
                      receiver_user_id=None, receiver_emp_code=None):
    """
    Sends a custom email using SMTP credentials from DB settings.
    """
 
    if get_setting('send_email', 'no').lower() != 'yes':
        print("🚫 Email sending is disabled in settings.")
        return False
 
    smtp_host = get_setting('smtp_host')
    smtp_port = int(get_setting('smtp_port'))
    smtp_username = get_setting('smtp_user')
    smtp_password = get_setting('smtp_password')
    smtp_use_ssl = get_setting('smtp_use_ssl', 'no').lower() == 'yes'
 
    if not smtp_host or not smtp_username or not smtp_password:
        print("❌ SMTP settings missing.")
        return False
 
    try:
        connection = get_connection(
            host=smtp_host,
            port=smtp_port,
            username=smtp_username,
            password=smtp_password,
            use_ssl=smtp_use_ssl
        )
 
        email = EmailMessage(
            subject=subject,
            body=message,
            from_email=smtp_username,
            to=[to_email],
            connection=connection
        )
        email.send()
        status = "sent"
        print(f"✅ Email sent to {to_email}")
 
    except Exception as e:
        print(f"❌ Email sending failed: {e}")
        status = "error"
 
    try:
        NotificationLog.objects.create(
            sender_user_id=sender_user_id or 0,
            sender_employee_code=sender_emp_code or '',
            receiver_user_id=receiver_user_id or 0,
            receiver_employee_code=receiver_emp_code or '',
            channel='email',
            recipient=to_email,
            subject=subject,
            message=message,
            status=status,
            created_on=now()
        )
        print("📌 Email NotificationLog saved.")
    except Exception as log_err:
        print("❌ Failed to save notification log:", log_err)
 
    return status == "sent"
 



def send_employee_welcome_email(first_name, username, password, to_email, company_code,
                                sender_user_id=None, sender_emp_code=None,
                                receiver_user_id=None, receiver_emp_code=None):

    if get_setting('send_email', 'no').lower() != 'yes':
        print("🚫 Email sending is disabled in settings.")
        return False

    smtp_host = get_setting('smtp_host')
    smtp_port = int(get_setting('smtp_port'))
    smtp_username = get_setting('smtp_user')
    smtp_password = get_setting('smtp_password')
    smtp_use_ssl = get_setting('smtp_use_ssl')

    if not smtp_username or not smtp_password:
        print("❌ Missing SMTP username or password in settings.")
        return False

    try:
        company = Company.objects.filter(company_code=company_code).first()
        company_name = company.company_name if company else "Your Company"

        subject = "Welcome to the Company!"
        body = (
            f"Hello {first_name},\n\n"
            f"Welcome to the {company_name} team!\n"
            f"Your employee profile has been successfully created in our system.\n\n"
            f"🔐 Login Credentials:\n"
            f"Username: {username}\n"
            f"Password: {password}\n\n"
            f"Please keep your credentials safe and do not share them with anyone.\n\n"
            f"Regards,\n"
            f"{company_name} HR Team"
        )

        connection = get_connection(
            host=smtp_host,
            port=smtp_port,
            username=smtp_username,
            password=smtp_password,
            use_ssl=smtp_use_ssl
        )

        email = EmailMessage(
            subject=subject,
            body=body,
            from_email=smtp_username,
            to=[to_email],
            connection=connection
        )
        email.send()
        status = "sent"
        print("✅ Welcome email sent successfully.")

    except Exception as e:
        print("❌ Email sending failed:", e)
        status = "error"

    try:
        print("📌 Logging email notification...")
        log = NotificationLog.objects.create(
            sender_user_id=sender_user_id or 0,
            sender_employee_code=sender_emp_code or '',
            receiver_user_id=receiver_user_id or 0,
            receiver_employee_code=receiver_emp_code or '',
            channel='email',
            recipient=to_email,
            subject=subject,
            message=body,
            status=status,
            created_on=now()
        )
        print(f"✅ NotificationLog entry created with ID: {log.id}")
    except Exception as log_err:
        print("❌ Failed to log notification:", log_err)

    return status == "sent"




def send_employee_whatsapp_message(mobile_number, message_body, company_code,
                                   sender_user_id=None, sender_emp_code=None,
                                   receiver_user_id=None, receiver_emp_code=None):
    """
    Sends a WhatsApp message using Fast2SMS if 'send_whatsapp' is enabled.
    The message body must be passed as a parameter.
    """

    if get_setting('send_whatsapp', 'no').lower() != 'yes':
        print("🚫 WhatsApp sending is disabled in settings.")
        return False

    try:
        # ✅ Compose WhatsApp request
        url = "https://www.fast2sms.com/dev/bulkV2"
        headers = {
            "authorization": "YOUR_FAST2SMS_API_KEY",
            "Content-Type": "application/x-www-form-urlencoded"
        }
        payload = {
            "route": "q",
            "message": message_body,
            "language": "english",
            "flash": "0",
            "numbers": mobile_number,
        }

        # Disabled until API approved
        # response = requests.post(url, data=payload, headers=headers)
        # print("📲 WhatsApp response:", response.json())

        status = "sent"
        print(f"✅ WhatsApp message prepared for {mobile_number}")

    except Exception as e:
        print("❌ WhatsApp sending failed:", e)
        status = "error"

    try:
        log = NotificationLog.objects.create(
            sender_user_id=sender_user_id or 0,
            sender_employee_code=sender_emp_code or '',
            receiver_user_id=receiver_user_id or 0,
            receiver_employee_code=receiver_emp_code or '',
            channel='whatsapp',
            recipient=mobile_number,
            subject="Employee Onboarding (WhatsApp)",
            message=message_body,
            status=status,
            created_on=now()
        )
        print(f"✅ NotificationLog (WhatsApp) entry created with ID: {log.id}")
    except Exception as log_err:
        print("❌ Failed to log WhatsApp notification:", log_err)

    return status == "sent"



def send_employee_sms_message(mobile_number, message_body, company_code,
                              sender_user_id=None, sender_emp_code=None,
                              receiver_user_id=None, receiver_emp_code=None):
    """
    Sends an SMS using Fast2SMS if 'send_sms' is enabled in the settings table.
    The actual message is passed as a parameter.
    """

    if get_setting('send_sms', 'no').lower() != 'yes':
        print("🚫 SMS sending is disabled in settings.")
        return False

    try:
        # ✅ Compose SMS request
        url = "https://www.fast2sms.com/dev/bulkV2"
        headers = {
            "authorization": "YOUR_FAST2SMS_API_KEY",  # Replace when approved
            "Content-Type": "application/x-www-form-urlencoded"
        }
        payload = {
            "route": "q",
            "message": message_body,
            "language": "english",
            "flash": "0",
            "numbers": mobile_number,
        }

        # Disabled until API approved
        # response = requests.post(url, data=payload, headers=headers)
        # print("📲 SMS response:", response.json())

        status = "sent"
        print(f"✅ SMS prepared for {mobile_number}")

    except Exception as e:
        print("❌ SMS sending failed:", e)
        status = "error"

    try:
        log = NotificationLog.objects.create(
            sender_user_id=sender_user_id or 0,
            sender_employee_code=sender_emp_code or '',
            receiver_user_id=receiver_user_id or 0,
            receiver_employee_code=receiver_emp_code or '',
            channel='sms',
            recipient=mobile_number,
            subject="Employee Onboarding (SMS)",
            message=message_body,
            status=status,
            created_on=now()
        )
        print(f"✅ NotificationLog (SMS) entry created with ID: {log.id}")
    except Exception as log_err:
        print("❌ Failed to log SMS notification:", log_err)

    return status == "sent"


def employee(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Master data from APIs
    employees = fetch_api_data(f"{domain}api/employee/")
    departments = fetch_api_data(f"{domain}api/department/")
    divisions = fetch_api_data(f"{domain}api/division/")
    designations = fetch_api_data(f"{domain}api/designation/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")
    user_types = fetch_api_data(f"{domain}api/usertype/")
    user_types = [ut for ut in user_types if ut.get("usertype_name") != "superadmin"]
    user_types_raw = fetch_api_data(f"{domain}api/usertype/")
    usertype_lookup = {ut["usertype_id"]: ut["usertype_name"].lower() for ut in user_types_raw}
    employees_raw = fetch_api_data(f"{domain}api/employee/")
    employees = [
        emp for emp in employees_raw
        if usertype_lookup.get(emp.get("usertype_id"), "") != "superadmin"
    ]

    if request.method == "POST" and request.POST.get("submitType") == "Save":
        try:
            photo_base64 = ""
            if 'photo' in request.FILES:
                photo_binary = request.FILES['photo'].read()
                photo_base64 = base64.b64encode(photo_binary).decode('utf-8')

            first_name = request.POST.get("first_name", "")
            username = request.POST.get("username", "")
            password = request.POST.get("password", "")
            employee_email = request.POST.get("email", "")
            mobile_number = request.POST.get("mobile", "")
            company_code = request.POST.get("company_code", "")

            employee_data = {
                "submitType": "Save",
                "employeeFirstName": first_name,
                "employeeMiddleName": request.POST.get("middle_name", ""),
                "employeeLastName": request.POST.get("last_name", ""),
                "employeeDob": request.POST.get("dob", None),
                "employeeJoiningDate": request.POST.get("joining_date", None),
                "employeeGender": request.POST.get("gender", ""),
                "employeeStatus": request.POST.get("status", ""),
                "usertype_id": request.POST.get("usertype_id", ""),
                "financialYearId": request.POST.get("financialyear_id", ""),
                "companyId": company_code,
                "designationId": request.POST.get("designation_id", ""),
                "departmentId": request.POST.get("department_code", ""),
                "divisionId": request.POST.get("division_code", ""),
                "employeeAddress1": request.POST.get("address1", ""),
                "employeeAddress2": request.POST.get("address2", ""),
                "employeeQualification": request.POST.get("qualification", ""),
                "employeeTotalExperience": request.POST.get("experience", ""),
                "employeeCountry": request.POST.get("country", ""),
                "employeeState": request.POST.get("state", ""),
                "employeeCity": request.POST.get("city", ""),
                "employeePincode": request.POST.get("pincode", ""),
                "employeePhone": request.POST.get("phone", ""),
                "employeeMobile": mobile_number,
                "employeeEmail": employee_email,
                "terminationDate": request.POST.get("termination_date", None),
                "terminationReason": request.POST.get("termination_reason", None),
                "employeePhoto": photo_base64,
                "domain": domain,
                "username": username,
                "password": password,
            }

            response = requests.post(f"{domain}api/employeelist/create/", data=employee_data)

            if response.status_code in [200, 201]:
                messages.success(request, "✅ Employee saved successfully.")

                sender_id = request.session.get("UserId")
                sender_code = request.session.get("EmployeeCode")

                # Step 1: Send Email
                try:
                    if employee_email and username and password:
                        sent = send_employee_welcome_email(
                            first_name, username, password, employee_email, company_code,
                            sender_user_id=sender_id,
                            sender_emp_code=sender_code
                        )
                        print(f"📧 Email sending status: {sent}")
                except Exception as e:
                    print(f"❌ Email sending exception: {e}")

                # Step 2: WhatsApp Message
                try:
                    whatsapp_msg = (
                        f"👋 Hello {first_name},\n"
                        f"Welcome to our company. Your username is {username}.\n"
                        f"Check your email for login details!"
                    )
                    send_employee_whatsapp_message(
                        mobile_number=mobile_number,
                        message_body=whatsapp_msg,
                        company_code=company_code,
                        sender_user_id=sender_id,
                        sender_emp_code=sender_code,
                        receiver_user_id=None,
                        receiver_emp_code=None
                    )
                except Exception as e:
                    print(f"❌ WhatsApp sending exception: {e}")

                # Step 3: SMS Message
                try:
                    sms_msg = (
                        f"Hello {first_name}, welcome to our team. "
                        f"Your login is {username}. Check your email for details."
                    )
                    send_employee_sms_message(
                        mobile_number=mobile_number,
                        message_body=sms_msg,
                        company_code=company_code,
                        sender_user_id=sender_id,
                        sender_emp_code=sender_code,
                        receiver_user_id=None,
                        receiver_emp_code=None
                    )
                except Exception as e:
                    print(f"❌ SMS sending exception: {e}")

                return redirect("/employees/")

            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")

        except Exception as e:
            messages.error(request, f"Error saving employee: {e}")

    return render(request, "Employee/employee.html", {
        "employee": employees,
        "department": departments,
        "divisions": divisions,
        "designation": designations,
        "company": companies,
        "financialyear": financialyears,
        "user_types": user_types,
    })


 

def edit_employee(request, employee_code):
    selectedEmployee = get_object_or_404(Employee, employee_code=employee_code)
 
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []
 
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
 
    # Master data from APIs
    departments = fetch_api_data(f"{domain}api/department/")
    divisions = fetch_api_data(f"{domain}api/division/")
    designations = fetch_api_data(f"{domain}api/designation/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")
    user_types = fetch_api_data(f"{domain}api/usertype/")
    users = fetch_api_data(f"{domain}api/users/")
 
    if request.method == "POST":
        try:
            with transaction.atomic():
                # Update fields from POST data
                selectedEmployee.employee_firstname = request.POST.get("first_name")
                selectedEmployee.employee_middlename = request.POST.get("middle_name")
                selectedEmployee.employee_lastname = request.POST.get("last_name")
                selectedEmployee.employee_dob = request.POST.get("dob") or None
                selectedEmployee.employee_joiningdate = request.POST.get("joining_date") or None
                selectedEmployee.employee_gender = request.POST.get("gender")
                selectedEmployee.employee_status = request.POST.get("status")
                selectedEmployee.usertype_id = request.POST.get("user_type")
                selectedEmployee.company_code = request.POST.get("company_code")
                selectedEmployee.financialyear_id = int(request.POST.get("financialyear_id") or 0)
                selectedEmployee.designation_id = int(request.POST.get("designation_id") or 0)
                selectedEmployee.department_code = request.POST.get("department_code")
                selectedEmployee.division_code = request.POST.get("division_code")
                selectedEmployee.employee_address1 = request.POST.get("address1")
                selectedEmployee.employee_address2 = request.POST.get("address2")
                selectedEmployee.employee_country = request.POST.get("country")
                selectedEmployee.employee_state = request.POST.get("state")
                selectedEmployee.employee_city = request.POST.get("city")
                selectedEmployee.employee_pincode = request.POST.get("pincode")
                selectedEmployee.employee_qualification = request.POST.get("qualification")
                selectedEmployee.employee_totalexperiance = request.POST.get("experience")
                selectedEmployee.employee_phone = request.POST.get("phone")
                selectedEmployee.employee_mobile = request.POST.get("mobile")
                selectedEmployee.employee_email = request.POST.get("email")
                selectedEmployee.updatedon = now()
 
                # Save only these fields to avoid touching binary/photo data
                selectedEmployee.save(update_fields=[
                    'employee_firstname', 'employee_middlename', 'employee_lastname',
                    'employee_dob', 'employee_joiningdate', 'employee_gender',
                    'employee_status', 'usertype_id', 'company_code',
                    'financialyear_id', 'designation_id', 'department_code',
                    'division_code', 'employee_address1', 'employee_address2',
                    'employee_country', 'employee_state', 'employee_city',
                    'employee_pincode', 'employee_qualification',
                    'employee_totalexperiance', 'employee_phone', 'employee_mobile',
                    'employee_email', 'updatedon'
                ])
 
                messages.success(request, "Employee updated successfully.")
                return redirect('/employees/')
 
        except Exception as e:
            messages.error(request, f"Error updating employee: {e}")
 
    context = {
        'selectedEmployee': selectedEmployee,
        'companies': companies,
        'financialyear': financialyear,
        'designation': designations,
        'department': departments,
        'division': divisions,
        'user_types': user_types,
        'users': users,
    }
 
    return render(request, 'Employee/employee_edit.html', context)
 


@csrf_exempt
def weeklyoff(request):
    domain = get_domain()
    weekdays = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

    # 🔄 POST: Create weekly off using API
    if request.method == 'POST':
        company_code = request.POST.get('CompanyId')
        day = request.POST.get('weekly_off')

        if company_code and day:
            try:
                payload = {
                    "company_code": company_code,
                    "day": day,
                    "createdon": str(now()),
                    "createdby": request.user.id if request.user.is_authenticated else None
                }

                api_url = f"{domain}api/weeklyoff/create/"
                response = requests.post(api_url, json=payload)

                if response.status_code == 201:
                    messages.success(request, "Weekly Off added successfully.")
                else:
                    try:
                        error = response.json()
                    except:
                        error = response.text
                    messages.error(request, f"Error from API: {error}")

            except Exception as e:
                messages.error(request, f"API Error: {str(e)}")

        return redirect('weeklyoff')

    # ✅ GET: Fetch data from APIs
    try:
        companies_response = requests.get(f"{domain}api/companies/")
        weeklyoff_response = requests.get(f"{domain}api/weeklyoff/")

        companies = companies_response.json() if companies_response.status_code == 200 else []
        weeklyoffs = weeklyoff_response.json() if weeklyoff_response.status_code == 200 else []

    except Exception as e:
        companies = []
        weeklyoffs = []
        messages.error(request, f"API Error: {str(e)}")

    # 🧠 Enrich weeklyoff data with company names
    enriched_records = []
    for record in weeklyoffs:
        company = next((c for c in companies if c.get("company_code") == record.get("company_code")), None)
        record["company_name"] = company.get("company_name") if company else "N/A"
        enriched_records.append(record)

    return render(request, 'Employee/weeklyoff.html', {
        'weeklyoff': enriched_records,
        'weekdays': weekdays,
        'employees': companies
    })



@csrf_exempt
def weeklyoffedit(request, weeklyoff_id):
    domain = get_domain()
    weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

    # Step 1: Fetch weekly off record and companies via API
    try:
        weekly_off_url = f"{domain}api/weeklyoff/{weeklyoff_id}/"
        companies_url = f"{domain}api/companies/"

        weekly_off_response = requests.get(weekly_off_url)
        companies_response = requests.get(companies_url)

        if weekly_off_response.status_code != 200:
            messages.error(request, "Weekly off record not found via API.")
            return redirect("/weeklyoff/")

        weekly_off = weekly_off_response.json()
        company_list = companies_response.json() if companies_response.status_code == 200 else []

    except Exception as e:
        messages.error(request, f"API Error: {str(e)}")
        return redirect("/weeklyoff/")

    # Step 2: Handle form submission
    if request.method == "POST":
        data = {
            "company_code": request.POST.get("company_code"),
            "day": request.POST.get("weekly_off"),
            "status": request.POST.get("status", "Active"),
        }

        try:
            update_url = f"{domain}api/weeklyoff/update/{weeklyoff_id}/"
            response = requests.post(update_url, json=data)

            if response.status_code == 200:
                messages.success(request, "✅ Weekly Off updated successfully.")
                return redirect("/weeklyoff/")
            else:
                try:
                    error = response.json()
                except:
                    error = response.text
                messages.error(request, f"Update failed: {error}")

        except Exception as e:
            messages.error(request, f"API Error: {str(e)}")

    return render(request, "Employee/weeklyoffedit.html", {
        "weekly_off": weekly_off,
        "company": company_list,
        "selectedWeeklyOff": weekly_off,
        "weekdays": weekdays,
    })
    


def weeklyoffdelete(request, weeklyoff_id):
    try:
        weeklyoff = get_object_or_404(Weeklyoff, id=weeklyoff_id)
        weeklyoff.delete()
        messages.success(request, "✅ Weekly Off deleted successfully.")
    except Exception as e:
        messages.error(request, f"❌ Error deleting Weekly Off: {e}")

    return redirect("/weeklyoff/")





def payable_type(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"API Fetch Error: {e}")
        return []

    # Get domain
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Configuration Error: {e}")
        return redirect("/")

    # Fetch initial data for dropdowns and table
    payable_types = fetch_api_data(f"{domain}api/payabletype/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financial_years = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST request for creating new payable type
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        try:
            # Cast to proper data types
            financialyear_id = int(request.POST.get("financialyear_id", "0"))
            created_by = int(request.session.get("UserId", 0))  # If session-based user tracking

            data = {
                "payabletype_name": request.POST.get("payable_name", "").strip(),
                "company_code": request.POST.get("company_code", "").strip(),
                "financialyear_id": financialyear_id,
                "createdby": created_by,
            }

            response = requests.post(
                f"{domain}api/payabletype/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )

            if response.status_code in [200, 201]:
                messages.success(request, "✅ Payable Type saved successfully.")
                return redirect("/payable_type/")
            else:
                try:
                    error_detail = response.json()
                except Exception:
                    error_detail = response.text
                messages.error(request, f"❌ API Error: {response.status_code} - {error_detail}")

        except ValueError:
            messages.error(request, "❌ Invalid input: Financial Year or User ID must be a number.")
        except Exception as e:
            messages.error(request, f"🚨 Submission Error: {e}")

    # Render page with context
    return render(request, "Payroll/payable_type.html", {
        "payable_types": payable_types,
        "companies": companies,
        "financial_years": financial_years,
    })


 
def payable_typeedit(request, payabletype_id):
    selectedPayableType = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
 
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []
 
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
 
    companies = fetch_api_data(f"{domain}api/companies/")
    financial_years = fetch_api_data(f"{domain}api/financialyears/")
 
    if request.method == "POST":
        payabletype_name = request.POST.get("payable_name")
        company_code = request.POST.get("company_code")
        financialyear_id = request.POST.get("financial_year")
 
        data = {
            "payabletype_name": payabletype_name,
            "company_code": company_code,
            "financialyear_id": financialyear_id,
        }
 
        api_url = f"{domain}api/payabletype/update/{payabletype_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Payable Type updated successfully.")
                return redirect('/payable_type/')
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Payable Type: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")
 
    context = {
        'selectedPayableType': selectedPayableType,
        'companies': companies,
        'financial_years': financial_years,
    }
 
    return render(request, 'Payroll/payable_typeedit.html', context)
 
def payable_typedelete(request, payabletype_id):
    api_url = f"{domain}api/payabletype/delete/{payabletype_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "Payable Type deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
 
        messages.error(request, f"Error occurred while deleting: {error_message}")
 
    return redirect('/payable_type/')
 
 


def attendance(request):
    return render(request, 'Attendance/attendance.html')
 
# def assignloan(request):
#     assignloans = Assignloan.objects.all()
#     financialyear = Financialyear.objects.all()
#     company = Company.objects.all()
#     employees = Employee.objects.all()
 
#     context = {
#         'assignloans': assignloans,
#         'financialyear': financialyear,
#         'company': company,
#         'employees': employees,
#     }
 
#     if request.method == "POST":
#         data = {
#             "employee_code": request.POST.get("employee_code"),
#             "designation_id": request.POST.get("designation_id"),
#             "interest_rate": request.POST.get("interest_rate"),
#             "duration": request.POST.get("duration"),
#             "amount": request.POST.get("amount"),
#             "deduction_period": request.POST.get("deduction_period"),
#             "company_code": request.POST.get("company_code"),
#             "financialyear_id": request.POST.get("financialyear_id"),
#         }
 
#         # Call your API to create Assign Loan
#         api_url = f"{domain}api/assignloan/create/"
#         try:
#             response = requests.post(api_url, json=data)
 
#             if response.status_code == 201:
#                 messages.success(request, "Assign Loan added successfully.")
#                 return redirect('/assignloan/')
#             else:
#                 try:
#                     error_message = response.json()
#                 except ValueError:
#                     error_message = f"Unexpected API response: {response.text.strip()}"
#                 messages.error(request, error_message)
 
#         except requests.exceptions.RequestException as e:
#             messages.error(request, f"API Request failed: {str(e)}")
 
#     return render(request, 'Payroll/Assignloan.html', context)
 
# from django.shortcuts import render, redirect
# from django.contrib import messages
# import requests
# from .models import Assignloan, Financialyear, Company, Employee  # adjust imports based on your structure
 
# def assignloanedit(request, assignloan_id):
#     try:
#         assignloan = Assignloan.objects.get(id=assignloan_id)
#     except Assignloan.DoesNotExist:
#         messages.error(request, "Assign loan record not found.")
#         return redirect('/assignloan/')
 
#     financialyear = Financialyear.objects.all()
#     company = Company.objects.all()
#     employees = Employee.objects.all()
 
#     context = {
#         'assignloan': assignloan,
#         'financialyear': financialyear,
#         'company': company,
#         'employees': employees,
#     }
 
#     if request.method == "POST":
#         data = {
#             "employee_code": request.POST.get("employee_code"),
#             "designation_id": request.POST.get("designation_id"),
#             "interest_rate": request.POST.get("interest_rate"),
#             "duration": request.POST.get("duration"),
#             "amount": request.POST.get("amount"),
#             "deduction_period": request.POST.get("deduction_period"),
#             "company_code": request.POST.get("company_code"),
#             "financialyear_id": request.POST.get("financialyear_id"),
#         }
 
#         api_url = f"{domain}api/assignloan/update/{assignloan_id}/"
#         try:
#             response = requests.put(api_url, json=data)
 
#             if response.status_code == 200:
#                 messages.success(request, "Assign Loan updated successfully.")
#                 return redirect('/assignloan/')
#             else:
#                 try:
#                     error_message = response.json().get("error", response.text.strip())
#                 except ValueError:
#                     error_message = response.text.strip()
#                 messages.error(request, error_message)
 
#         except requests.exceptions.RequestException as e:
#             messages.error(request, f"API Request failed: {str(e)}")
 
#     return render(request, 'Payroll/Assignloanedit.html', context)
 
 
# def assignloandelete(request, assignloan_id):
#     # Check if the assign loan is being used somewhere (optional - depends on your business logic)
#     # For example, if you have an EMI table referencing it, you can add a check here
 
#     api_url = f"{domain}api/assignloan/delete/{assignloan_id}/"
#     response = requests.delete(api_url)
 
 
#     if response.status_code == 204:
#         messages.success(request, "Assign Loan deleted successfully.")
#     else:
#         try:
#             error_message = response.json().get("error", "Unknown error.")
#         except ValueError:
#             error_message = response.text or "Unknown error occurred."
 
#         messages.error(request, f"Error occurred while deleting: {error_message}")
 
#     return redirect('/assignloan/')
 

 


def department(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()  # Ensure this function is defined elsewhere
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
    departments = fetch_api_data(f"{domain}api/department/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financial_years = fetch_api_data(f"{domain}api/financialyears/")

    context = {
        'department': departments,
        'company': companies,
        'financialyear': financial_years,
    }
   
    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            data = {
                " department_code": request.POST.get(" department_code"),
                "department_name": request.POST.get("department_name"),
                "financial_year_id": request.POST.get("financial_year_id"),
                "company_code": request.POST.get("company_code"),
               
            }
           
            api_url = f"{domain}api/department/create/"
            response = requests.post(api_url, json=data)
 
            
            if response.status_code == 201:
                messages.success(request, "Loan added successfully")
                return redirect('/department/')
            else:
                try:
                    error_message = response.json()  # Try parsing JSON
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"  # Handle empty/invalid JSON
 
                messages.error(request, error_message)
   
    return render(request, 'Admin/department.html', context)
 



def Appraisal(request):
    return render(request, 'Admin/Appraisal.html')
def Attendance(request):
    return render(request, 'Admin/Attendance.html')
def Approval(request):
    return render(request, 'Admin/Approval.html')
def Application(request):
    return render(request, 'Admin/Application.html')



def leavecategory(request):
    leavecategory = Leavecategory.objects.all()
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
 
    context = {
        'leavecategory': leavecategory,
        'financialyear': financialyear,
        'company': company,
 
    }
   
    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            data = {
                "leavecategory_name": request.POST.get("leavecategory_name"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
               
            }
           
         
            api_url = f"{domain}api/leavecategories/create/"
            response = requests.post(api_url, json=data)
 
            if response.status_code == 201:
                messages.success(request, "leavecategory added successfully")
                return redirect('/leavecategory/')
            else:
                try:
                    error_message = response.json()  # Try parsing JSON
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"  # Handle empty/invalid JSON
 
                messages.error(request, error_message)
   
    return render(request, 'Leave Management/leavecateogry.html',context)
 
 
def leavecategoryedit(request, leavecategory_id):
    try:
        leavecategory = Leavecategory.objects.get(leavecategory_id=leavecategory_id)
    except Leavecategory.DoesNotExist:
        messages.error(request, "Leave category not found.")
        return redirect('/leavecategory/')
 
    financialyear = Financialyear.objects.all()
    company = Company.objects.all()
 
    context = {
        'leavecategory': leavecategory,
        'financialyear': financialyear,
        'company': company,
    }
 
    if request.method == "POST":
        data = {
            "leavecategory_name": request.POST.get("leavecategory_name"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
        }
 
        api_url = f"{domain}api/leavecategories/edit/{leavecategory_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "Leave category updated successfully")
            return redirect('/leavecategory/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
 
            messages.error(request, error_message)
 
    return render(request, 'Leave Management/leavecategoryedit.html', context)
 
 
def leavecategorydelete(request, leavecategory_id):
    api_url = f"{domain}api/leavecategories/delete/{leavecategory_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "Leave category deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
 
        messages.error(request, f"Error occurred while deleting: {error_message}")
 
    return redirect('/leavecategory/')



def leavedetails(request):
    user_id = request.session.get("UserId")
    leavecategory = Leavecategory.objects.all()
    if not user_id:
        messages.error(request, "User session expired. Please login again.")
        return redirect('/login/')

    # ✅ Get employee_code from Users table
    try:
        user = Users.objects.get(user_id=user_id)
        employee_code = user.employee_code
    except Users.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('/login/')

    # ✅ Get company_code from Employee table
    try:
        employee = Employee.objects.get(employee_code=employee_code)
        company_code = employee.company_code
    except Employee.DoesNotExist:
        messages.error(request, "Employee not found.")
        return redirect('/login/')

    try:
        designations_response = requests.get(f"{domain}api/designation/")
        financialyears_response = requests.get(f"{domain}api/financialyears/")
        companies_response = requests.get(f"{domain}api/companies/")
        leavedetails_response = requests.get(f"{domain}api/leavedetails/")
        designations = designations_response.json() if designations_response.status_code == 200 else []
        financial_years = financialyears_response.json() if financialyears_response.status_code == 200 else []
        companies = companies_response.json() if companies_response.status_code == 200 else []
        leavedetails_list = leavedetails_response.json() if leavedetails_response.status_code == 200 else []

    except Exception as e:
        messages.error(request, f"Error fetching data from APIs: {str(e)}")
        leavecategory = designations = financial_years = companies = leavedetails_list = []

    if request.method == "POST":
        submitType = request.POST.get("submitType")
        if submitType == "Save":
            try:
                data = {
                    "submitType": submitType,
                    "leavecategory_id": request.POST.get("category_id"),
                    "designation_id": request.POST.get("designation_id"),
                    "count": request.POST.get("count"),
                    "financialyear_id": request.POST.get("financialyear_id"),
                    "company_code": request.POST.get("company_code"),
                    "createdby": user_id
                }

                api_url = f"{domain}api/leavedetails/create/"
                response = requests.post(api_url, json=data, headers={'Content-Type': 'application/json'})

                try:
                    response_json = response.json()
                except requests.JSONDecodeError:
                    response_json = {"error": response.text.strip()}

                if response.status_code == 201:
                    messages.success(request, "Leave Details added successfully.")
                    return redirect("/leavedetails/")
                else:
                    messages.error(request, response_json.get("error", "Failed to add leave details"))

            except Exception as e:
                messages.error(request, f"Error occurred: {str(e)}")

    context = {
        'leavecategory': leavecategory,
        'designation': designations,
        'financialyear': financial_years,
        'company': companies,
        'leavedetails': leavedetails_list,
    }

    return render(request, "Leave Management/leavedetails.html", context)

def edit_leavedetails(request, id):
    user_id = request.session.get("UserId")
    if not user_id:
        messages.error(request, "User session expired. Please login again.")
        return redirect('/login/')

    # Get employee_code from Users
    try:
        user = Users.objects.get(user_id=user_id)
        employee_code = user.employee_code
    except Users.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('/login/')

    # Get company_code from Employee
    try:
        employee = Employee.objects.get(employee_code=employee_code)
        company_code = employee.company_code
    except Employee.DoesNotExist:
        messages.error(request, "Employee not found.")
        return redirect('/login/')

    # Fetch dropdown options using API (except leavecategory from DB like in main view)
    leavecategory = Leavecategory.objects.all()  # From DB, same as in leavedetails view

    try:
        designations_response = requests.get(f"{domain}api/designation/")
        financialyears_response = requests.get(f"{domain}api/financialyears/")
        companies_response = requests.get(f"{domain}api/companies/")
        designations = designations_response.json() if designations_response.status_code == 200 else []
        financial_years = financialyears_response.json() if financialyears_response.status_code == 200 else []
        companies = companies_response.json() if companies_response.status_code == 200 else []
    except Exception as e:
        messages.error(request, f"Error fetching data from APIs: {str(e)}")
        designations = financial_years = companies = []

    # Get the existing Leave Detail to be edited
    try:
        api_url = f"{domain}api/leavedetails/{id}/"
        response = requests.get(api_url)
        if response.status_code == 200:
            selectedLeaveDetails = response.json()
        else:
            messages.error(request, "Failed to retrieve leave detail.")
            return redirect("/leavedetails/")
    except Exception as e:
        messages.error(request, f"Error fetching leave detail: {str(e)}")
        return redirect("/leavedetails/")

    # Handle form submission
    if request.method == "POST":
        try:
            data = {
                "leavecategory_id": request.POST.get("category_id"),
                "designation_id": request.POST.get("designation_id"),
                "count": request.POST.get("count"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "company_code": request.POST.get("company_code"),
                "createdby": user_id
            }

            api_update_url = f"{domain}api/leavedetails/update/{id}/"
            response = requests.put(api_update_url, json=data, headers={'Content-Type': 'application/json'})

            try:
                response_json = response.json()
            except requests.JSONDecodeError:
                response_json = {"error": response.text.strip()}

            if response.status_code in [200, 202]:
                messages.success(request, "Leave Details updated successfully.")
                return redirect("/leavedetails/")
            else:
                messages.error(request, response_json.get("error", "Failed to update leave details."))

        except Exception as e:
            messages.error(request, f"Error occurred: {str(e)}")

    context = {
        'leavecategory': leavecategory,
        'designation': designations,
        'financialyear': financial_years,
        'company': companies,
        'selectedLeaveDetails': selectedLeaveDetails,
    }

    return render(request, "Leave Management/leavedetailsedit.html", context)



def leavedetailsdelete(request, leavedetails_id):
    # Check if any leave application references this leave details
    if Leaveapplication.objects.filter(leavedetails_id=leavedetails_id).exists():
        messages.error(request, "Cannot delete: Leave details are being used in leave applications.")
        return redirect('/leavedetails/')

    api_url = f"{domain}api/leavedetails/delete/{leavedetails_id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "Leave details deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."

        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/leavedetails/')





def attendanceapproval(request):
    employee_code = request.session.get("EmployeeCode")

    if request.method == "POST":
        attendance_id = request.POST.get("attendance_id")
        status_value = request.POST.get("status")

        if attendance_id and status_value:
            try:
                attendance = AttenadanceWeekly.objects.get(id=attendance_id)

                # Prevent approving own attendance
                if attendance.employee_code == employee_code:
                    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                        return JsonResponse({'success': False, 'error': 'Cannot approve your own attendance'}, status=403)
                    messages.error(request, "❌ You cannot approve your own attendance.")
                    return redirect("attendanceapproval")

                attendance.status = status_value
                attendance.save()

                print(f"✅ Weekly Attendance ID: {attendance.id} updated to status: {attendance.status}")

                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'success': True, 'status': attendance.status})

                messages.success(request, "✅ Weekly attendance status updated successfully.")
            except AttenadanceWeekly.DoesNotExist:
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'success': False, 'error': 'Attendance not found'}, status=404)
                messages.error(request, "❌ Attendance not found.")
            except Exception as e:
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'success': False, 'error': str(e)}, status=500)
                messages.error(request, f"❌ Error: {str(e)}")

        if not request.headers.get('x-requested-with'):
            return redirect("attendanceapproval")

    # ✅ Step 1: Get all employee_codes where logged-in user is the RM
    rm_employees = EmployeeRmDetails.objects.filter(rm_code=employee_code).values_list("employee_code", flat=True)

    # ✅ Step 2: Get attendance records only for those employees
    attendances = AttenadanceWeekly.objects.filter(employee_code__in=rm_employees).order_by('-attendance_date', '-actual_intime')

    # Add day name
    for attendance in attendances:
        attendance.day = calendar.day_name[attendance.attendance_date.weekday()] if attendance.attendance_date else ''

    context = {
        'attendances': attendances,
        'employees': Employee.objects.all(),
        'companies': Company.objects.all(),
    }

    return render(request, 'Attendance/attendanceapproval.html', context)



def fetch_data(url):
    try:
        response = requests.get(url)
        return response.json() if response.status_code == 200 else []
    except:
        return []

def dailyattendance(request):
    domain = get_domain()

    urls = {
        "dailyattendance": f"{domain}api/getdailyattendance/",
        "employees": f"{domain}api/employee/",
        "companies": f"{domain}api/companies/",
        "department": f"{domain}api/department/",
    }

    data = {}

    try:
        with concurrent.futures.ThreadPoolExecutor() as executor:
            future_to_key = {executor.submit(fetch_data, url): key for key, url in urls.items()}
            for future in concurrent.futures.as_completed(future_to_key):
                key = future_to_key[future]
                data[key] = future.result()
    except Exception as e:
        messages.error(request, f"API Error: {str(e)}")
        data = {key: [] for key in urls}

    context = {
        'dailyattendance': data.get("dailyattendance", [])[::-1],
        'employees': data.get("employees", []),
        'companies': data.get("companies", []),
        'department': data.get("department", []),
    }

    if request.method == "POST":
        submitType = request.POST.get("submitType")
        if submitType == "Save":
            attendance_data = {
                "employee_code": request.POST.get("employee_code"),
                "date": request.POST.get("date"),
                "in_time": request.POST.get("in_time"),
                "out_time": request.POST.get("out_time"),
                "remarks": request.POST.get("remarks"),
            }

            try:
                api_url = f"{domain}api/attendance/create/"
                response = requests.post(api_url, json=attendance_data)

                if response.status_code == 201:
                    messages.success(request, "Attendance added successfully")
                    return redirect('/dailyAttendance/')
                else:
                    try:
                        error_message = response.json()
                    except ValueError:
                        error_message = f"Unexpected API response: {response.text.strip()}"
                    messages.error(request, error_message)

            except Exception as e:
                messages.error(request, f"API submission failed: {str(e)}")

    return render(request, 'Attendance/dailyattendance.html', context)
 
 

def dailyattendanceedit(request, attendance_id):
    domain = get_domain()
 
    # This line remains unchanged as per your request
    try:
        attendance = AttendanceDaily.objects.get(attendance_id=attendance_id)
    except AttendanceDaily.DoesNotExist:
        messages.error(request, "Attendance record not found.")
        return redirect('/dailyAttendance/')
 
    # Fetch employees and companies using API
    try:
        employees_response = requests.get(f"{domain}api/employee/")
        companies_response = requests.get(f"{domain}api/companies/")
 
        employees = employees_response.json() if employees_response.status_code == 200 else []
        companies = companies_response.json() if companies_response.status_code == 200 else []
    except Exception as e:
        employees = []
        companies = []
        messages.error(request, f"API error: {str(e)}")
 
    context = {
        'attendance': attendance,
        'employees': employees,
        'companies': companies,
    }
 
    if request.method == "POST":
        data = {
            "employee_code": request.POST.get("employee_code"),
            "company_code": request.POST.get("company_code"),
            "date": request.POST.get("date"),
            "in_time": request.POST.get("in_time"),
            "out_time": request.POST.get("out_time"),
            "remarks": request.POST.get("remarks"),
        }
 
        api_url = f"{domain}api/attendanceedit/{attendance_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "Attendance record updated successfully.")
            return redirect('/dailyAttendance/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
            messages.error(request, error_message)
 
    return render(request, 'Attendance/dailyattendanceedit.html', context)
 
 
def dailyattendancedelete(request, attendance_id):
    api_url = f"{domain}api/attendancedelete/{attendance_id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, "Dailyattendance category deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
 
        messages.error(request, f"Error occurred while deleting: {error_message}")
 
    return redirect('/dailyAttendance/')
 
 
 


def rights(request):
    return render(request, 'Admin/rights.html') 
def assigntask(request):
    return render(request, 'Task Manager/assigntask.html')
 
def mytask(request):
    return render(request, 'Task Manager/mytask.html')
 

 
   
 
   

def addloans(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch data from APIs
    addloans_list = fetch_api_data(f"{domain}api/addloans/")
    loantype_list = fetch_api_data(f"{domain}api/loantype/")
    companies = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")

    # Handle POST
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "submitType": "Save",
            "loantype_id": int(request.POST.get("loantype_id", 0) or 0),
            "loan_interestrate": request.POST.get("loan_interestrate", ""),
            "loan_remarks": request.POST.get("loan_remarks", ""),
            "company_code": request.POST.get("company_code", ""),
            "financialyear_id": int(request.POST.get("financialyear_id", 0) or 0),
        }
        try:
            response = requests.post(
                f"{domain}api/addloans/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Loan added successfully.")
                return redirect("/addloans/")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Admin/addloans.html", {
        "addloans": addloans_list,
        "loantype": loantype_list,
        "company": companies,
        "financialyear": financialyear,
    })



def addloansedit(request, addloans_id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch dropdown data
    loantype = fetch_api_data(f"{domain}api/loantype/")
    company = fetch_api_data(f"{domain}api/companies/")
    financialyear = fetch_api_data(f"{domain}api/financialyears/")

    # Fetch specific loan record
    addloan = {}
    try:
        loan_resp = requests.get(f"{domain}api/addloans/{addloans_id}/")
        if loan_resp.status_code == 200:
            addloan = loan_resp.json()
        else:
            messages.error(request, f"Failed to fetch loan data: {loan_resp.status_code}")
    except requests.exceptions.RequestException as e:
        messages.error(request, f"API fetch error: {e}")

    if request.method == "POST":
        data = {
            "loantype_id": request.POST.get("loantype_id"),
            "loan_interestrate": request.POST.get("loan_interestrate"),
            "loan_remarks": request.POST.get("loan_remarks"),
            "company_code": request.POST.get("company_code"),
            "financialyear_id": request.POST.get("financialyear_id"),
        }

        api_url = f"{domain}api/addloans/update/{addloans_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Loan updated successfully.")
                return redirect("/addloans/")
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating Loan: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'addloan': addloan,
        'loantype': loantype,
        'company': company,
        'financialyear': financialyear,
    }

    return render(request, 'Admin/addloansedit.html', context)




def addloansdelete(request, addloans_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect('/addloans/')

    api_url = f"{domain}api/addloans/delete/{addloans_id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "✅ Loan deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"❌ Error occurred while deleting: {error_message}")

    return redirect('/addloans/')




# ============================ Reports =====================================
# ============================ LeaveReport ================================= 
def generate_pdf2(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '')

        if not html_content.strip():
            return HttpResponse("Error: No content provided for PDF", status=400)

        pdf_file = BytesIO()
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)

        if pisa_status.err:
            return HttpResponse("Error generating PDF", status=500)

        response = HttpResponse(pdf_file.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Leave_Report.pdf"'
        return response

    return HttpResponse("Invalid request method", status=400)




# ============================ LeaveReport ================================= 
def generate_pdf2(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '')

        if not html_content.strip():
            return HttpResponse("Error: No content provided for PDF", status=400)

        pdf_file = BytesIO()
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)

        if pisa_status.err:
            return HttpResponse("Error generating PDF", status=500)

        response = HttpResponse(pdf_file.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Leave_Report.pdf"'
        return response

    return HttpResponse("Invalid request method", status=400)






def leave_report_view(request):
    employees = []
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')
    today_date = dt.today().strftime('%m-%d-%Y')

    # Fetch employee data from API
    try:
        employees = requests.get(f"{domain}api/employee/").json()
    except Exception as e:
        messages.error(request, f"Error fetching employee data: {str(e)}")

    context = {
        'employees': employees,
        'months': enumerate(months, start=1),
        'years': years,
        'today_date': today_date,
        'launch_modal': False,
    }

    if request.method == 'POST':
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "getDetails":
            employee_code = data.get("employeeId")
            month = int(data.get("monthDropdown", 1))
            year = int(data.get("yearDropdown", dt.today().year))

            try:
                employee = Employee.objects.get(employee_code=employee_code)
                desig = Designation.objects.get(designation_id=employee.designation_id)
                dept = Department.objects.get(department_code=employee.department_code)
                company = Company.objects.get(company_code=employee.company_code)

                start_date = dt(year, month, 1)
                _, last_day = calendar.monthrange(year, month)
                end_date = dt(year, month, last_day)

                # Filter leave applications by selected employee and month/year
                leave_applications = Leaveapplication.objects.filter(
                    employee_code=employee_code,
                    fromdate__range=(start_date, end_date)
                )

                leave_categories = Leavecategory.objects.all()

                # Calculate total leave days for each leave application
                for app in leave_applications:
                    app.total_days = (app.todate - app.fromdate).days + 1

                context.update({
                    'emp': employee,
                    'dept': dept,
                    'desig': desig,
                    'company': company,
                    'leaveapplication': leave_applications,
                    'leavecategory': leave_categories,
                    'month': months[month - 1],
                    'year': year,
                    'launch_modal': True,
                })

            except Exception as e:
                messages.error(request, f"Error fetching leave report details: {str(e)}")

    return render(request, 'Reports/LeaveReport.html', context)




def leave_report_view(request):
    employees = []
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')
    today_date = dt.today().strftime('%m-%d-%Y')
    leave_categories = Leavecategory.objects.all()

    category_map = {c.leavecategory_id: c.leavecategory_name for c in Leavecategory.objects.all()}


    # Fetch employee data from API
    try:
        employees = requests.get(f"{domain}api/employee/").json()
    except Exception as e:
        messages.error(request, f"Error fetching employee data: {str(e)}")

    context = {
        'employees': employees,
        'months': enumerate(months, start=1),
        'years': years,
        'today_date': today_date,
        'launch_modal': False,
        'category_map' : category_map,
    }

    if request.method == 'POST':
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "getDetails":
            employee_code = data.get("employeeId")
            month = int(data.get("monthDropdown", 1))
            year = int(data.get("yearDropdown", dt.today().year))

            try:
                employee = Employee.objects.get(employee_code=employee_code)
                desig = Designation.objects.get(designation_id=employee.designation_id)
                dept = Department.objects.get(department_code=employee.department_code)
                company = Company.objects.get(company_code=employee.company_code)

                start_date = dt(year, month, 1)
                _, last_day = calendar.monthrange(year, month)
                end_date = dt(year, month, last_day)

                # Filter leave applications by selected employee and month/year
                leave_applications = Leaveapplication.objects.filter(
                    employee_code=employee_code,
                    fromdate__range=(start_date, end_date)
                )

                leave_categories = Leavecategory.objects.all()

                # Calculate total leave days for each leave application
                for app in leave_applications:
                    app.total_days = (app.todate - app.fromdate).days + 1

                context.update({
                    'emp': employee,
                    'dept': dept,
                    'desig': desig,
                    'company': company,
                    'leaveapplication': leave_applications,
                    'leavecategory': leave_categories,
                    'month': months[month - 1],
                    'year': year,
                    'launch_modal': True,
                })

            except Exception as e:
                messages.error(request, f"Error fetching leave report details: {str(e)}")

    return render(request, 'Reports/LeaveReport.html', context)




def monthwiseReport(request):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    company = Company.objects.all()
    employees = Employee.objects.all()
    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')
    
    context = {
        'company': company,
        'years': years,
        'employees': employees,
    }

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "Search":
            month = int(data.get("monthDropdown"))
            year = int(data.get("yearDropdown"))
            companyId = data.get("companyId")
            employee_code = data.get("employeeId")  # Optional
            
            api_url = f"{domain}/api/monthwise_report/" 
          
            
            salary_qs = Salarydetail.objects.filter(
                month=month, year=year, company_code=companyId
            )

            if employee_code:  # if specific employee selected
                salary_qs = salary_qs.filter(employee_code=employee_code)

            employeeAvailable = salary_qs.values_list('employee_code', flat=True).distinct()

            employees = Employee.objects.filter(
                employee_code__in=employeeAvailable
            ).order_by('employee_firstname', 'employee_middlename', 'employee_lastname')

            selectedCompany = Company.objects.get(company_code=companyId)
            company = Company.objects.filter(company_code=selectedCompany.company_code)
            payheadmaster = Payheadmaster.objects.exclude(payheadmaster_id__in=[20])

            # Attendance Range Setup
            start_date = dt(year, month, 1)
            _, last_day = calendar.monthrange(year, month)
            end_date = dt(year, month, last_day)

            # Build employee salary summary from Salarydetail
            salary_by_employee = {}
            payhead_lookup = {ph.payheadmaster_id: ph.payheadname for ph in Payheadmaster.objects.all()}

            # Filter all relevant salarydetails
            salary_details = Salarydetail.objects.filter(
                month=month, year=year, company_code=companyId
            )

            if employee_code:
                salary_details = salary_details.filter(employee_code=employee_code)

            # Initialize column totals
            column_totals = {
                "Basic Salary": 0.0,
                "House Rent": 0.0,
                "Conveyance": 0.0,
                "CLA": 0.0,
                "Medical": 0.0,
                "Other All": 0.0,
                "Over Time": 0.0,
                "Arrears": 0.0,
                "Bonus": 0.0,
                "Gross Total": 0.0,
                "travelling allowa": 0.0,
                "Others": 0.0,
                "Total DED": 0.0,
                "PF Count Bal": 0.0,
                "net_pay": 0.0,
            }

            for sd in salary_details:
                emp_code = sd.employee_code
                if emp_code not in salary_by_employee:
                    salary_by_employee[emp_code] = {}

                if sd.pay_allowances:
                    ph_id = sd.payheadmaster_id
                    key = payhead_lookup.get(ph_id, f"pay_{ph_id}")
                    amount = sd.amount if sd.amount is not None else 0.0
                    salary_by_employee[emp_code][key] = float(amount)
                    if key in column_totals:
                        column_totals[key] += float(amount)
                elif sd.deduction:
                    ph_id = sd.deduction
                    key = payhead_lookup.get(ph_id, f"ded_{ph_id}")
                    amount = sd.amounts if sd.amounts is not None else 0.0
                    salary_by_employee[emp_code][key] = float(amount)
                    if key in column_totals:
                        column_totals[key] += float(amount)

            
            # Attendance count
            empattendance = {}
            for employee in employees:
                attendance_count = AttenadanceWeekly.objects.filter(
                    employee_code=employee.employee_code,
                    attendance_date__range=(start_date, end_date)
                ).count()
                empattendance[employee.employee_code] = attendance_count
                
            month_name = calendar.month_name[int(month)] if month else ""
            
            context.update({
                'payheadmaster': payheadmaster,
                'salarydetail': salary_qs,
                'employees': employees,
                'sal': salary_details,
                'salary_by_employee': salary_by_employee,
                'empattendance': empattendance,
                'selected_month': str(month),
                'selected_employee': employee_code if employee_code else "",
                'selected_year': year,
                'selected_company': companyId,
                'selectedCompany': selectedCompany,
                'column_totals': column_totals,
                'selected_month_name': month_name,
            })

    return render(request, 'Reports/monthwiseReport.html', context)

# # ============================ yearwiseReport =================================       
# def yearwiseReport(request):
#     company=Company.objects.all()
#     employeess  = Employee.objects.all()
#     years = list(range(2005, 2051)) 
#     context = {
#             'company':company,
#             'employeess':employeess,
#             'years': years,
#         }
#     if request.method == "POST":
#         data = request.POST
#         submitType = data.get("submitType")
       
#         if submitType == "Search":
#             year = int(data.get("yearDropdown"))
#             companyId =data.get("companyId")
#             EmployeeIdss = data.get('EmployeeId')
#             print("year",year)
#             print("companyId",companyId)
#             print("EmployeeIdss",EmployeeIdss)
#             employees1 = Employee.objects.filter(employee_code=EmployeeIdss)
            
 
#             salarydetail = Salarydetail.objects.filter(year=year, company_code=companyId )
#             selectedCompany = Company.objects.get(company_code=companyId)
#             payheadmaster = Payheadmaster.objects.exclude(payheadmaster_id__in=[16, 17])
 
#             selectedCompany = Company.objects.get(company_code=companyId)
#             salary = Salary.objects.filter(year=year)
#             company = Company.objects.filter(company_code=selectedCompany.company_code)

#             salary = {}
#             salary[EmployeeIdss] = {
#                         'basic': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=1).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'houserent': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=2).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'convey': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=3).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'cla': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=4).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'medical': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=5).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'otherall': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=6).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'overtime': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=7).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'arrears': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=8).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'bonus': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=9).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'grosstotal': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=10).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'pfcounter': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=11).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'others': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, deduction="12").aggregate(a=Sum('amounts')).get('a', 0) or 0,
#                         'totalded': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, deduction="13").aggregate(a=Sum('amounts')).get('a', 0) or 0,
#                         'pfcountbal': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, deduction="14").aggregate(a=Sum('amounts')).get('a', 0) or 0,
#                         'salarycredited': Salary.objects.filter(year=year, company_code=companyId, employee_code=EmployeeIdss, pay_allowances=15).aggregate(a=Sum('amount')).get('a', 0) or 0,
#                         'bnkname': Salary.objects.filter(employee_code=EmployeeIdss).first().bank_name if Bankdetails.objects.filter(employee_code=EmployeeIdss).exists() else "-",
#                         'bnkbranch': Salary.objects.filter(employee_code=EmployeeIdss).first().bank_branch if Bankdetails.objects.filter(employee_code=EmployeeIdss).exists() else "-"
#                     }

#             for emp_id, details in salarydetails.items():
#                 print(f"\nEmployee ID: {emp_id}")
#                 print("=" * 50)
#                 for key, value in details.items():
#                     print(f"{key}: {value}")
#                 print("-" * 50)  # Separator for clarity
#             sum_salary= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 4).aggregate(Sum('amount'))
#             sum_salary1= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 5).aggregate(Sum('amount'))
#             sum_salary2= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 6).aggregate(Sum('amount'))          
#             sum_salary3= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 7).aggregate(Sum('amount'))
#             sum_salary4= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 8).aggregate(Sum('amount'))
#             sum_salary5= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 9).aggregate(Sum('amount'))          
#             sum_salary6= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 10).aggregate(Sum('amount'))
#             sum_salary7= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 11).aggregate(Sum('amount'))
#             sum_salary8= Salarydetail.objects.filter(year=year, company_code=companyId, deduction = 12).aggregate(Sum('amounts'))          
#             sum_salary9= Salarydetail.objects.filter(year=year, company_code=companyId, deduction = 13).aggregate(Sum('amounts'))
#             sum_salary10= Salarydetail.objects.filter(year=year, company_code=companyId, deduction = 14).aggregate(Sum('amounts'))
#             sum_salary11= Salarydetail.objects.filter(year=year, company_code=companyId, pay_allowances = 15).aggregate(Sum('amount'))          
           
                         
#             empattendance={}
#             for employee in employees1:
#                 attendance_count = AttenadanceWeekly.objects.filter(employee_code=employee.employee_code).count()
#                 empattendance[employee.employee_code] = attendance_count
           
#             context.update({
#                 'emp': employees1,
               
#                 'sal': salary,
#                 'year': year,
#                 'salarydetail':salarydetail,
#                 'payheadmaster' :payheadmaster,
#                 'empattendance': empattendance,
#                 'selectedCompany':selectedCompany,
#                 'sum_salary':sum_salary,
#                 'sum_salary1':sum_salary1,
#                 'sum_salary2':sum_salary2,
#                 'sum_salary3':sum_salary3,
#                 'sum_salary4':sum_salary4,
#                 'sum_salary5':sum_salary5,
#                 'sum_salary6':sum_salary6,
#                 'sum_salary7':sum_salary7,
#                 'sum_salary8':sum_salary8,
#                 'sum_salary9':sum_salary9,
#                 'sum_salary10':sum_salary10,
#                 'sum_salary11':sum_salary11,
#                 'employee_id':EmployeeIdss
#             })
#     return render(request, 'Reports/yearwiseReport.html',context)
 


# ============================ yearwiseReport =================================       


def yearwiseReport(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    company = Company.objects.all()
    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')
    employees = Employee.objects.all()

    context = {
        'company': company,
        'years': years,
        'employees': employees,
    }

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "Search":
            year = int(data.get("yearDropdown"))
            companyId = data.get("companyId")
            employeeId = data.get("employeeId")
           
            api_url = f"{domain}/api/yearwise_report/" 
            salarydetail_qs = Salarydetail.objects.filter(
                year=year, company_code=companyId
            )

            if employeeId:
                salarydetail_qs = salarydetail_qs.filter(employee_code=employeeId)
                selected_employee = Employee.objects.filter(employee_code=employeeId).first()
            else:
                selected_employee = None

            # Distinct employees for the selected data
            employeeAvailable = salarydetail_qs.values_list('employee_code', flat=True).distinct()
            employees = Employee.objects.filter(employee_code__in=employeeAvailable).order_by(
                'employee_firstname', 'employee_middlename', 'employee_lastname'
            )

            selectedCompany = Company.objects.get(company_code=companyId)
            payheadmaster = Payheadmaster.objects.exclude(payheadmaster_id__in=[16, 17])
            salary = Salary.objects.filter(year=year)

            # Prepare month-wise data
            month_names = [
                "January", "February", "March", "April", "May", "June",
                "July", "August", "September", "October", "November", "December"
            ]

            monthwise_data = defaultdict(lambda: defaultdict(int))
            total_row = defaultdict(int)

            for month in range(1, 13):
                for pay_id, key_name in [
                    (1, 'basic'), (2, 'houserent'), (3, 'convey'), (4, 'cla'),
                    (5, 'medical'), (6, 'otherall'), (7, 'overtime'),
                    (8, 'arrears'), (9, 'bonus'), (10, 'grosstotal'),
                    (11, 'pfcounter'), (12, 'others'), (13, 'totalded'),
                    (14, 'pfcountbal'), (15, 'salarycredited')
                ]:
                    total = salarydetail_qs.filter(month=month, pay_allowances=pay_id).aggregate(
                        total=Sum('amount')
                    )['total'] or 0
                    monthwise_data[month_names[month-1]][key_name] = total
                    total_row[key_name] += total

            context.update({
                'emp': employees,
                'sal': salary,
                'year': year,
                'selectedCompany': selectedCompany,
                'selected_employee': selected_employee,
                'monthwise_data': dict(monthwise_data),
                'total_row': dict(total_row),
            })

    return render(request, 'Reports/yearwiseReport.html', context)

def generate_pdf12(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '')

        html_full = f"""
        <html>
        <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4 landscape;
                margin: 1cm;
            }}
            body {{
                font-family: DejaVu Sans, sans-serif;
                font-size: 10px;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
            }}
            th, td {{
                border: 1px solid #000;
                padding: 2px;
                text-align: center;
                word-break: break-word;
            }}
            th {{
                background-color: #f0f0f0;
            }}
            h1, h5, h6 {{
                text-align: center;
                margin: 0;
            }}
        </style>
        </head>
        <body>
        {html_content}
        </body>
        </html>
        """

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Yearwise-salary.pdf"'

        pisa_status = pisa.CreatePDF(html_full, dest=response)

        if pisa_status.err:
            return HttpResponse(f'Error generating PDF: {pisa_status.err}', status=500)

        return response

    return HttpResponse('Invalid request method', status=400)


def generate_pdf(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '')

        html_full = f"""
        <html>
        <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4 landscape;
                margin: 1cm;
            }}
            body {{
                font-family: DejaVu Sans, sans-serif;
                font-size: 10px;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
            }}
            th, td {{
                border: 1px solid #000;
                padding: 2px;
                text-align: center;
                word-break: break-word;
            }}
            th {{
                background-color: #f0f0f0;
            }}
            h1, h5, h6 {{
                text-align: center;
                margin: 0;
            }}
        </style>
        </head>
        <body>
        {html_content}
        </body>
        </html>
        """

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Monthe-salary.pdf"'

        pisa_status = pisa.CreatePDF(html_full, dest=response)

        if pisa_status.err:
            return HttpResponse(f'Error generating PDF: {pisa_status.err}', status=500)

        return response

    return HttpResponse('Invalid request method', status=400)
    
def pfStatement(request):
    employees = []
    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')
 
    try:
        employees = Employee.objects.all()
    except Exception as e:
        messages.error(request, f"Error fetching data: {str(e)}")
 
    context = {
        'employees': employees,
        'years': years,
    }
 
    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")
 
        if submitType == "Search":
            employee_code = data.get('employeeId')  
            year = data.get("yearDropdown")
 
            try:
                employee = Employee.objects.get(employee_code=employee_code)
                salary = Salary.objects.filter(employee_code=employee_code)
                company = Company.objects.get(company_code=employee.company_code)
                pfstate = Pfstatement.objects.filter(employee_code=employee_code)
 
                # Sum calculations
                sum_pfstatement1 = sum(float(entry.earned_wages or 0) for entry in pfstate)
                sum_pfstatement2 = sum(float(entry.pf or 0) for entry in pfstate)
                sum_pfstatement3 = sum(float(entry.vpf or 0) for entry in pfstate)
                sum_pfstatement4 = sum(float(entry.total or 0) for entry in pfstate)
                sum_pfstatement5 = sum(float(entry.eps or 0) for entry in pfstate)
                sum_pfstatement6 = sum(float(entry.epf or 0) for entry in pfstate)
                sum_pfstatement7 = sum(float(entry.totals or 0) for entry in pfstate)
 
                context.update({
                    'emp': employee,
                    'pfstate': pfstate,
                    'company': company,
                    'salary': salary,
                    'year': year,
                    'selectedEmployee': employee,
                    'sum_pfstatement1': sum_pfstatement1,
                    'sum_pfstatement2': sum_pfstatement2,
                    'sum_pfstatement3': sum_pfstatement3,
                    'sum_pfstatement4': sum_pfstatement4,
                    'sum_pfstatement5': sum_pfstatement5,
                    'sum_pfstatement6': sum_pfstatement6,
                    'sum_pfstatement7': sum_pfstatement7,
                })
 
            except Exception as e:
                messages.error(request, f"Error fetching employee data: {str(e)}")
 
    return render(request, 'Reports/pfStatement.html', context)

def generate_pdf1(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '')

        if not html_content.strip():
            return HttpResponse("Error: No content provided for PDF", status=400)

        # Generate the PDF file
        pdf_file = BytesIO()
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)

        if pisa_status.err:
            return HttpResponse("Error generating PDF", status=500)

        # Prepare the response for file download
        response = HttpResponse(pdf_file.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="salary_Report.pdf"'
        return response



# ============================Pf Details==============================

# def pfDetails(request):#new
#     queryset = Pfdetails.objects.all()  # Fetching data
#     employee=Employee.objects.all()
#     branch=Branch.objects.all()
#     state=States.objects.all()
#     context = {'pfdetails': queryset,
#                'employee':employee,
#                'branch':branch,
#                'states':state,
#                } 
    
#     if request.method == "POST":
#         data=request.POST
#         submitType = data.get("submitType")

#         # ============================Add New & Update Existing ==============================
#         # ============================Add New==============================
#         if submitType == "Save" or submitType == "Update":
#             employee_code = data.get('empCode')
#             pf_number = data.get('pfNum')
#             u_a_n = data.get('uan')
#             branch_code = data.get('branchcode')
#             state_code = data.get('state')

#             if submitType == "Save":
#                 if Pfdetails.objects.filter(employee_code=employee_code).exists():
#                     messages.error(request, "Employee Name already exists")
#                     return redirect('/pfDetails/')

#                 pfdetails = Pfdetails.objects.create(
#                     employee_code=employee_code,
#                     pf_number=pf_number,
#                     u_a_n=u_a_n,
#                     branch_code=branch_code,
#                     state_code=state_code
#                     )
#                 pfdetails.pfdetails_id=pfdetails.id
#                 pfdetails.save()
#                 messages.success(request, "Pf Details added successfully")

#             # ============================Update==============================
#             elif submitType == "Update":
#                 pfdetailsId = data.get("pfdetailsId")
#                 pfdetails = Pfdetails.objects.get(pfdetails_id=pfdetailsId)
#                 pfdetails.employee_code = data.get('empCode')
#                 pfdetails.pf_number = data.get('pfNum')
#                 pfdetails.u_a_n = data.get('uan')
#                 pfdetails.branch_code = data.get('branchcode')
#                 pfdetails.state_code = data.get('state')
#                 pfdetails.save()

#                 messages.success(request, "Pf Details updated successfully")

#             return redirect('/pfDetails/')

#         # ============================Delete==============================
#         elif submitType == "getToDelete":
#             pfdetailsIds = data.getlist("selectedIdsOfPfdetails")

#             try:
#                 Pfdetails.objects.filter(pfdetails_id__in=pfdetailsIds).delete()
#                 messages.success(request, "Pf Details deleted successfully ")

#             except:
#                 messages.error(request, "Cannot delete selected Pf Details")

#         # ============================For edit==============================
#         elif submitType == "getToEdit":
#             pfdetailsId = data.get("selectedIdsOfPfdetails")
#             selectedPfdetails = Pfdetails.objects.get(id=pfdetailsId)
#             context.update(
#                 {'selectedPfdetails': selectedPfdetails, 'launchEditModal': True})

#     return render(request, 'Payroll/pfDetails.html', context)

def salaryReports(request):
    employees = fetch_api_data(f"{domain}api/employee/")
    companies = fetch_api_data(f"{domain}api/companies/")
    designation = fetch_api_data(f"{domain}api/designation/")
    department = fetch_api_data(f"{domain}api/department/")
    years = get_year_range()
    today_date = dt.today().strftime('%m-%d-%Y')
    month_list = [(i, calendar.month_name[i]) for i in range(1, 13)]

    context = {
        'employeess': employees,
        'company': companies,
        'department':department,
        'designation':designation,
        'month_list': month_list,
        'years': years,
        'today_date': today_date,
        'salary_data': None,
        'launch_modal': False
    }

    if request.method == 'POST':
        company_code = request.POST.get('companyId')
        employee_code = request.POST.get('EmployeeId')
        year = int(request.POST.get('yearDropdown', dt.today().year))
        month = int(request.POST.get('monthDropdown', dt.today().month))

        payload = {
            "company_code": company_code,
            "employee_code": employee_code,
            "year": year,
            "month": month
        }

        try:
            response = requests.post("https://hrmsapi.sanpurnam.inapi/salaryreport/", json=payload)
            if response.status_code == 200:
                salary_data = response.json()
                context['salary_data'] = salary_data
                context['launch_modal'] = True
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"Error while connecting to API: {e}")

    return render(request, 'Reports/salaryReports.html', context)


def customerReport(request):
    context = {}
    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")
        
        customers = Customer.objects.all()
        
        if submitType == "Search":
            try:
                date_str = data.get("custDate")  
                if date_str:
                    date = dt.strptime(date_str, '%Y-%m-%d').date()
                    customers = Customer.objects.filter(date=date)  
                    sum_customers = Customer.objects.filter(date=date).aggregate(Sum('amount'))

                    if customers.exists():  # Check if data exists for the selected date
                        context = {
                            'customers': customers,
                            'date': date_str,  
                            'sum_customers': sum_customers,
                            'launch_modal': True,
                        }
                    else:
                        messages.warning(request, "No customer found for the selected date.")
                        return render(request, 'Reports/customerReport.html', context)
            except:
                messages.error(request, "An error occurred while fetching customer.")
    
    return render(request, 'Reports/customerReports.html', context)


# def leaveapproval(request):
#     def fetch_api_data(url):
#         try:
#             response = requests.get(url)
#             if response.status_code == 200:
#                 return response.json()
#             else:
#                 messages.error(request, f"API Error: {response.status_code}")
#         except Exception as e:
#             messages.error(request, f"API Error: {e}")
#         return []

#     try:
#         domain = get_domain()
#     except Exception as e:
#         messages.error(request, f"Domain Error: {e}")
#         return redirect("/")

#     # Master data from APIs
#     employee = fetch_api_data(f"{domain}api/employee/")
#     company = fetch_api_data(f"{domain}api/companies/")
#     leavedetails = fetch_api_data(f"{domain}api/leavedetails/")
#     leavecategory = Leavecategory.objects.all()

#     user_type = request.session.get("UserType", "").lower()
#     employee_code = request.session.get("EmployeeCode")

#     # Default filter values
#     selected_status = "All"
#     selected_employee_code = request.POST.get("filterEmployeeCode", "All")
#     selected_company_code = request.POST.get("filterCompanyCode", "All")

#     # ✅ Base queryset — exclude logged-in employee's own applications
#     if user_type == "admin":
#         leaveapplications = Leaveapplication.objects.exclude(employee_code=employee_code)
#     else:
#         leaveapplications = Leaveapplication.objects.filter(approver=employee_code).exclude(employee_code=employee_code)

#     # ✅ Handle POST
#     if request.method == "POST":
#         data = request.POST
#         submit_type = data.get("submitType")
#         selected_ids = data.getlist("selectedIdsOfApplications")

#         if submit_type in ["approve", "reject"]:
#             selected_leaves = Leaveapplication.objects.filter(leaveapplication_id__in=selected_ids)

#             # Double-check to avoid approving own leaves
#             if selected_leaves.filter(employee_code=employee_code).exists():
#                 messages.error(request, "❌ You cannot approve or reject your own leave.")
#             else:
#                 new_status = "Approved" if submit_type == "approve" else "Rejected"
#                 selected_leaves.update(
#                     status=new_status,
#                     updatedby=request.session.get("UserId")
#                 )
#                 messages.success(request, f"✅ Leave(s) {new_status.lower()} successfully.")

#         elif submit_type == "filter":
#             selected_status = data.get("filterStatus", "All")
#             selected_employee_code = data.get("filterEmployeeCode", "All")
#             selected_company_code = data.get("filterCompanyCode", "All")

#             if user_type == "admin":
#                 leaveapplications = Leaveapplication.objects.exclude(employee_code=employee_code)
#             else:
#                 leaveapplications = Leaveapplication.objects.filter(approver=employee_code).exclude(employee_code=employee_code)

#             if selected_status != "All":
#                 leaveapplications = leaveapplications.filter(status=selected_status)

#             if selected_employee_code != "All":
#                 leaveapplications = leaveapplications.filter(employee_code=selected_employee_code)

#             if selected_company_code != "All":
#                 leaveapplications = leaveapplications.filter(company_code=selected_company_code)

#     context = {
#         'leaveapplications': leaveapplications,
#         'leavecategory': leavecategory,
#         'leavedetails': leavedetails,
#         'employee': employee,
#         'company': company,
#         'selectedStatus': selected_status,
#         'selectedEmployeeCode': selected_employee_code,
#         'selectedCompanyCode': selected_company_code,
#     }

#     return render(request, 'Leave Management/leaveapproval.html', context)

def leaveapproval(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Master data from APIs
    employee = fetch_api_data(f"{domain}api/employee/")
    company = fetch_api_data(f"{domain}api/companies/")
    leavedetails = fetch_api_data(f"{domain}api/leavedetails/")
    leavecategory = Leavecategory.objects.all()

    user_type = request.session.get("UserType", "").lower()
    employee_code = request.session.get("EmployeeCode")

    # Default filter values
    selected_status = "All"
    selected_employee_code = request.POST.get("filterEmployeeCode", "All")
    selected_company_code = request.POST.get("filterCompanyCode", "All")

    # ✅ Base queryset — show all leave applications (no filtering by approver)
    leaveapplications = Leaveapplication.objects.all()

    # Exclude the logged-in user's own leave application
    leaveapplications = leaveapplications.exclude(employee_code=employee_code)

    # ✅ Handle POST
    if request.method == "POST":
        data = request.POST
        submit_type = data.get("submitType")
        selected_ids = data.getlist("selectedIdsOfApplications")

        if submit_type in ["approve", "reject"]:
            selected_leaves = Leaveapplication.objects.filter(leaveapplication_id__in=selected_ids)

            # Double-check to avoid approving own leaves (even though we've excluded it)
            if selected_leaves.filter(employee_code=employee_code).exists():
                messages.error(request, "❌ You cannot approve or reject your own leave.")
            else:
                new_status = "Approved" if submit_type == "approve" else "Rejected"
                selected_leaves.update(
                    status=new_status,
                    approver=request.session.get("EmployeeCode"),
                    updatedby=request.session.get("UserId")
                )
                messages.success(request, f"✅ Leave(s) {new_status.lower()} successfully.")

        elif submit_type == "filter":
            selected_status = data.get("filterStatus", "All")
            selected_employee_code = data.get("filterEmployeeCode", "All")
            selected_company_code = data.get("filterCompanyCode", "All")

            # Show all leave applications (no filtering by approver)
            leaveapplications = Leaveapplication.objects.all()  # Reset to show all

            # Exclude the logged-in user's own leave application
            leaveapplications = leaveapplications.exclude(employee_code=employee_code)

            if selected_status != "All":
                leaveapplications = leaveapplications.filter(status=selected_status)

            if selected_employee_code != "All":
                leaveapplications = leaveapplications.filter(employee_code=selected_employee_code)

            if selected_company_code != "All":
                leaveapplications = leaveapplications.filter(company_code=selected_company_code)

    context = {
        'leaveapplications': leaveapplications,
        'leavecategory': leavecategory,
        'leavedetails': leavedetails,
        'employee': employee,
        'company': company,
        'selectedStatus': selected_status,
        'selectedEmployeeCode': selected_employee_code,
        'selectedCompanyCode': selected_company_code,
    }

    return render(request, 'Leave Management/leaveapproval.html', context)



def repoappraisal(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    employees = fetch_api_data(f"{domain}api/employee/")
    erdetails = fetch_api_data(f"{domain}api/employeermdetails/")
    employees = Employee.objects.all().order_by('employee_firstname', 'employee_middlename', 'employee_lastname')

    context = {
        'erdetails': erdetails,
        'employees': employees
    }

    if request.method == "POST":
        submitType = request.POST.get("submitType")

        if submitType == "Delete":
            employee_codes = [code for code in request.POST.getlist("selectedIdsOfEmployees") if code.strip()]
            try:
                EmployeeRmDetails.objects.filter(employee_code__in=employee_codes).delete()
                messages.success(request, "Assignments deleted successfully.")
            except Exception as e:
                messages.error(request, f"Error deleting: {e}")
            return redirect('/repoappraisal/')

        elif submitType == "Save":
            employee_codes = [code for code in request.POST.getlist("selectedIdsOfEmployees") if code.strip()]
            rm_code = request.POST.get("rmCode")
            am_code = request.POST.get("amCode")
            user_id = request.session.get("UserId")

            if not employee_codes:
                messages.error(request, "No employees selected.")
                return redirect('/repoappraisal/')

            # ❌ Self-assignment check
            for emp_code in employee_codes:
                if emp_code == rm_code or emp_code == am_code:
                    if not (emp_code == rm_code and emp_code == am_code):
                        messages.error(request, f"❌ Employee {emp_code} cannot be assigned as their own RM or AM.")
                        return redirect('/repoappraisal/')

            data = {
                "selectedIdsOfEmployees": employee_codes,
                "rm_code": rm_code,
                "am_code": am_code,
                "updatedby": user_id,
            }

            try:
                api_url = f"{domain}api/repoappraisal/assign/"
                response = requests.post(api_url, json=data, cookies=request.COOKIES)

                if response.status_code == 200:
                    messages.success(request, "✅ Assignments updated successfully.")
                else:
                    messages.error(request, f"API Error: {response.json()}")
            except Exception as e:
                messages.error(request, f"Failed to call API: {e}")

            return redirect('/repoappraisal/')

    return render(request, 'Employee/repoappraisal.html', context)

def repoappraisaldelete(request, employee_code):
    api_url = f"{domain}api/repoappraisal/delete/{employee_code}/"
    response = requests.delete(api_url)

    if response.status_code == 200:
        messages.success(request, "Assignment deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/repoappraisal/')

def department(request):
    department = Department.objects.all()
    company = Company.objects.all()
    financialyear = Financialyear.objects.all()
    context = {
        'department': department,
        'company':company,
        'financialyear':financialyear
    }
    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")
 
        if submitType == "Save":  
            department_name = data.get("department_name")
            financialyear_id = data.get("financialyear_id")  # removed space in key
            company_code = data.get("company_code")

            # Create department object first
            department = Department.objects.create(
                department_name=department_name,
                financialyear_id=financialyear_id,
                company_code=company_code
            )

            # Generate and save department code
            department.department_code = f'DEPT{department.id:07d}'
            department.save()

            messages.success(request, "Department added successfully")
            return redirect('/department/')
 
 
    return render(request, 'Admin/department.html',context)

def departmentedit(request, department_code):
    department = Department.objects.get(department_code=department_code)  
    company = Company.objects.all()
    financialyear = Financialyear.objects.all()
    
    context = {
        'department': department,
        'company': company,
        'financialyear': financialyear
    }

    if request.method == "POST":
        data = request.POST
       
        department_name = data.get("department_name")
        financialyear_id = data.get("financialyear_id")
        company_code = data.get("company_code")

        # ✅ FIXED: No commas
        department.department_name = department_name
        department.financialyear_id = financialyear_id
        department.company_code = company_code

        department.save()

        messages.success(request, "Department updated successfully")
        return redirect('/department/')
 
    return render(request, 'Admin/departmentedit.html', context)  


def departmentdelete(request, department_code):
    department = Department.objects.get(department_code=department_code)
    department.delete()
    messages.success(request, "Department deleted successfully")
    return redirect('department')


def divisions(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()  # Ensure this function is defined elsewhere
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
    
    divisions = fetch_api_data(f"{domain}api/division/")
    departments = fetch_api_data(f"{domain}api/department/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")
    companies = fetch_api_data(f"{domain}api/companies/")
    
    context = {
        'division': divisions,
        'department': departments,
        'financialyear': financialyears,
        'company': companies,
    }

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        if submitType == "Save":
            # Auto-generate division_code
            last_div = Division.objects.order_by('-division_code').first()
            if last_div and last_div.division_code.startswith('DIV'):
                last_num = int(last_div.division_code[3:])
                new_num = last_num + 1
            else:
                new_num = 1
            division_code = f'DIV{new_num:05d}'

            division_name = data.get("division_name")
            department_code = data.get("department_code")
            financialyear_id = data.get("financialyear_id")
            company_code = data.get("company_code")
        
            # Create new division
            divisions = Division.objects.create(
                division_code=division_code,
                division_name=division_name,
                department_code=department_code,
                financialyear_id=financialyear_id,
                company_code=company_code  
            )
            
            messages.success(request, "Division added successfully")
            return redirect('/divisions/')

    return render(request, 'Admin/divisions.html', context)

def divisionsedit(request, division_code):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return None

    def update_api_data(url, data):
        try:
            response = requests.put(url, json=data)
            response.raise_for_status()
            return True
        except Exception as e:
            messages.error(request, f"Update Failed: {e}")
            return False

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # ✅ Fetch the current division data
    division = fetch_api_data(f"{domain}api/division/{division_code}/")
    if not division:
        messages.error(request, "Division not found.")
        return redirect('/divisions/')

    # ✅ Fetch supporting lists
    departments = fetch_api_data(f"{domain}api/department/")
    financialyears = fetch_api_data(f"{domain}api/financialyears/")
    companies = fetch_api_data(f"{domain}api/companies/")

    if request.method == "POST":
        data = {
            "division_name": request.POST.get("division_name"),
            "department_code": request.POST.get("department_code"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
        }

        updated = update_api_data(f"{domain}api/division/{division_code}/", data)
        if updated:
            messages.success(request, "Division updated successfully")
            return redirect('/divisions/')

    context = {
        'selectedDivision': division,
        'department': departments,
        'financialyear': financialyears,
        'company': companies,
    }

    return render(request, 'Admin/divisionsedit.html', context)

def divisionsdelete(request, division_code):
    division = Division.objects.get(division_code=division_code)
    division.delete()
    messages.success(request, "Division deleted successfully")
    return redirect('divisions')

def jobcategory(request):
    jobcategory = Jobcategory.objects.all()
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    division = Division.objects.all()
    department = Department.objects.all()
 
    context = {
        'jobcategory': jobcategory,
        'financialyear': financialyear,
        'company': company,
        'division': division,
        'department': department
    }
 
    if request.method == "POST":
        submitType = request.POST.get("submitType")
       
        if submitType == "Save":
            data = {
                "jobcategory_name": request.POST.get("jobcategory_name"),
                "company_code": request.POST.get("company_code"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "department_code": request.POST.get("department_code"),
                "division_code": request.POST.get("division_code"),
            }
 
            # Debugging step: Print the data you're sending to the API
            print("Sending data to API:", data)
 
            api_url = f"{domain}api/jobcategories/create/"
            response = requests.post(api_url, json=data)
 
            # Debugging step: Check the response status and body
            print("Response Status Code:", response.status_code)
            print("Response Body:", response.text)
 
            if response.status_code == 201:
                messages.success(request, "Job Category added successfully")
                return redirect('/jobcategory/')
            else:
                try:
                    error_message = response.json()  # Try parsing JSON
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"  # Handle empty/invalid JSON
 
                messages.error(request, error_message)
   
    return render(request, 'Recruitment/jobcategory.html', context)
 
def jobcategoryedit(request, jobcategory_id):
    jobcategory = Jobcategory.objects.get(jobcategory_id=jobcategory_id)
    financialyear = Financialyear.objects.all()
    company  = Company.objects.all()
    division = Division.objects.all()
    department = Department.objects.all()
 
    context = {
        'jobcategory': jobcategory,
        'financialyear': financialyear,
        'company': company,
        'division': division,
        'department': department
    }
 
    if request.method == "POST":
        data = {
                "jobcategory_name": request.POST.get("jobcategory_name"),
                "company_code": request.POST.get("company_code"),
                "financialyear_id": request.POST.get("financialyear_id"),
                "department_code": request.POST.get("department_code"),
                "division_code": request.POST.get("division_code"),
            }
 
        api_url = f"{domain}api/jobcategories/update/{jobcategory_id}/"
        response = requests.put(api_url, json=data)
 
        if response.status_code == 200:
            messages.success(request, "Job Categories updated successfully")
            return redirect('/jobcategory/')
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
           
            messages.error(request, error_message)
 
    return render(request, 'Recruitment/jobcategoryedit.html', context) 
 
def jobcategorydelete(request, jobcategory_id):
    jobcategory = get_object_or_404(Jobcategory, jobcategory_id=jobcategory_id)
    jobcategory.delete()
    messages.success(request, "Job Category deleted successfully.")
    return redirect('jobcategory')  # or use '/jobcategory/' if not using named URLs  
 
   
def dashboard_view(request):
    employee_code = request.session.get('EmployeeCode')
    user_id = request.session.get('UserId')
 
    employee = Employee.objects.filter(employee_code=employee_code).first()
    designation_data = Designation.objects.all()
    today = dt.now().date()
    now = dt.now()
 
    punch_status = 'Absent'
    shift_start = shift_end = shift_name = None
    shift_start_dt = shift_end_dt = None
    today_shift = None
 
    # ✅ Always fetch today's shift
    shift_record = EmployeeShift.objects.filter(
        employee_code=employee_code,
        startdate__lte=today,
        enddate__gte=today
    ).first()
 
    if shift_record:
        workshift = Workshift.objects.filter(workshift_id=shift_record.workshift_id).first()
        if workshift:
            shift_start = workshift.workshift_starttime.strftime('%I:%M %p')
            shift_end = workshift.workshift_endtime.strftime('%I:%M %p')
            shift_name = workshift.workshift_name
            today_shift = shift_record
 
            shift_start_dt = dt.combine(today, workshift.workshift_starttime)
            shift_end_dt = dt.combine(today, workshift.workshift_endtime)
            if workshift.workshift_endtime <= workshift.workshift_starttime:
                shift_end_dt += timedelta(days=1)
 
    # ✅ Handle Punch-In
    if request.method == 'POST':
        try:
            in_time = now.time()
            address = request.POST.get('address')
            photo_data = request.POST.get('photo')
 
            if shift_end_dt and now > shift_end_dt:
                return render(request, 'error.html', {
                    'error_message': 'Punch-in error: Shift already ended.'
                })
 
            if not AttendanceDaily.objects.filter(employee_code=employee_code, date=today).exists():
                AttendanceDaily.objects.create(
                    employee_code=employee_code,
                    date=today,
                    in_time=in_time,
                    out_time=in_time,
                    remarks='Present',
                    company_code=employee.company_code,
                    workshift_id=employee.workshift_id,
                    department_code=employee.department_code,
                    createdby=user_id,
                    createdon=now
                )
        except Exception as e:
            print("Error saving punch-in:", str(e))
        return redirect('dashboard')
 
    # ✅ Dashboard Metrics
    first_day = today.replace(day=1)
    all_days = [first_day + timedelta(days=i) for i in range((today - first_day).days + 1)]
    sundays = [d for d in all_days if d.weekday() == SUNDAY]
    total_days = len(all_days)
    holidays = len(sundays)
 
    attendance_qs = AttendanceDaily.objects.filter(
        employee_code=employee_code,
        date__range=(first_day, today)
    )
 
    present_days = attendance_qs.exclude(in_time=None).count()
    absent_days = total_days - present_days - holidays
 
    leaves_qs = Leaveapplication.objects.filter(
        employee_code=employee_code,
        status__iexact='Approved',
        fromdate__month=today.month
    )
    leave_days = leaves_qs.count()
 
    late_coming = attendance_qs.filter(remarks='Late').count()
 
    punchin_time = punchout_time = work_hours_today = None
 
    try:
        attendance_record = attendance_qs.filter(date=today).first()
        if attendance_record and attendance_record.in_time:
            punchin_time = attendance_record.in_time.strftime('%I:%M %p')
            punch_status = attendance_record.remarks if attendance_record.remarks else 'On Time'
 
            if attendance_record.out_time and attendance_record.out_time != attendance_record.in_time:
                punchout_time = attendance_record.out_time.strftime('%I:%M %p')
                in_datetime = dt.combine(attendance_record.date, attendance_record.in_time)
                out_datetime = dt.combine(attendance_record.date, attendance_record.out_time)
                duration = out_datetime - in_datetime
                work_hours_today = round(duration.total_seconds() / 3600, 2)
        else:
            if shift_start_dt and shift_end_dt:
                setting = Settings.objects.filter(
                    setting_name='granted_minutes_for_latemark',
                    company_code=employee.company_code
                ).first()
                granted_minutes = int(setting.setting_value) if setting else 15
                late_limit = shift_start_dt + timedelta(minutes=granted_minutes)
 
                if now > shift_end_dt:
                    punch_status = 'Missed'
                elif now > late_limit:
                    punch_status = 'Late'
                elif now >= shift_start_dt:
                    punch_status = 'On Time'
                else:
                    punch_status = 'Absent'
 
    except Exception as e:
        print("Punch error:", str(e))
 
    total_work_hours = attendance_qs.exclude(work_hours=None).aggregate(
        total_hours_sum=Sum('work_hours')
    )['total_hours_sum'] or 0
 
    pending_leaves = Leaveapplication.objects.filter(
        status__iexact='Pending',
        employee_code=employee_code
    )
 
    status_data = [
        ('Absent Days', absent_days, 'danger'),
        ('Present Days', present_days, 'success'),
        ('Leaves', leave_days, 'info'),
        ('Working Days', present_days, 'primary'),
        ('Holidays', holidays, 'warning'),
        ('Late Comings', late_coming, 'primary'),
    ]
 
    last_break = EmployeeBreakLog.objects.filter(
        employee_code=employee_code,
        date=today
    ).order_by('-break_in').first()
 
    context = {
        'designation_data': designation_data,
        'employee': employee,
        'status_data': status_data,
        'current_date': dt.now().strftime('%a, %d %b %Y'),
        'duration': f'{work_hours_today:.2f} hrs' if work_hours_today else '--',
        'monthly_duration': f'{total_work_hours:.2f} hrs',
        'status': 'Present' if punchin_time else 'Absent',
        'punch_in': punchin_time,
        'punch_out': punchout_time or '--:--',
        'punch_date': today.strftime('%d %b %Y'),
        'pending_leaves': pending_leaves,
        'work_hours': work_hours_today,
        'punch_status': punch_status,
        'shift_start': shift_start or '--:--',
        'shift_end': shift_end or '--:--',
        'shift_name': shift_name or 'No Shift',
        'today_shift': today_shift,
        'last_break': last_break,
    }
 
    return render(request, 'dashboard.html', context)
  
def break_in(request):
    if request.method == 'POST':
        employee_code = request.session.get('EmployeeCode')
        user_id = request.session.get('UserId')
        now = tz_now()
        try:
            EmployeeBreakLog.objects.create(
                employee_code=employee_code,
                break_in=now,
                date=now.date(),
                day=now.strftime('%A'),
                created_on=now,
                created_by=user_id
            )
            messages.success(request, "Break-in recorded successfully.")
        except Exception as e:
            print("Break In Error:", e)
            messages.error(request, f"Break-in failed: {str(e)}")
        return redirect('dashboard')
 
def break_out(request):
    if request.method == 'POST':
        employee_code = request.session.get('EmployeeCode')
        user_id = request.session.get('UserId')
        now = tz_now()
        try:
            last_break = EmployeeBreakLog.objects.filter(
                employee_code=employee_code,
                break_out__isnull=True
            ).order_by('-break_in').first()
            if last_break:
                last_break.break_out = now
                last_break.updated_on = now
                last_break.updated_by = user_id
                last_break.save()
                messages.success(request, "Break-out recorded successfully.")
            else:
                messages.warning(request, "No active break-in found.")
        except Exception as e:
            print("Break Out Error:", e)
            messages.error(request, f"Break-out failed: {str(e)}")
        return redirect('dashboard')

 
from datetime import date
from django.shortcuts import render, redirect
from django.contrib import messages
from main.models import Employee, Notifications

from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import date
from django.db.models import Max
from .models import Employee, Taskmanager, Taskstatusmanager
from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import date
from django.db.models import Max
from .models import Employee, Taskmanager, Taskstatusmanager

def home_dashboard(request):
    employee_code = request.session.get('EmployeeCode')
    employee = None
    employee_tasks = []
    show_task_popup = False
    birthday_message = None
    anniversary_message = None
    birthday_messages_for_all = []
    anniversary_messages_for_all = []
    
    # Check if employee is logged in
    if not employee_code:
        messages.error(request, "Unauthorized access.")
        return redirect('login')
    
    usertype_name = request.session.get('UserType', '').lower()

    try:
        # Get employee details
        employee = Employee.objects.get(employee_code=employee_code)
        
        # Check for birthdays
        today = date.today()
        employees_birthday = Employee.objects.filter(employee_dob__month=today.month, employee_dob__day=today.day)
        if employees_birthday.exists():
            for emp in employees_birthday:
                if emp.employee_code == employee_code:  # Check if it's the logged-in employee
                    birthday_message = f"Happy Birthday to you, {emp.employee_firstname}! Today is your special day!"
                # Show birthday message for all employees
                birthday_messages_for_all.append(f"Today is {emp.employee_firstname}'s birthday! Wish them a happy birthday!")
        
        # Check for work anniversaries
        employees_anniversary = Employee.objects.filter(employee_joiningdate__month=today.month, employee_joiningdate__day=today.day)
        if employees_anniversary.exists():
            for emp in employees_anniversary:
                # Calculate years worked
                years_worked = today.year - emp.employee_joiningdate.year

                # Check if the employee has already celebrated their anniversary this year
                if today.month < emp.employee_joiningdate.month or (today.month == emp.employee_joiningdate.month and today.day < emp.employee_joiningdate.day):
                    years_worked -= 1  # If anniversary hasn't occurred yet this year, subtract 1
                
                if emp.employee_code == employee_code:  # Check if it's the logged-in employee
                    anniversary_message = f"Congratulations {emp.employee_firstname} on completing {years_worked} year(s) with the company!"
                # Show anniversary message for all employees
                anniversary_messages_for_all.append(f"Today is {emp.employee_firstname}'s work anniversary! Congratulations!")
        
        # Filter relevant tasks (excluding task_status = 0)
        tasks_queryset = Taskmanager.objects.filter(
            assigned_to=employee.employee_code
        ).exclude(task_status=0)
        
        # Find latest task for each task_id
        latest_task_ids = tasks_queryset.values('task_id').annotate(
            latest_id=Max('id')
        ).values_list('latest_id', flat=True)
        
        # Fetch actual Taskmanager entries
        latest_tasks = Taskmanager.objects.filter(id__in=latest_task_ids)
        
        # Exclude 'completed' and 'closed' tasks
        employee_tasks = latest_tasks.exclude(
            status__iexact='completed'
        ).exclude(
            status__iexact='closed'
        )
        
        # Map task_status to status name from Taskstatusmanager
        status_mapping = {
            s.status_id: s.status_name
            for s in Taskstatusmanager.objects.all()
        }
        
        # Attach readable status to each task object
        for task in employee_tasks:
            task.task_status_display = status_mapping.get(task.task_status, "Open")
        
        # Trigger popup if tasks exist
        show_task_popup = employee_tasks.exists()
        
    except Employee.DoesNotExist:
        messages.error(request, "Employee not found.")
        return redirect('login')
    
    # Dashboard icons and navigation
    dashboard_items = [
        {"name": "Add Your Employee", "icon": "icons/attendance.png", "url": "/add-employee/"},
        {"name": "Payslip", "icon": "icons/payslip.png", "url": "/salary_slip/"},
        {"name": "Payroll", "icon": "icons/payroll.png", "url": "/payrollProcessing/"},
        {"name": "Leave", "icon": "icons/leave.png", "url": "/leaveapplications/"},
        {"name": "My Profile", "icon": "icons/myprofile.png", "url": "#"},
        {"name": "Calendar", "icon": "icons/calender.png", "url": "#"},
        {"name": "Support", "icon": "icons/support.png", "url": "#"},
        {"name": "Settings", "icon": "icons/settings.png", "url": "/settings/"},
    ]
    
    if usertype_name in ['superadmin', 'admin', 'manager', 'hr']:
        # These items will be shown only to users with the roles: Superadmin, Admin, Manager, HR
        admin_only_items = [
            {"name": "Attendance", "icon": "icons/attendance.png", "url": "add-employee"},
            {"name": "Payslip ", "icon": "icons/payslip.png", "url": "/salaryReports/"},
            {"name": "Payroll", "icon": "icons/payroll.png", "url": "/payrollProcessing/"}
        ]
        dashboard_items = admin_only_items + dashboard_items  # Add the admin-only items at the start


    return render(request, 'home.html', {
        'employee': employee,
        'dashboard_items': dashboard_items,
        'tasks': employee_tasks,
        'show_task_popup': show_task_popup,
        'birthday_message': birthday_message,
        'anniversary_message': anniversary_message,
        'birthday_messages_for_all': birthday_messages_for_all,
        'anniversary_messages_for_all': anniversary_messages_for_all,
    })



 
def daily_attendance_report(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    employees = fetch_api_data(f"{domain}api/employee/")
    companies = Company.objects.all()

    months = [
        (1, 'January'), (2, 'February'), (3, 'March'),
        (4, 'April'), (5, 'May'), (6, 'June'),
        (7, 'July'), (8, 'August'), (9, 'September'),
        (10, 'October'), (11, 'November'), (12, 'December'),
    ]

    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')

    attendance_list = []
    selected_employee = None
    selected_company = None
    selected_month = None
    selected_year = None

    if request.method == 'POST':
        employee_code = request.POST.get('employee_code')
        company_code = request.POST.get('company_code')
        month = request.POST.get('month')
        year = request.POST.get('year')

        if employee_code and company_code and month and year:
            attendance_list = AttendanceDaily.objects.filter(
                employee_code=employee_code,
                company_code=company_code,
                date__month=int(month),
                date__year=int(year)
            ).order_by('date')

            try:
                selected_employee = Employee.objects.get(employee_code=employee_code)
            except Employee.DoesNotExist:
                pass

            try:
                selected_company = Company.objects.get(company_code=company_code)
            except Company.DoesNotExist:
                pass

            dept_map = {d.department_code: d.department_name for d in Department.objects.all()}
            comp_map = {c.company_code: c.company_name for c in companies}

            for record in attendance_list:
                record.company_name = comp_map.get(record.company_code, "")
                record.department_name = dept_map.get(record.department_code, "")

            selected_month = dict(months).get(int(month))
            selected_year = year

    context = {
        'employees': employees,
        'companies': companies,
        'months': months,
        'years': years,
        'attendance_list': attendance_list,
        'selected_employee': selected_employee,
        'selected_company': selected_company,
        'selected_month': selected_month,
        'selected_year': selected_year,
    }
    return render(request, 'Reports/dailyattendancereport.html', context)

def attendance_report(request):
    return render (request, "attendance.html")

def generate_attendance_pdf(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '').strip()
        filename = request.POST.get("filename", "Attendance_Report")

        if not html_content:
            logger.warning("No HTML content provided for attendance PDF.")
            return HttpResponse("Error: No content provided for PDF", status=400)

        pdf_file = BytesIO()
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)

        if pisa_status.err:
            logger.error("Error generating attendance PDF.")
            return HttpResponse("Error generating PDF", status=500)

        response = HttpResponse(pdf_file.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}.pdf"'
        return response

    return HttpResponse("Invalid request method", status=405)

def customer_billing_view(request):
    customer_billing_list = Customer.objects.all().order_by('-id')
    selectedCustomerBilling = None

    if request.method == "GET":
        selected_id = request.GET.get("selected_id")
        if selected_id:
            selectedCustomerBilling = get_object_or_404(Customer, id=selected_id)

    elif request.method == "POST":
        billing_id = request.POST.get("billingId")
        submit_type = request.POST.get("submitType")

        if submit_type == "Save":
            customer = Customer()
            customer.created_on = timezone.now()
            customer.created_by = request.session.get("UserId")

        elif submit_type == "Update" and billing_id:
            customer = get_object_or_404(Customer, id=billing_id)
            customer.updated_on = timezone.now()
            customer.updated_by = request.session.get("UserId")

        else:
            messages.error(request, "Invalid form submission.")
            return redirect("/customer/")

        # Common fields
        customer.customer_name = request.POST.get("customer")
        customer.state_code = request.POST.get("state")
        customer.city_code = request.POST.get("city")
        customer.address = request.POST.get("address")
        customer.gstnumber = request.POST.get("gst_number")

        try:
            customer.save()
            if submit_type == "Save":
                messages.success(request, "✅ Customer added successfully.")
            else:
                messages.success(request, "✅ Customer updated successfully.")
        except Exception as e:
            messages.error(request, f"❌ Error: {e}")

        return redirect("/customer/")

    return render(request, "Billing/customer.html", {
        "customer_billing_list": customer_billing_list,
        "selectedCustomerBilling": selectedCustomerBilling
    })

def customer_edit_view(request, id):
    customer = get_object_or_404(Customer, id=id)

    if request.method == "POST":
        customer.customer_name = request.POST.get("customer")
        customer.state_code = request.POST.get("state")
        customer.city_code = request.POST.get("city")
        customer.address = request.POST.get("address")
        customer.gstnumber = request.POST.get("gst_number")
        customer.updated_by = request.session.get("UserId")
        customer.updated_on = timezone.now()
        customer.save()
        messages.success(request, "Customer updated successfully.")
        return redirect('/customer/')

    context = {
        "selectedCustomerBilling": customer
    }
    return render(request, "Billing/customer.html", context)


def customer_delete_view(request, id):
    customer = get_object_or_404(Customer, id=id)

    try:
        customer.delete()
        messages.success(request, "Customer deleted successfully.")
    except Exception as e:
        messages.error(request, f"Error deleting customer: {str(e)}")

    return redirect("/customer/")

def product(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()  # Ensure this function is defined elsewhere
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch product list
    product_list = fetch_api_data(f"{domain}api/products/")

    # Prefill for edit
    selected_product = None
    selected_id = request.GET.get("id")
    if selected_id:
        try:
            response = requests.get(f"{domain}api/products/{selected_id}/")
            if response.status_code == 200:
                selected_product = response.json()
            else:
                messages.error(request, f"Failed to fetch product for editing.")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

        # Handle POST
    if request.method == "POST":
        product_id = request.POST.get("productId")
        product_name = request.POST.get("product_name", "")
        product_type = request.POST.get("product_type", "")
        product_category = request.POST.get("product_category", "")
        hsn_number = request.POST.get("hsn_number", "")
        submit_type = request.POST.get("submitType")

        data = {
            "product_name": product_name,
            "type": product_type,
            "category": product_category,
            "hsn_number": hsn_number
        }


        try:
            if submit_type == "Save":
                # Check if product exists
                if any(p["product_name"] == product_name for p in product_list):
                    messages.error(request, "Product already exists.")
                else:
                    response = requests.post(
                        f"{domain}api/products/create/",
                        json=data,
                        headers={"Content-Type": "application/json"}
                    )
                    if response.status_code in [200, 201]:
                        messages.success(request, "✅ Product added successfully.")
                    else:
                        messages.error(request, f"API Error: {response.status_code}")
            elif submit_type == "Update" and product_id:
                response = requests.put(
                    f"{domain}api/products/{product_id}/update/",
                    json=data,
                    headers={"Content-Type": "application/json"}
                )
                if response.status_code == 200:
                    messages.success(request, "✅ Product updated successfully.")
                else:
                    messages.error(request, f"Update Failed: {response.status_code}")
            return redirect("/product/")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Billing/product.html", {
        "product": product_list,
        "selectedProduct": selected_product
    })

def product_edit_view(request, id):
    product = get_object_or_404(Product, id=id)

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    if request.method == "POST":
        product_name = request.POST.get("product_name")
        product_type = request.POST.get("product_type")
        product_category = request.POST.get("product_category")
        hsn_number = request.POST.get("hsn_number")


        data = {
            "product_name": product_name,
            "type": product_type,
            "category": product_category,
            "hsn_number" : hsn_number,
        }

        api_url = f"{domain}api/products/update/{id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ Product updated successfully.")
                return redirect('/product/')
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating product: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'selectedProduct': product,
        # You can pass static or model-based options if needed
        'product_types': ["Type A", "Type B", "Type C"],  # Example static types
        'product_categories': ["Category X", "Category Y"],  # Example static categories
    }

    return render(request, "Billing/product_edit.html", context)

def product_delete_view(request, id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/product/")

    api_url = f"{domain}api/products/delete/{id}/"
    try:
        response = requests.delete(api_url)

        if response.status_code == 204:
            messages.success(request, "✅ Product deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error deleting product: {error_message}")
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect("/product/")

def unit(request):
    unit_choices = ['Kg', 'Litre', 'Piece', 'Box']
    selectedUnit = None

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/unit/")

    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    unit_list = fetch_api_data(f"{domain}api/units/")
    product_list = fetch_api_data(f"{domain}api/products/")

    if request.method == "POST":
        unit_id = request.POST.get("unitId")
        product_name = request.POST.get("product")
        unit_name = request.POST.get("unit_name")
        submit_type = request.POST.get("submitType")

        if not product_name or not unit_name:
            messages.error(request, "All fields are required.")
            return redirect('/unit/')

        data = {
            "product_name": product_name,
            "unit_of_product": unit_name
        }

        if submit_type == "Save":
            api_url = f"{domain}api/units/create/"
            try:
                response = requests.post(api_url, json=data, headers={'Content-Type': 'application/json'})
                if response.status_code == 201:
                    messages.success(request, "✅ Unit added successfully.")
                elif response.status_code == 400:
                    error = response.json().get("error", "Invalid data.")
                    messages.error(request, f"❌ {error}")
                else:
                    messages.error(request, f"❌ Failed to add unit: {response.status_code}")
            except Exception as e:
                messages.error(request, f"Connection Error: {e}")

        elif submit_type == "Update" and unit_id:
            api_url = f"{domain}api/units/update/{unit_id}/"
            try:
                response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
                if response.status_code == 200:
                    messages.success(request, "✅ Unit updated successfully.")
                else:
                    error_message = response.json().get("error", "Unknown error.")
                    messages.error(request, f"❌ Error updating unit: {error_message}")
            except Exception as e:
                messages.error(request, f"Connection Error: {e}")

        return redirect('/unit/')

    elif request.method == "GET":
        selected_id = request.GET.get("id")
        if selected_id:
            selectedUnit = next((unit for unit in unit_list if str(unit["id"]) == selected_id), None)

    context = {
        'unit_list': unit_list,
        'product_list': product_list,
        'unit_choices': unit_choices,
        'selectedUnit': selectedUnit
    }
    return render(request, 'Billing/unit.html', context)

def unitedit(request, id):
    unit_choices = ['Kg', 'Litre', 'Piece', 'Box']
    selectedUnit = {}
    unit_list = []
    product_list = []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/unit/")

    try:
        # Fetch all units
        unit_response = requests.get(f"{domain}api/units/")
        if unit_response.status_code == 200:
            unit_list = unit_response.json()

        # Fetch all products
        product_response = requests.get(f"{domain}api/products/")
        if product_response.status_code == 200:
            product_list = product_response.json()

        # Fetch selected unit
        unit_detail_response = requests.get(f"{domain}api/units/{id}/")
        if unit_detail_response.status_code == 200:
            selectedUnit = unit_detail_response.json()
        else:
            messages.error(request, "❌ Selected unit not found.")
            return redirect("/unit/")
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")
        return redirect("/unit/")

    if request.method == "POST":
        product_name = request.POST.get("product")
        unit_name = request.POST.get("unit_name")

        if not product_name or not unit_name:
            messages.error(request, "All fields are required.")
        else:
            data = {
                "product_name": product_name,
                "unit_of_product": unit_name
            }

            api_url = f"{domain}api/units/update/{id}/"
            try:
                response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
                if response.status_code == 200:
                    messages.success(request, "✅ Unit updated successfully.")
                    return redirect("/unit/")
                else:
                    try:
                        error = response.json().get("error", "Unknown error.")
                    except ValueError:
                        error = response.text.strip()
                    messages.error(request, f"❌ Error updating unit: {error}")
            except Exception as e:
                messages.error(request, f"Connection Error: {e}")

    context = {
        'unit_list': unit_list,
        'product_list': product_list,
        'unit_choices': unit_choices,
        'selectedUnit': selectedUnit
    }
    return render(request, 'Billing/unitedit.html', context)

def unitdelete(request, id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/unit/")

    api_url = f"{domain}api/units/delete/{id}/"
    try:
        response = requests.delete(api_url)

        if response.status_code == 204:
            messages.success(request, "✅ Unit deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error deleting unit: {error_message}")
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect("/unit/")

def gst(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/gst/")

    gst_list = fetch_api_data(f"{domain}api/gst/")
    product_list = fetch_api_data(f"{domain}api/products/")

    selected_gst = None
    selected_id = request.GET.get("id")
    if selected_id:
        try:
            response = requests.get(f"{domain}api/gst/{selected_id}/")
            if response.status_code == 200:
                selected_gst = response.json()
            else:
                messages.error(request, "❌ Failed to fetch GST for editing.")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    if request.method == "POST":
        gst_id = request.POST.get("gstId")
        product_id = request.POST.get("product")
        cgst = request.POST.get("cgst")
        sgst = request.POST.get("sgst")
        submit_type = request.POST.get("submitType")

        if not product_id or not cgst or not sgst:
            messages.error(request, "All fields are required.")
            return redirect("/gst/")

        product_name = ""
        for product in product_list:
            if str(product.get("id")) == str(product_id):
                product_name = product.get("product_name")
                break

        data = {
            "product_name": product_name,
            "cgst": cgst,
            "sgst": sgst
        }

        try:
            if submit_type == "Save":
                if any(g["product_name"] == product_name for g in gst_list):
                    messages.error(request, "GST for this product already exists.")
                else:
                    response = requests.post(
                        f"{domain}api/gst/create/",
                        json=data,
                        headers={"Content-Type": "application/json"}
                    )
                    if response.status_code in [200, 201]:
                        messages.success(request, "✅ GST added successfully.")
                    else:
                        messages.error(request, f"API Error: {response.status_code}")
            elif submit_type == "Update" and gst_id:
                response = requests.put(
                    f"{domain}api/gst/{gst_id}/update/",
                    json=data,
                    headers={"Content-Type": "application/json"}
                )
                if response.status_code == 200:
                    messages.success(request, "✅ GST updated successfully.")
                else:
                    messages.error(request, f"Update Failed: {response.status_code}")
            return redirect("/gst/")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    return render(request, "Billing/gst.html", {
        "gst_list": gst_list,
        "product_list": product_list,
        "selectedGst": selected_gst
    })

def gstdelete(request, gst_id):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/gst/")

    api_url = f"{domain}api/gst/delete/{gst_id}/"
    try:
        response = requests.delete(api_url)

        if response.status_code == 204:
            messages.success(request, "✅ GST entry deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Unknown error.")
            except ValueError:
                error_message = response.text or "Unknown error occurred."
            messages.error(request, f"❌ Error deleting GST entry: {error_message}")
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")

    return redirect("/gst/")

def gstedit(request, gst_id):
    try:
        domain = get_domain()  # Ensure this function is defined
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    try:
        response = requests.get(f"{domain}api/gst/{gst_id}/")
        if response.status_code == 200:
            selected_gst = response.json()
        else:
            messages.error(request, "❌ Failed to fetch GST entry.")
            return redirect('/gst/')
    except Exception as e:
        messages.error(request, f"Connection Error: {e}")
        return redirect('/gst/')

    try:
        product_response = requests.get(f"{domain}api/products/")
        product_list = product_response.json() if product_response.status_code == 200 else []
    except Exception as e:
        messages.error(request, f"Product List Error: {e}")
        product_list = []

    if request.method == "POST":
        product_id = request.POST.get("product")
        cgst = request.POST.get("cgst")
        sgst = request.POST.get("sgst")

        if not product_id or not cgst or not sgst:
            messages.error(request, "All fields are required.")
            return redirect('gst_edit', gst_id=gst_id)

        data = {
            "product": product_id,
            "cgst": cgst,
            "sgst": sgst
        }

        api_url = f"{domain}api/gst/update/{gst_id}/"
        try:
            response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                messages.success(request, "✅ GST updated successfully.")
                return redirect('/gst/')
            else:
                try:
                    error_json = response.json()
                    error_message = error_json.get("error") or str(error_json)
                except ValueError:
                    error_message = response.text.strip()
                messages.error(request, f"❌ Error updating GST: {error_message}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    context = {
        'selectedGst': selected_gst,
        'product_list': product_list,
    }
    return render(request, "Billing/gstedit.html", context)

UNIT_MAP = {
    'pcs': 1,
    'kg': 2,
    'litre': 3
}

UNIT_REVERSE_MAP = {v: k for k, v in UNIT_MAP.items()}

def billing(request):
    if request.method == "POST":
        customer_code = request.POST.get('customer')
        items_json = request.POST.get('items_json')

        if not items_json:
            return redirect('billing')

        items = json.loads(items_json)
        hsn_no = request.POST.get('hsn_no')
        gst_number = request.POST.get('gst_number')
        bill_no = f"BILL-{uuid.uuid4().hex[:6]}"

        grand_total_amount = 0  # calculate grand total from items
        for item in items:
            try:
                rate = float(item['rate'])
                qty = int(item['quantity'])
                cgst = float(item.get('cgst', 0))
                sgst = float(item.get('sgst', 0))
                total = rate * qty * (1 + (cgst + sgst) / 100)
                grand_total_amount += total
                unit_name = item['unit']
                unit_id = UNIT_MAP.get(unit_name, 0)
            except Exception as e:
                print("Item error:", e)
                continue

            amount = rate * qty  # Without GST
            total = amount * (1 + (cgst + sgst) / 100)
            grand_total_amount += total

            Billing.objects.create(
                customer_code=customer_code,
                product_id=item['product_id'],
                unit_id=unit_id,
                rate=rate,
                toat_count=str(qty),
                g_gst=str(cgst),
                hsn_no=hsn_no,
                s_gst=str(sgst),
                amount=str(round(amount, 2)),
                total=round(total, 2),
                bill_no=bill_no,
                gst_number=gst_number,
                total_in_words="",  # will update later
                created_on=timezone.now(),
                updated_on=timezone.now(),
                created_by=request.session.get("UserId"),
                updated_by=request.user.id if request.user.is_authenticated else 0
            )

        # Compute words after processing all items
        total_in_words = num2words(grand_total_amount, to='currency', lang='en_IN')

        # Optional: update total_in_words for each item if needed
        Billing.objects.filter(bill_no=bill_no).update(total_in_words=total_in_words)

        return redirect('billing')

    # ---------- GET request logic ----------
    filter_q = Q()
    from_date = request.GET.get("from")
    to_date = request.GET.get("to")
    customer_code = request.GET.get("customer")

    if from_date:
        filter_q &= Q(created_on__date__gte=from_date)
    if to_date:
        filter_q &= Q(created_on__date__lte=to_date)
    if customer_code:
        filter_q &= Q(customer_code=customer_code)

    filtered_bills = Billing.objects.filter(filter_q).order_by('-created_on')
    customers = Customer.objects.all()
    products = Product.objects.all()

    bill_groups = defaultdict(list)
    for bill in filtered_bills:
        bill_groups[bill.bill_no].append(bill)

    bill_summary = {}
    grand_total_amount = 0
    for bill_no, bill_list in bill_groups.items():
        try:
            total_qty = round(sum(float(b.toat_count or 0) for b in bill_list), 2)
        except ValueError:
            total_qty = 0

        try:
            total_amount = round(sum(float(b.total or 0) for b in bill_list), 2)
        except ValueError:
            total_amount = 0

        grand_total_amount += total_amount

        customer = next((c for c in customers if str(c.id) == str(bill_list[0].customer_code)), None)
        product = next((p for p in products if str(p.id) == str(bill_list[0].product_id)), None)

        for bill in bill_list:
            bill.customer_name = customer.customer_name if customer else "-"
            bill.product_name = product.product_name if product else "-"
            bill.unit = UNIT_REVERSE_MAP.get(bill.unit_id, '-')
            bill.qty = bill.toat_count
            bill.cgst = bill.g_gst
            bill.sgst = bill.s_gst

        bill_summary[bill_no] = {
            'items': bill_list,
            'total_qty': total_qty,
            'total_amount': total_amount,
            'item_count': len(bill_list),
            'customer_name': bill_list[0].customer_name,
            'date': bill_list[0].created_on,
            'gst_number': bill_list[0].gst_number,
            'total_in_words': bill_list[0].total_in_words,
        }

    total_in_words = num2words(grand_total_amount, to='currency', lang='en_IN') if grand_total_amount > 0 else ""

    context = {
        'bill_groups': bill_groups,
        'bill_summary': bill_summary,
        'grand_total_amount': grand_total_amount,
        'total_in_words': total_in_words,
        'customers': customers,
        'products': products,
    }

    return render(request, 'Billing/billing.html', context)

def invoice_view(request, bill_id):
    bill = get_object_or_404(Billing, id=bill_id)
    items = Billing.objects.filter(bill_no=bill.bill_no)
    customer = Customer.objects.filter(id=bill.customer_code).first()
    products = Product.objects.all()

    total_without_gst = 0
    total_cgst = 0
    total_sgst = 0

    for item in items:
        product = next((p for p in products if str(p.id) == str(item.product_id)), None)
        item.product_name = product.product_name if product else 'N/A'
        item.qty = int(item.toat_count)
        item.rate = float(item.rate)
        item.cgst = float(item.g_gst)
        item.sgst = float(item.s_gst)
        item.hsn = item.hsn_no
        item.amount = item.qty * item.rate  # base amount

        item.cgst_amt = item.amount * item.cgst / 100
        item.sgst_amt = item.amount * item.sgst / 100


        total_without_gst += item.amount
        total_cgst += item.cgst_amt
        total_sgst += item.sgst_amt

    grand_total = total_without_gst + total_cgst + total_sgst
    total_in_words = num2words(grand_total, to='currency', lang='en_IN')

    return render(request, 'Billing/invoice.html', {
        'bill': bill,
        'items': items,
        'customer': customer,
        'total_without_gst': total_without_gst,
        'total_cgst': total_cgst,
        'total_sgst': total_sgst,
        'grand_total': grand_total,
        'total_in_words': total_in_words,
    })

def invoice_pdf(request, bill_id):
    bill = get_object_or_404(Billing, id=bill_id)
    items = Billing.objects.filter(bill_no=bill.bill_no)
    customer = Customer.objects.filter(id=bill.customer_code).first()
    products = Product.objects.all()

    total_without_gst = 0
    total_cgst = 0
    total_sgst = 0

    for item in items:
        product = next((p for p in products if str(p.id) == str(item.product_id)), None)
        item.product_name = product.product_name if product else 'N/A'
        item.qty = int(item.toat_count)
        item.rate = float(item.rate)
        item.cgst = float(item.g_gst)
        item.sgst = float(item.s_gst)
        item.hsn = item.hsn_no
        item.amount = item.qty * item.rate

        item.cgst_amt = item.amount * item.cgst / 100
        item.sgst_amt = item.amount * item.sgst / 100

        total_without_gst += item.amount
        total_cgst += item.cgst_amt
        total_sgst += item.sgst_amt

    grand_total = total_without_gst + total_cgst + total_sgst
    total_in_words = num2words(grand_total, to='currency', lang='en_IN')

    html = render_to_string('Billing/invoice.html', {
        'bill': bill,
        'items': items,
        'customer': customer,
        'total_without_gst': total_without_gst,
        'total_cgst': total_cgst,
        'total_sgst': total_sgst,
        'grand_total': grand_total,
        'total_in_words': total_in_words,
    }, request=request)

    config = pdfkit.configuration(wkhtmltopdf=r"/usr/bin/wkhtmltopdf")
    pdf = pdfkit.from_string(html, False, configuration=config)

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="invoice_{bill.bill_no}.pdf"'
    return response

def salary_slip_view(request):
    employees = Employee.objects.all()
    years = Financialyear.objects.values_list('financialyear_startyear', flat=True).distinct().order_by('-financialyear_startyear')
    months = Months.objects.all()  # ✅ Use Month table for dropdown if you want month names in dropdown too
    salary = None
    employee_name = None
    company_name = None
    month_name = None

    if request.method == 'POST':
        employee_code = request.session.get('EmployeeCode')
        month = request.POST.get('month')
        year = request.POST.get('year')

        salary = Salary.objects.filter(employee_code=employee_code, month=month, year=year).first()
        employee = Employee.objects.filter(employee_code=employee_code).first()
        
        if employee:
            employee_name = f"{employee.employee_firstname} {employee.employee_middlename} {employee.employee_lastname}"
            company = Company.objects.filter(company_code=employee.company_code).first()
            if company:
                company_name = company.company_name

        if month:
            try:
                month_obj = Months.objects.get(month_id=month)
                month_name = month_obj.month_name
            except Months.DoesNotExist:
                month_name = f"Month-{month}"

    context = {
        'employees': employees,
        'years': years,
        'months': months,
        'salary': salary,
        'employee_name': employee_name,
        'company_name': company_name,
        'month_name': month_name,  
    }
    return render(request, 'salary_slip_page.html', context)

def download_salary_slip(request, employee_code, month, year):
    try:
        salary = Salary.objects.get(employee_code=employee_code, month=month, year=year)

        employee = Employee.objects.get(employee_code=salary.employee_code)

        try:
            month_obj = Months.objects.get(month_id=salary.month)
            month_name = month_obj.month_name
        except Months.DoesNotExist:
            month_name = f"Month-{salary.month}"

        employee_name = " ".join(filter(None, [
            employee.employee_firstname,
            employee.employee_middlename,
            employee.employee_lastname
        ]))

        if salary.salarycredited:
            amount_in_words = num2words(
                salary.salarycredited,
                to='currency',
                lang='en_IN'
            ).replace('euro', 'Rupees').replace('cents', 'paise')
        else:
            amount_in_words = "Zero Rupees"

        context = {
            "salary": salary,
            "employee_name": employee_name,
            "company_name": "SanPurnam Infotech Pvt. Ltd.",
            "amount_in_words": amount_in_words,
            "month_name": month_name  
        }

        template = get_template('salary_slip_pdf_template.html')
        html = template.render(context)

        # ✅ PDF config
        config = pdfkit.configuration(
            wkhtmltopdf=r"/usr/bin/wkhtmltopdf"
        )

        # ✅ Generate PDF
        pdf = pdfkit.from_string(html, False, configuration=config)

        # ✅ HTTP response
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="SalarySlip_{employee_code}_{month}_{year}.pdf"'

        return response

    except Salary.DoesNotExist:
        return HttpResponse("Salary details not found.", status=404)
    except Employee.DoesNotExist:
        return HttpResponse("Employee details not found.", status=404)
 
def advance_cutting(request):
    employee = Employee.objects.all()
    months = list(calendar.month_name)[1:]  # ['January', ..., 'December']
    current_year = dt.now().year
 
    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")
 
        employee_code = data.get("employee_code")
        month = data.get("month")
        year = data.get("year")
        amount = data.get("amount")
        ctype = data.get("type")
 
        # Save or update logic
        if submitType == "Save":
            AdvanceCutting.objects.create(
                employee_code=employee_code,
                month=months.index(month) + 1,
                year=int(year),
                cutting=amount,
                type=ctype,
                createdon=timezone.now(),
                createdby=request.session.get("UserId")
            )
            return redirect("/advance_cutting/")
 
        elif submitType == "Update":
            cuttingId = data.get("cuttingId")
            if cuttingId:
                update = AdvanceCutting.objects.get(id=cuttingId)
                update.employee_code = employee_code
                update.month = months.index(month) + 1
                update.year = int(year)
                update.cutting = amount
                update.type = ctype
                update.updatedon = timezone.now()
                update.updatedby = request.session.get("UserId")
                update.save()
                return redirect("/advance_cutting/")
 
        elif submitType == "getToEdit":
            cuttingId = data.get("selectedAdvanceCuttings")
            selectedCutting = AdvanceCutting.objects.get(id=cuttingId)
            selectedCutting.month_name = months[selectedCutting.month - 1] if selectedCutting.month else ''
            context = {
                "employee": employee,
                "months": months,
                "current_year": current_year,
                "advance_cuttings": AdvanceCutting.objects.all().order_by("-year", "-month"),
                "selectedCutting": selectedCutting,
                "launchEditModal": True
            }
            return render(request, "Payroll/advance_cutting.html", context)
 
    # GET request
    advance_cuttings = AdvanceCutting.objects.all().order_by("-year", "-month")
    for record in advance_cuttings:
        record.month_name = months[record.month - 1] if record.month and 1 <= record.month <= 12 else ''
 
    context = {
        "employee": employee,
        "months": months,
        "current_year": current_year,
        "advance_cuttings": advance_cuttings
    }
    return render(request, "Payroll/advance_cutting.html", context)
 
def advance_cuttingedit(request, cutting_id):
    months = list(calendar.month_name)[1:]  # ['January', ..., 'December']
    current_year = dt.now().year
    employee = Employee.objects.all()
 
    try:
        cutting = AdvanceCutting.objects.get(id=cutting_id)
    except AdvanceCutting.DoesNotExist:
        messages.error(request, "Advance Cutting record not found.")
        return redirect('/advance_cutting/')
 
    # Derive month name from stored numeric value (e.g., 1 -> January)
    month_name = calendar.month_name[cutting.month] if cutting.month else ''
 
    if request.method == "POST":
        data = request.POST
 
        cutting.employee_code = data.get("employee_code")
        month = data.get("month")
        cutting.month = months.index(month) + 1 if month in months else None
        cutting.year = int(data.get("year")) if data.get("year") else None
        cutting.cutting = data.get("amount")
        cutting.type = data.get("type")
        cutting.updatedon = timezone.now()
        cutting.updatedby = request.session.get("UserId")
 
        cutting.save()
        messages.success(request, "Advance Cutting updated successfully.")
        return redirect('/advance_cutting/')
 
    context = {
        'selectedCutting': cutting,
        'employee': employee,
        'months': months,
        'month_name': month_name,
        'current_year': current_year,
    }
    return render(request, 'Payroll/advance_cuttingedit.html', context)
 
def advance_cuttingdelete(request, cutting_id):
    try:
        cutting = AdvanceCutting.objects.get(id=cutting_id)
        cutting.delete()
        messages.success(request, "Advance Cutting deleted successfully.")
    except AdvanceCutting.DoesNotExist:
        messages.error(request, "Advance Cutting record not found.")
    return redirect('/advance_cutting/')
 
def advance_paid(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    employees = fetch_api_data(f"{domain}api/employee/")
    today = date.today()
    selectedPaid = None

    if request.method == "POST":
        data = request.POST
        submitType = data.get("submitType")

        employee_code = data.get("employee_code")
        paid_date = data.get("date")  # Avoid overwriting `date` class
        paid_amount = data.get("paid_amount")

        if submitType == "Save":
            AdvancePaid.objects.create(
                employee_code=employee_code,
                date=paid_date,
                paid_amount=paid_amount,
                createdon=timezone.now(),
                createdby=request.session.get("UserId")
            )
            return redirect("/advance_paid/")

        elif submitType == "Update":
            advancePaidId = data.get("advancePaidId")
            if advancePaidId:
                update = AdvancePaid.objects.get(id=advancePaidId)
                update.employee_code = employee_code
                update.date = paid_date
                update.paid_amount = paid_amount
                update.updatedon = timezone.now()
                update.updatedby = request.session.get("UserId")
                update.save()
                return redirect("/advance_paid/")

        elif submitType == "getToEdit":
            advancePaidId = data.get("selectedAdvancePaid")
            if advancePaidId:
                selectedPaid = AdvancePaid.objects.get(id=advancePaidId)

    # Define context regardless of request method
    context = {
        "employees": employees,
        "advance_paids": AdvancePaid.objects.all().order_by("-date"),
        "selectedPaid": selectedPaid,
        "today": today
    }

    return render(request, "Payroll/advance_paid.html", context) 

def employee_shifts(request):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/employeeshift/")

    # Get logged-in employee_code from session
    employee_code = request.session.get("EmployeeCode")
    if not employee_code:
        messages.error(request, "Employee code not found in session.")
        return redirect("/login/")

    # Fetch employee data from DB
    try:
        employee = Employee.objects.filter(employee_code=employee_code)
        company = Company.objects.all()
        financialyear = Financialyear.objects.all()
        department = Department.objects.all()
        workshifts = Workshift.objects.all()
    except Exception as e:
        messages.error(request, f"Database Error: {e}")
        return redirect("/employeeshift/")

    # If you have EmployeeShift model in DB, use it, else use API as fallback:
    try:
        from .models import EmployeeShift  # Assuming model exists
        shifts = EmployeeShift.objects.filter(employee_code=employee_code)
    except ImportError:
        # Fallback: Fetch shifts from API
        def fetch_api_data(url):
            try:
                response = requests.get(url)
                if response.status_code == 200:
                    return response.json()
                else:
                    messages.error(request, f"API Error: {response.status_code}")
            except Exception as e:
                messages.error(request, f"API Error: {e}")
            return []

        all_shifts = fetch_api_data(f"{domain}api/employeeshifts/")
        shifts = [s for s in all_shifts if s.get("employee_code") == employee_code]

    # Handle POST request (still using API)
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "employee_code": [employee_code],
            "workshiftId": request.POST.get("workshift_id"),
            "startDate": request.POST.get("startdate"),
            "endDate": request.POST.get("enddate")
        }

        try:
            response = requests.post(
                f"{domain}api/employeeshifts/assign/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Employee shift assigned successfully.")
                return redirect("/employeeshift/")
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"
                messages.error(request, error_message)
        except requests.exceptions.RequestException as e:
            messages.error(request, f"Connection Error: {str(e)}")

    context = {
        'shifts': shifts,
        'company': company,
        'financialyear': financialyear,
        'employee': employee,
        'department': department,
        'workshifts': workshifts,
    }

    return render(request, 'Employee/shift.html', context)


def dailyattendances(request):
    domain = get_domain()

    # Get employee code from session
    employee_code = request.session.get("EmployeeCode")
    if not employee_code:
        messages.error(request, "Employee code not found in session.")
        return redirect('/login/')

    # Generate year list for dropdown
    current_year = dt.now().year
   
    years = list(range(2005, 2026))[::-1]
    # Handle selected filters
    selected_month = request.POST.get('monthDropdown') if request.method == 'POST' else None
    selected_year = request.POST.get('yearDropdown') if request.method == 'POST' else None

    try:
        dailyattendance = AttendanceDaily.objects.filter(employee_code=employee_code)

        # Filter by month and year if selected
        if selected_month:
            dailyattendance = dailyattendance.filter(date__month=int(selected_month))
        if selected_year:
            dailyattendance = dailyattendance.filter(date__year=int(selected_year))

        employees = fetch_api_data(request, f"{domain}api/employee/")
        companies = fetch_api_data(request, f"{domain}api/companies/")
        department = fetch_api_data(request, f"{domain}api/department/")


    except Exception as e:
        dailyattendance = []
        employees = []
        companies = []
        department = []
        messages.error(request, f"Database Error: {str(e)}")

    # Handle attendance form submission
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "employee_code": employee_code,
            "date": request.POST.get("date"),
            "in_time": request.POST.get("in_time"),
            "out_time": request.POST.get("out_time"),
            "remarks": request.POST.get("remarks"),
        }

        try:
            response = requests.post(f"{domain}api/attendance/create/", json=data)
            if response.status_code == 201:
                messages.success(request, "Attendance added successfully")
                return redirect('/dailyAttendance/')
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"
                messages.error(request, error_message)
        except Exception as e:
            messages.error(request, f"API Error: {str(e)}")

    context = {
        'dailyattendance': dailyattendance,
        'employees': employees,
        'companies': companies,
        'department': department,
        'years': years,
        'selected_month': selected_month,
        'year': selected_year,
    }

    return render(request, 'Attendance/dailyattendances.html', context)
 
def format_hours(work_hours, in_time=None, out_time=None):
    hours = int(work_hours)
    minutes = int((work_hours - hours) * 60)
    if in_time and out_time:
        return f"{in_time.strftime('%H:%M')} - {out_time.strftime('%H:%M')} ({hours}h {minutes}m)"
    return f"{hours}h {minutes}m"
 
def monthly_timesheet(request):
    try:
        employee_code = request.session.get("EmployeeCode")
        if not employee_code:
            return redirect('/login/')
 
        employee = Employee.objects.get(employee_code=employee_code)
        today = date.today()
        year = int(request.GET.get('year', today.year))
        month = int(request.GET.get('month', today.month))
 
        _, num_days = monthrange(year, month)
        start_date = date(year, month, 1)
        end_date = date(year, month, num_days)
 
        records = AttendanceDaily.objects.filter(
            employee_code=employee_code,
            date__range=(start_date, end_date)
        )
 
        timesheet = {}
        attendance_events = []
        total_minutes = 0
        attendance_days = 0
        record_days = set()
 
        for day in range(1, num_days + 1):
            timesheet[day] = {"in_time": "--:--", "out_time": "--:--", "hours": "-", "status": "absent"}
 
        for rec in records:
            if rec.date > today:
                continue
 
            day = rec.date.day
            record_days.add(day)
 
            in_time_str = rec.in_time.strftime('%H:%M') if rec.in_time else "--:--"
            out_time_str = rec.out_time.strftime('%H:%M') if rec.out_time else "--:--"
            hours_text = "-"
            status = "absent"
 
            if rec.work_hours:
                if rec.in_time and rec.out_time:
                    hours_text = format_hours(rec.work_hours, rec.in_time, rec.out_time)
                else:
                    hours_text = format_hours(rec.work_hours)
 
                total_minutes += rec.work_hours * 60
                attendance_days += 1
 
                if rec.remarks and "late" in rec.remarks.lower():
                    status = "late"
                else:
                    status = "present"
 
            elif rec.remarks and "late" in rec.remarks.lower():
                status = "late"
                hours_text = "-"
                attendance_days += 1
 
            elif rec.remarks and "present" in rec.remarks.lower():
                status = "present"
                hours_text = "-"
                attendance_days += 1
 
            timesheet[day] = {
                "in_time": in_time_str,
                "out_time": out_time_str,
                "hours": hours_text,
                "status": status
            }
 
            color = "#28a745" if status == "present" else "#ffc107" if status == "late" else "#dc3545"
            attendance_events.append({
                "title": hours_text if status != "absent" else "Absent",
                "start": rec.date.strftime("%Y-%m-%d"),
                "color": color
            })
 
        # Mark Absent only for past dates without record
        end_day_for_absent = today.day - 1 if (year == today.year and month == today.month) else num_days
        for day in range(1, end_day_for_absent + 1):
            if day not in record_days:
                d = date(year, month, day)
                timesheet[day] = {
                    "in_time": "--:--",
                    "out_time": "--:--",
                    "hours": "-",
                    "status": "absent"
                }
                attendance_events.append({
                    "title": "Absent",
                    "start": d.strftime("%Y-%m-%d"),
                    "color": "#dc3545"
                })
 
        # Add Sunday as weekend background
        for day in range(1, num_days + 1):
            d = date(year, month, day)
            if d > today:
                continue
            if d.weekday() == 6:
                attendance_events.append({
                    "start": d.strftime("%Y-%m-%d"),
                    "display": "background",
                    "color": "#ffffff"
                })
 
        # Return total hours in both formats
        total_hours = f"{int(total_minutes // 60)}h {int(total_minutes % 60)}m"
        total_hours_decimal = round(total_minutes / 60, 2)
 
        context = {
            "employee_name": f"{employee.employee_firstname} {employee.employee_lastname}",
            "timesheet": timesheet,
            "year": year,
            "month": month,
            "month_name": start_date.strftime('%B'),
            "num_days": num_days,
            "start_date": start_date,
            "total_hours": total_hours,
            "total_hours_decimal": total_hours_decimal,
            "attendance_days": attendance_days,
            "months": list(range(1, 13)),
            "years": list(range(today.year - 2, today.year + 2)),
            "attendance_events": attendance_events
        }
 
        return render(request, 'Attendance/timesheet.html', context)
 
    except Exception as e:
        return render(request, 'Attendance/error.html', {'error': str(e)})

def profile(request):
    try:
        employee_code = request.session.get("EmployeeCode")
        if not employee_code:
            messages.error(request, "Session expired or employee code not found.")
            return redirect('/login/')
 
        employee = Employee.objects.get(employee_code=employee_code)
        today = now().date()
        current_month = today.month
        current_year = today.year
 
        # 🗓️ Start and end of month
        start_date = date(current_year, current_month, 1)
        end_date = date(current_year, current_month, calendar.monthrange(current_year, current_month)[1])
        total_days = (end_date - start_date).days + 1
 
        # ✅ Attendance for current month
        month_attendance = AttendanceDaily.objects.filter(
            employee_code=employee_code,
            date__range=(start_date, end_date)
        )
 
        present_days = month_attendance.filter(remarks__iexact="Present").count()
        late_days = month_attendance.filter(remarks__icontains="Late").count()
 
        attendance_dates = set(month_attendance.values_list("date", flat=True))
        all_month_dates = set(start_date + timedelta(days=i) for i in range(total_days))
 
        absent_days = len(all_month_dates - attendance_dates)
 
        # ✅ Percentages
        if total_days > 0:
            present_percent = round((present_days / total_days) * 100, 1)
            late_percent = round((late_days / total_days) * 100, 1)
            absent_percent = round((absent_days / total_days) * 100, 1)
        else:
            present_percent = late_percent = absent_percent = 0
 
        # ✅ All attendance data
        attendance_qs = AttendanceDaily.objects.filter(employee_code=employee_code)
        attendance_today = attendance_qs.filter(date=today)
        attendance_all = attendance_qs.order_by('-date')
 
        # ✅ Default shift
        shift = Workshift.objects.first()
 
        # ✅ Leave (for summary, not for absent logic)
        leave_data = Leaveapplication.objects.filter(employee_code=employee_code)
        leave_categories = Leavecategory.objects.all()
 
        for app in leave_data:
            app.total_days = (app.todate - app.fromdate).days + 1 if app.fromdate and app.todate else 0
 
        leave_summary = []
        for category in leave_categories:
            approved = leave_data.filter(leavecategory_id=category.leavecategory_id, status="Approved")
            total_used = sum((app.todate - app.fromdate).days + 1 for app in approved if app.fromdate and app.todate)
            leave_summary.append({
                "leavecategory_name": category.leavecategory_name,
                "total_leaves": total_used,
                "remaining": 0
            })
 
        # ✅ FullCalendar events (Attendance + Leave + Absent + Sunday)
        attendance_events = []
 
        # Step 1: Add attendance-based colors
        attendance_dates_set = set()
        for log in attendance_qs:
            attendance_dates_set.add(log.date)
 
            if log.remarks in ["In-time", "Present"]:
                color = "#28a745"  # green
            elif "Late" in log.remarks:
                color = "#f8c221"  # yellow
            elif log.remarks == "Absent":
                color = "#dc3545"  # red
            elif log.remarks == "Leave":
                color = "#17a2b8"  # blue
       
 
            attendance_events.append({
                "start": log.date.strftime("%Y-%m-%d"),
                "display": "background",
                "color": color
            })
 
        # Step 2: Add leave dates from Leaveapplication
        leave_dates_set = set()
        approved_leaves = leave_data.filter(status="Approved")
        for leave in approved_leaves:
            if leave.fromdate and leave.todate:
                for i in range((leave.todate - leave.fromdate).days + 1):
                    dt = leave.fromdate + timedelta(days=i)
                    if dt not in attendance_dates_set:
                        leave_dates_set.add(dt)
                        attendance_events.append({
                            "start": dt.strftime("%Y-%m-%d"),
                            "display": "background",
                            "color": "#0d0e0e"  # dark blue for leave
                        })
 
        # Step 3: Fill in absent dates
        if attendance_qs.exists():
            min_date = attendance_qs.order_by('date').first().date
            max_date = attendance_qs.order_by('-date').first().date
            full_range = [min_date + timedelta(days=i) for i in range((max_date - min_date).days + 1)]
 
            for dt in full_range:
                if dt not in attendance_dates_set and dt not in leave_dates_set:
                    attendance_events.append({
                        "start": dt.strftime("%Y-%m-%d"),
                        "display": "background",
                        "color": "#dc3545"  # red for absent
                    })
 
            # Step 4: Mark Sundays (if not already present)
            for dt in full_range:
                if dt.weekday() == 6:  # Sunday
                    if dt not in attendance_dates_set and dt not in leave_dates_set:
                        attendance_events.append({
                            "start": dt.strftime("%Y-%m-%d"),
                            "display": "background",
                            "color": "#faf8f8ff"  # white for Sunday
                        })
 
        # ✅ Overtime sample data
        overtime_labels = ['May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct']
        overtime_data = [31.1, 31.7, 28.1, 25.8, 21.9, 7.8]

        # ✅ FETCH base64 photo from EmployeePhoto table
        base64_photo = None
        try:
            photo = EmployeePhoto.objects.get(employee_code=employee_code)
            base64_photo = base64.b64encode(photo.image).decode('utf-8')
        except EmployeePhoto.DoesNotExist:
            base64_photo = None
 
 
        context = {
            "employee": employee,
            "today": today,
            "attendance": attendance_today,
            "attendance_all": attendance_all,
            "present_days": present_days,
            "late_days": late_days,
            "absent_days": absent_days,
            "present_percent": present_percent,
            "late_percent": late_percent,
            "absent_percent": absent_percent,
            "total_days": total_days,
            "shift": shift,
            "leave": leave_data,
            "leavecategory": leave_categories,
            "leave_summary": leave_summary,
            "overtime_labels": overtime_labels,
            "overtime_data": overtime_data,
            "attendance_events": attendance_events,
            "global_profile_photo": base64_photo,
 
        }
 
        return render(request, "Employee/profile.html", context)
 
    except Exception as e:
        messages.error(request, f"Error: {e}")
        return redirect("/") 
 
def taskdashboard(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
    # Get all statuses in sequence order
    statuses = Taskstatusmanager.objects.order_by('sequence')
 
    # Create a dictionary to hold tasks grouped by status
    tasks_by_status = {}
 
    for status in statuses:
        tasks = Taskmanager.objects.filter(task_status=status.status_id)
        tasks_by_status[status.status_name] = tasks
 
    # Get all employees
    employees = Employee.objects.all()
 
    # Annotate task counts and completed task counts per employee
    task_counts = (
        Taskmanager.objects
        .values('assigned_to')
        .annotate(
            total=Count('id'),
            completed=Count('id', filter=Q(task_status='0'))  # Adjust if your closed status has another name
        )
    )
 
    # Convert counts to dictionary
    counts_lookup = {
        item['assigned_to']: (item['total'], item['completed']) for item in task_counts
    }
 
    # Attach count and completion rate to each employee
    for emp in employees:
        total, completed = counts_lookup.get(emp.employee_code, (0, 0))
        emp.task_count = total
        emp.completion_rate = f"{(completed / total * 100):.0f}%" if total > 0 else "0%"
 
    return render(request, "Task_Manager/taskmanagerdashboard.html", {
        "tasks_by_status": tasks_by_status,
        "employees": employees,
    })
  
def taskstatusmanager(request):
    if request.method == "POST":
        new_status = request.POST.get("status")
        after_status_id = request.POST.get("after")  # <-- Getting status_id from dropdown
 
        if not new_status or not after_status_id:
            return render(request, "Task_Manager/taskstatusmanager.html", {
                "task_status_list": Taskstatusmanager.objects.all().order_by('sequence'),
                "after_options": Taskstatusmanager.objects.all().order_by('sequence'),
                "error": "Both fields are required."
            })
 
        # Fetch all current statuses in order
        status_list = list(Taskstatusmanager.objects.all().order_by('sequence'))
 
        # Create new status ID
        new_id = f"STS{len(status_list) + 1:03d}"
 
        # New entry (temporary, will assign sequence later)
        new_entry = Taskstatusmanager(
            status_id=new_id,
            status_name=new_status,
            created_at=timezone.now()
        )
 
        # Find index of the selected status_id and insert after
        insert_index = next(
            (i for i, s in enumerate(status_list) if s.status_id == after_status_id),
            len(status_list)
        ) + 1
 
        status_list.insert(insert_index, new_entry)
 
        # Reassign sequence
        for i, item in enumerate(status_list):
            item.sequence = i
 
        # Save using update_or_create
        with transaction.atomic():
            for item in status_list:
                Taskstatusmanager.objects.update_or_create(
                    status_id=item.status_id,
                    defaults={
                        'status_name': item.status_name,
                        'sequence': item.sequence,
                        'created_at': item.created_at
                    }
                )
 
        return redirect("taskstatusmanager")
 
    return render(request, "Task_Manager/taskstatusmanager.html", {
        "task_status_list": Taskstatusmanager.objects.all().order_by('sequence'),
        "after_options": Taskstatusmanager.objects.all().order_by('sequence')
    })
 
def taskmanager_report(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []
 
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
 
    # Master data from APIs
    employees = fetch_api_data(f"{domain}api/employee/")
    years = list(reversed([y for y in range(2022, dt.now().year + 2)]))
    months = [(i, month_name[i]) for i in range(1, 13)]
 
    task_list = fetch_api_data(f"{domain}api/task/")
    selected_employee = None
    selected_month = None
    selected_year = None
 
    # Create a mapping of employee_code -> full name
    emp_dict = {
        emp["employee_code"]: f"{emp['employee_firstname']} {emp['employee_lastname']}"
        for emp in employees
    }
 
    if request.method == "POST":
        emp_code = request.POST.get("employee_code")
        month = request.POST.get("month")
        year = request.POST.get("year")
 
        if emp_code:
            task_list = [t for t in task_list if t.get("assigned_to") == emp_code]
            selected_employee = Employee.objects.filter(employee_code=emp_code).first()
 
        if month and year:
            selected_month = month_name[int(month)]
            selected_year = year
            task_list = [
                t for t in task_list
                if dt.fromisoformat(t.get("date_timestap")).month == int(month)
                and dt.fromisoformat(t.get("date_timestap")).year == int(year)
            ]
 
 
    # Attach employee name to each task
    for task in task_list:
        task["employee_name"] = emp_dict.get(task.get("assigned_to"), "Unknown")
 
    return render(request, "Reports/taskmanagerReport.html", {
        "task_list": task_list,
        "employees": employees,
        "months": months,
        "years": years,
        "selected_employee": selected_employee,
        "selected_month": selected_month,
        "selected_year": selected_year,
    })
 
 
def generate_task_pdf(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '').strip()
        filename = request.POST.get("filename", "Task_Report")
 
        if not html_content:
            return HttpResponse("Error: No content provided for PDF", status=400)
 
        pdf_file = BytesIO()
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)
 
        if pisa_status.err:
            return HttpResponse("Error generating PDF", status=500)
 
        response = HttpResponse(pdf_file.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}.pdf"'
        return response
 
    return HttpResponse("Invalid request method", status=405)

def get_task_details(request, task_id):
    try:
        task = Taskmanager.objects.get(task_id=task_id)
    except Taskmanager.DoesNotExist:
        raise Http404("Task not found.")
 
    data = {
        "description": task.task_description,
        "assigned_to": task.assigned_to,
        "status": str(task.task_status.status_name) if task.task_status else "No Status",
        "date": task.date_timestap.strftime("%Y-%m-%d %H:%M") if task.date_timestap else "",
        "priority": task.taskpriority,
        "note": task.notes or "No Notes",
        "reason": task.reason or "",
        "deadline": task.deadline_date.strftime("%Y-%m-%d %H:%M") if task.deadline_date else "",
    }
    return JsonResponse(data)
 
def edit_task_modal(request, task_id):
    task = get_object_or_404(Taskmanager, id=task_id)
    employees = Employee.objects.all()
    statuses = Taskstatusmanager.objects.order_by('sequence')
 
    if request.method == 'POST':
        task.task_description = request.POST.get('description')
        task.taskpriority = request.POST.get('priority')
        task.notes = request.POST.get('notes')
        task.reason = request.POST.get('reason')
        task.assigned_to = request.POST.get('assigned_to')
 
        status_id = request.POST.get('status')
        if status_id:
            task.task_status = get_object_or_404(Taskstatusmanager, status_id=status_id)
 
        deadline = request.POST.get('deadline')
        if deadline:
            task.deadline_date = timezone.dt.strptime(deadline, '%Y-%m-%dT%H:%M')
 
        task.save()
        return redirect('taskdashboard')
 
    return render(request, 'Admin/edit_task.html', {
        'task': task,
        'employees': employees,
        'statuses': statuses,
    })
 
def employee_task_list(request):
    employee_code = request.session.get("EmployeeCode")
    user_role = request.session.get("Role")
    status_list = Taskstatusmanager.objects.order_by('sequence')
 
    if not employee_code:
        messages.error(request, "Please log in first.")
        return redirect("/login/")
 
    excluded_statuses = ["Completed", "Closed", "Reassign"]
 
    # Build a Q object that excludes case-insensitive matches
    exclusion_filter = Q()
    for status in excluded_statuses:
        exclusion_filter |= Q(status__iexact=status)
 
    if user_role == "Admin":
        tasks = Taskmanager.objects.exclude(exclusion_filter).order_by("-id")
        employees = Employee.objects.all()
    else:
        tasks = Taskmanager.objects.filter(
            assigned_to=employee_code
        ).exclude(exclusion_filter).order_by("-id")
        employees = Employee.objects.filter(employee_code=employee_code)
 
    return render(request, "Admin/tasks.html", {
        "tasks": tasks,
        "employees": employees,
        "status_list": status_list,
        "user_role": user_role,
    })
 
def employee_edit_task(request, task_id):
    task = get_object_or_404(Taskmanager, id=task_id)

    if request.method == "POST":
        status_value = request.POST.get("task_status")
        reason_value = request.POST.get("reason", "").strip()
        assigned_to = request.POST.get("assigned_to")

        # ✅ Validation: Reason is mandatory if status is "In Progress" (1)
        if status_value == "1" and not reason_value:
            messages.error(request, "Reason is required for 'In Progress' tasks.")
            return redirect("edit_employee_task", task_id=task.id)

        # ✅ Prepare payload for API call
        payload = {
            "task_status": status_value,
            "reason": reason_value,
            "assigned_to": assigned_to
        }

        try:
            api_url = f"{get_domain()}api/employeetask/update/{task_id}/"
            response = requests.put(api_url, data=payload)
            res_data = response.json()

            if response.status_code == 200:
                messages.success(request, "✅ Task updated successfully")
            else:
                messages.error(request, f"❌ API Error: {res_data}")
        except Exception as e:
            messages.error(request, f"❌ API Exception: {e}")

        return redirect("employee_tasks")

    employees = Employee.objects.all()
    return render(request, "Admin/taskedit.html", {
        "task": task,
        "employees": employees
    })
 
def employeeProfile(request):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    employeeCode = request.session.get("EmployeeCode")
    employee = Employee.objects.get(employee_code=employeeCode)
    contact = Contact.objects.get(contact_id=employee.contact_id)
    cities = fetch_api_data(request, f"{domain}api/cities/")
    states = fetch_api_data(request, f"{domain}api/states/")
    countries = fetch_api_data(request, f"{domain}api/countries/")

 
    context = {
        'employee': employee,
        'contact': contact,
        'department': department,
        'designation': designation,
        'cities': cities,
        'states': states,
        'countries': countries,
        'active': "overview",
    }
 
    # Handle image display
    try:
        photo = EmployeePhoto.objects.get(employee_code=employeeCode)
        context['base64_photo'] = base64.b64encode(photo.image).decode('utf-8')
    except EmployeePhoto.DoesNotExist:
        context['base64_photo'] = None
 
    if request.method == 'POST':
        data = request.POST
        submitType = data.get('submitType')
 
        # ✅ Image Upload Section
        if submitType == "uploadImage":
            if 'profileImage' in request.FILES:
                image_data = request.FILES['profileImage'].read()
                EmployeePhoto.objects.update_or_create(
                    employee_code=employeeCode,
                    defaults={
                        'image': image_data,
                        'uploaded_at': timezone.now()
                    }
                )
                context['base64_photo'] = base64.b64encode(image_data).decode('utf-8')
                messages.success(request, "Profile image saved successfully!")
                context["active"] = "personalDetails"
 
        elif submitType == "savePersonal":
            employee.employee_firstname = data.get("fName")
            employee.employee_middlename = data.get("mName")
            employee.employee_lastname = data.get("lName")
            employee.employee_gender = data.get("gender")
            employee.employee_dob = data.get("dob")
            employee.save()
 
            employee = Employee.objects.get(employee_code=employeeCode)
            context["active"] = "personalDetails"
            context["employee"] = employee
            messages.success(request, "Profile updated successfully!")
 
        elif submitType == "saveContact":
            employee.employee_email = data.get("email")
            employee.employee_mobile = data.get('mobileNo')
 
            contact.email = data.get("email")
            contact.mobile_no = data.get('mobileNo')
            contact.adhaar_no = data.get("adhaarNo")
            contact.pancard_no = data.get("pancardNo")
            contact.twitter = data.get("twitter")
            contact.facebook = data.get("facebook")
            contact.instagram = data.get("instagram")
            contact.linkedin = data.get("linkedin")
 
            employee.save()
            contact.save()
            context["active"] = "contactDetails"
            context["contact"] = contact
            messages.success(request, "Contact details updated successfully!")
 
        elif submitType == "saveAddress":
            employee.employee_city = data.get("city")
            employee.employee_state = data.get("state")
            employee.employee_country = data.get("country")
            employee.employee_address1 = data.get("address1")
            employee.employee_address2 = data.get("address2")
            employee.employee_pincode = data.get("pincode")
 
            employee.save()
            messages.success(request, "Address updated successfully!")
            context["active"] = "address"
 
        elif submitType == "saveBankDetails":
            # Handle bank detail logic if needed
            messages.success(request, "Bank details added successfully!")
            context["active"] = "bankDetails"
 
        elif submitType == "changePassword":
            old_password = data.get('password')
            new_password = data.get('newpassword')
            username = request.session.get('Username')
 
            if Users.objects.filter(username=username).exists():
                user = Users.objects.get(username=username)
                if check_password(old_password, user.password):
                    user.password = make_password(new_password)
                    user.save()
                    messages.success(request, "Password updated successfully!")
                    return redirect('/employeeProfile/')
                else:
                    messages.error(request, "Password doesn't match")
 
    return render(request, 'Profile/eProfile.html', context)

domain = "http://127.0.0.1:8000/"

@csrf_exempt
def settings_view(request):
    settings_list = Settings.objects.filter(used_for='hrms')
    modules = EngineModule.objects.all()
    submodules = EngineSubmodule.objects.all()
    activities = EngineActivity.objects.all()
    company = Company.objects.all()
 
    context = {
        'settings_list': settings_list,
        'modules': modules,
        'submodules': submodules,
        'activities': activities,
        'company': company,
    }

    activity_id_raw = request.POST.get("0")
    activity_id = int(activity_id_raw) if activity_id_raw is not None and activity_id_raw.isdigit() else 0
 
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "company_code": request.POST.get("company_code"),
            "setting_name": request.POST.get("setting_name"),
            "module_id": int(request.POST.get("module_id")),
            "submodule_id": int(request.POST.get("submodule_id")),
            "activity_id": activity_id,
            "setting_value": request.POST.get("setting_value"),
            "setting_value2": request.POST.get("setting_value2"),
            "used_for": request.POST.get("used_for"),
        }
 
        user_id = request.session.get("UserId")
        if user_id:
            data["createdby"] = user_id
 
        api_url = f"{domain}api/settings/create/"
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }
 
        try:
            response = requests.post(api_url, json=data, headers=headers)
 
            if response.status_code in [200, 201]:
                messages.success(request, "Setting created successfully.")
                return redirect("settings")
            else:
                try:
                    error_message = response.json().get("error", "Creation failed.")
                except requests.exceptions.JSONDecodeError:
                    error_message = "Invalid response from server."
                messages.error(request, f"Error: {error_message}")
 
        except Exception as e:
            messages.error(request, f"API request failed: {str(e)}")
 
    return render(request, 'Admin/settings.html', context) 
 

def settings_edit(request, setting_id):
    selected_setting = get_object_or_404(Settings, setting_id=setting_id)
    modules = EngineModule.objects.all()
    submodules = EngineSubmodule.objects.all()
    activities = EngineActivity.objects.all()
    company = Company.objects.all()
 
    if request.method == "POST":
        activity_id = request.POST.get("activity_id")
        data = {
            "company_code": request.POST.get("company_code"),
            "setting_name": request.POST.get("setting_name"),
            "module_id": int(request.POST.get("module_id")) if request.POST.get("module_id") else None,
            "submodule_id": int(request.POST.get("submodule_id")) if request.POST.get("submodule_id") else None,
            "activity_id": int(activity_id) if activity_id else None,
            "setting_value": request.POST.get("setting_value"),
            "setting_value2": request.POST.get("setting_value2"),
            "used_for": request.POST.get("used_for"),
        }
        print("data", data)
 
        user_id = request.session.get("UserId")
        if user_id:
            data["modifiedby"] = user_id
 
        api_url = f"{domain}api/settings/update/{setting_id}/"  
        response = requests.put(api_url, json=data, headers={'Content-Type': 'application/json'})
 
        if response.status_code == 200:
            messages.success(request, "Settings updated successfully.")
            return redirect('/settings/')  
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text.strip()
            messages.error(request, error_message)
 
    context = {
        'selected_setting': selected_setting,
        'modules': modules,
        'submodules': submodules,
        'activities': activities,
        'company': company,
    }
 
    return render(request, 'Admin/settingsedit.html', context) 
 
def settings_delete(request, setting_id):
    setting = get_object_or_404(Settings, setting_id=setting_id)
 
    try:
        api_url = f"{domain}api/settings/delete/{setting_id}/"
        response = requests.delete(api_url)
 
        if response.status_code == 204:
            messages.success(request, "Setting deleted successfully.")
        else:
            try:
                error_message = response.json().get("error", "Failed to delete.")
            except Exception:
                error_message = "Unexpected error occurred."
            messages.error(request, f"Error: {error_message}")
 
    except Exception as e:
        messages.error(request, f"API request failed: {str(e)}")
 
    return redirect('settings')
 
def is_holiday_or_weekoff(employee_code, current_date):
    is_weekoff = False
    is_holiday = False
 
    # ✅ Check weekly off
    weekday = current_date.strftime('%A')  # 'Monday', 'Tuesday', etc.
    is_weekoff = EmpWeeklyOff.objects.filter(
        employee_code=employee_code,
        from_date__lte=current_date,
        to_date__gte=current_date,
        week_off__icontains=weekday
    ).exists()
 
    # ✅ Check company holiday from API
    try:
        domain = get_domain()
        response = requests.get(f"{domain}api/holidays/latest/")
        if response.status_code == 200:
            holidays = response.json()
            for holiday in holidays:
                if holiday["holiday_date"] == current_date.strftime('%Y-%m-%d'):
                    is_holiday = True
                    break
    except Exception as e:
        print("Holiday check error:", e)
 
    # ❌ Prevent punch if either holiday or weekly off
    return is_weekoff or is_holiday
 
 
@csrf_exempt
def punchin_view(request):
    if request.method == 'POST':
        try:
            employee_code = request.session.get('EmployeeCode')
            user_id = request.session.get('UserId')
            company_code = request.session.get('CompanyCode')
            now = datetime.now()  # naive datetime (USE_TZ=False)
 
            if not employee_code or not user_id or not company_code:
                messages.error(request, "Session expired. Please log in again.")
                return redirect('login')
 
            employee = Employee.objects.filter(employee_code=employee_code).first()
            if not employee:
                messages.error(request, "Employee not found.")
                return redirect('dashboard')
 
            # Check for holiday or weekly off
            if is_holiday_or_weekoff(employee_code, now.date()):
                messages.error(request, "Cannot punch in. Today is a holiday or weekly off.")
                return redirect('dashboard')
 
            if Leaveapplication.objects.filter(
                employee_code=employee_code,
                status__iexact='Approved',
                fromdate__lte=now.date(),
                todate__gte=now.date()
            ).exists():
                messages.error(request, "You are on approved leave today.")
                return redirect('dashboard')
 
            if AttendanceDaily.objects.filter(employee_code=employee_code, date=now.date()).exists():
                messages.info(request, "Already punched in today.")
                return redirect('dashboard')
 
            # Get employee shift for today
            shift_record = EmployeeShift.objects.filter(
                employee_code=employee_code,
                startdate__lte=now.date(),
                enddate__gte=now.date()
            ).first()
            if not shift_record:
                messages.error(request, "No active shift assigned.")
                return redirect('dashboard')
 
            workshift = Workshift.objects.filter(workshift_id=shift_record.workshift_id).first()
            if not workshift or not workshift.workshift_starttime or not workshift.workshift_endtime:
                messages.error(request, "Invalid or missing workshift times.")
                return redirect('dashboard')
 
            # Prepare shift datetime
            today = now.date()
            shift_start = datetime.combine(today, workshift.workshift_starttime)
            shift_end = datetime.combine(today, workshift.workshift_endtime)
 
            # Handle overnight shift
            if workshift.workshift_endtime <= workshift.workshift_starttime:
                shift_end += timedelta(days=1)
 
            # Check if punch-in is too early
            earliest_punchin = shift_start - timedelta(minutes=30)
            if now < earliest_punchin:
                messages.error(request, f"You can punch in only after {earliest_punchin.strftime('%I:%M %p')}.")
                return redirect('dashboard')
 
            # Check if punch-in is too late (after shift end)
            if now > shift_end:
                messages.error(request, "You missed your shift. Punch-in not allowed.")
                return redirect('dashboard')
 
            # Grace period for late mark
            setting = Settings.objects.filter(setting_name='granted_minutes_for_latemark', company_code=company_code).first()
            granted_minutes = int(setting.setting_value) if setting and setting.setting_value else 15
            late_limit = shift_start + timedelta(minutes=granted_minutes)
 
            if now > late_limit:
                remarks = 'Late'
            else:
                remarks = 'Present'
 
            # Save attendance
            attendance = AttendanceDaily.objects.create(
                employee_code=employee_code,
                date=now.date(),
                in_time=now.time(),
                remarks=remarks,
                company_code=employee.company_code,
                department_code=employee.department_code,
                workshift_id=shift_record.workshift_id,
                createdby=user_id,
                createdon=now
            )
            attendance.attendance_id = attendance.id
            attendance.save(update_fields=['attendance_id'])
 
            # Save photo if provided
            photo_data = request.POST.get('photo')
            address = request.POST.get('address')
            if photo_data:
                AttendancePhotos.objects.create(
                    employee_code=employee_code,
                    attendance_id=attendance.attendance_id,
                    photo=base64.b64decode(photo_data.split(',')[1]),
                    address=address,
                    createdby=user_id,
                    createdon=now
                )
 
            request.session['last_punchin'] = now.strftime('%I:%M %p')
            messages.success(request, f"Punched in at {request.session['last_punchin']} ({remarks})")
 
        except Exception as e:
            messages.error(request, f"Punch-in error: {str(e)}")
 
    return redirect('dashboard')
 
@csrf_exempt
def punchout_view(request):
    if request.method == 'POST':
        try:
            employee_code = request.session.get('EmployeeCode')
            user_id = request.session.get('UserId')
            now = timezone.now()
 
            if not employee_code or not user_id:
                messages.error(request, "Session expired. Please log in again.")
                return redirect('login')
 
            if is_holiday_or_weekoff(employee_code, now.date()):
                messages.error(request, "Cannot punch out. Today is a holiday or weekly off.")
                return redirect('dashboard')
 
            attendance = AttendanceDaily.objects.filter(employee_code=employee_code, date=now.date()).first()
            if not attendance:
                messages.error(request, "No punch-in record found.")
                return redirect('dashboard')
 
            if attendance.out_time and attendance.out_time != attendance.in_time:
                messages.warning(request, f"Already punched out at {attendance.out_time.strftime('%I:%M %p')}")
                return redirect('dashboard')
 
            shift_record = EmployeeShift.objects.filter(
                employee_code=employee_code,
                startdate__lte=now.date(),
                enddate__gte=now.date()
            ).first()
            if not shift_record:
                messages.error(request, "No shift assigned for punch-out.")
                return redirect('dashboard')
 
            workshift = Workshift.objects.filter(workshift_id=shift_record.workshift_id).first()
            if not workshift or not workshift.workshift_endtime:
                messages.error(request, "Shift end time not found.")
                return redirect('dashboard')
 
            shift_end = datetime.combine(now.date(), workshift.workshift_endtime)
            if now < shift_end:
                messages.warning(request, f"Shift ends at {shift_end.strftime('%I:%M %p')}. You are punching out early.")
 
            # Calculate work duration
            in_datetime = datetime.combine(attendance.date, attendance.in_time)
            work_duration = (now - in_datetime).total_seconds() / 3600
 
            # Save punch-out
            attendance.out_time = now.time()
            attendance.work_hours = round(work_duration, 2)
            attendance.updatedby = user_id
            attendance.updatedon = now
            attendance.save()
 
            # Save punch-out photo
            photo_data = request.POST.get('photo')
            address = request.POST.get('address')
            if photo_data:
                photo_binary = base64.b64decode(photo_data.split(',')[1])
                photo_record, created = AttendancePhotos.objects.get_or_create(
                    employee_code=employee_code,
                    attendance_id=attendance.attendance_id,
                    defaults={
                        'punchout_photo': photo_binary,
                        'punchout_address': address,
                        'createdby': user_id,
                        'createdon': now
                    }
                )
                if not created:
                    photo_record.punchout_photo = photo_binary
                    photo_record.punchout_address = address
                    photo_record.updatedby = user_id
                    photo_record.updatedon = now
                    photo_record.save()
 
            # Save weekly record
            AttenadanceWeekly.objects.create(
                attendance_id=attendance.attendance_id,
                employee_code=attendance.employee_code,
                company_code=attendance.company_code,
                present=1,
                weekoff=0,
                company_holiday=0,
                day_name=now.strftime('%A'),
                attendance_date=attendance.date,
                work_hours=attendance.work_hours,
                actual_hours=8.0,
                intime=attendance.in_time,
                outtime=attendance.out_time,
                actual_intime=attendance.in_time,
                actual_outtime=attendance.out_time,
                approver=None,
                status='Pending',
                createdon=now,
                createdby=user_id
            )
 
            request.session['last_punchout'] = now.strftime('%I:%M %p')
            request.session['work_hours'] = round(work_duration, 2)
            messages.success(request, f"Punched out at {request.session['last_punchout']} | Work Hours: {round(work_duration, 2)} hrs")
 
        except Exception as e:
            messages.error(request, f"Punch-out error: {str(e)}")
 
    return redirect('dashboard')
 
def pf_report_view(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    company_code = request.GET.get('company_code')
    employee_code = request.GET.get('employee') or request.session.get('EmployeeCode')
    month = request.GET.get('month')
    selected_year = request.GET.get('yearDropdown')

    years = Financialyear.objects.values_list(
        'financialyear_startyear', flat=True
    ).distinct().order_by('-financialyear_startyear')

    queryset = Pfstatement.objects.all()

    if company_code:
        queryset = queryset.filter(company_code=company_code)
    if employee_code:
        queryset = queryset.filter(employee_code=employee_code)
    if month:
        queryset = queryset.filter(month=month)
    if selected_year:
        queryset = queryset.filter(year=selected_year)  # assuming you have a year field

    company_name = None
    company_address = None
    pfreports = []

    if company_code:
        try:
            company = Company.objects.get(company_code=company_code)
            company_name = company.company_name
            company_address = company.company_address
        except Company.DoesNotExist:
            pass

    for record in queryset:
        try:
            emp = Employee.objects.get(employee_code=record.employee_code)
            month_obj = Months.objects.get(month_id=record.month)

            pf_detail = Pfdetails.objects.filter(employee_code=record.employee_code).first()
            pf_number = pf_detail.pf_number if pf_detail else ''
            uan = pf_detail.u_a_n if pf_detail else ''
            division_code = pf_detail.division_code if pf_detail else ''
            joining_date = emp.employee_joiningdate if emp else ''

            pf_division = PfDivisionalOffice.objects.filter(divisional_office_code=division_code).first()
            pf_division_office = pf_division.office if pf_division else ''
            pf_division_address = pf_division.address if pf_division else ''

            pfreports.append({
                'employee_name': f"{emp.employee_firstname or ''} {emp.employee_middlename or ''} {emp.employee_lastname or ''}",
                'employee_code': record.employee_code,
                'month': month_obj.month_name,
                'da_amount': record.da_amount,
                'pf_amount': record.pf_amount,
                'pf_number': pf_number,
                'uan': uan,
                'division_code': division_code,
                'division_office': pf_division_office,
                'division_address': pf_division_address,
                'employee_joiningdate': joining_date,
            })

        except Employee.DoesNotExist:
            continue

    context = {
        'pfreports': pfreports,
        'companies': fetch_api_data(f"{domain}api/companies/"),
        'employees': fetch_api_data(f"{domain}api/employee/"),
        'months': Months.objects.all(),
        'company_name': company_name,
        'company_address': company_address,
        'years': years,
        'year': selected_year,
    }
    return render(request, 'Reports/pf_report.html', context)

def render_to_pdf(template_src, context_dict={}):
    """Utility function to render HTML to PDF"""
    template = get_template(template_src)
    html = template.render(context_dict)
    result = io.BytesIO()
    pdf = pisa.pisaDocument(io.BytesIO(html.encode("UTF-8")), result)
    if not pdf.err:
        return HttpResponse(result.getvalue(), content_type='application/pdf')
    return None


def download_pf_report(request, employee_code, month, year):
    """Generate and download PF Report as PDF"""

    # Filter PF statement for this employee, month, year
    queryset = Pfstatement.objects.filter(
        employee_code=employee_code,
        month=month
    )

    # Prepare data (similar to pf_report_view)
    pfreports = []
    company_name = None
    company_address = None

    for record in queryset:
        try:
            emp = Employee.objects.get(employee_code=record.employee_code)
            month_obj = Months.objects.get(month_id=record.month)

            # PF Details
            pf_detail = Pfdetails.objects.filter(employee_code=record.employee_code).first()
            pf_number = pf_detail.pf_number if pf_detail else ''
            uan = pf_detail.u_a_n if pf_detail else ''
            division_code = pf_detail.division_code if pf_detail else ''
            joining_date = emp.employee_joiningdate if emp else ''

            pf_division = PfDivisionalOffice.objects.filter(divisional_office_code=division_code).first()
            pf_division_office = pf_division.office if pf_division else ''
            pf_division_address = pf_division.address if pf_division else ''

            # Get company info
            if not company_name:
                try:
                    company = Company.objects.get(company_code=record.company_code)
                    company_name = company.company_name
                    company_address = company.company_address
                except Company.DoesNotExist:
                    pass

            pfreports.append({
                'employee_name': f"{emp.employee_firstname or ''} {emp.employee_middlename or ''} {emp.employee_lastname or ''}",
                'employee_code': record.employee_code,
                'month': month_obj.month_name,
                'da_amount': record.da_amount,
                'pf_amount': record.pf_amount,
                'pf_number': pf_number,
                'uan': uan,
                'division_code': division_code,
                'division_office': pf_division_office,
                'division_address': pf_division_address,
                'employee_joiningdate': joining_date,
            })

        except Employee.DoesNotExist:
            continue

    # PDF context
    context = {
        'pfreports': pfreports,
        'company_name': company_name,
        'company_address': company_address,
        'month': month,
        'year': year,
    }

    # Generate PDF
    pdf = render_to_pdf('Reports/pf_report_pdf.html', context)
    if pdf:
        response = HttpResponse(pdf.content, content_type='application/pdf')
        filename = f"PF_Report_{employee_code}_{month}_{year}.pdf"
        content = f"attachment; filename='{filename}'"
        response['Content-Disposition'] = content
        return response
    return HttpResponse("Error generating PDF", status=500)

def generate_pdf22(request):
    if request.method == 'POST':
        html_content = request.POST.get('html_content', '')
        filename = request.POST.get('filename', 'report')

        html_full = f"""
        <html>
        <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4 landscape;
                margin: 1cm;
            }}
            body {{
                font-family: DejaVu Sans, sans-serif;
                font-size: 10px;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
            }}
            th, td {{
                border: 1px solid #000;
                padding: 4px;
                text-align: center;
                word-break: break-word;
            }}
            th {{
                background-color: #0d6efd;
                color: white;
            }}
            h5, h6 {{
                margin: 4px 0;
            }}
        </style>
        </head>
        <body>
        {html_content}
        </body>
        </html>
        """

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}.pdf"'

        pisa_status = pisa.CreatePDF(html_full, dest=response)
        if pisa_status.err:
            return HttpResponse('PDF generation failed.', status=500)
        return response

    return HttpResponse('Invalid request method.', status=400)
 
def pf_div(request):
    """Handles PF Divisional Office creation and listing using API calls."""
   
    try:
        domain = get_domain()  # ✅ Your helper for base API URL
    except Exception as e:
        messages.error(request, f"❌ Domain Error: {e}")
        return redirect("/")
 
    # ✅ Fetch initial data for dropdowns and list
    try:
        offices = requests.get(f"{domain}api/pfdivisionaloffice/").json()
        states = requests.get(f"{domain}api/states/").json()
        cities = requests.get(f"{domain}api/cities/").json()
    except Exception as e:
        messages.error(request, f"❌ API Fetch Error: {e}")
        offices, states, cities = [], [], []
 
    # ✅ Handle form submission
    if request.method == 'POST':
        payload = {
            "office": request.POST.get('office'),
            "address": request.POST.get('address'),
            "state": request.POST.get('state'),
            "district": request.POST.get('district')
        }
        try:
            response = requests.post(f"{domain}api/pf_divisional_office/create/", json=payload,
                                     headers={"Content-Type": "application/json"})
            if response.status_code == 201:
                messages.success(request, "✅ Saved successfully.")
            else:
                messages.error(request, f"❌ Failed to save (Status {response.status_code}).")
        except Exception as e:
            messages.error(request, f"❌ Save Error: {e}")
       
        return redirect('pf_div')
 
    return render(request, 'Employee/pf_div.html', {
        'offices': offices,
        'states': states,
        'cities': cities,
    }) 
 
def pf_divedit(request, id):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    offices = PfDivisionalOffice.objects.get(id=id)
    states = fetch_api_data(f"{domain}api/states/")
    cities = fetch_api_data(f"{domain}api/employee/")
 
    if request.method == 'POST':
        offices.office = request.POST.get('office')
        offices.address = request.POST.get('address')
        offices.state = request.POST.get('state')
        offices.district = request.POST.get('district')
        offices.save()  # ✅ This updates the existing record
       
        messages.success(request, " Edit successfully.")
        return redirect('pf_div')  # ✅ Redirect to your listing page
 
    return render(request, 'Employee/pf_divedit.html', {
        'offices': offices,
        'states': states,
        'cities': cities,
    }) 
 
def pf_divdelete(request, id):
    offices = get_object_or_404(PfDivisionalOffice, id=id)
    offices.delete()
    messages.success(request, " deleted successfully.")
    return redirect('/pf_div/')

@csrf_exempt
def generate_pdf22(request):
    if request.method == "POST":
        html_content = request.POST.get("html_content")
        filename = request.POST.get("filename", "report") + ".pdf"
        config = pdfkit.configuration(wkhtmltopdf="/usr/bin/wkhtmltopdf")  # path may vary in Windows
        pdf = pdfkit.from_string(html_content, False, configuration=config)
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response


from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.core.mail import send_mail
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth.hashers import make_password
from django.core.cache import cache
from .models import Users
import random



def generate_otp():
    return str(random.randint(100000, 999999))


@csrf_exempt
@require_POST
def send_otp(request):
    email = request.POST.get('email')
    if not email:
        return JsonResponse({'error': 'Email is required'}, status=400)

    # Check if user exists before sending OTP
    try:
        Users.objects.get(email=email)
    except Users.DoesNotExist:
        return JsonResponse({'error': 'No user registered with this email.'}, status=404)

    otp = generate_otp()
    cache.set(f"otp_{email}", otp, timeout=300)  # Save OTP for 5 minutes

    try:
        send_mail(
            subject='Your OTP for Password Reset',
            message = (
                f"Dear User,\n\n"
                f"Your One-Time Password (OTP) is: {otp}\n\n"
                f"Please use this OTP to proceed with your password reset process. "
                f"This OTP is valid for the next 10 minutes. Do not share it with anyone.\n\n"
                f"If you did not request this, please ignore this email or contact our support team.\n\n"
                f"Best regards,\n"
                f"YOUR HRMS Team"
            ),
            from_email='admin@sanpurnam.in',
            recipient_list=[email],
            fail_silently=False,
        )
        return JsonResponse({'message': 'OTP sent successfully'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
@require_POST
def verify_otp(request):
    email = request.POST.get('email')
    otp_input = request.POST.get('otp')

    if not email or not otp_input:
        return JsonResponse({'error': 'Email and OTP are required'}, status=400)

    real_otp = cache.get(f"otp_{email}")
    if real_otp == otp_input:
        return JsonResponse({'message': 'OTP verified'})
    else:
        return JsonResponse({'error': 'Invalid OTP'}, status=400)

@csrf_exempt
@require_POST
def get_username_by_email(request):
    email = request.POST.get('email')
    try:
        user = Users.objects.get(email=email)
        return JsonResponse({'username': user.username})
    except Users.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)

def change_password(request):
    context = {}

    if request.method == "POST":
        action = request.POST.get("action")
        email = request.POST.get("email")

        # ---- Step 1: Send OTP ----
        if action == "send_otp":
            if not email:
                context["error"] = "Email is required."
            else:
                try:
                    Users.objects.get(email=email)
                except Users.DoesNotExist:
                    context["error"] = "No user registered with this email."
                else:
                    otp = str(random.randint(100000, 999999))
                    expiry = now() + timedelta(minutes=5)

                    # Clear any old OTPs for this email
                    PasswordResetOTP.objects.filter(email=email, is_used=0).delete()

                    # Save OTP in DB
                    PasswordResetOTP.objects.create(
                        email=email,
                        code=otp,
                        created_at=now(),
                        expires_at=expiry,
                        attempts=0,
                        is_used=0,
                    )

                    # Send mail
                    send_mail(
                        "Your OTP for Password Reset",
                        f"Dear User,\n\nYour OTP is: {otp}\nIt is valid for 5 minutes.",
                        "admin@sanpurnam.in",
                        [email],
                        fail_silently=False,
                    )

                    context["message"] = "OTP sent successfully."
                    context["step"] = "otp"
                    context["email"] = email

        # ---- Step 2: Verify OTP ----
        elif action == "verify_otp":
            otp = request.POST.get("otp")
            otp_record = PasswordResetOTP.objects.filter(email=email, is_used=0).order_by("-created_at").first()

            if otp_record and otp_record.expires_at > now() and otp_record.code == otp:
                otp_record.is_used = 1
                otp_record.verified_at = now()
                otp_record.verify_token = uuid.uuid4().hex
                otp_record.token_expires_at = now() + timedelta(minutes=10)
                otp_record.save()

                try:
                    user = Users.objects.get(email=email)
                    context["username"] = user.username
                except Users.DoesNotExist:
                    context["error"] = "User not found."
                else:
                    context["message"] = "OTP verified. You can now change your password."
                    context["step"] = "password"
                    context["email"] = email
            else:
                context["error"] = "Invalid or expired OTP."
                context["step"] = "otp"
                context["email"] = email

        # ---- Step 3: Change Password ----
        elif action == "change_password":
            new_password = request.POST.get("new_password")
            confirm_password = request.POST.get("confirm_password")

            if not all([email, new_password, confirm_password]):
                context["error"] = "All fields are required."
                context["step"] = "password"
                context["email"] = email
            elif new_password != confirm_password:
                context["error"] = "Passwords do not match."
                context["step"] = "password"
                context["email"] = email
            else:
                try:
                    user = Users.objects.get(email=email)
                except Users.DoesNotExist:
                    context["error"] = "User not found."
                else:
                    user.password = make_password(new_password)
                    user.new_password_set = "1"
                    user.password_changed_at = now()
                    user.first_login = "false"
                    user.save()

                    subject = "Password Changed Successfully"
                    message = f"Dear {user.username},\n\nYour password has been updated successfully."
                    send_mail(subject, message, "admin@sanpurnam.in", [email], fail_silently=True)

                    NotificationLog.objects.create(
                        sender_user_id="0",
                        sender_employee_code="admin@sanpurnam.in",
                        receiver_user_id="0",
                        receiver_employee_code="to_email",
                        channel="email",
                        recipient=email,
                        subject=subject,
                        message=message,
                        created_on=now()
                    )

                    return redirect("login")

    return render(request, "change_password.html", context)

 
@csrf_exempt
def useractivity_log_view(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
    employees = fetch_api_data(f"{domain}api/employee/")
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        employee_code = request.POST.get('employee_code')
        timestamp = request.POST.get('timestamp')
        action = request.POST.get('action')
        details = request.POST.get('details')
 
        with connection.cursor() as cursor:
            cursor.execute('''
                INSERT INTO useractivity_log (user_id, employee_code, timestamp, action, details)
                VALUES (%s, %s, %s, %s, %s)
            ''', [user_id, employee_code, parse_datetime(timestamp), action, details])
 
        return redirect('useractivity_log')  
 
    logs = fetch_api_data(f"{domain}api/user-activity-logs/")
    return render(request, 'Admin/useractivity_log.html', {'useractivity_logs': logs, 'employees': employees,})
 
def notification_logs_view(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
    logs = fetch_api_data(f"{domain}api/notification-logs/")
    return render(request, 'Admin/notification_log.html', {'logs': logs})


def get_domain():
    return "http://127.0.0.1:8000/"



def add_employee_view(request):
    
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # Fetch usertype list
    usertype_list = fetch_api_data(f"http://127.0.0.1:8000/api/usertype/")

    # Handle POST to create employee via API
    if request.method == "POST":
        data = {
            "submitType": "Save",
            "employee_firstname": request.POST.get("employee_firstname", ""),
            "employee_middlename": request.POST.get("employee_middlename", ""),
            "employee_lastname": request.POST.get("employee_lastname", ""),
            "employee_mobile": request.POST.get("employee_mobile", ""),
            "employee_email": request.POST.get("employee_email", ""),
            "employee_dob": request.POST.get("employee_dob", ""),
            "employee_joiningdate": request.POST.get("employee_joiningdate", ""),
            "usertype_id": int(request.POST.get("usertype_id", 0) or 0),
            "username": request.POST.get("username", ""),
            "password": "123456",
            "domain": domain,
            "createdby": request.session.get("UserId") or 0
        }

        try:
            response = requests.post(
                f"http://127.0.0.1:8000/api/addemployee/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
            if response.status_code in [200, 201]:
                resp_data = response.json()

                # ✅ get employee id/code from API response
                employee_id = resp_data.get("id") or resp_data.get("employee_id") or resp_data.get("employee_code")

                messages.success(request, "✅ Employee added successfully.")

                if employee_id:
                    return redirect("add_employee_payhead", employee_id=employee_id)
                else:
                    # fallback: go back to employee list if API didn’t return id
                    return redirect("employee_page")

            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"Connection Error: {e}")

    # Fetch current employees (optional display in list)
    employees = Employee.objects.all()

    return render(request, "Employee/add-employee.html", {
        "employees": employees,
        "usertypes": usertype_list
    })



from django.db.models import Max
def generate_appraisal_code():
    last = EmployeeAppraisal.objects.aggregate(last_code=Max("appriasal_code"))["last_code"]
    if last:
        num = int(last.replace("APR", "")) + 1
    else:
        num = 1
    return f"APR{num:04d}"

from django.utils import timezone
from itertools import zip_longest
from django.shortcuts import get_object_or_404

def add_employee_payhead(request, employee_id):
    employee = get_object_or_404(Employee, employee_code=employee_id)

    # Split payheads into addition and deduction
    addition_payheads = Payheadmaster.objects.filter(isadditionordeduction="1")
    deduction_payheads = Payheadmaster.objects.filter(isadditionordeduction="2")

    if request.method == "POST":
        api_url = request.build_absolute_uri(f"/api/employee/{employee_id}/payheads/")
        print("api_url:", api_url)

        try:
            # Prepare POST data properly
            post_data = []

            # Addition payheads
            for value in request.POST.getlist("addition_payhead_id[]"):
                if value:
                    post_data.append(("payhead_id[]", value))  # send as common field

            # Deduction payheads
            for value in request.POST.getlist("deduction_payhead_id[]"):
                if value:
                    post_data.append(("payhead_id[]", value))  # send as common field

            # Salary type, percentage, amount
            for value in request.POST.getlist("payhead_type[]"):
                post_data.append(("payhead_type[]", value))

            for value in request.POST.getlist("percentage[]"):
                post_data.append(("percentage[]", value))

            for value in request.POST.getlist("amount[]"):
                post_data.append(("amount[]", value))

            # Hidden employee field
            post_data.append(("employee", request.POST.get("employee")))

            post_data.append(("appraisal_from", request.POST.get("appraisal_from")))
            post_data.append(("appraisal_to", request.POST.get("appraisal_to")))

            response = requests.post(api_url, data=post_data, cookies=request.COOKIES)

            if response.status_code == 201:
                messages.success(request, response.json().get("message", "Payheads added successfully."))
                return redirect("add_employee")
            else:
                messages.error(
                    request,
                    f"API Error: {response.json().get('error', response.text)}"
                )

        except Exception as e:
            messages.error(request, f"API Call Failed: {e}")

    return render(
        request,
        "Employee/employee_payhead_form.html",
        {
            "employee": employee,
            "addition_payheads": addition_payheads,
            "deduction_payheads": deduction_payheads,
        }
    )



# --- List BioEvents ---
def bioevent_list(request):
    try:
        api_url = f"{domain}api/bioevents/"
        response = requests.get(api_url)
        events = response.json() if response.status_code == 200 else []
    except Exception as e:
        messages.error(request, f"Error fetching events: {e}")
        events = []
    return render(request, "Biometric/bio_event.html", {"events": events})

# --- Create BioEvent ---
def bioevent_create(request):
    if request.method == "POST":
        submitType = request.POST.get("submitType")

        if submitType == "Save":
            data = {
                "ipaddress": request.POST.get("ipaddress"),
                "portno": request.POST.get("portno"),
                "protocol": request.POST.get("protocol"),
                "macaddress": request.POST.get("macaddress"),
                "channelid": request.POST.get("channelid"),
                "datetime": request.POST.get("datetime"),
                "eventtype": request.POST.get("eventtype"),
                "eventstate": request.POST.get("eventstate"),
                "eventdescription": request.POST.get("eventdescription"),
                "deviceid": request.POST.get("deviceid"),
                "devicename": request.POST.get("devicename"),
                "majoreventtype": request.POST.get("majoreventtype"),
                "subeventtype": request.POST.get("subeventtype"),
                "name": request.POST.get("name"),
                "cardreaderkind": request.POST.get("cardreaderkind"),
                "cardreaderno": request.POST.get("cardreaderno"),
                "verifyno": request.POST.get("verifyno"),
                "employeenostring": request.POST.get("employeenostring"),
                "serialno": request.POST.get("serialno"),
                "usertype": request.POST.get("usertype"),
                "currentverifymode": request.POST.get("currentverifymode"),
                "currentevent": request.POST.get("currentevent"),
                "frontserialno": request.POST.get("frontserialno"),
                "attendancestatus": request.POST.get("attendancestatus"),
                "label": request.POST.get("label"),
                "statusvalue": request.POST.get("statusvalue"),
                "mask": request.POST.get("mask"),
                "picturesnumber": request.POST.get("picturesnumber"),
                "purepwdverifyenable": request.POST.get("purepwdverifyenable"),
                "facerect_height": request.POST.get("facerect_height"),
                "facerect_width": request.POST.get("facerect_width"),
                "facerect_x": request.POST.get("facerect_x"),
                "facerect_y": request.POST.get("facerect_y"),
                "image": request.POST.get("image"),
            }
            
            print("Creating BioEvent with data:", data)


            # Save into local DB
            BioEvent.objects.create(**data)

            # Optionally send to API
            api_url = f"{domain}api/bioeventcreate/"
            response = requests.post(api_url, json=data)

            if response.status_code == 201:
                messages.success(request, "BioEvent created successfully (local and API).")
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected response: {response.text}"
                messages.warning(request, f"Saved locally, but API error: {error_message}")

            return redirect("/bioevent/")

    return render(request, "Biometric/bio_event.html")

# --- Edit BioEvent ---
def bioevent_edit(request, id):
    try:
        get_url = f"{domain}api/bioeventedit/{id}/"
        event = requests.get(get_url).json()
    except Exception as e:
        messages.error(request, f"Event not found: {e}")
        return redirect("/bioevent/")

    if request.method == "POST":
        data = {
            "ipaddress": request.POST.get("ipaddress"),
            "portno": request.POST.get("portno"),
            "protocol": request.POST.get("protocol"),
            "macaddress": request.POST.get("macaddress"),
            "channelid": request.POST.get("channelid"),
            "datetime": request.POST.get("datetime"),
            "eventtype": request.POST.get("eventtype"),
            "eventstate": request.POST.get("eventstate"),
            "eventdescription": request.POST.get("eventdescription"),
            "deviceid": request.POST.get("deviceid"),
            "devicename": request.POST.get("devicename"),
            "majoreventtype": request.POST.get("majoreventtype"),
            "subeventtype": request.POST.get("subeventtype"),
            "name": request.POST.get("name"),
            "cardreaderkind": request.POST.get("cardreaderkind"),
            "cardreaderno": request.POST.get("cardreaderno"),
            "verifyno": request.POST.get("verifyno"),
            "employeenostring": request.POST.get("employeenostring"),
            "serialno": request.POST.get("serialno"),
            "usertype": request.POST.get("usertype"),
            "currentverifymode": request.POST.get("currentverifymode"),
            "currentevent": request.POST.get("currentevent"),
            "frontserialno": request.POST.get("frontserialno"),
            "attendancestatus": request.POST.get("attendancestatus"),
            "label": request.POST.get("label"),
            "statusvalue": request.POST.get("statusvalue"),
            "mask": request.POST.get("mask"),
            "picturesnumber": request.POST.get("picturesnumber"),
            "purepwdverifyenable": request.POST.get("purepwdverifyenable"),
            "facerect_height": request.POST.get("facerect_height"),
            "facerect_width": request.POST.get("facerect_width"),
            "facerect_x": request.POST.get("facerect_x"),
            "facerect_y": request.POST.get("facerect_y"),
            "image": request.POST.get("image"),
        }

        api_url = f"{domain}api/bioeventedit/{id}/"
        response = requests.put(api_url, json=data)

        if response.status_code == 200:
            messages.success(request, "BioEvent updated successfully.")
            return redirect("/bioevent/")
        else:
            try:
                error_message = response.json().get("error", response.text.strip())
            except ValueError:
                error_message = response.text
            messages.error(request, error_message)

    return render(request, "Biometric/bio_eventedit.html", {"event": event})

# --- Delete BioEvent ---
def bioevent_delete(request, id):
    api_url = f"{domain}api/bioeventdelete/{id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "BioEvent deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."

        messages.error(request, f"Error deleting event: {error_message}")

    return redirect("/bioevent/")

# Device Config
DEVICE_IP = '192.168.29.215'
USERNAME = 'admin'
PASSWORD = 'Samarth@2803'
STREAM_URL = f"http://{DEVICE_IP}/ISAPI/Event/notification/alertStream"


# Helper: Extract JSON and image from multipart stream
def extract_json_and_image(part):
    try:
        if b'application/json' in part:
            json_start = part.find(b'{')
            json_end = part.rfind(b'}') + 1
            json_data = part[json_start:json_end].decode('utf-8')
            return json.loads(json_data), None
        elif b'image/jpeg' in part:
            img_start = part.find(b'\xff\xd8')
            img_end = part.rfind(b'\xff\xd9') + 2
            return None, part[img_start:img_end]
    except Exception as e:
        print(f"Parse error: {e}")
    return None, None

# Helper: Save event data to database
def save_stream_event(json_data, image_data):
    try:
        ac = json_data.get("AccessControllerEvent", {})
        face = ac.get("FaceRect", {})
        image_file = None

        if image_data:
            image_file = ContentFile(image_data, name='event.jpg')

        dt = parse_datetime(json_data.get("dateTime"))
        if is_aware(dt):
            dt = dt.replace(tzinfo=None)

        employee_no = ac.get("employeeNoString", "")

        # Prevent duplicates by checking first
        event = BioEvent.objects.filter(employeenostring=employee_no, datetime=dt).first()

        if not event:
            event = BioEvent(
                employeenostring=employee_no,
                datetime=dt
            )

        # Update all fields
        event.ipaddress = json_data.get("ipAddress")
        event.portno = json_data.get("portNo")
        event.protocol = json_data.get("protocol")
        event.macaddress = json_data.get("macAddress")
        event.channelid = json_data.get("channelID")
        event.eventtype = json_data.get("eventType")
        event.eventstate = json_data.get("eventState")
        event.eventdescription = json_data.get("eventDescription")
        event.deviceid = json_data.get("deviceID")
        event.devicename = ac.get("deviceName")
        event.majoreventtype = ac.get("majorEventType")
        event.subeventtype = ac.get("subEventType")
        event.name = ac.get("name")
        event.cardreaderkind = ac.get("cardReaderKind")
        event.cardreaderno = ac.get("cardReaderNo")
        event.verifyno = ac.get("verifyNo")
        event.serialno = ac.get("serialNo")
        event.usertype = ac.get("userType")
        event.currentverifymode = ac.get("currentVerifyMode")
        event.currentevent = ac.get("currentEvent")
        event.frontserialno = ac.get("frontSerialNo")
        event.attendancestatus = ac.get("attendanceStatus")
        event.label = ac.get("label")
        event.statusvalue = ac.get("statusValue")
        event.mask = ac.get("mask")
        event.picturesnumber = ac.get("picturesNumber")
        event.purepwdverifyenable = ac.get("purePwdVerifyEnable")
        event.facerect_height = face.get("height")
        event.facerect_width = face.get("width")
        event.facerect_x = face.get("x")
        event.facerect_y = face.get("y")
        event.image = image_file

        event.save()

    except Exception as e:
        print(f"Error saving event: {e}")

# Stream from device and process multipart data
def stream_biometric_data():
    buffer = b""
    try:
        with requests.get(STREAM_URL, auth=HTTPDigestAuth(USERNAME, PASSWORD), stream=True, timeout=30) as response:
            boundary = b'--MIME_boundary'
            for chunk in response.iter_content(chunk_size=1024):
                buffer += chunk
                while boundary in buffer:
                    parts = buffer.split(boundary)
                    for part in parts[:-1]:
                        json_data, image_data = extract_json_and_image(part)
                        if json_data:
                            print(f"Received JSON: {json_data}")
                            save_stream_event(json_data, image_data)
                    buffer = parts[-1]
    except Exception as e:
        print(f"Connection or streaming error: {e}")

# Django View: Trigger stream on POST
def fetch_biometric_data(request):
    if request.method == 'POST':
        try:
            stream_biometric_data()
            return redirect('/bioevent/')  # Replace with your actual target URL
        except Exception as e:
            print(f"Fetch biometric data error: {e}")
            return HttpResponse("Error processing biometric data.", status=500)
    else:
        return HttpResponseNotAllowed(['POST'], "Only POST requests are allowed.")

@csrf_exempt
def bulk_delete_bio_events(request):
    if request.method == "POST":
        data = json.loads(request.body)
        ids_to_delete = data.get("ids", [])
        BioEvent.objects.filter(id__in=ids_to_delete).delete()
        return JsonResponse({"status": "success"})
    return JsonResponse({"status": "error"}, status=400)
 
def repo(request):
    employee_code = request.session.get("EmployeeCode")
   
    if not employee_code:
        messages.error(request, "Session expired or employee not logged in.")
        return redirect('/login/')
 
    # Get all employees to build a code-name mapping
    all_employees = Employee.objects.all()
    emp_dict = {
        emp.employee_code: f"{emp.employee_firstname} {emp.employee_lastname}"
        for emp in all_employees
    }
 
    # Filter employee list to show in UI
    employees = Employee.objects.order_by('employee_firstname', 'employee_middlename', 'employee_lastname')
 
    # Filter EmployeeRmDetails for logged-in user
    erdetails = EmployeeRmDetails.objects.filter(employee_code=employee_code)
 
    # Attach readable RM and AM names
    for er in erdetails:
        er.rm_name = emp_dict.get(er.rm_code, 'N/A')
        er.am_name = emp_dict.get(er.am_code, 'N/A')
 
    context = {
        'employees': employees,
        'erdetails': erdetails
    }
 
    if request.method == "POST":
        submitType = request.POST.get("submitType")
        employee_codes = [code for code in request.POST.getlist("selectedIdsOfEmployees") if code.strip()]
 
        if submitType == "Delete":
            try:
                EmployeeRmDetails.objects.filter(employee_code__in=employee_codes).delete()
                messages.success(request, "Assignments deleted successfully.")
            except Exception as e:
                messages.error(request, f"Error deleting: {e}")
            return redirect('/repo/')
 
        elif submitType == "Save":
            rm_code = request.POST.get("rmCode")
            am_code = request.POST.get("amCode")
            user_id = request.session.get("UserId")
 
            if not employee_codes:
                messages.error(request, "No employees selected.")
                return redirect('/repo/')
 
            data = {
                "selectedIdsOfEmployees": employee_codes,
                "rm_code": rm_code,
                "am_code": am_code,
                "updatedby": user_id,
            }
 
            try:
                api_url = f"{domain}api/repoappraisal/assign/"
                response = requests.post(api_url, json=data, cookies=request.COOKIES)
 
                if response.status_code == 200:
                    messages.success(request, "Assignments updated successfully.")
                else:
                    messages.error(request, f"Error from API: {response.json()}")
            except Exception as e:
                messages.error(request, f"Failed to call API: {e}")
 
            return redirect('/repo/')
 
    return render(request, 'Employee/repo.html', context)

def import_employee_excel(request):
    message = None
 
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        try:
            df = pd.read_excel(excel_file, sheet_name='employee')
        except Exception as e:
            return render(request, 'import_employee.html', {'message': f"Failed to read Excel: {str(e)}"})
 
        df.fillna('', inplace=True)
 
        try:
            settings = Settings.objects.first()
            if not settings:
                return render(request, 'import_employee.html', {'message': 'Settings not configured!'})
 
            company_code = settings.company_code
 
            with transaction.atomic():
                for idx, row in df.iterrows():
                    try:
                        dob = pd.to_datetime(row.get("employee_dob"), errors='coerce')
                        joining_date = pd.to_datetime(row.get("employee_joiningdate"), errors='coerce')
 
                        # Financial Year
                        financialyear_id = None
                        fy_str = str(row.get("financialyear_id", "")).strip()
                        if "-" in fy_str:
                            try:
                                start_year, end_year = map(int, fy_str.split("-"))
                                fy_obj = Financialyear.objects.filter(
                                    financialyear_startyear=start_year,
                                    financialyear_endyear=end_year
                                ).first()
                                if fy_obj:
                                    financialyear_id = fy_obj.financialyear_id
                            except Exception as fy_err:
                                print(f"[Row {idx + 1}] Invalid FY format '{fy_str}': {fy_err}")
 
                        # Department
                        department_code = ''
                        dept_str = str(row.get("department_name", "")).strip()
                        if dept_str:
                            dept_obj = Department.objects.filter(department_name=dept_str).first()
                            if dept_obj:
                                department_code = dept_obj.department_code
 
                        # Division
                        division_code = ''
                        division_str = str(row.get("division_name", "")).strip()
                        if division_str:
                            div_obj = Division.objects.filter(division_name=division_str).first()
                            if div_obj:
                                division_code = div_obj.division_code
 
                        # Designation
                        designation_id = None
                        desig_str = str(row.get("designation_name", "")).strip()
                        if desig_str:
                            desig_obj = Designation.objects.filter(designation_name=desig_str).first()
                            if desig_obj:
                                designation_id = desig_obj.designation_id
 
                        # Usertype
                        usertype_id = None
                        usertype_str = str(row.get("usertype_name", "")).strip()
                        if usertype_str:
                            usertype_obj = Usertype.objects.filter(usertype_name__iexact=usertype_str).first()
                            if usertype_obj:
                                usertype_id = usertype_obj.usertype_id
 
                        raw_password = row.get("password")
                        password = make_password(str(raw_password)) if raw_password else make_password("123456")
 
                        # Save to default DB
                        employee = Employee.objects.create(
                            employee_firstname=row.get("employee_firstname", ""),
                            employee_middlename=row.get("employee_middlename", ""),
                            employee_lastname=row.get("employee_lastname", ""),
                            employee_joiningdate=joining_date.date() if pd.notnull(joining_date) else None,
                            employee_qualification=row.get("employee_qualification", ""),
                            employee_totalexperiance=row.get("employee_totalexperiance", ""),
                            financialyear_id=financialyear_id,
                            department_code=department_code,
                            designation_id=designation_id,
                            usertype_id=usertype_id,
                            division_code=division_code,
                            employee_dob=dob.date() if pd.notnull(dob) else None,
                            employee_gender=row.get("employee_gender", ""),
                            employee_address1=row.get("employee_address1", ""),
                            employee_address2='',
                            employee_country=row.get("employee_country", ""),
                            employee_state=row.get("employee_state", ""),
                            employee_city=row.get("employee_city", ""),
                            employee_pincode=row.get("employee_pincode", ""),
                            employee_phone='',
                            employee_mobile=row.get("employee_mobile", ""),
                            employee_email=row.get("employee_email", ""),
                            employee_photo=None,
                            employee_status='Active',
                            termination_date=None,
                            termination_reason='',
                            company_code=company_code,
                        )
 
                        # Set employee_code and save again
                        employee.employee_code = f"SAN{employee.id:07d}"
                        employee.save(update_fields=['employee_code'])
 
                        # Clone and save to second DB using same employee_code
                        employee_second = Employee.objects.get(pk=employee.pk)
                        employee_second.pk = None
                        employee_second.save(using='second_db')
 
                        # Create user in default DB
                        username = row.get("username") or employee.employee_email.split('@')[0]
                        domain = get_domain()
                        mobile_no = row.get("employee_mobile")
 
                        user = Users.objects.create(
                            username=username,
                            email=employee.employee_email,
                            employee_code=employee.employee_code,
                            company_code=employee.company_code,
                            password=password,
                            mobile_no=mobile_no,
                            superuser=1,
                            status=0,
                            usertype_id=usertype_id,
                            domain=domain,
                            first_login=True, 
                        )
                        user.user_id = user.id
                        user.save(update_fields=["user_id"])
                        
                        contact = Contact.objects.create(
                            first_name=employee.employee_firstname,
                            middle_name=employee.employee_middlename,
                            last_name=employee.employee_lastname,
                            email=employee.employee_email,
                            mobile_no=employee.employee_mobile,
                            user_id=None,  
                        )

                        contact.contact_id = contact.id
                        contact.save(update_fields=['contact_id'])

                        employee.contact_id = contact.contact_id
                        employee.save(update_fields=['contact_id'])
                        # ✅ Send Welcome Email to imported employee
                        try:
                            send_employee_welcome_email(
                                employee.employee_firstname,
                                username,
                                raw_password or "123456",  
                                employee.employee_email,
                                company_code,
                                sender_user_id=request.session.get("UserId"),
                                sender_emp_code=request.session.get("EmployeeCode")
                            )
                            print(f"📧 Welcome email sent to: {employee.employee_email}")
                        except Exception as email_err:
                            print(f"❌ Email error for {employee.employee_email}: {email_err}")

                        
                        try:
                            employee_clone = Employee.objects.using('second_db').get(employee_code=employee.employee_code)
                           
                            # Clone user object and set second_db-specific values
                            user.pk = None  # This ensures a new user record will be created
                            user.user_id = None  # Clear any existing user_id
                            user.employee_code = employee_clone.employee_code
 
                            # Save to second_db
                            user.save(using='second_db')
 
                            new_user_in_second_db = Users.objects.using('second_db').get(username=user.username)
 
                            # Save back the new user_id from second_db into the first DB user
                            user.user_id = new_user_in_second_db.id
                            user.save()  # Default DB save
 
                        except Employee.DoesNotExist:
                            print(f"⚠️ [Row {idx + 1}] Employee not found in second_db for user: {employee.employee_code}")
 
                    except Exception as row_err:
                        print(f"⚠️ Error importing row {idx + 1}: {str(row_err)}")
                        continue
 
            message = "✅ Employee data imported to both databases successfully!"
 
        except Exception as e:
            message = f"❌ Error: {str(e)}"
 
    return render(request, 'import_employee.html', {'message': message})
 
def parse_excel_date(value):
    """Try to parse the Excel date using multiple common formats."""
    if not value:
        return None
    if isinstance(value, datetime):
        return value  # Excel might have already parsed it
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(str(value), fmt)
        except ValueError:
            continue
    raise ValueError(f"Invalid date format: {value}")
 
def import_salarydetails_view(request):
    message = ""
 
    if request.method == 'POST' and request.POST.get('import_type') == 'salarydetails':
        excel_file = request.FILES.get('excel_file')
 
        if excel_file:
            wb = load_workbook(excel_file)
            if 'salarydetails' in wb.sheetnames:
                ws = wb['salarydetails']
                headers = [cell.value for cell in ws[1]]
 
                for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True)):
                    row_data = dict(zip(headers, row))
                    try:
                        first_name = (row_data.get("employee_firstname") or "").strip()
                        last_name = (row_data.get("employee_lastname") or "").strip()
 
                        # Find employee by first + last name
                        employee = Employee.objects.filter(
                            employee_firstname__iexact=first_name,
                            employee_lastname__iexact=last_name
                        ).first()
 
                        if not employee:
                            print(f"❌ [Row {idx + 2}] Employee not found: {first_name} {last_name}")
                            continue
 
                        applicable_from_dt = parse_excel_date(row_data.get("applicable_from"))
                        applicable_to_dt = parse_excel_date(row_data.get("applicable_to"))
 
                        salary_obj = Salarydetails.objects.create(
                            employee_code=employee.employee_code,
                            designation_id=employee.designation_id,
                            company_code=employee.company_code,
                            financialyear_id=None,
                            unit=row_data.get("unit"),
                            type=row_data.get("type") or "yes",
                            bank_name=row_data.get("bank_name"),
                            branch=row_data.get("branch"),
                            payment_mode=row_data.get("payment_mode"),
                            applicable_from=applicable_from_dt,
                            applicable_to=applicable_to_dt,
                            payheadmaster_id=1,
                        )
 
                        salary_obj.salarydetails_id = salary_obj.id
                        salary_obj.save()
 
                    except Exception as e:
                        print(f"⚠️ [Row {idx + 2}] Error: {e}")
 
                message = "✅ Salary Details imported successfully!"
            else:
                message = "❌ Sheet 'salarydetails' not found in uploaded file."
        else:
            message = "❌ No file uploaded."
 
    return render(request, 'import_employee.html', {'message': message})

def import_employee_shift_view(request):
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']

        try:
            xls = pd.ExcelFile(excel_file)
            print("Uploaded sheet names:", xls.sheet_names)

            target_sheet = 'employee_shift'
            sheet_name = next((s for s in xls.sheet_names if s.strip().lower() == target_sheet), None)

            if not sheet_name:
                messages.error(request, f"Sheet '{target_sheet}' not found. Found sheets: {xls.sheet_names}")
                return redirect(request.path)

            df = pd.read_excel(xls, sheet_name=sheet_name)

            required_columns = ['employee_firstname', 'employee_lastname', 'startdate', 'enddate']
            if not all(col in df.columns for col in required_columns):
                messages.error(request, f"Missing required columns: {required_columns}")
                return redirect(request.path)

            for _, row in df.iterrows():
                first_name = str(row['employee_firstname']).strip()
                last_name = str(row['employee_lastname']).strip()

                try:
                    start_date = pd.to_datetime(row['startdate'], dayfirst=True)
                    end_date = pd.to_datetime(row['enddate'], dayfirst=True)
                except Exception:
                    messages.warning(request, f"Invalid date for {first_name} {last_name}. Skipping.")
                    continue

                employee = Employee.objects.filter(
                    employee_firstname__iexact=first_name,
                    employee_lastname__iexact=last_name
                ).first()

                if not employee:
                    messages.warning(request, f"Employee '{first_name} {last_name}' not found. Skipping.")
                    continue

                # ✅ FIXED: Use employee.employee_code (CharField value)
                shift = EmployeeShift.objects.create(
                    employee_code=employee.employee_code,  # ✅ Pass as string
                    startdate=start_date,
                    company_code=employee.company_code,
                    enddate=end_date,
                    workshift_id=1
                )

                shift.employeeshift_code = f'SHIFT{shift.id:03}'  # e.g. SHIFT001
                shift.save()

            messages.success(request, "Shift details imported successfully!")
            return redirect(request.path)

        except Exception as e:
            messages.error(request, f"Error reading Excel file: {e}")
            return redirect(request.path)

    return render(request, 'import_employee.html')

def import_employee_reporting_view(request):
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']

        try:
            xls = pd.ExcelFile(excel_file)
            target_sheet = 'employee_reporting'
            sheet_name = next((s for s in xls.sheet_names if s.strip().lower() == target_sheet), None)

            if not sheet_name:
                messages.error(request, f"Sheet '{target_sheet}' not found. Found sheets: {xls.sheet_names}")
                return redirect(request.path)

            df = pd.read_excel(xls, sheet_name=sheet_name)

            required_columns = ['employee_firstname', 'employee_lastname', 'Reporting_manager', 'Appraisal_manager']
            if not all(col in df.columns for col in required_columns):
                messages.error(request, f"Missing required columns: {required_columns}")
                return redirect(request.path)

            for _, row in df.iterrows():
                first_name = str(row['employee_firstname']).strip()
                last_name = str(row['employee_lastname']).strip()
                rm_full_name = str(row['Reporting_manager']).strip()
                am_full_name = str(row['Appraisal_manager']).strip()

                # Get employee's own code
                employee = Employee.objects.filter(
                    employee_firstname__iexact=first_name,
                    employee_lastname__iexact=last_name
                ).first()

                if not employee:
                    messages.warning(request, f"Employee '{first_name} {last_name}' not found. Skipping.")
                    continue

                # Get RM code
                rm_parts = rm_full_name.split(maxsplit=1)
                rm_code = None
                if len(rm_parts) == 2:
                    rm = Employee.objects.filter(
                        employee_firstname__iexact=rm_parts[0],
                        employee_lastname__iexact=rm_parts[1]
                    ).first()
                    rm_code = rm.employee_code if rm else None
                    if not rm:
                        messages.warning(request, f"Reporting Manager '{rm_full_name}' not found.")
                else:
                    messages.warning(request, f"Invalid RM name format '{rm_full_name}'.")

                # Get AM code
                am_parts = am_full_name.split(maxsplit=1)
                am_code = None
                if len(am_parts) == 2:
                    am = Employee.objects.filter(
                        employee_firstname__iexact=am_parts[0],
                        employee_lastname__iexact=am_parts[1]
                    ).first()
                    am_code = am.employee_code if am else None
                    if not am:
                        messages.warning(request, f"Appraisal Manager '{am_full_name}' not found.")
                else:
                    messages.warning(request, f"Invalid AM name format '{am_full_name}'.")

                # Save the record
                EmployeeRmDetails.objects.create(
                    employee_code=employee.employee_code,
                    rm_code=rm_code,
                    am_code=am_code
                )

            messages.success(request, "Employee reporting details imported successfully!")
            return redirect(request.path)

        except Exception as e:
            messages.error(request, f"Error reading Excel file: {e}")
            return redirect(request.path)

    return render(request, 'import_employee.html')

@csrf_exempt
def empweekly_off_view(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []

    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")

    # ✅ On POST: Call your create API
    if request.method == 'POST':
        emp_code = request.POST.get('EmployeeId')
        payload = {
            "employee_code": emp_code,
            "from_date": request.POST.get('from_date'),
            "to_date": request.POST.get('to_date'),
            "week_off": request.POST.get('week_off')
        }

        try:
            response = requests.post(f"{domain}api/weeklyoffs/create/", json=payload)
            if response.status_code != 201:
                messages.error(request, f"Create API Error: {response.json()}")
        except Exception as e:
            messages.error(request, f"Create API Error: {e}")

        return redirect('empweekly_off')

    # ✅ Fetch employees and weekly offs using API
    employees = fetch_api_data(f"{domain}api/employee/")
    enriched_records = fetch_api_data(f"{domain}api/weeklyoffs/")

    return render(request, 'Employee/empweekly_off.html', {
        'assignments': enriched_records,
        'employees': employees
    })

def holidays(request):
    holidays_data = []
    domain = get_domain()
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "holiday_name": request.POST.get("holiday_name", ""),
            "holiday_date": request.POST.get("holiday_date", ""),
            "day_of_week": request.POST.get("day_of_week", ""),
            "year": request.POST.get("year", ""),
            "is_national_holiday": request.POST.get("is_national_holiday", ""),
            "is_optional": request.POST.get("is_optional", "")
        }
        print(" Data to be sent to API:", data)
        try:
           
            response = requests.post(f"{domain}api/holidays/create/", json=data)
            if response.status_code == 201:
                messages.success(request, "Holiday saved successfully.")
            else:
                messages.error(request, f"Save failed: {response.content}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")


    # Get latest holidays
    try:
       
        response = requests.get(f"{domain}api/holidays/latest/")
        if response.status_code == 200:
            holidays_data = response.json()
        else:
            messages.error(request, f"API Error: {response.status_code}")
    except Exception as e:
        messages.error(request, f"API Error: {e}")

    context = {
        "holidays": holidays_data,
    }
    return render(request, "Attendance/holidays.html", context)

def holidaysedit(request, id):
    holidays_data = CompanyHolidayMaster.objects.get(pk=id)

    if request.method == "POST":
        data = {
            "holiday_name": request.POST.get("holiday_name", ""),
            "holiday_date": request.POST.get("holiday_date", ""),
            "day_of_week": request.POST.get("day_of_week", ""),
            "year": request.POST.get("year", ""),
            "is_national_holiday": request.POST.get("is_national_holiday", ""),
            "is_optional": request.POST.get("is_optional", "")
        }
        print(" Data to be sent to API:", data)
        try:
           
            response = requests.put(f"{domain}api/holidays/update/{id}/", json=data)
            if response.status_code == 200:
                messages.success(request, "Holiday updated successfully.")
            else:
                messages.error(request, f"Update failed: {response.content}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")


    context = {
        "holiday": holidays_data,
    }
    return render(request, "Attendance/holidaysedit.html", context)

def holidaysdelete(request, id):
    holidays_data = get_object_or_404(CompanyHolidayMaster, pk=id)
    holidays_data.delete()
    messages.success(request, "Deleted successfully.")
    return redirect('/holidays/')

 
def empleavecat(request):
    emp_leaves_allocation = []
    domain = get_domain()
 
    # Handle POST (Save Operation)
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "employee_code": request.POST.get("employee_code"),
            "leavecategory_id": request.POST.get("leavecategory_id"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
            "total_leaves": request.POST.get("total_leaves"),
        }
 
        print("Data to be sent to API:", data)  # Debug print
 
        try:
            response = requests.post(f"{domain}api/empleavesallocation/create/", json=data)
            if response.status_code == 201:
                messages.success(request, "Leave allocation added successfully.")
                return redirect('/empleavecat/')
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"
                messages.error(request, error_message)
        except Exception as e:
            messages.error(request, f"API Error: {e}")
 
    # Handle GET (Load Dropdowns + Existing Allocations)
    try:
        emp_leaves_allocation = requests.get(f"{domain}api/empleavesallocation/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch leave allocations: {e}")
 
    try:
        leavecategory = Leavecategory.objects.all()
    except Exception as e:
        messages.error(request, f"Failed to fetch leave categories: {e}")
        leavecategory = []
 
    try:
        financialyear = requests.get(f"{domain}api/financialyears/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch financial years: {e}")
        financialyear = []
 
    try:
        company = requests.get(f"{domain}api/companies/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch companies: {e}")
        company = []
 
    try:
        employee = requests.get(f"{domain}api/employee/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch employees: {e}")
        employee = []
 
    context = {
        "leavecategory": leavecategory,
        "financialyear": financialyear,
        "company": company,
        "employee": employee,
        "emp_leaves_allocation": emp_leaves_allocation,
    }
 
    return render(request, "Leave Management/empleavecat.html", context) 
 
def empleavecatedit(request, id):
    domain = get_domain()
 
    # Fetch dropdown data
    try:
        leavecategory = Leavecategory.objects.all()
    except Exception as e:
        messages.error(request, f"Failed to fetch leave categories: {e}")
        leavecategory = []
 
    try:
        financialyear = requests.get(f"{domain}api/financialyears/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch financial years: {e}")
        financialyear = []
 
    try:
        company = requests.get(f"{domain}api/companies/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch companies: {e}")
        company = []
 
    try:
        employee = requests.get(f"{domain}api/employee/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch employees: {e}")
        employee = []
 
    # Fetch specific allocation by ID
    try:
        emp_leaves_allocation = requests.get(f"{domain}api/empleavesallocation/{id}/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch leave allocation: {e}")
        return redirect('/empleavecat/')
 
    if request.method == "POST":
        data = {
            "employee_code": request.POST.get("employee_code"),
            "leavecategory_id": request.POST.get("leavecategory_id"),
            "financialyear_id": request.POST.get("financialyear_id"),
            "company_code": request.POST.get("company_code"),
            "total_leaves": request.POST.get("total_leaves"),
        }
 
        print("Update Data Sent:", data)
 
        try:
            response = requests.put(f"{domain}api/empleavesallocation/update/{id}/", json=data)
            if response.status_code == 200:
                messages.success(request, "Leave allocation updated successfully.")
                return redirect('/empleavecat/')
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"
                messages.error(request, error_message)
        except Exception as e:
            messages.error(request, f"API Error: {e}")
 
    context = {
        "leavecategory": leavecategory,
        "financialyear": financialyear,
        "company": company,
        "employee": employee,
        "emp_leaves_allocation": emp_leaves_allocation,
    }
 
    return render(request, "Leave Management/empleavecatedit.html", context) 
 
def empleavecatdelete(request, id):
    api_url = f"{domain}api/empleavesallocation/delete/{id}/"
    response = requests.delete(api_url)
 
    if response.status_code == 204:
        messages.success(request, " deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
 
        messages.error(request, f"Error occurred while deleting: {error_message}")
 
    return redirect('/empleavecat/')
 
def multiple_shift(request):
    # --- 1. Search & Paginate Employees ---
    search_query = request.GET.get('search', '').strip()
    qs = Employee.objects.all()
    if search_query:
        qs = qs.filter(employee_firstname__icontains=search_query)

    paginator = Paginator(qs, 10)
    page_num = request.GET.get('page')
    employee_page = paginator.get_page(page_num)

    # --- 2. Fetch Supporting Data ---
    departments = Department.objects.all()
    workshifts = Workshift.objects.all()
    shifts = EmployeeShift.objects.all()

    # --- 3. Build Week Days for Board ---
    week_start_str = request.GET.get("week_start")
    if week_start_str:
        try:
            today = datetime.strptime(week_start_str, "%Y-%m-%d").date()
        except ValueError:
            today = datetime.today().date()
    else:
        today = datetime.today().date()

    week_days = [
        {
            "date": (today + timedelta(days=i)).strftime('%d %b'),
            "day": (today + timedelta(days=i)).strftime('%a'),
            "full_date": today + timedelta(days=i)
        } for i in range(7)
    ]
    week_start = week_days[0]['full_date']
    week_end = week_days[-1]['full_date']

    # --- 4. POST Handling: Save Shift Board Edits ---
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        try:
            # Loop over POST items
            for key, val in request.POST.items():
                if key.startswith("shift_"):
                    _, emp_code, day_idx = key.split("_")
                    day_date = week_days[int(day_idx)]["full_date"]
                    selected_shift = val.strip()

                    # Get existing shift for this employee and day
                    existing = EmployeeShift.objects.filter(
                        employee_code=emp_code,
                        startdate=day_date,
                        enddate=day_date
                    ).first()

                    # Handle "No Shift"
                    if selected_shift == "No Shift":
                        if existing:
                            existing.delete()
                        continue

                    # Get Workshift object
                    shift_obj = workshifts.filter(workshift_name=selected_shift).first()
                    if not shift_obj:
                        continue  # Skip invalid shift names

                    if existing:
                        # Only update if shift has changed
                        if existing.workshift_id != shift_obj.workshift_id:
                            existing.workshift_id = shift_obj.workshift_id
                            existing.save()
                    else:
                        # Create new shift entry
                        new_code = f"ESF{EmployeeShift.objects.count() + 1:03d}"
                        EmployeeShift.objects.create(
                            employeeshift_code=new_code,
                            employee_code=emp_code,
                            workshift_id=shift_obj.workshift_id,
                            startdate=day_date,
                            enddate=day_date
                        )

            messages.success(request, "✅ Shift board updated successfully.")
            return redirect(f"{reverse('multiple_shift')}?week_start={week_start}&search={search_query}")

        except Exception as e:
            messages.error(request, f"❌ Failed to save shift board: {e}")



    # --- 5. Build Shift Board View Data ---
    selected_emps = request.GET.getlist("selected")
    week_emp_codes = set(selected_emps)
    week_emp_codes.update(
        shifts.filter(
            startdate__lte=week_end,
            enddate__gte=week_start
        ).values_list('employee_code', flat=True)
    )

    selected_employees = []
    for emp in employee_page:
        if emp.employee_code in week_emp_codes:
            name = f"{emp.employee_firstname} {emp.employee_middlename or ''} {emp.employee_lastname}".strip()
            emp_dict = {
                "employee_code": emp.employee_code,
                "profiles": {"emp_name": name},
                "week_shifts": []
            }
            for day in week_days:
                ds = shifts.filter(
                    employee_code=emp.employee_code,
                    startdate__lte=day["full_date"],
                    enddate__gte=day["full_date"]
                ).first()

                if ds:
                    ws = workshifts.filter(workshift_id=ds.workshift_id).first()
                    label = ws.workshift_name if ws else "No Shift"
                    emp_dict["week_shifts"].append({
                        "label": label,
                        "workshift_starttime": ws.workshift_starttime if ws else None,
                        "workshift_endtime": ws.workshift_endtime if ws else None,
                        "workshift_hoursperday": ws.workshift_hoursperday if ws else ''
                    })
                else:
                    emp_dict["week_shifts"].append({"label": "No Shift"})
            selected_employees.append(emp_dict)

    return render(request, 'Employee/multiple_shift.html', {
        'employee': employee_page,
        'search_query': search_query,
        'department': departments,
        'workshifts': workshifts,
        'shifts': shifts,
        'week_days': week_days,
        'selected_employees': selected_employees,
        'paginator': paginator,
        'week_start': week_start,
        'prev_week': (week_start - timedelta(days=7)).isoformat(),
        'next_week': (week_start + timedelta(days=7)).isoformat()
    })

def overall(request):
    today = date.today()

    # All companies & licences
    all_companies = NewOrganisationSetup.objects.using('second_db').all()
    total_companies = all_companies.count()
    all_licences = LicenceCompanies.objects.using('second_db').all()

    # 🔴 Expiring Soon: 3 months before expiry_date
    expiring_licences = [
        lic for lic in all_licences
        if lic.date_of_expiry and (lic.date_of_expiry - timedelta(days=90) <= today < lic.date_of_expiry)
    ]

    # 🟢 Renewing Soon: 3 months before renew_date
    renewing_licences = [
        lic for lic in all_licences
        if lic.renew_date and (lic.renew_date - timedelta(days=90) <= today < lic.renew_date)
    ]
    company_map = {
    company.org_code: company.company_name
    for company in all_companies
}


    context = {
        "companies": all_companies,
        "total_companies": total_companies,
        "expiring_licences": expiring_licences,
        "renewing_licences": renewing_licences,
        "company_map": company_map,
    }

    return render(request, "overall.html", context)

def licence(request):
    if request.method == 'POST':
        company_id = request.POST.get('company_id')
        enrolled_date = request.POST.get('enrolled_date')
        date_of_expiry = request.POST.get('date_of_expiry')
        renew_date = request.POST.get('renew_date')

        try:
            LicenceCompanies.objects.using('second_db').create(
                company_id=company_id,
                enrolled_date=enrolled_date,
                date_of_expiry=date_of_expiry,
                renew_date=renew_date,
            )
            messages.success(request, "Licence successfully added.")  # ✅ Success message
        except Exception as e:
            messages.error(request, f"Error: {e}")  # Optional error message

        return redirect('licence')

    companies = NewOrganisationSetup.objects.using('second_db').all()
    licence_list = LicenceCompanies.objects.using('second_db').all()

    context = {
        "companies": companies,
        "licence_list": licence_list
    }
    return render(request, "licence.html", context)


def licenceedit(request, id):
    # Fetch all companies for dropdown
    companies = NewOrganisationSetup.objects.using('second_db').all()

    # Get the specific licence instance by ID
    licence_instance = get_object_or_404(LicenceCompanies.objects.using('second_db'), id=id)

    if request.method == 'POST':
        # Get updated form data
        company_id = request.POST.get('company_id')
        enrolled_date = request.POST.get('enrolled_date')
        date_of_expiry = request.POST.get('date_of_expiry')
        renew_date = request.POST.get('renew_date')

        # Update the fields
        licence_instance.company_id = company_id
        licence_instance.enrolled_date = enrolled_date
        licence_instance.date_of_expiry = date_of_expiry
        licence_instance.renew_date = renew_date

        try:
            licence_instance.save(using='second_db')  
            messages.success(request, "Licence successfully updated.")
            return redirect('licence')  
        except Exception as e:
            messages.error(request, f"Failed to update licence: {e}")

    context = {
        "companies": companies,
        "licence": licence_instance
    }
    return render(request, "licenceedit.html", context)


def licence_delete(request, id):
    licence = get_object_or_404(LicenceCompanies.objects.using('second_db'), id=id)
    
    try:
        licence.delete()
        messages.success(request, "Licence deleted successfully.")
    except Exception as e:
        messages.error(request, f"Error occurred while deleting: {e}")
    
    return redirect('/licence/')




def employeebiometric_list(request):
    biometric_list = []
    domain = get_domain()

    # Handle POST (Save Operation)
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {
            "employee_code": request.POST.get("employee_code"),
            "biometricemp_id": request.POST.get("biometricemp_id"),
            "createdon": request.POST.get("createdon"),
            "createdby": request.POST.get("createdby"),
            "updatedon": request.POST.get("updatedon"),
            "updatedby": request.POST.get("updatedby"),
        }

        try:
            response = requests.post(f"{domain}api/employeebiometric/create/", json=data)
            if response.status_code == 201:
                messages.success(request, "Biometric record added successfully.")
                return redirect('/employeebiometric/')
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"
                messages.error(request, error_message)
        except Exception as e:
            messages.error(request, f"API Error: {e}")

    # Handle GET (Load Existing Records)
    try:
        biometric_list = requests.get(f"{domain}api/employeebiometric/").json()
        employee = requests.get(f"{domain}api/employee/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch biometric records: {e}")

    context = {
        "biometric_list": biometric_list,
        "employee": employee,
    }
    return render(request, "Employee/employeebiometric_list.html", context)


def employeebiometric_edit(request, id):
    domain = get_domain()

    try:
        biometric_record = requests.get(f"{domain}api/employeebiometric/{id}/").json()
        employee = requests.get(f"{domain}api/employee/").json()
    except Exception as e:
        messages.error(request, f"Failed to fetch biometric record: {e}")
        return redirect('/employeebiometric/')

    # This extracts the matching employee dict from the employee list
    emp = None
    if biometric_record and 'employee_code' in biometric_record:
        for e in employee:
            if e.get('employee_code') == biometric_record['employee_code']:
                emp = e
                break

    if request.method == "POST":
        data = {
            "employee_code": request.POST.get("employee_code"),
            "biometricemp_id": request.POST.get("biometricemp_id"),
            "createdon": request.POST.get("createdon"),
            "createdby": request.POST.get("createdby"),
            "updatedon": request.POST.get("updatedon"),
            "updatedby": request.POST.get("updatedby"),
        }

        try:
            response = requests.put(f"{domain}api/employeebiometric/update/{id}/", json=data)
            if response.status_code == 200:
                messages.success(request, "Biometric record updated successfully.")
                return redirect('/employeebiometric/')
            else:
                try:
                    error_message = response.json()
                except ValueError:
                    error_message = f"Unexpected API response: {response.text.strip()}"
                messages.error(request, error_message)
        except Exception as e:
            messages.error(request, f"API Error: {e}")

    context = {
        "biometric_record": biometric_record,
        "employee": employee,
        "emp": emp,
    }
    return render(request, "Employee/employeebiometric_edit.html", context)



def employeebiometric_delete(request, id):
    domain = get_domain()
    api_url = f"{domain}api/employeebiometric/delete/{id}/"
    response = requests.delete(api_url)

    if response.status_code == 204:
        messages.success(request, "Biometric record deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."

        messages.error(request, f"Error occurred while deleting: {error_message}")

    return redirect('/employeebiometric/')

def get_device_settings():
    """Get active DEVICE_IP and PORT from settings."""
    settings = Settings.objects.filter(
        setting_name__in=['DEVICE_IP', 'PORT'],
        setting_value2='yes'
    ).values_list('setting_name', 'setting_value')

    settings_dict = {name: value for name, value in settings}
    if 'PORT' in settings_dict:
        settings_dict['PORT'] = int(settings_dict['PORT'])
    return settings_dict


# DEVICE_IP = "192.168.29.111"
# PORT = 4370


device_settings = get_device_settings()

DEVICE_IP = device_settings.get('DEVICE_IP')
PORT = device_settings.get('PORT')

SHIFT_HOURS = 9
WORKSHIFT_ID = 1
CREATED_BY = 1

def attendance_device_view(request):
    """
    GET: show date pickers
    POST + 'fetch': fetch from device & show records
    POST + 'save' : save posted records into DB (attendance_daily, attenadance_weekly, employee_break_log)
    """
    records = []
    if request.method == "POST" and "fetch" in request.POST:
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        if not start_date or not end_date:
            messages.error(request, "Please provide both From and To dates.")
        else:
            try:
                # Load mapping data from DB
                with connection.cursor() as cursor:
                    cursor.execute("SELECT employee_id, employee_code FROM employeebiometric")
                    emp_map = {str(r[0]): r[1] for r in cursor.fetchall()}

                    cursor.execute(
                        "SELECT employee_code, company_code, department_code FROM employee"
                    )
                    emp_info_map = {r[0]: (r[1], r[2]) for r in cursor.fetchall()}

                # Date range (make end_date exclusive)
                start_dt = datetime.strptime(start_date, "%Y-%m-%d")
                end_dt = datetime.strptime(end_date, "%Y-%m-%d") + timedelta(days=1)

                # Connect to device and fetch attendance
                zk = ZK(DEVICE_IP, port=PORT, timeout=5)
                conn = zk.connect()
                attendance = conn.get_attendance()
                conn.disconnect()

                # Group punches
                grouped = defaultdict(list)
                for att in attendance:
                    ts = att.timestamp
                    if start_dt <= ts < end_dt:
                        grouped[(str(att.user_id), ts.date())].append(ts)

                # Build records list (for display and later saving)
                for (emp_id, date_val), punches in sorted(grouped.items()):
                    punches.sort()
                    emp_code = emp_map.get(emp_id)
                    if not emp_code:
                        # skip if no mapping exists
                        continue
                    company_code, department_code = emp_info_map.get(emp_code, (None, None))
                    check_in = punches[0] if punches else None
                    check_out = punches[-1] if punches else None
                    break_in = punches[1] if len(punches) > 2 else None
                    break_out = punches[-2] if len(punches) > 3 else None

                    work_duration = (check_out - check_in) if (check_in and check_out) else timedelta(0)
                    work_hours = round(work_duration.total_seconds() / 3600, 2)
                    overtime = max(timedelta(0), work_duration - timedelta(hours=SHIFT_HOURS))

                    records.append({
                        "emp_id": emp_id,
                        "emp_code": emp_code,
                        "date": date_val.strftime("%Y-%m-%d"),
                        "check_in": check_in.strftime("%H:%M:%S") if check_in else "",
                        "break_in": break_in.strftime("%H:%M:%S") if break_in else "",
                        "break_out": break_out.strftime("%H:%M:%S") if break_out else "",
                        "check_out": check_out.strftime("%H:%M:%S") if check_out else "",
                        "work_hours": str(work_hours),
                        "overtime": str(overtime),
                        "company_code": company_code,
                        "department_code": department_code,
                    })

                messages.success(request, f"Fetched {len(records)} record(s) from device.")
            except Exception as e:
                messages.error(request, f"Fetch failed: {e}")

    # Save posted rows into DB
    if request.method == "POST" and "save" in request.POST:
        emp_codes = request.POST.getlist("emp_code")
        dates = request.POST.getlist("date")
        check_ins = request.POST.getlist("check_in")
        break_ins = request.POST.getlist("break_in")
        break_outs = request.POST.getlist("break_out")
        check_outs = request.POST.getlist("check_out")
        work_hours_list = request.POST.getlist("work_hours")
        overtime_list = request.POST.getlist("overtime")
        company_codes = request.POST.getlist("company_code")
        department_codes = request.POST.getlist("department_code")

        try:
            with transaction.atomic():
                with connection.cursor() as cursor:
                    for i, emp_code in enumerate(emp_codes):
                        date_val = dates[i]
                        ci = check_ins[i] or None
                        bi = break_ins[i] or None
                        bo = break_outs[i] or None
                        co = check_outs[i] or None
                        work_hours = work_hours_list[i] or "0"
                        overtime = overtime_list[i] or "0"
                        comp_code = company_codes[i] or None
                        dept_code = department_codes[i] or None

                        # Next attendance_id
                        cursor.execute("SELECT COALESCE(MAX(attendance_id), 0) + 1 FROM attendance_daily")
                        attendance_id = cursor.fetchone()[0]

                        # Insert attendance_daily
                        cursor.execute("""
                            INSERT INTO attendance_daily (
                                attendance_id, employee_code, date, in_time, out_time, work_hours,
                                remarks, workshift_id, company_code, department_code,
                                site_address, createdby
                            ) VALUES (%s, %s, %s, %s, %s, %s,
                                      %s, %s, %s, %s, %s, %s)
                        """, (
                            attendance_id,
                            emp_code,
                            date_val,
                            ci,
                            co,
                            work_hours,
                            None,
                            WORKSHIFT_ID,
                            comp_code,
                            dept_code,
                            None,
                            CREATED_BY
                        ))

                        # Insert attenadance_weekly (keep your table name as in DB)
                        cursor.execute("""
                            INSERT INTO attenadance_weekly (
                                attendance_id, employee_code, company_code, present, weekoff, Company_holiday,
                                day_Name, attendance_date, work_hours, actual_hours,
                                intime, outtime, actual_intime, actual_outtime,
                                approver, status, workshift_id, department_code, createdby
                            ) VALUES (%s, %s, %s, %s, %s, %s,
                                      %s, %s, %s, %s,
                                      %s, %s, %s, %s,
                                      %s, %s, %s, %s, %s)
                        """, (
                            attendance_id,
                            emp_code,
                            comp_code,
                            1, 0, 0,
                            datetime.strptime(date_val, "%Y-%m-%d").strftime("%A"),
                            date_val,
                            work_hours, work_hours,
                            ci, co, ci, co,
                            None, "pending", WORKSHIFT_ID, dept_code, CREATED_BY
                        ))

                        # Insert break log if present
                        if bi and bo:
                            cursor.execute("""
                                INSERT INTO employee_break_log (
                                    employee_code, break_in, break_out, day, date, created_by
                                ) VALUES (%s, %s, %s, %s, %s, %s)
                            """, (
                                emp_code,
                                bi,
                                bo,
                                datetime.strptime(date_val, "%Y-%m-%d").strftime("%A"),
                                date_val,
                                CREATED_BY
                            ))
                # transaction.atomic commits here
            messages.success(request, "Attendance saved successfully.")
            return redirect("attendance_device")
        except Exception as e:
            messages.error(request, f"Save failed: {e}")

    return render(request, "attendance_device.html", {"records": records})

def sales_list(request):
    return render(request, "sales.html")
 
def purchase_records(request):
    return render(request, 'purchase.html')

def supplier_Form(request):
    return render(request, 'supplier_Form.html')
 
def  ledger_master(request):
    return render(request,"ledger_master.html")

def transaction_success_view(request):
    return render(request, 'transactions.html')



import datetime

def employee_attendance(request, employee_code, month, year):
    # Step 1: Approved attendance count
    attendance_count = AttenadanceWeekly.objects.filter(
        employee_code=employee_code,
        status="Approved",
        attendance_date__month=month,
        attendance_date__year=year
    ).count()

    # Step 2: Holidays in that month
    holidays = CompanyHolidayMaster.objects.filter(
        holiday_date__month=month,
        holiday_date__year=year
    ).count()


    weekly_off_days = Weeklyoff.objects.values_list("day", flat=True)

    # Get all dates of the selected month
    total_days = monthrange(int(year), int(month))[1]  # number of days in the month
    weekly_off_count = 0
    for day in range(1, total_days + 1):
        date_obj = datetime.date(int(year), int(month), day)
        weekday_name = date_obj.strftime("%A")  # "Monday", "Tuesday" etc.

        if weekday_name in weekly_off_days:
            weekly_off_count += 1

    # Step 4: Total attended days
    total_attended = attendance_count + holidays + weekly_off_count

    return JsonResponse({
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "approved_attendance": attendance_count,
        "holidays_count": holidays,
        "weekly_off_count": weekly_off_count,
        "total_attended_days": total_attended
    })
    
def employeeleave_summary(request, employee_code, month, year):
    # Attendance count
    attendance_count = AttenadanceWeekly.objects.filter(
        employee_code=employee_code,
        status="Approved",
        attendance_date__month=month,
        attendance_date__year=year
    ).count()

    # Leaves total + status wise
    leaves = Leaveapplication.objects.filter(
        employee_code=employee_code,
        fromdate__month=month,
        fromdate__year=year
    )

    total_leaves = leaves.count()
    pending_leaves = leaves.filter(status="Pending").count()
    approved_leaves = leaves.filter(status="Approved").count()
    rejected_leaves = leaves.filter(status="Rejected").count()

    return JsonResponse({
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "attendance_count": attendance_count,
        "total_leaves": total_leaves,
        "pending_leaves": pending_leaves,
        "approved_leaves": approved_leaves,
        "rejected_leaves": rejected_leaves,
    })


def employee_workhours(request, employee_code, month, year):
    # 1. Get daily shift working hours from Settings
    try:
        daily_hours = float(Settings.objects.get(setting_name="Shift_workingHours").setting_value)
    except Settings.DoesNotExist:
        return JsonResponse({"error": "Shift_workingHours not found in Settings"}, status=400)

    # 2. Days in the given month
    days_in_month = monthrange(year, month)[1]
    all_dates = [date(year, month, d) for d in range(1, days_in_month + 1)]

    # 3. Count holidays
    holidays = CompanyHolidayMaster.objects.filter(
        holiday_date__month=month,
        holiday_date__year=year
    ).values_list("holiday_date", flat=True)

    holidays = set(holidays)  # unique holiday dates

    # 4. Weekly offs
    weekly_off_days = Weeklyoff.objects.values_list("day", flat=True)  # e.g. ["Sunday","Saturday"]
    weekly_off_days = set(day.lower() for day in weekly_off_days)

    weekly_offs = set()
    for d in all_dates:
        if d.strftime("%A").lower() in weekly_off_days:
            weekly_offs.add(d)

    # 5. Total working days
    total_working_days = days_in_month - len(holidays) - len(weekly_offs)

    # 6. Expected working hours
    expected_hours = total_working_days * daily_hours

    # 7. Actual employee worked hours
    actual_hours = AttenadanceWeekly.objects.filter(
        employee_code=employee_code,
        attendance_date__month=month,
        attendance_date__year=year
    ).aggregate(total=Sum("work_hours"))["total"] or 0

    # 8. Overtime calculation
    overtime_hours = max(0, actual_hours - expected_hours)

    return JsonResponse({
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "days_in_month": days_in_month,
        "holidays": len(holidays),
        "weekly_offs": len(weekly_offs),
        "total_working_days": total_working_days,
        "daily_shift_hours": daily_hours,
        "expected_hours": expected_hours,
        "actual_hours": actual_hours,
        "overtime_hours": overtime_hours,
    })

def employee_late_marks(request, employee_code, month, year):
    # Step 1: Count total late marks
    late_marks = AttendanceDaily.objects.filter(
        employee_code=employee_code,
        date__month=month,
        date__year=year,
        remarks__icontains="Late"   # ✅ matches "Late" / "Late mark"
    ).count()

    # Step 2: Get settings values (with safe defaults)
    try:
        concession_days = int(Settings.objects.get(setting_name="concession_days_latemark").setting_value)
    except Settings.DoesNotExist:
        concession_days = 0  # default if not found

    try:
        deduction_rule = Settings.objects.get(setting_name="latemark_deduction_days").setting_value.lower()
    except Settings.DoesNotExist:
        deduction_rule = "2_late_1_day"  # default rule

    # Step 3: Calculate deduction
    deducted_days = 0
    if late_marks > concession_days:
        extra_late = late_marks - concession_days

        # ✅ Rule: every 2 lates beyond concession = 1 full day deduction
        if deduction_rule in ["2_late_1_day", "full_day"]:
            deducted_days = extra_late // 2

        # Optional: still allow "half_day" from settings
        elif deduction_rule == "half_day":
            deducted_days = extra_late * 0.5

    # Step 4: Return response
    return JsonResponse({
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "late_marks_days": late_marks,
        "concession_days": concession_days,
        "deduction_rule": deduction_rule,
        "deducted_days": deducted_days
    })
    
from django.core.exceptions import ObjectDoesNotExist    

def calculate_overtime_hours(employee_code, month, year):
    # 1. Get daily shift working hours from Settings
    try:
        daily_hours = float(Settings.objects.get(setting_name="Shift_workingHours").setting_value)
    except Settings.DoesNotExist:
        return 0  # If not configured, treat as 0 overtime

    # 2. Days in the given month
    days_in_month = monthrange(year, month)[1]
    all_dates = [date(year, month, d) for d in range(1, days_in_month + 1)]

    # 3. Holidays
    holidays = CompanyHolidayMaster.objects.filter(
        holiday_date__month=month,
        holiday_date__year=year
    ).values_list("holiday_date", flat=True)
    holidays = set(holidays)

    # 4. Weekly offs
    weekly_off_days = Weeklyoff.objects.values_list("day", flat=True)  # e.g. ["Sunday","Saturday"]
    weekly_off_days = set(day.lower() for day in weekly_off_days)

    weekly_offs = set()
    for d in all_dates:
        if d.strftime("%A").lower() in weekly_off_days:
            weekly_offs.add(d)

    # 5. Total working days
    total_working_days = days_in_month - len(holidays) - len(weekly_offs)

    # 6. Expected working hours
    expected_hours = total_working_days * daily_hours

    # 7. Actual worked hours
    actual_hours = AttenadanceWeekly.objects.filter(
        employee_code=employee_code,
        attendance_date__month=month,
        attendance_date__year=year
    ).aggregate(total=Sum("work_hours"))["total"] or 0

    # 8. Overtime hours
    overtime_hours = max(0, actual_hours - expected_hours)

    return overtime_hours


def employee_salary(request, employee_code, month, year):
    # Convert to integers if needed
    month = int(month)
    year = int(year)

    print(f"\n==== Calculating Salary for {employee_code}, Month: {month}, Year: {year} ====")

    # Get appraisal record with error handling
    try:
        appraisal = EmployeeAppraisal.objects.get(
            employee_code=employee_code,
            appraisal_from__year__lte=year,
            appraisal_to__year__gte=year
        )
        print(f"✔ Appraisal Found: {appraisal.appriasal_code}")
        print(f"Appraisal Valid From: {appraisal.appraisal_from}, To: {appraisal.appraisal_to}")
    except ObjectDoesNotExist:
        print(f"✘ No appraisal found for employee {employee_code} in {year}")
        return JsonResponse(
            {"error": f"No appraisal found for employee {employee_code} in {year}"},
            status=404
        )

    # Calculate overtime hours before using it
    overtime_hours = calculate_overtime_hours(employee_code, month, year)
    print(f"Overtime Hours: {overtime_hours}")

    # Filter EmployeePayhead based on appraisal period (appraisal_from to appraisal_to)
    payheads = EmployeePayhead.objects.filter(
        employee_code=employee_code,
        appriasal_code=appraisal.appriasal_code,
        created_on__gte=appraisal.appraisal_from,
        created_on__lte=appraisal.appraisal_to
    )

    print(f"Payheads Count for {month}/{year}: {payheads.count()}")

    salary_breakup = []
    total_monthly_salary = 0

    for ph in payheads:
        payhead_master = Payheadmaster.objects.filter(payheadmaster_id=ph.payhead_name).first()
        payhead_display = payhead_master.payheadname if payhead_master else f"ID-{ph.payhead_name}"
        payhead_id = payhead_master.payheadmaster_id if payhead_master else ph.payhead_name

        # Convert unit safely
        try:
            unit_value = float(ph.unit) if ph.unit else 0
        except:
            unit_value = 0

        if payhead_display.lower() == "over time":
            print(f"→ Overtime payhead detected: Original unit: {unit_value}")
            unit_value *= overtime_hours
            print(f"→ Adjusted unit after overtime hours: {unit_value}")

        # Add to monthly salary if it's an addition
        if payhead_master and payhead_master.isadditionordeduction == 1:
            total_monthly_salary += unit_value
            print(f"→ Added to salary: {payhead_display} = {unit_value}")

        salary_breakup.append({
            "payheadmaster_id": payhead_id,
            "payhead_name": payhead_display,
            "unit": round(unit_value, 2)
        })

    # Calculate yearly package
    yearly_package = total_monthly_salary * 12

    print(f"✔ Monthly Standard Salary: {total_monthly_salary}")
    print(f"✔ Yearly Package: {yearly_package}")

    return JsonResponse({
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "appriasal_code": appraisal.appriasal_code,
        "salary_breakup": salary_breakup,
        "monthly_standard_salary": round(total_monthly_salary, 2),
        "yearly_package": round(yearly_package, 2),
        "overtime_hours": overtime_hours,  # Now it's defined
    })


    
    
from django.http import JsonResponse
from calendar import monthrange
import datetime
from django.core.exceptions import ObjectDoesNotExist

from django.http import JsonResponse
from django.core.exceptions import ObjectDoesNotExist
from calendar import monthrange
import datetime
from django.db import transaction

def employee_attendance_salary(request, employee_code, month, year):
    # Step 1: Attendance calculation
    attendance_count = AttenadanceWeekly.objects.filter(
        employee_code=employee_code,
        status="Approved",
        attendance_date__month=month,
        attendance_date__year=year
    ).count()

    holidays = CompanyHolidayMaster.objects.filter(
        holiday_date__month=month,
        holiday_date__year=year
    ).count()

    weekly_off_days = Weeklyoff.objects.values_list("day", flat=True)
    total_days_in_month = monthrange(int(year), int(month))[1]

    weekly_off_count = 0
    for day in range(1, total_days_in_month + 1):
        date_obj = datetime.date(int(year), int(month), day)
        if date_obj.strftime("%A") in weekly_off_days:
            weekly_off_count += 1

    total_attended = attendance_count + holidays + weekly_off_count

    # Step 2: Appraisal Lookup
    month_start = datetime.date(int(year), int(month), 1)
    month_end = datetime.date(int(year), int(month), total_days_in_month)

    try:
        appraisal = EmployeeAppraisal.objects.get(
            employee_code=employee_code,
            appraisal_from__lte=month_end,
            appraisal_to__gte=month_start
        )
    except ObjectDoesNotExist:
        return JsonResponse(
            {"error": f"No appraisal found for employee {employee_code} in {month}-{year}"},
            status=404
        )

    # Step 3: Payhead Lookup
    payheads = EmployeePayhead.objects.filter(
        employee_code=employee_code,
        appriasal_code=appraisal.appriasal_code
    )

    salary_breakup = []
    attended_based_salary = 0
    fixed_base_salary = 0  # For isadditionordeduction == 2

    # For actual net pay calc
    sum_units_addition = 0
    sum_units_fixed = 0

    with transaction.atomic():  # ensure inserts are consistent
        # delete previous entries for this employee + month
        EmployeeSalaryDetailsMonthly.objects.filter(
            employee_code=employee_code, month=month, year=year
        ).delete()

        for ph in payheads:
            ph_master = Payheadmaster.objects.filter(
                payheadmaster_id=ph.payhead_name
            ).first()
            if not ph_master:
                continue

            try:
                unit_value = float(ph.unit) if ph.unit else 0
            except:
                unit_value = 0

            per_day_value = unit_value / total_days_in_month if total_days_in_month else 0
            attended_value = 0

            if ph_master.isadditionordeduction == 2:
                fixed_base_salary += unit_value  # Fixed full salary
                sum_units_fixed += unit_value
                expected_value = unit_value
                actual_value = expected_value
            elif ph_master.isadditionordeduction == 1:
                attended_value = per_day_value * total_attended
                attended_based_salary += attended_value
                sum_units_addition += unit_value
                expected_value = attended_value
                actual_value = unit_value
            elif ph_master.isadditionordeduction == -1:
                attended_value = per_day_value * total_attended
                attended_based_salary += attended_value * -1
                expected_value = attended_value
                actual_value = unit_value
            else:
                expected_value = attended_value
                actual_value = unit_value

            # Insert this payhead row
            EmployeeSalaryDetailsMonthly.objects.create(
                employee_code=employee_code,
                month=month,
                year=year,
                payheadmaster_id=ph_master.payheadmaster_id,
                actual_amount=round(actual_value, 2),
                per_day=round(per_day_value, 2),
                expected_amount=round(expected_value, 2),
                isadditionordeduction=ph_master.isadditionordeduction
            )

            # For JSON response
            salary_breakup.append({
                "payhead_name": ph_master.payheadname,
                "Actual_amount": round(actual_value, 2),
                "per_day": round(per_day_value, 2),
                "Expected_amount": round(expected_value, 2),
                "isadditionordeduction": ph_master.isadditionordeduction,
            })

        # Step 4: Net Pay
        expected_net_pay = attended_based_salary - fixed_base_salary
        actual_net_pay = sum_units_addition - sum_units_fixed

        # Insert Net Pay row also
        netpay_master = Payheadmaster.objects.filter(
            payheadname__iexact="net_pay"
        ).first()
        if netpay_master:
            EmployeeSalaryDetailsMonthly.objects.create(
                employee_code=employee_code,
                month=month,
                year=year,
                payheadmaster_id=netpay_master.payheadmaster_id,
                actual_amount=round(actual_net_pay, 2),    # ✅ fixed
                per_day=0,
                expected_amount=round(expected_net_pay, 2),  # ✅ attendance based
                isadditionordeduction=0
            )

    # Final JSON response
    return JsonResponse({
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "total_days_in_month": total_days_in_month,
        "total_attended_days": total_attended,
        "salary_breakup": salary_breakup,
        "attended_based_salary": round(attended_based_salary, 2),
        "fixed_base_salary": round(fixed_base_salary, 2),
        "net_pay_expected": round(expected_net_pay, 2),
        "net_pay_actual": round(actual_net_pay, 2)
    })




from django.http import JsonResponse
from django.db import transaction
import json

@transaction.atomic
def process_employee_monthly_report(request, employee_code, month, year):
    # Ensure integers
    month = int(month)
    year = int(year)

    # Convert JsonResponse -> Python dict
    attendance_data = json.loads(employee_attendance(request, employee_code, month, year).content)
    leave_data = json.loads(employeeleave_summary(request, employee_code, month, year).content)
    workhours_data = json.loads(employee_workhours(request, employee_code, month, year).content)
    latemark_data = json.loads(employee_late_marks(request, employee_code, month, year).content)
    salary_data = json.loads(employee_salary(request, employee_code, month, year).content)
    att_salary_data = json.loads(employee_attendance_salary(request, employee_code, month, year).content)

    # Save report

    report = EmployeeMonthlyReport.objects.create(
        employee_code=employee_code,
        month=month,
        year=year,

        # Attendance
        approved_attendance=attendance_data.get("approved_attendance", 0),
        holidays_count=attendance_data.get("holidays_count", 0),
        weekly_off_count=attendance_data.get("weekly_off_count", 0),
        total_attended_days=attendance_data.get("total_attended_days", 0),

        # Leave Summary
        total_leaves=leave_data.get("total_leaves", 0),
        pending_leaves=leave_data.get("pending_leaves", 0),
        approved_leaves=leave_data.get("approved_leaves", 0),
        rejected_leaves=leave_data.get("rejected_leaves", 0),

        # Work Hours
        days_in_month=workhours_data.get("days_in_month", 0),
        work_holidays=workhours_data.get("work_holidays", 0),
        work_weekly_offs=workhours_data.get("work_weekly_offs", 0),  # ✅ fixed
        total_working_days=workhours_data.get("total_working_days", 0),
        daily_shift_hours=workhours_data.get("daily_shift_hours", 0),
        expected_hours=workhours_data.get("expected_hours", 0),
        actual_hours=workhours_data.get("actual_hours", 0),
        overtime_hours=workhours_data.get("overtime_hours", 0),

        # Late Marks
        late_marks_days=latemark_data.get("late_marks_days", 0),
        concession_days=latemark_data.get("concession_days", 0),
        deduction_rule=latemark_data.get("deduction_rule", ""),
        deducted_days=latemark_data.get("deducted_days", 0),

        # Salary
        appriasal_code=salary_data.get("appriasal_code", ""),
        monthly_standard_salary=salary_data.get("monthly_standard_salary", 0),
        yearly_package=salary_data.get("yearly_package", 0),
        attended_based_salary=att_salary_data.get("attended_based_salary", 0),
        monthly_deduction=att_salary_data.get("fixed_base_salary", 0),
        net_pay=att_salary_data.get("net_pay", 0),

        # JSON salary breakup
        salary_breakup=salary_data.get("salary_breakup", {}),
    )

    return JsonResponse({
        "message": "Employee monthly report processed and saved successfully",
        "employee_code": employee_code,
        "month": month,
        "year": year,
        "report_id": report.id
    })


from django.shortcuts import render
from django.db import transaction
import datetime, json
from django.http import JsonResponse
from django.db.models import Q
# home/views.py
import datetime
import json
import calendar
from django.shortcuts import render
from .models import Months, Employee, EmployeePayhead, EmployeeSalaryDetailsMonthly
# import your processor if needed
# from .salary_processor import process_employee_monthly_report
def process_employee_salary_page(request):
    # --- months dropdown from DB ---
    months = list(Months.objects.all().order_by("month_id"))

    current_year = datetime.date.today().year
    year_range = [y for y in range(current_year - 5, current_year + 2)]

    # defaults
    selected_month = datetime.date.today().month
    selected_year = current_year

    context = {
        "months": months,
        "year_range": year_range,
        "current_year": current_year,
        "selected_month": selected_month,
        "selected_year": selected_year,
    }

    # Collect distinct employees once
    employees_qs = EmployeePayhead.objects.values_list("employee_code", flat=True).distinct()
    employees = list(employees_qs)

    if request.method == "POST":
        # Process button clicked
        try:
            selected_month = int(request.POST.get("month"))
            selected_year = int(request.POST.get("year"))
        except (TypeError, ValueError):
            context["error"] = "Invalid month or year."
            return render(request, "process_employee_salary.html", context)

        results = []
        for emp in employees:
            # Check if salary data already exists for the selected month/year
            existing_salary_record = EmployeeSalaryDetailsMonthly.objects.filter(
                employee_code=emp, month=selected_month, year=selected_year
            ).first()

            if existing_salary_record:
                # If a salary record already exists, show an error message for that employee
                results.append({
                    "employee_code": emp,
                    "error": f"Salary for {calendar.month_name[selected_month]} {selected_year} has already been processed.",
                })
                continue  # Skip processing for this employee

            # run salary calculation (your existing processor function)
            try:
                emp_result = process_employee_monthly_report(request, emp, selected_month, selected_year)
                emp_report = json.loads(emp_result.content)
            except Exception as e:
                emp_report = {"error": str(e)}

            emp_obj = Employee.objects.filter(employee_code=emp).first()

            # After processing fetch the salary row for that employee & selected month/year
            salary_record = EmployeeSalaryDetailsMonthly.objects.filter(
                employee_code=emp, month=selected_month, year=selected_year
            ).order_by("-created_on", "-year", "-month").first()

            # Resolve month_name using Months table; fallback to calendar
            month_name = ""
            if salary_record and getattr(salary_record, "month", None):
                try:
                    month_val = int(salary_record.month)
                except (TypeError, ValueError):
                    month_val = None

                if month_val:
                    month_obj = Months.objects.filter(month_id=month_val).first()
                    month_name = month_obj.month_name if month_obj and month_obj.month_name else calendar.month_name[month_val]

            results.append({
                "employee_code": emp,
                "employee_firstname": getattr(emp_obj, "employee_firstname", "") if emp_obj else "",
                "employee_lastname": getattr(emp_obj, "employee_lastname", "") if emp_obj else "",
                "report": emp_report,
                "salary_record": salary_record,
                "month_name": month_name,
            })

        context["results"] = results
        context["selected_month"] = selected_month
        context["selected_year"] = selected_year

    else:
        # GET request: show last saved record for each employee
        results = []
        for emp in employees:
            emp_obj = Employee.objects.filter(employee_code=emp).first()

            salary_record = EmployeeSalaryDetailsMonthly.objects.filter(
                employee_code=emp
            ).order_by("-created_on", "-year", "-month").first()

            month_name = ""
            if salary_record and getattr(salary_record, "month", None):
                try:
                    month_val = int(salary_record.month)
                except (TypeError, ValueError):
                    month_val = None

                if month_val:
                    month_obj = Months.objects.filter(month_id=month_val).first()
                    month_name = month_obj.month_name if month_obj and month_obj.month_name else calendar.month_name[month_val]

            if salary_record:
                report_dict = {
                    "net_pay_expected": salary_record.expected_amount,
                    "net_pay_actual": salary_record.actual_amount,
                    "month": salary_record.month,
                    "year": salary_record.year,
                }

                results.append({
                    "employee_code": emp,
                    "employee_firstname": getattr(emp_obj, "employee_firstname", "") if emp_obj else "",
                    "employee_lastname": getattr(emp_obj, "employee_lastname", "") if emp_obj else "",
                    "report": report_dict,
                    "salary_record": salary_record,
                    "month_name": month_name,
                })

        context["results"] = results

    return render(request, "process_employee_salary.html", context)



@csrf_exempt
def process_all_employees(request):
    if request.method == "POST":
        month = request.POST.get("month")
        year = request.POST.get("year")

        if not (month and year):
            return JsonResponse({"error": "Month and Year required"}, status=400)

        employees = EmployeePayhead.objects.values_list("employee_code", flat=True).distinct()

        for emp in employees:
            process_employee_monthly_report(request, emp, month, year)

        salary_details = EmployeeSalaryDetailsMonthly.objects.filter(
            month=month, year=year
        ).values(
            "employee_code", "payheadmaster_id", "actual_amount",
            "per_day", "expected_amount"
        )

        return JsonResponse(list(salary_details), safe=False)

    return JsonResponse({"error": "Invalid request"}, status=405)




from django.shortcuts import render
from .models import EmployeeSalaryDetailsMonthly, EmployeeMonthlyReport, Employee



from django import template

register = template.Library()

# Custom filter to get value from dictionary by key
@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)

from django.shortcuts import render
from .models import EmployeeSalaryDetailsMonthly, EmployeeMonthlyReport, Employee

from django.shortcuts import render
from .models import EmployeeSalaryDetailsMonthly, EmployeeMonthlyReport, Employee

def salary_dashboard(request):
    # Fetching data for the first model
    employee = Employee.objects.all()
    salary_details = EmployeeSalaryDetailsMonthly.objects.all()
    payheads = Payheadmaster.objects.all()
    months = Months.objects.all()
    
    # Fetching data for the second model (EmployeeMonthlyReport)
    monthly_reports = EmployeeMonthlyReport.objects.all()

    # Prepare the employee dictionary mapping employee_code to employee_name
    employee_dict = {emp.employee_code: f"{emp.employee_firstname} {emp.employee_lastname}" for emp in employee}

    # Pass employee_dict, salary_details, and monthly_reports to the template
    return render(request, 'salary_dashboard.html', {
        'employee_dict': employee_dict,
        'salary_details': salary_details,
        'monthly_reports': monthly_reports,
        'employee' : employee,
        'payheads' : payheads,
        'months' : months
    })


def expenses_reimburse_list(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code}")
        except Exception as e:
            messages.error(request, f"API Error: {e}")
        return []
 
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect("/")
 
    expenses_reimburse = fetch_api_data(f"{domain}api/expenses_reimburse/")
    employee = fetch_api_data(f"{domain}api/employee/")
 
    if request.method == "POST" and request.POST.get("submitType") == "Save":
        try:
            date_str = request.POST.get("date")
            date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            date_formatted = date_obj.strftime("%Y-%m-%d")
 
            data = {
                "exp_reimcode": request.POST.get("exp_reimcode", ""),
                "employee_code": request.POST.get("employee_code", ""),
                "exp_type": request.POST.get("exp_type", ""),
                "reimburse_required": request.POST.get("reimburse_required", ""),
                "amount": int(request.POST.get("amount", 0) or 0),
                "date": date_formatted,
                "paid_to_emp": request.POST.get("paid_to_emp", ""),
                "claim_approved": request.POST.get("claim_approved", ""),
                "created_by": request.session.get("UserId", "system"),
                "updated_by": request.session.get("UserId", "system"),
                "created_on": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "updated_on": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
 
            response = requests.post(
                f"{domain}api/expenses_reimburse/create/",
                json=data,
                headers={"Content-Type": "application/json"}
            )
 
            if response.status_code in [200, 201]:
                messages.success(request, "✅ Expenses Reimburse added successfully.")
                return redirect("expenses_reimburse_list")
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
 
        except Exception as e:
            messages.error(request, f"Processing Error: {e}")
 
    return render(request, "Admin/expensesReimburse.html", {
        "expenses_reimburse": expenses_reimburse,
        "employee": employee,
    })
 
 
from django.urls import reverse
 
def expenses_reimburse_delete(request, sr_no):
    try:
        domain = get_domain()
    except Exception as e:
        messages.error(request, f"Domain Error: {e}")
        return redirect(reverse("expenses_reimburse_list"))  
 
    api_url = f"{domain}api/expenses_reimburse/delete/{sr_no}/"
    response = requests.delete(api_url)
 
    if response.status_code in [200, 204]:
        messages.success(request, "✅ Expense Reimburse deleted successfully.")
    else:
        try:
            error_message = response.json().get("error", "Unknown error.")
        except ValueError:
            error_message = response.text or "Unknown error occurred."
        messages.error(request, f"❌ Error occurred while deleting: {error_message}")
 
    return redirect(reverse("expenses_reimburse"))




def generate_exp_reimcode():
    """Generate unique exp_reimcode like Expen001, Expen002..."""
    last_code = ExpensesReimburse.objects.aggregate(Max("exp_reimcode"))["exp_reimcode__max"]
    if last_code and last_code.startswith("Expen"):
        last_num = int(last_code.replace("Expen", ""))
        new_num = last_num + 1
    else:
        new_num = 1
    return f"Expen{new_num:03d}"


def expenses_reimburse_view(request):
    def fetch_api_data(url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                messages.error(request, f"API Error: {response.status_code} - {response.text}")
        except Exception as e:
            messages.error(request, f"API Exception: {e}")
        return []


    employee_code = request.session.get("EmployeeCode")
    user_id = request.session.get("UserId")

    if not employee_code or not user_id:
        return redirect("login")  
    
    expenses = fetch_api_data(f"{domain}api/expenses/")

    if request.method == "POST":
        exp_type = request.POST.get("exp_type")
        amount = request.POST.get("amount")
        date = request.POST.get("date")

        exp_reimcode = generate_exp_reimcode()

        # Save Expenses Reimburse entry
        exp_reim = ExpensesReimburse.objects.create(
            exp_reimcode=exp_reimcode,
            employee_code=employee_code,
            exp_type=exp_type,
            reimburse_required="Yes",   
            amount=amount,
            date=datetime.datetime.strptime(date, "%Y-%m-%d").date(),
            approver=None,
            claim_approved="Pending",   
            created_on=timezone.now(),
            created_by=user_id
        )

        # Save uploaded bills
        bills = request.FILES.getlist("bills[]")
        for bill in bills:
            ExpensesBills.objects.create(
                expense_code=exp_reim.exp_reimcode,
                bill=bill.read(),  # store as BLOB
                created_on=timezone.now(),
                created_by=user_id
            )

        return redirect("expenses_reimburse")  # refresh page after save

    # Show only reimbursements of logged-in employee
    expenses_reimburse = ExpensesReimburse.objects.filter(employee_code=employee_code).order_by("-date")

    return render(request, "Admin/expensesReimburse.html", {
        "expenses_reimburse": expenses_reimburse,
        "expenses": expenses
    })

import base64

def expenses_reimburse_edit(request, sr_no):
    selectedExpenseReimburse = get_object_or_404(ExpensesReimburse, sr_no=sr_no)
    expenses = ExpensesMaster.objects.all()
   
    user_id = request.session.get("UserId")
    # Fetch existing bills for this reimburse
    bills = ExpensesBills.objects.filter(expense_code=selectedExpenseReimburse.exp_reimcode)

    if request.method == "POST":
        exp_type = request.POST.get("exp_type")
        amount = request.POST.get("amount")
        date = request.POST.get("date")
        claim_approved = request.POST.get("claim_approved")

        # Update reimburse record
        selectedExpenseReimburse.exp_type = exp_type
        selectedExpenseReimburse.amount = amount
        selectedExpenseReimburse.date = date
        selectedExpenseReimburse.save()

        # Save new bills if uploaded
        uploaded_bills = request.FILES.getlist("bills[]")
        for file in uploaded_bills:
            bill_data = file.read()
            ExpensesBills.objects.create(
                expense_code=selectedExpenseReimburse.exp_reimcode,
                bill=bill_data,
                created_on=now(),
                created_by=user_id,
            )

        messages.success(request, "Expense Reimburse updated successfully ✅")
        return redirect("expensesReimburse_edit", sr_no=sr_no)

    # Convert existing bills to base64 for preview
    bill_previews = []
    for b in bills:
        if b.bill:
            # Detect if file is image or PDF
            if b.bill[:4] == b'%PDF':
                bill_previews.append({
                    "id": b.id,
                    "is_pdf": True,
                    "src": f"data:application/pdf;base64,{base64.b64encode(b.bill).decode('utf-8')}",
                })
            else:
                bill_previews.append({
                    "id": b.id,
                    "is_pdf": False,
                    "src": f"data:image/png;base64,{base64.b64encode(b.bill).decode('utf-8')}",
                })

    context = {
        "selectedExpenseReimburse": selectedExpenseReimburse,
        "expenses": expenses,
        "bill_previews": bill_previews,
    }
    return render(request, "Admin/expensesReimburse_edit.html", context)


from collections import defaultdict
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse, Http404


def expenses_reimburse_list(request):
    reimbursements = list(
        ExpensesReimburse.objects.all().values(
            "exp_reimcode", "employee_code", "exp_type", "reimburse_required",
            "amount", "date", "approver", "claim_approved"
        )
    )

    expenses = ExpensesMaster.objects.all()

    # Map employee names
    employee_map = {
        emp.employee_code: f"{emp.employee_firstname} {emp.employee_lastname}"
        for emp in Employee.objects.all()
    }

    # ❗ Map by `expenses_master_id` as STRING for matching with `exp_type`
    expense_map = {
        str(exp.expenses_master_id): exp.expenses_name
        for exp in expenses
    }

    # Map bills
    bills_map = defaultdict(list)
    for b in ExpensesBills.objects.all().values("id", "expense_code"):
        bills_map[b["expense_code"]].append(b["id"])

    # Attach employee name, expense name, and bill count
    for r in reimbursements:
        r["employee_firstname"] = employee_map.get(r["employee_code"], "Unknown")
        r["expense_name"] = expense_map.get(str(r["exp_type"]), "Unknown")  # match string to string
        r["bill_count"] = len(bills_map.get(r["exp_reimcode"], []))

    return render(
        request,
        "Admin/expenses_reimburse_list.html",
        {
            "reimbursements": reimbursements,
            "bills_map": dict(bills_map),
        },
    )


def expenses_reimburse_bulk_action(request):
    if request.method == "POST":
        expense_id = request.POST.get("expense_id")
        status = request.POST.get("status")  # "Approved" or "Rejected"

        if not expense_id or not status:
            return JsonResponse({"error": "Missing expense_id or status"}, status=400)

        # Get logged-in user employee_code
        approver_code = request.session.get("EmployeeCode")

        # Update single expense
        ExpensesReimburse.objects.filter(exp_reimcode=expense_id).update(
            claim_approved=status,
            approver=approver_code
        )

        return JsonResponse({"success": True, "status": status})

    return JsonResponse({"error": "Invalid request"}, status=405)


# Serve bill image
def bill_preview(request, pk):
    try:
        bill = ExpensesBills.objects.get(id=pk)
        if bill.bill:
            return HttpResponse(bill.bill, content_type="image/jpeg")
        else:
            raise Http404("Bill not found")
    except ExpensesBills.DoesNotExist:
        raise Http404("Bill not found")



def expense_master(request):
    domain = get_domain()
    expenses = requests.get(f"{domain}api/expenses/").json()

    if request.method == "POST" and request.POST.get("submitType") == "Save":
        data = {"expenses_name": request.POST.get("expenses_name", "")}
        requests.post(f"{domain}api/expenses/create/", json=data)
        messages.success(request, "Expense added successfully!")
        return redirect("/expenses-master/")

    return render(request, "Admin/expenses_master.html", {"expenses": expenses})


def expense_master_edit(request, id):
    domain = get_domain()
    expense = ExpensesMaster.objects.get(id=id)

    if request.method == "POST":
        data = {"expenses_name": request.POST.get("expenses_name", "")}
        requests.put(f"{domain}api/expenses/edit/{id}/", json=data)
        messages.success(request, "Expense updated successfully!")
        return redirect("/expenses-master/")

    return render(request, "Admin/expense_master_edit.html", {"expense": expense})


def expense_master_delete(request, id):
    domain = get_domain()
    requests.delete(f"{domain}api/expenses/delete/{id}/")
    messages.success(request, "Expense deleted successfully!")
    return redirect("/expenses-master/")

from django.contrib.auth.decorators import login_required

@login_required
def send_wish(request, employee_code):
    # Get the logged-in employee details
    from_emp = request.session.get('EmployeeCode')  # Logged-in employee code
    created_by = request.user.id  # Created by logged-in user

    try:
        # Fetch the employee's first name from the Employee model
        employee = Employee.objects.get(employee_code=employee_code)
    except Employee.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Employee not found.'})

    # Create the message
    message = f"🎉 Happy Birthday, {employee.employee_firstname}! 🎂\n\nWishing you a day filled with love, laughter, and happiness. May this year bring you success, growth, and all the joy you deserve. Enjoy your special day to the fullest! 🎉🎈"

    # Create a new notification entry in the database
    notification = Notifications(
        employee_code=employee_code,
        from_emp=from_emp,
        message=message,
        notification_date=date.today(),
        created_by=created_by
    )
    notification.save()

    return redirect('home_dashboard') 





