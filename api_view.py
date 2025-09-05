from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from main.models import *
from main.serializers import *
from rest_framework.exceptions import NotFound
from rest_framework import status 
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth.hashers import make_password
from django.shortcuts import get_object_or_404
from .models import Users, Candidate, Contact, Usertype

# @api_view(['POST'])
# def register_user_api(request):
#     data = request.data

#     first_name = data.get('first_name')
#     middle_name = data.get('middle_name')
#     last_name = data.get('last_name')
#     email = data.get('email')
#     mobile_no = data.get('mobileNo')
#     highest_qualification = data.get('highest_qualification')
#     specialization = data.get('specialization')
#     current_position = data.get('current_position')
#     work_experience = data.get('work_experience')
#     username = data.get('username')
#     password = data.get('password')
#     encrypted_password = make_password(password)

#     superuser = 1
#     user_status = 0

#     if Users.objects.filter(username=username).exists():
#         return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

#     if Users.objects.filter(email=email).exists():
#         return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

#     if Contact.objects.filter(mobile_no=mobile_no).exists():
#         return Response({'error': 'Mobile no already exists'}, status=status.HTTP_400_BAD_REQUEST)

#     try:
#         usertype = Usertype.objects.get(usertype_name="Candidate")
#     except Usertype.DoesNotExist:
#         return Response({'error': 'Usertype "Candidate" does not exist.'}, status=status.HTTP_400_BAD_REQUEST)

#     # Save in default DB
#     candidate = Candidate.objects.create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         highest_qualification=highest_qualification,
#         specialization=specialization,
#         current_position=current_position,
#         work_experience=work_experience,
#     )
#     candidate.candidate_id = candidate.id
#     candidate.save()

#     user = Users.objects.create(
#         username=username,
#         email=email,
#         password=encrypted_password,
#         candidate_id=candidate.id,
#         superuser=superuser,
#         status=user_status,
#         usertype_id=usertype.usertype_id,
#     )
#     user.user_id = user.id
#     user.save()

#     contact = Contact.objects.create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         email=email,
#         mobile_no=mobile_no,
#         user_id=user.id,
#     )
#     contact.contact_id = contact.id
#     contact.save()

#     candidate.user_id = user.user_id
#     candidate.contact_id = contact.contact_id
#     candidate.save()

#     # ✅ Save the same data in second DB
#     Candidate.objects.using('second_db').create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         highest_qualification=highest_qualification,
#         specialization=specialization,
#         current_position=current_position,
#         work_experience=work_experience,
#     )

#     Users.objects.using('second_db').create(
#         username=username,
#         email=email,
#         password=encrypted_password,
#         superuser=superuser,
#         status=user_status,
#         usertype_id=usertype.usertype_id,
#     )

#     Contact.objects.using('second_db').create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         email=email,
#         mobile_no=mobile_no,
#     )

#     return Response({'message': 'User registered successfully in both databases'}, status=status.HTTP_201_CREATED)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import make_password
from .models import Users, Candidate, Contact, Usertype


@api_view(['POST'])
def register_user_api(request):
    data = request.data

    # Extract fields
    first_name = data.get('first_name')
    middle_name = data.get('middle_name')
    last_name = data.get('last_name')
    email = data.get('email')
    mobile_no = data.get('mobileNo')
    highest_qualification = data.get('highest_qualification')
    specialization = data.get('specialization')
    current_position = data.get('current_position')
    work_experience = data.get('work_experience')
    username = data.get('username')
    password = data.get('password')
    domain = data.get('domain')
    encrypted_password = make_password(password)

    superuser = 1
    user_status = 0

    # Uniqueness checks in default DB
    if Users.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

    if Users.objects.filter(email=email).exists():
        return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

    if Contact.objects.filter(mobile_no=mobile_no).exists():
        return Response({'error': 'Mobile no already exists'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        usertype = Usertype.objects.get(usertype_name="Candidate")
    except Usertype.DoesNotExist:
        return Response({'error': 'Usertype "Candidate" does not exist.'}, status=status.HTTP_400_BAD_REQUEST)

    # Create in default DB
    candidate = Candidate.objects.create(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        highest_qualification=highest_qualification,
        specialization=specialization,
        current_position=current_position,
        work_experience=work_experience,
    )
    candidate.candidate_id = candidate.id
    candidate.save()

    user = Users.objects.create(
        username=username,
        email=email,
        password=encrypted_password,
        candidate_id=candidate.id,
        superuser=superuser,
        domain=domain,
        mobile_no = data.get('mobileNo'),
        status=user_status,
        usertype_id=usertype.usertype_id,
    )
    user.user_id = user.id
    user.save()

    contact = Contact.objects.create(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        email=email,
        mobile_no=mobile_no,
        user_id=user.id,
    )
    contact.contact_id = contact.id
    contact.save()

    candidate.user_id = user.user_id
    candidate.contact_id = contact.contact_id
    candidate.save()

    try:
        candidate2 = Candidate.objects.using('second_db').create(
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            highest_qualification=highest_qualification,
            specialization=specialization,
            current_position=current_position,
            work_experience=work_experience,
        )
        candidate2.candidate_id = candidate2.id
        candidate2.save(using='second_db')

        user2 = Users.objects.using('second_db').create(
            username=username,
            email=email,
            password=encrypted_password,
            candidate_id=candidate.id,
            superuser=superuser,
            domain=domain,
            mobile_no = data.get('mobileNo'),
            status=user_status,
            usertype_id=usertype.usertype_id,
        )
        user2.user_id = user2.id
        user2.save(using='second_db')

        contact2 = Contact.objects.using('second_db').create(
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            email=email,
            mobile_no=mobile_no,
            user_id=user2.id,
        )
        contact2.contact_id = contact2.id
        contact2.save(using='second_db')

        candidate2.user_id = user2.user_id
        candidate2.contact_id = contact2.contact_id
        candidate2.save(using='second_db')

    except Exception as e:
        return Response({'error': f'Failed to save to second DB: {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return Response({'message': 'User registered successfully in both databases'}, status=status.HTTP_201_CREATED)



from django.shortcuts import get_object_or_404
from django.contrib.auth.hashers import check_password
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import json
from datetime import datetime, date


@api_view(['POST'])
def login_user_api(request):
    import json
    from django.http import JsonResponse

    print("Raw Body:", request.body)  
    if not request.body:
        return Response({"error": "Empty request body"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        data = json.loads(request.body.decode('utf-8'))  
    except json.JSONDecodeError:
        return Response({"error": "Invalid JSON format"}, status=status.HTTP_400_BAD_REQUEST)

    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return Response({"error": "Username and Password are required"}, status=status.HTTP_400_BAD_REQUEST)

    user = Users.objects.filter(username=username).first()
    if not user:
        return Response({'error': 'User not found'}, status=status.HTTP_400_BAD_REQUEST)

    if not check_password(password, user.password):
        print("password", password)
        return Response({'error': "Password doesn't match"}, status=status.HTTP_400_BAD_REQUEST)

    userType = get_object_or_404(Usertype, usertype_id=user.usertype_id).usertype_name

    if userType == "Candidate":
        candidate = Candidate.objects.filter(id=user.candidate_id).first()
        print("candidate_id", candidate)
        contact = get_object_or_404(Contact, contact_id=candidate.contact_id)

        response_data = {
            'UserType': user.usertype_id,
            'Username': username,
            'CandidateId': candidate.candidate_id,
            'Name': f"{candidate.first_name} {candidate.last_name}",
            'FullName': f"{candidate.first_name} {candidate.middle_name or ''} {candidate.last_name}".strip(),
            'Email': contact.email,
            'UserId': user.user_id,
            'MobileNo': contact.mobile_no,
            'CompanyCode': user.company_code,
        }
    else:
        print(f"🔍 Debug: user.employee_code = {user.employee_code}")

        employee = Employee.objects.filter(employee_code=user.employee_code).first()
        if not employee:
            return Response({'error': "No employee found for this user"}, status=status.HTTP_404_NOT_FOUND)

        master = Master.objects.filter(user_id=user.user_id).first()
        domain = master.domain if master else None

        response_data = {
            'UserType': userType,
            'Username': username,
            'Name': f"{employee.employee_firstname} {employee.employee_lastname}",
            'FullName': f"{employee.employee_firstname} {employee.employee_middlename or ''} {employee.employee_lastname}".strip(),
            'UserId': user.user_id,
            'EmployeeCode': employee.employee_code,
            'CompanyCode': employee.company_code,
            'Domain': domain
        }

    user.lastvisiton = datetime.now()
    user.save()

    return Response({'message': 'Successfully Logged in', 'data': response_data}, status=status.HTTP_200_OK)


            
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import base64

import base64
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def get_all_attendance(request):

    try:
        attendance_records = AttendanceDaily.objects.all().order_by('-attendance_date')

        if not attendance_records.exists():
            return Response({"message": "No attendance records found."}, status=status.HTTP_404_NOT_FOUND)

        attendance_data = []

        for attendance in attendance_records:
            photo_record = AttendancePhotos.objects.filter(
                employee_code=attendance.employee_code,
                date=attendance.attendance_date  
            ).first()

            photo_base64 = None
            if photo_record and photo_record.photo:
                photo_base64 = base64.b64encode(photo_record.photo).decode('utf-8')

            attendance_data.append({
                "employee_code": attendance.employee_code,
                "date": attendance.attendance_date.strftime('%Y-%m-%d'),
                "in_time": attendance.check_in_time.strftime('%H:%M:%S') if attendance.check_in_time else None,
                "out_time": attendance.check_out_time.strftime('%H:%M:%S') if attendance.check_out_time else None,
                "photo": photo_base64,
                "address": photo_record.address if photo_record else None
            })

        return Response(attendance_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



@api_view(['GET'])
def get_dailyattendance_by_employee(request, employee_code):
    """Fetch attendance details (date, in_time, out_time) along with photos by employee_code"""
    try:
        # Fetch attendance records for the given employee_code
        attendance_records = AttendanceDaily.objects.filter(employee_code=employee_code)

        if not attendance_records.exists():
            return Response({"message": "No records found for this employee."}, status=status.HTTP_404_NOT_FOUND)

        # Fetch corresponding AttendancePhotos for each attendance record
        attendance_data = []
        for attendance in attendance_records:
            photo_record = AttendancePhotos.objects.filter(employee_code=employee_code).first()
            
            # Convert photo binary data to Base64 for JSON response
            photo_base64 = None
            if photo_record and photo_record.photo:
                photo_base64 = base64.b64encode(photo_record.photo).decode('utf-8')

            attendance_data.append({
                "attendance_id": attendance.attendance_id,
                "date": attendance.date,  
                "work_hours": attendance.work_hours,
                "in_time": attendance.in_time,  
                "out_time": attendance.out_time,  
                "address": photo_record.address if photo_record else None,
                "department": attendance.department_code,
                "company": attendance.company_code
            })

        return Response(attendance_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)





from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from .serializers import AttendanceDailySerializer

@api_view(['POST'])
@transaction.atomic  
def create_attendance(request):
    """Create a new attendance record with auto department & shift assignment"""
    serializer = AttendanceDailySerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()  
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




@api_view(['DELETE'])
def delete_attendance(request, attendance_id):
    """Delete an attendance record"""
    try:
        attendance = AttendanceDaily.objects.get(attendance_id=attendance_id)
        attendance.delete()
        return Response({"message": "Attendance record deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    except AttendanceDaily.DoesNotExist:
        return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)



from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils.timezone import now
from django.contrib.auth.hashers import make_password
from rest_framework import status
import json
from .models import Users

from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils.timezone import now
from django.contrib.auth.hashers import make_password
from rest_framework import status
import json
from .models import Users


@api_view(['POST'])
def change_password_api(request):
    print("Raw Body:", request.body)
    
    if not request.body:
        return Response({"error": "Empty request body"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return Response({"error": "Invalid JSON format"}, status=status.HTTP_400_BAD_REQUEST)

    mobile_no = data.get('mobile_no')
    new_password = data.get('new_password')
    confirm_password = data.get('confirm_password')

    if not mobile_no or not new_password or not confirm_password:
        return Response({"error": "Mobile number, New Password, and Confirm Password are required"}, status=status.HTTP_400_BAD_REQUEST)

    if new_password != confirm_password:
        return Response({"error": "New Password and Confirm Password do not match"}, status=status.HTTP_400_BAD_REQUEST)

    user = Users.objects.filter(mobile_no=mobile_no).first()
    if not user:
        return Response({'error': 'User not found'}, status=status.HTTP_400_BAD_REQUEST)

    # ✅ Update user's password
    user.password = make_password(new_password)
    user.password_changed_at = now()  # Optional, but recommended
    user.first_login = "false"  # ✅ For CharField
    # If using BooleanField: user.first_login = False
    user.save()

    return Response({'message': 'Password changed successfully. Please log in again.'}, status=status.HTTP_200_OK)


from django.db import DatabaseError
    
from django.contrib.auth.hashers import make_password
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
import json
from .models import Users, Contact, Candidate

@api_view(['POST'])
def reset_password_via_mobile(request):
    print("Raw Body:", request.body)

    if not request.body:
        return Response({"error": "Empty request body"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return Response({"error": "Invalid JSON format"}, status=status.HTTP_400_BAD_REQUEST)

    mobile_no = data.get('mobile_no')
    new_password = data.get('new_password')
    confirm_password = data.get('confirm_password')

    if not mobile_no:
        return Response({"error": "Mobile No is required"}, status=status.HTTP_400_BAD_REQUEST)


    contact = Contact.objects.filter(mobile_no=mobile_no).first()
    if not contact:
        return Response({'error': 'Mobile number not found'}, status=status.HTTP_400_BAD_REQUEST)

    print(f"🟢 Found Contact: ID={contact.contact_id}, User ID={contact.user_id}")  


    if not contact.user_id:
        return Response({'error': 'No user is linked to this mobile number'}, status=status.HTTP_400_BAD_REQUEST)


    user = Users.objects.filter(user_id=int(contact.user_id)).first()

    if not user:
        return Response({'error': f'No user found for this mobile number, user_id={contact.user_id}'}, status=status.HTTP_400_BAD_REQUEST)

    print(f"🟢 Found User: ID={user.user_id}, Username={user.username}") 


    if new_password and confirm_password:
        if new_password != confirm_password:
            return Response({"error": "New Password and Confirm Password do not match"}, status=status.HTTP_400_BAD_REQUEST)

        user.password = make_password(new_password)
        user.save()
        return Response({
            'message': 'Password changed successfully',
            'mobile_no': mobile_no
        }, status=status.HTTP_200_OK)

    return Response({'message': 'Mobile number verified. Proceed to change password.'}, status=status.HTTP_200_OK)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Employee, Designation, Department

@api_view(['GET'])
def get_employee_profile(request, employee_code):
    """Fetch and return employee profile details"""
    try:

        employee = Employee.objects.filter(employee_code=employee_code).first()
        if not employee:
            return Response({"message": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)


        full_name = f"{employee.employee_firstname or ''} {employee.employee_middlename or ''} {employee.employee_lastname or ''}".strip()


        designation_name = "Not Assigned"
        if employee.designation_id:
            designation = Designation.objects.filter(designation_id=employee.designation_id).first()
            if designation:
                designation_name = designation.designation_name


        department_name = "Not Assigned"
        if employee.department_code:
            department = Department.objects.filter(department_code=employee.department_code).first()
            if department:
                department_name = department.department_name


        response_data = {
            "name": full_name,
            "designation_name": designation_name,
            "department_name": department_name,
            "employee_joiningdate": employee.employee_joiningdate,
            "employee_totalexperiance": employee.employee_totalexperiance,
            "employee_qualification": employee.employee_qualification,
            "employee_email": employee.employee_email
        }

        return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from .models import AttenadanceWeekly

class AttendanceApprovaldetailsAPI(APIView):
    def get(self, request):
        """Fetch all attendance records with pagination."""
        weekly_attendance = AttenadanceWeekly.objects.all().order_by('-createdon')

        # Pagination - Show 100 records per page
        paginator = Paginator(weekly_attendance, 100)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        data = [
            {
                "attendance_id": att.attendance_id,
                "employee_code": att.employee_code,
                "company_code": att.company_code,
                "present": att.present,
                "weekoff": att.weekoff,
                "company_holiday": att.company_holiday,
                "day_name": att.day_name,
                "attendance_date": att.attendance_date,
                "work_hours": att.work_hours,
                "actual_hours": att.actual_hours,
                "intime": att.intime,
                "outtime": att.outtime,
                "actual_intime": att.actual_intime,
                "actual_outtime": att.actual_outtime,
                "approver": att.approver,
                "status": att.status,
                "created_on": att.createdon
            }
            for att in page_obj
        ]

        return Response({
            "message": "Attendance records fetched successfully.",
            "attendance_records": data,
            "pagination": {
                "current_page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_entries": paginator.count
            }
        }, status=status.HTTP_200_OK)

    def post(self, request, attendance_id=None):
        """Admin approves or rejects attendance for a specific employee."""
        data = request.data
        employee_code = data.get("employee_code")
        admin_action = data.get("admin_action", "").strip().lower()
        user_type = request.session.get("UserType")
        admin_id = request.session.get("UserId")

        # Ensure only Admin can approve/reject attendance records
        if user_type not in ["Admin", "admin"]:
            return Response({"message": "Unauthorized: Only admins can approve or reject attendance.", "status": "error"}, status=status.HTTP_403_FORBIDDEN)

        if not employee_code:
            return Response({"message": "Missing 'employee_code'.", "status": "error"}, status=status.HTTP_400_BAD_REQUEST)

        if admin_action not in ["approve", "reject"]:
            return Response({"message": "Invalid input. Admin must type 'approve' or 'reject'.", "status": "error"}, status=status.HTTP_400_BAD_REQUEST)

        # Retrieve attendance record based on ID (if provided) or employee_code
        filter_kwargs = {"attendance_id": attendance_id} if attendance_id else {"employee_code": employee_code}
        attendance = get_object_or_404(AttenadanceWeekly, **filter_kwargs)

        # Update status based on admin action
        new_status = "Approved" if admin_action == "approve" else "Rejected"
        attendance.status = new_status
        attendance.updatedby = request.session.get('UserId')
        attendance.save()

        updated_data = {
            "attendance_id": attendance.attendance_id,
            "employee_code": attendance.employee_code,
            "company_code": attendance.company_code,
            "present": attendance.present,
            "weekoff": attendance.weekoff,
            "company_holiday": attendance.company_holiday,
            "day_name": attendance.day_name,
            "attendance_date": attendance.attendance_date,
            "work_hours": attendance.work_hours,
            "actual_hours": attendance.actual_hours,
            "intime": attendance.intime,
            "outtime": attendance.outtime,
            "actual_intime": attendance.actual_intime,
            "actual_outtime": attendance.actual_outtime,
            "approver": attendance.approver,
            "status": attendance.status,
            "updated_by": admin_id,
            "created_on": attendance.createdon
        }

        return Response({
            "message": f"Admin (User ID: {admin_id}) updated attendance for Employee {employee_code} with '{admin_action}'.",
            "updated_record": updated_data,
            "status": "success"
        }, status=status.HTTP_200_OK)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from main.models import AttenadanceWeekly  # Assuming you have an Attendance model
from main.serializers import AttendanceSerializer  # Assuming you have a serializer for Attendance

class AttendanceApprovalAPI(APIView):
    def get(self, request, attendance_id, *args, **kwargs):
        """
        Fetch attendance details by attendance_id.
        """
        attendance = get_object_or_404(AttenadanceWeekly, id=attendance_id)
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, attendance_id, *args, **kwargs):
        """
        Update approval status of attendance.
        """
        attendance = get_object_or_404(AttenadanceWeekly, id=attendance_id)
        data = request.data  # Get request body data
        serializer = AttendanceSerializer(attendance, data=data, partial=True)
        
        if serializer.is_valid():
            serializer.save(updatedby = request.session.get('UserId'))
            return Response({"message": "Attendance updated successfully"}, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, attendance_id, *args, **kwargs):
        """
        Delete an attendance record.
        """
        attendance = get_object_or_404(AttenadanceWeekly, id=attendance_id)
        attendance.delete()
        return Response({"message": "Attendance record deleted"}, status=status.HTTP_204_NO_CONTENT)


class LeavecategoryAPI(APIView):
    def get(self, request, leavecategory_id=None):
        if leavecategory_id:
            leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
            serializer = LeavecategorySerializer(leavecategory)
            return Response(serializer.data, status=status.HTTP_200_OK)

        leavecategories = Leavecategory.objects.all().order_by('-createdon')
        paginator = Paginator(leavecategories, 10)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        serializer = LeavecategorySerializer(page_obj, many=True)
        return Response({
            "leavecategories": serializer.data,
            "pagination": {
                "current_page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_entries": paginator.count
            }
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = LeavecategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category added successfully", "leavecategory": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category updated successfully", "leavecategory": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        leavecategory.delete()
        return Response({"message": "Leave Category deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

class GetLeavecategoryAPI(APIView):
    def get(self, request):
        leavecategories = Leavecategory.objects.all().order_by('-createdon')
        paginator = Paginator(leavecategories, 10)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        serializer = LeavecategorySerializer(page_obj, many=True)
        return Response({
            "leavecategories": serializer.data,
            "pagination": {
                "current_page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_entries": paginator.count
            }
        }, status=status.HTTP_200_OK)

class AddLeavecategoryAPI(APIView):
    def post(self, request):
        serializer = LeavecategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category added successfully", "leavecategory": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EditLeavecategoryAPI(APIView):
    def get(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory)
        return Response({"leavecategory": serializer.data}, status=status.HTTP_200_OK)

    def put(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category updated successfully", "leavecategory": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteLeavecategoryAPI(APIView):
    def get(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory)
        return Response({"leavecategory": serializer.data}, status=status.HTTP_200_OK)
    
    def delete(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        leavecategory.delete()
        return Response({"message": "Leave Category deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Leaveapplication, Leavecategory, Leavedetails, Employee

class LeaveApplicationListAPI(APIView):
    def get(self, request):
        leave_applications = Leaveapplication.objects.all()
        print(f"Total Leave Applications: {leave_applications.count()}")  # Debugging

        response_data = []

        for application in leave_applications:
            print(f"Processing Leave Application ID: {application.leaveapplication_id}")

            # Fetch related leave category
            leave_category = Leavecategory.objects.filter(leavecategory_id=application.leavecategory_id).first()
            leave_details = Leavedetails.objects.filter(leavedetails_id=application.leavedetails_id).first()
            employee = Employee.objects.filter(employee_code=application.employee_code).first()

            if not leave_category or not leave_details or not employee:
                print(f"Skipping application {application.leaveapplication_id} due to missing data")
                continue  # Skip incomplete records

            employee_name = f"{employee.employee_firstname} {employee.employee_middlename} {employee.employee_lastname}".strip()

            response_data.append({
                "leaveapplication_id": application.leaveapplication_id,
                "name": employee_name,  # Combined Employee Name
                "employee_code": employee.employee_code,
                "leavecategory": {
                    "leavecategory_id": leave_category.leavecategory_id,
                    "leavecategory_name": leave_category.leavecategory_name
                },
                "fromdate": application.fromdate,
                "todate": application.todate,
                "financialyear_id": application.financialyear_id,
                "reason": application.reason,
                "status": application.status,
                "approver": application.approver,
                "company_code": application.company_code,
                "leavedetails": {
                    "leavedetails_id": leave_details.leavedetails_id,
                    "count": leave_details.count
                }
            })

        return Response(
            {"message": "Leave applications retrieved successfully", "leave_applications": response_data}, 
            status=status.HTTP_200_OK
        )


    from django.core.exceptions import ObjectDoesNotExist

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from django.shortcuts import get_object_or_404
from django.core.exceptions import ObjectDoesNotExist
from .models import Employee, Leavecategory, Leaveapplication, EmployeeRmDetails
from .serializers import LeaveApplicationSerializer, LeavedetailsSerializer


class LeaveApplicationCreateAPI(APIView):
    def post(self, request):
        try:
            # ✅ Get JSON data
            data = request.data
            submit_type = data.get("submitType")

            # ✅ Extract company_code, employee_code, and user_id from JSON input
            employee_code = data.get("employeeCode")
            company_code = data.get("companyCode")
            user_id = data.get("createdby")
            duration = data.get("duration")

            # ✅ Validate required fields
            if not employee_code or not company_code or not user_id:
                return Response({"error": "Missing company_code, employee_code, or user_id"}, status=status.HTTP_400_BAD_REQUEST)

            if submit_type not in ["Save", "Update", "getToDelete"]:
                return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

            # ✅ Get Employee and Approver
            employee = get_object_or_404(Employee, employee_code=employee_code)

            try:
                approvered = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
            except EmployeeRmDetails.DoesNotExist:
                return Response({"error": "Approver not found for the employee"}, status=status.HTTP_404_NOT_FOUND)

            # ✅ Extract and validate datetime fields
            from_date_str = data.get("fromDate")
            to_date_str = data.get("toDate")
            approver = data.get("approver")

            if not from_date_str or not to_date_str:
                return Response({"error": "Missing fromDate or toDate"}, status=status.HTTP_400_BAD_REQUEST)

            # ✅ Handle date parsing
            try:
                if " " in from_date_str:
                    from_date_obj = datetime.strptime(from_date_str, "%Y-%m-%d %H:%M:%S").date()
                    to_date_obj = datetime.strptime(to_date_str, "%Y-%m-%d %H:%M:%S").date()
                else:
                    from_date_obj = datetime.strptime(from_date_str, "%Y-%m-%d").date()
                    to_date_obj = datetime.strptime(to_date_str, "%Y-%m-%d").date()
            except ValueError:
                return Response(
                    {"error": "Invalid datetime format. Use YYYY-MM-DD or YYYY-MM-DD HH:MM:SS"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # ✅ Calculate leave count
            count = (to_date_obj - from_date_obj).days + 1
            if count < 1:
                return Response({"error": "Invalid date range"}, status=status.HTTP_400_BAD_REQUEST)

            # ✅ Validate Leave Category
            leavecategory_id = data.get("leavecategoryId")

            if not leavecategory_id:
                return Response({"error": "Missing leavecategory_id"}, status=status.HTTP_400_BAD_REQUEST)

            try:
                leave_category = Leavecategory.objects.get(id=leavecategory_id)
            except ObjectDoesNotExist:
                return Response({"error": "Invalid leavecategory_id. No matching category found."},
                                status=status.HTTP_400_BAD_REQUEST)

            # ==================== Handle Save Operation ====================
            if submit_type == "Save":
                # ✅ Check for existing overlapping leave
                existing_leave = Leaveapplication.objects.filter(
                    employee_code=employee_code,
                    fromdate__lte=to_date_obj,
                    todate__gte=from_date_obj
                ).exists()

                if existing_leave:
                    return Response({
                        "error": "A leave application already exists for the selected date range."
                    }, status=status.HTTP_400_BAD_REQUEST)

                # ✅ Create `Leavedetails`
                designation_id = employee.designation_id
                leave_details_data = {
                    "leavecategory_id": leavecategory_id,
                    "designation_id": designation_id,
                    "count": count,
                    "financialyear_id": data.get("financialyear_id"),
                    "company_code": company_code,
                    "createdby": user_id,
                    "duration":duration
                }

                leave_details_serializer = LeavedetailsSerializer(data=leave_details_data)

                if leave_details_serializer.is_valid():
                    leave_details = leave_details_serializer.save()
                else:
                    return Response(leave_details_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

                # ✅ Create `Leaveapplication`
                leave_application_data = {
                    "leavecategory_id": leavecategory_id,
                    "fromdate": from_date_obj,
                    "todate": to_date_obj,
                    "employee_code": employee_code,
                    "duration": duration,
                    "employee_code": employee_code,
                    "financialyear_id": data.get("financialyear_id"),
                    "status": "Pending",
                    "reason": data.get("reason"),
                    "approver": approver,
                    "createdby": user_id,
                    "leavedetails_id": leave_details.leavedetails_id
                }

                leave_application_serializer = LeaveApplicationSerializer(data=leave_application_data)

                if leave_application_serializer.is_valid():
                    leave_application = leave_application_serializer.save()

                    return Response({
                        "message": "Leave applied successfully",
                        "application_id": leave_application.leaveapplication_id,
                        "leavedetails_id": leave_details.leavedetails_id
                    }, status=status.HTTP_201_CREATED)

                return Response(leave_application_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

            # Future: Implement Update/Delete if needed
            return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

# class LeaveApplicationCreateAPI(APIView):
#     def post(self, request):
#         try:
#             # ✅ Get JSON data
#             data = request.data
#             submit_type = data.get("submitType")

#             # ✅ Extract company_code, employee_code, and user_id from JSON input
#             employee_code = data.get("employeeCode")
#             company_code = data.get("companyCode")
#             user_id = data.get("createdby")
#             duration = data.get("duration")

#             # ✅ Validate required fields
#             if not employee_code or not company_code or not user_id:
#                 return Response({"error": "Missing company_code, employee_code, or user_id"}, status=status.HTTP_400_BAD_REQUEST)

#             if submit_type not in ["Save", "Update", "getToDelete"]:
#                 return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

#             # ✅ Get Employee and Approver
#             employee = get_object_or_404(Employee, employee_code=employee_code)

#             try:
#                 approver = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
#             except EmployeeRmDetails.DoesNotExist:
#                 return Response({"error": "Approver not found for the employee"}, status=status.HTTP_404_NOT_FOUND)

#             # ✅ Extract and validate datetime fields
#             from_date_str = data.get("fromDate")
#             to_date_str = data.get("toDate")

#             if not from_date_str or not to_date_str:
#                 return Response({"error": "Missing fromDate or toDate"}, status=status.HTTP_400_BAD_REQUEST)

#             # ✅ Handle date parsing
#             try:
#                 if " " in from_date_str:
#                     from_date_obj = datetime.strptime(from_date_str, "%Y-%m-%d %H:%M:%S").date()
#                     to_date_obj = datetime.strptime(to_date_str, "%Y-%m-%d %H:%M:%S").date()
#                 else:
#                     from_date_obj = datetime.strptime(from_date_str, "%Y-%m-%d").date()
#                     to_date_obj = datetime.strptime(to_date_str, "%Y-%m-%d").date()
#             except ValueError:
#                 return Response(
#                     {"error": "Invalid datetime format. Use YYYY-MM-DD or YYYY-MM-DD HH:MM:SS"},
#                     status=status.HTTP_400_BAD_REQUEST
#                 )

#             # ✅ Calculate leave count
#             count = (to_date_obj - from_date_obj).days + 1
#             if count < 1:
#                 return Response({"error": "Invalid date range"}, status=status.HTTP_400_BAD_REQUEST)

#             # ✅ Validate Leave Category
#             leavecategory_id = data.get("leavecategoryId")

#             if not leavecategory_id:
#                 return Response({"error": "Missing leavecategory_id"}, status=status.HTTP_400_BAD_REQUEST)

#             try:
#                 leave_category = Leavecategory.objects.get(id=leavecategory_id)
#             except ObjectDoesNotExist:
#                 return Response({"error": "Invalid leavecategory_id. No matching category found."},
#                                 status=status.HTTP_400_BAD_REQUEST)

#             # ==================== Handle Save Operation ====================
#             if submit_type == "Save":
#                 # ✅ Check for existing overlapping leave
#                 existing_leave = Leaveapplication.objects.filter(
#                     employee_code=employee_code,
#                     fromdate__lte=to_date_obj,
#                     todate__gte=from_date_obj
#                 ).exists()

#                 if existing_leave:
#                     return Response({
#                         "error": "A leave application already exists for the selected date range."
#                     }, status=status.HTTP_400_BAD_REQUEST)

#                 # ✅ Create `Leavedetails`
#                 designation_id = employee.designation_id
#                 leave_details_data = {
#                     "leavecategory_id": leavecategory_id,
#                     "designation_id": designation_id,
#                     "count": count,
#                     "financialyear_id": data.get("financialyear_id"),
#                     "company_code": company_code,
#                     "createdby": user_id,
#                     "duration":duration
#                 }

#                 leave_details_serializer = LeavedetailsSerializer(data=leave_details_data)

#                 if leave_details_serializer.is_valid():
#                     leave_details = leave_details_serializer.save()
#                 else:
#                     return Response(leave_details_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#                 # ✅ Create `Leaveapplication`
#                 leave_application_data = {
#                     "leavecategory_id": leavecategory_id,
#                     "fromdate": from_date_obj,
#                     "todate": to_date_obj,
#                     "employee_code": employee_code,
#                     "duration": duration,
#                     "employee_code": employee_code,
#                     "financialyear_id": data.get("financialyear_id"),
#                     "status": "Pending",
#                     "reason": data.get("reason"),
#                     "approver": approver,
#                     "createdby": user_id,
#                     "leavedetails_id": leave_details.leavedetails_id
#                 }

#                 leave_application_serializer = LeaveApplicationSerializer(data=leave_application_data)

#                 if leave_application_serializer.is_valid():
#                     leave_application = leave_application_serializer.save()

#                     return Response({
#                         "message": "Leave applied successfully",
#                         "application_id": leave_application.leaveapplication_id,
#                         "leavedetails_id": leave_details.leavedetails_id
#                     }, status=status.HTTP_201_CREATED)

#                 return Response(leave_application_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#             # Future: Implement Update/Delete if needed
#             return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

#         except Exception as e:
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)



class LeaveApplicationRetrieveAPI(APIView):
    def get(self, request, leaveapplication_id):
        leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
        serializer = LeaveApplicationSerializer(leave_application)
        return Response(serializer.data, status=status.HTTP_200_OK)

class LeaveApplicationUpdateAPI(APIView):
    def get(self, request, leaveapplication_id):
        leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
        serializer = LeaveApplicationSerializer(leave_application)
        return Response(serializer.data, status=status.HTTP_200_OK)


    def put(self, request, leaveapplication_id):
        try:
            leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
            data = request.data

            leave_application.leavecategory_id = data.get('leavecategoryId')
            leave_application.fromdate = data.get('fromDate')
            leave_application.todate = data.get('toDate')
            leave_application.financialyear_id = data.get('financialyearId')
            leave_application.reason = data.get('reason')
            leave_application.status = "Pending"
            leave_application.updatedby = request.session.get('UserId')
            leave_application.save()

            leave_details = get_object_or_404(Leavedetails, leavedetails_id=leave_application.leavedetails_id)
            from_date_obj = datetime.strptime(data.get('fromDate'), '%Y-%m-%d')
            to_date_obj = datetime.strptime(data.get('toDate'), '%Y-%m-%d')
            count = (to_date_obj - from_date_obj).days + 1
            leave_details.count = count
            leave_details.updatedby = request.session.get("UserId")
            leave_details.save()

            return Response({"message": "Leave application updated successfully"}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class LeaveApplicationDeleteAPI(APIView):
    def get(self, request, leaveapplication_id):
        leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
        serializer = LeaveApplicationSerializer(leave_application)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, leaveapplication_id):
        try:
            leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
            leave_details_id = leave_application.leavedetails_id
            leave_application.delete()
            Leavedetails.objects.filter(leavedetails_id=leave_details_id).delete()

            return Response({"message": "Leave application deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from .models import Leaveapplication
from .serializers import LeaveApplicationSerializer



# class LeaveApprovalAPI(APIView):

#     def post(self, request):
#         """Approve or Reject a Leave Application"""
#         data = request.data
#         print("Received Request Data:", data)  # Debugging line

#         # Extract required fields
#         application_id = data.get("applicationId")
#         submit_type = data.get("submitType", "").lower()
#         user_type = data.get("userType", "").lower()
#         employee_code = data.get("employeeCode")
#         company_code = data.get("companyCode")
#         user_id = data.get("userId")

#         # ✅ Check if required fields are present
#         if not application_id or not submit_type or not user_type or not employee_code or not company_code or not user_id:
#             return Response(
#                 {"status": "error", "message": "Missing required fields"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         # ✅ Allow only specific user types to approve/reject
#         allowed_roles = ["admin", "hr", "manager", "hmsadmin"]
#         if user_type not in allowed_roles:
#             return Response(
#                 {"status": "error", "message": "Permission denied. Only Admin, HR, Manager, or HMS Admin can approve/reject."},
#                 status=status.HTTP_403_FORBIDDEN
#             )

#         # ✅ Ensure submitType is valid
#         if submit_type not in ["approve", "reject"]:
#             return Response(
#                 {"status": "error", "message": "Invalid submitType. Use 'approve' or 'reject'."},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         # ✅ Check if leave application exists
#         try:
#             leave_application = Leaveapplication.objects.get(leaveapplication_id=application_id)
#         except Leaveapplication.DoesNotExist:
#             return Response(
#                 {"status": "error", "message": "Leave application not found."},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         # ✅ Set the status based on submitType
#         new_status = "Approved" if submit_type == "approve" else "Rejected"

#         # ✅ Update only the status and updatedby fields (preserving all other data)
#         leave_application.status = new_status
#         leave_application.updatedby = user_id
#         leave_application.save(update_fields=["status", "updatedby"])  # Prevents null fields

#         # ✅ Return success response
#         return Response(
#             {
#                 "status": "success",
#                 "message": f"Leave application {new_status.lower()} successfully",
#                 "applicationId": application_id,
#                 "newStatus": new_status
#             },
#             status=status.HTTP_200_OK
#         )

class LeaveApprovalAPI(APIView):

    def post(self, request):
        """Approve or Reject a Leave Application"""
        data = request.data
        print("Received Request Data:", data)  # Debugging line

        # ✅ Extract required fields
        application_id = data.get("applicationId")
        submit_type = data.get("submitType", "").lower()
        user_type = data.get("userType", "").lower()
        updatedby = data.get("updatedby")

        # ✅ Validate required fields
        if not all([application_id, submit_type, user_type, updatedby]):
            return Response(
                {"status": "error", "message": "Missing required fields"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Restrict approval/rejection to allowed roles
        allowed_roles = ["admin", "hr", "manager", "hmsadmin"]
        if user_type not in allowed_roles:
            return Response(
                {"status": "error", "message": "Permission denied. Only Admin, HR, Manager, or HMS Admin can approve/reject."},
                status=status.HTTP_403_FORBIDDEN
            )

        # ✅ Ensure valid submitType
        if submit_type not in ["approve", "reject"]:
            return Response(
                {"status": "error", "message": "Invalid submitType. Use 'approve' or 'reject'."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Fetch the leave application
        try:
            leave_application = Leaveapplication.objects.get(leaveapplication_id=application_id)
        except Leaveapplication.DoesNotExist:
            return Response(
                {"status": "error", "message": "Leave application not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        # ✅ Update only the required fields (preserving others)
        new_status = "Approved" if submit_type == "approve" else "Rejected"
        leave_application.status = new_status
        leave_application.updatedby = request.session.get("UserId")
        leave_application.save(update_fields=["status", "updatedby"])  # ✅ Prevents null fields

        # ✅ Return success response
        return Response(
            {
                "status": "success",
                "message": f"Leave application {new_status.lower()} successfully",
                "applicationId": application_id,
                "newStatus": new_status
            },
            status=status.HTTP_200_OK
        )
    

from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

class LeaveApprovalUpdateAPI(APIView):
    def post(self, request):
        """Approve or Reject pending leave applications"""

        # Get session user type
        user_type = request.session.get("UserType")

        # Only Admin or HR can approve/reject
        if user_type not in ["Admin", "admin", "HR"]:
            return Response({"error": "Unauthorized access"}, status=status.HTTP_403_FORBIDDEN)

        # Get request data
        data = request.data
        application_ids = data.get("leaveapplication_ids", [])  # List of leave application IDs
        new_status = data.get("status")  # "Approved" or "Rejected"

        # Validate status
        if new_status not in ["Approved", "Rejected"]:
            return Response({"error": "Invalid status. Use 'Approved' or 'Rejected'."}, status=status.HTTP_400_BAD_REQUEST)

        # Filter only pending applications
        pending_applications = Leaveapplication.objects.filter(leaveapplication_id__in=application_ids, status="Pending")

        if not pending_applications.exists():
            return Response({"message": "No pending leave applications found for the given IDs."}, status=status.HTTP_404_NOT_FOUND)

        # Update status
        pending_applications.update(status=new_status, updatedby=request.session.get("UserId"))

        return Response({"message": f"Leave applications successfully {new_status.lower()}."}, status=status.HTTP_200_OK)



class FinancialyearCreateAPIView(APIView):
    def post(self, request):
        serializer = FinancialyearSerializer(data=request.data)
        if serializer.is_valid():
            financial_year = serializer.save()
            financial_year.financialyear_id = financial_year.id
            financial_year.save(update_fields=['financialyear_id'])
            return Response(FinancialyearSerializer(financial_year).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class FinancialyearListAPIView(APIView):
    def get(self, request):
        financialyears = Financialyear.objects.all()
        serializer = FinancialyearSerializer(financialyears, many=True)
        return Response(serializer.data)


class FinancialyearEditAPIView(APIView):
    def get(self, request, financialyear_id):  # Changed from financialyear_id to pk
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        serializer = FinancialyearSerializer(financial_year)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, financialyear_id):  # Changed from financialyear_id to pk
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        serializer = FinancialyearSerializer(financial_year, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FinancialyearDeleteAPIView(APIView):
    def get(self, request, financialyear_id):  
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        serializer = FinancialyearSerializer(financial_year)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, financialyear_id):  
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        financial_year.delete()
        return Response({"message": "Financial year deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

class CompanyCreateAPIView(APIView):
    def post(self, request):
        serializer = CompanySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompanyListAPIView(APIView):
    def get(self, request):
        companies = Company.objects.all()
        serializer = CompanySerializer(companies, many=True)
        return Response(serializer.data)


class CompanyEditAPIView(APIView):
    def get(self, request, company_code):  
        company = get_object_or_404(Company, company_code=company_code)
        serializer = CompanySerializer(company)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, company_code):
        company = get_object_or_404(Company, company_code=company_code)
        serializer = CompanySerializer(company, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompanyDeleteAPIView(APIView):
    def get(self, request, company_code): 
        company = get_object_or_404(Company, company_code=company_code)
        serializer = CompanySerializer(company)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, company_code):  
        company = get_object_or_404(Company, company_code=company_code)
        company.delete()
        return Response({"message": "Company deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

import base64    

import base64
from django.utils import timezone
from django.contrib.auth.hashers import make_password
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
        
from django.utils import timezone
from django.db import transaction

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.contrib.auth.hashers import make_password
import base64

from .models import Employee, Users, Contact, EmployeePhoto  # Adjust this based on your app structure


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.contrib.auth.hashers import make_password
import base64

from .views import (
    send_employee_welcome_email,
    send_employee_whatsapp_message,
    send_employee_sms_message
)

class EmployeeListCreateAPIView(APIView):

    def post(self, request):
        data = request.data
        submit_type = data.get("submitType")

        if submit_type not in ["Save", "Update"]:
            return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

        username = data.get('username')
        financialyearid = data.get('financialYearId')
        companyid = data.get('companyId')
        departmentid = data.get('departmentId')
        designationid = data.get('designationId')
        usertype_id = data.get('usertype_id')
        password = data.get('password')
        encrypted_password = make_password(password)
        divisionid = data.get('divisionId')
        employee_email = data.get('employeeEmail')
        domain = data.get('domain')

        # Handle base64 image
        employee_photo_data = data.get('image') or data.get('employeePhoto') or data.get('employee_photo')
        photo_binary = base64.b64decode(employee_photo_data) if employee_photo_data else None

        if submit_type == "Save":
            if Employee.objects.filter(employee_email=employee_email).exists():
                return Response({"error": "Employee email already exists"}, status=status.HTTP_400_BAD_REQUEST)

            employee = Employee.objects.create(
                employee_firstname=data.get("employeeFirstName"),
                employee_middlename=data.get("employeeMiddleName"),
                employee_lastname=data.get("employeeLastName"),
                employee_joiningdate=data.get("employeeJoiningDate"),
                employee_qualification=data.get("employeeQualification"),
                employee_totalexperiance=data.get("employeeTotalExperience"),
                employee_dob=data.get("employeeDob"),
                employee_gender=data.get("employeeGender"),
                employee_address1=data.get("employeeAddress1"),
                employee_address2=data.get("employeeAddress2"),
                employee_country=data.get("employeeCountry"),
                employee_state=data.get("employeeState"),
                employee_city=data.get("employeeCity"),
                employee_pincode=data.get("employeePincode"),
                employee_phone=data.get("employeePhone"),
                employee_mobile=data.get("employeeMobile"),
                employee_email=employee_email,
                employee_photo=photo_binary,
                employee_status=data.get("employeeStatus"),
                termination_date=data.get("terminationDate"),
                termination_reason=data.get("terminationReason"),
                financialyear_id=financialyearid,
                company_code=companyid,
                department_code=departmentid,
                designation_id=designationid,
                division_code=divisionid,
                usertype_id=usertype_id,
                createdby=request.session.get('UserId'),
            )
            employee.employee_code = f"SAN{employee.id:07d}"
            employee.save(update_fields=['employee_code'])

            user = Users.objects.create(
                username=username,
                email=employee_email,
                employee_code=employee.employee_code,
                password=encrypted_password,
                mobile_no=data.get("employeeMobile"),
                superuser=1,
                status=0,
                usertype_id=usertype_id,
                domain=domain,
                first_login=True,
                password_created_at=timezone.now()
            )
            user.user_id = user.id
            user.save(update_fields=['user_id'])

            contact = Contact.objects.create(
                first_name=data.get("employeeFirstName"),
                middle_name=data.get("employeeMiddleName"),
                last_name=data.get("employeeLastName"),
                email=employee_email,
                mobile_no=data.get("employeeMobile"),
            )
            contact.contact_id = contact.id
            contact.save(update_fields=['contact_id'])

            employee.contact_id = contact.contact_id
            employee.save(update_fields=['contact_id'])

            if photo_binary:
                EmployeePhoto.objects.create(
                    employee_code=employee.employee_code,
                    image=photo_binary,
                    uploaded_at=timezone.now()
                )

            # Save to second DB
            try:
                with transaction.atomic(using='second_db'):
                    employee_2nd = Employee.objects.using('second_db').create(
                        employee_firstname=employee.employee_firstname,
                        employee_middlename=employee.employee_middlename,
                        employee_lastname=employee.employee_lastname,
                        employee_joiningdate=employee.employee_joiningdate,
                        employee_qualification=employee.employee_qualification,
                        employee_totalexperiance=employee.employee_totalexperiance,
                        employee_dob=employee.employee_dob,
                        employee_gender=employee.employee_gender,
                        employee_address1=employee.employee_address1,
                        employee_address2=employee.employee_address2,
                        employee_country=employee.employee_country,
                        employee_state=employee.employee_state,
                        employee_city=employee.employee_city,
                        employee_pincode=employee.employee_pincode,
                        employee_phone=employee.employee_phone,
                        employee_mobile=employee.employee_mobile,
                        employee_email=employee.employee_email,
                        employee_photo=employee.employee_photo,
                        employee_status=employee.employee_status,
                        termination_date=employee.termination_date,
                        termination_reason=employee.termination_reason,
                        financialyear_id=employee.financialyear_id,
                        company_code=employee.company_code,
                        department_code=employee.department_code,
                        designation_id=employee.designation_id,
                        division_code=employee.division_code,
                        usertype_id=employee.usertype_id,
                        createdby=employee.createdby,
                        employee_code=employee.employee_code
                    )

                    user_2nd = Users.objects.using('second_db').create(
                        username=user.username,
                        email=user.email,
                        employee_code=user.employee_code,
                        password=user.password,
                        mobile_no=user.mobile_no,
                        superuser=user.superuser,
                        status=user.status,
                        usertype_id=user.usertype_id,
                        first_login=user.first_login,
                        domain=user.domain
                    )
                    user_2nd.user_id = user_2nd.id
                    user_2nd.save(update_fields=['user_id'])

                    contact_2nd = Contact.objects.using('second_db').create(
                        first_name=contact.first_name,
                        middle_name=contact.middle_name,
                        last_name=contact.last_name,
                        email=contact.email,
                        mobile_no=contact.mobile_no,
                    )
                    contact_2nd.contact_id = contact_2nd.id
                    contact_2nd.save(update_fields=['contact_id'])

                    employee_2nd.contact_id = contact_2nd.contact_id
                    employee_2nd.save(update_fields=['contact_id'])

                    if photo_binary:
                        EmployeePhoto.objects.using('second_db').create(
                            employee_code=employee.employee_code,
                            image=photo_binary,
                            uploaded_at=timezone.now()
                        )
            except Exception as e:
                return Response({"error": f"Second DB insert failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            # ✅ Communication logic
            try:
                sender_id = request.session.get("UserId")
                sender_code = request.session.get("EmployeeCode")

                # 📧 Email
                if employee_email and username and password:
                    sent_email = send_employee_welcome_email(
                        first_name=employee.employee_firstname,
                        username=username,
                        password=password,
                        to_email=employee_email,
                        company_code=companyid,
                        sender_user_id=sender_id,
                        sender_emp_code=sender_code
                    )
                    print(f"📧 Email sent: {sent_email}")
            except Exception as e:
                print(f"❌ Email error: {e}")

            try:
                # 📲 WhatsApp
                whatsapp_msg = (
                    f"👋 Hello {employee.employee_firstname},\n"
                    f"Welcome to our company. Your username is {username}.\n"
                    f"Check your email for login details!"
                )
                send_employee_whatsapp_message(
                    mobile_number=employee.employee_mobile,
                    message_body=whatsapp_msg,
                    company_code=companyid,
                    sender_user_id=sender_id,
                    sender_emp_code=sender_code,
                    receiver_user_id=None,
                    receiver_emp_code=None
                )
            except Exception as e:
                print(f"❌ WhatsApp error: {e}")

            try:
                # 📩 SMS
                sms_msg = (
                    f"Hello {employee.employee_firstname}, welcome to our team. "
                    f"Your login is {username}. Check your email for details."
                )
                send_employee_sms_message(
                    mobile_number=employee.employee_mobile,
                    message_body=sms_msg,
                    company_code=companyid,
                    sender_user_id=sender_id,
                    sender_emp_code=sender_code,
                    receiver_user_id=None,
                    receiver_emp_code=None
                )
            except Exception as e:
                print(f"❌ SMS error: {e}")

            return Response({
                "message": "Employee created successfully in both databases. Email, WhatsApp, and SMS sent.",
                "status_code": status.HTTP_201_CREATED,
                "employee_code": employee.employee_code
            }, status=status.HTTP_201_CREATED)

        elif submit_type == "Update":
            # Unchanged update logic...
            employee_id = data.get("employeeId")
            employee = get_object_or_404(Employee, id=employee_id)

            update_fields = [
                "employee_firstname", "employee_middlename", "employee_lastname", "employee_joiningdate",
                "employee_qualification", "employee_totalexperiance", "employee_dob", "employee_gender",
                "employee_address1", "employee_address2", "employee_country", "employee_state",
                "employee_city", "employee_pincode", "employee_phone", "employee_mobile",
                "employee_email", "employee_status", "termination_date", "termination_reason",
                "financialyear_id", "company_code", "department_code", "designation_id",
                "division_code", "usertype_id"
            ]

            for field in update_fields:
                value = data.get(field)
                if value is not None:
                    setattr(employee, field, value)

            if photo_binary:
                employee.employee_photo = photo_binary
                photo_obj, _ = EmployeePhoto.objects.get_or_create(employee_code=employee.employee_code)
                photo_obj.image = photo_binary
                photo_obj.uploaded_at = timezone.now()
                photo_obj.save()

                with transaction.atomic(using='second_db'):
                    photo_obj_2nd, _ = EmployeePhoto.objects.using('second_db').get_or_create(employee_code=employee.employee_code)
                    photo_obj_2nd.image = photo_binary
                    photo_obj_2nd.uploaded_at = timezone.now()
                    photo_obj_2nd.save()

            employee.updatedby = request.user.id
            employee.save()

            with transaction.atomic(using='second_db'):
                employee_2nd = get_object_or_404(Employee.objects.using('second_db'), employee_code=employee.employee_code)
                for field in update_fields:
                    setattr(employee_2nd, field, getattr(employee, field, None))
                if photo_binary:
                    employee_2nd.employee_photo = photo_binary
                employee_2nd.updatedby = request.user.id
                employee_2nd.save()

            return Response({
                "message": "Employee updated successfully",
                "status_code": status.HTTP_200_OK,
                "employee_code": employee.employee_code
            }, status=status.HTTP_200_OK)



class EmployeeProfileAPIView(APIView):
    def get(self, request, employee_code):
        employee = get_object_or_404(Employee, employee_code=employee_code)
        
        # Fetch employee contact details
        contact = Contact.objects.filter(id=employee.contact_id).first()

        # Fetch employee photo (convert binary to base64 for API response)
        try:
            employee_photo = EmployeePhoto.objects.get(employee_code=employee_code)
            photo_base64 = base64.b64encode(employee_photo.image).decode()
        except EmployeePhoto.DoesNotExist:
            photo_base64 = None

        response_data = {
            "employee_code": employee.employee_code,
            "financial_year_id": employee.financialyear_id,
            "company_id": employee.company_code,
            "department_id": employee.department_code,
            "designation_id": employee.designation_id,
            "division_id": employee.division_code,
            "user_type_id": employee.usertype_id,
            "employee_email": employee.employee_email,
            "created_by": employee.createdby,
            "updated_by": employee.updatedby,
            "contact": {
                "first_name": contact.first_name if contact else None,
                "middle_name": contact.middle_name if contact else None,
                "last_name": contact.last_name if contact else None,
                "email": contact.email if contact else None,
                "mobile_no": contact.mobile_no if contact else None
            },
            "employee_photo": photo_base64
        }

        return Response(response_data, status=status.HTTP_200_OK)



class EmployeeUpdateAPIView(APIView):
    def get(self, request, employee_code):
        """Fetch and return details of the employee before updating."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, employee_code):
        """Update employee details."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save(createdby = request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeDeleteAPIView(APIView):
    def get(self, request, employee_code):
        """Fetch and return details of the employee before deleting."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, employee_code):
        """Delete employee details."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        employee.delete()
        return Response({"message": "Employee deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from django.utils.timezone import now

class EmployeeProfileAPIView(APIView):
    def get(self, request, employee_code):
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee)

        try:
            employee_photo = EmployeePhoto.objects.get(employee_code=employee_code)
            photo = base64.b64encode(employee_photo.image).decode()
        except EmployeePhoto.DoesNotExist:
            photo = None

        return Response({"employee": serializer.data, "photo": photo}, status=status.HTTP_200_OK)

    def post(self, request, employee_code):
        try:
            employee_photo = EmployeePhoto.objects.get(employee_code=employee_code)
            employee_photo.image = request.FILES['image'].read()
            employee_photo.uploaded_at = now()
            employee_photo.save()
        except EmployeePhoto.DoesNotExist:
            EmployeePhoto.objects.create(
                employee_code=employee_code,
                image=request.FILES['image'].read(),
                uploaded_at=now()
            )
        return Response({"message": "Employee photo uploaded successfully"}, status=status.HTTP_201_CREATED)


class EmployeeListAPIView(APIView):
    def get(self, request):
        """Fetch and return details of all saved employees."""
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import EmployeeRmDetails, Employee
from .serializers import EmployeeRmDetailsSerializer

# ============================ Get Details API ===============================
@api_view(['GET'])
def get_employee_assignments(request):

    er_details = EmployeeRmDetails.objects.all()
    serializer = EmployeeRmDetailsSerializer(er_details, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)





@api_view(['GET'])
def get_employee_shift_details(request):
    employeeshifts = EmployeeShift.objects.all()
    serializer = EmployeeShiftSerializer(employeeshifts, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# @api_view(['POST'])
# def assign_employee_shift(request):

#     data = request.data
#     employeeCodes = data.get("employeeCodes", [])
#     workshiftId = data.get("workshiftId")
#     startDate = data.get("startDate")
#     endDate = data.get("endDate")
#     user_id = request.session.get("UserId")  

#     if not employeeCodes:
#         return Response({"error": "No employee codes provided"}, status=status.HTTP_400_BAD_REQUEST)

#     for employee_code in employeeCodes:

#         if EmployeeShift.objects.filter(employee_code=employee_code).exists():
#             shift_obj = EmployeeShift.objects.get(employee_code=employee_code)
#             shift_obj.workshift_id = workshiftId
#             shift_obj.startdate = startDate
#             shift_obj.enddate = endDate
#             shift_obj.updatedby = user_id
#             shift_obj.save()
#         else:
#             shift_obj = EmployeeShift.objects.create(
#                 employee_code=employee_code,
#                 workshift_id=workshiftId,
#                 startdate=startDate,
#                 enddate=endDate,
#                 createdby = request.session.get('UserId')
#             )

#             shift_obj.employeeshift_id = shift_obj.id
#             shift_obj.save()

#     return Response({"message": "Shift assigned successfully"}, status=status.HTTP_200_OK)


@api_view(['POST'])
def assign_employee_shift(request):
    data = request.data
    employeeCodes = data.get("employeeCodes")
    workshiftId = data.get("workshiftId")
    startDate = data.get("startDate")
    endDate = data.get("endDate")
    user_id = request.session.get("UserId")  

    if not employeeCodes:
        return Response({"error": "No employee codes provided"}, status=status.HTTP_400_BAD_REQUEST)

    for employee_code in employeeCodes:
        try:

            employee = Employee.objects.get(employee_code=employee_code)
            company_code = employee.company_code
            department_code = employee.department_code
        except Employee.DoesNotExist:
            return Response({"error": f"Employee with code {employee_code} not found"}, status=status.HTTP_400_BAD_REQUEST)


        shift_obj, created = EmployeeShift.objects.get_or_create(
            employee_code=employee_code,
            defaults={
                "workshift_id": workshiftId,
                "startdate": startDate,
                "enddate": endDate,
                "company_code": company_code,
                "department_code": department_code,
                "createdby": user_id
            }
        )

        if created:

            shift_obj.employeeshift_code = f"ESF{shift_obj.id:03d}"
            shift_obj.save(update_fields=["employeeshift_code"])
        else:
            # If shift already exists, update it
            shift_obj.workshift_id = workshiftId
            shift_obj.startdate = startDate
            shift_obj.enddate = endDate
            shift_obj.company_code = company_code
            shift_obj.department_code = department_code
            shift_obj.updatedby = user_id
            shift_obj.save()

    return Response({"message": "Shift assigned successfully"}, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_employee_shift_for_edit(request, employee_code):

    try:
        employee = Employee.objects.get(employee_code=employee_code)
    except Employee.DoesNotExist:
        return Response({
            "error": "Employee not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    
    try:
        assignment = EmployeeShift.objects.get(employee_code=employee_code)
    except EmployeeShift.DoesNotExist:
        return Response({
            "error": "Shift assignment not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    
    serializer = EmployeeShiftSerializer(assignment)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def delete_employee_shift(request, employee_code):

    from .models import Employee  
    try:
        employee = Employee.objects.get(employee_code=employee_code)
    except Employee.DoesNotExist:
        return Response({
            "error": "Employee not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)

    assignment = EmployeeShift.objects.filter(employee_code=employee_code).first()
    if not assignment:
        return Response({
            "error": "No shift assignment found for the given employee",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    
    serializer = EmployeeShiftSerializer(assignment)
    assignment_data_before_deletion = serializer.data
    
    assignment.delete()
    
    return Response({
        "message": "Shift assignment deleted successfully",
        "employee_code": employee_code,
        "assignment_before_deletion": assignment_data_before_deletion
    }, status=status.HTTP_200_OK)


@api_view(['PUT'])
def update_employee_shift(request):

    data = request.data
    employeeshiftId = data.get("employeeshiftId")
    workshiftId = data.get("workshiftId")
    startDate = data.get("startDate")
    endDate = data.get("endDate")
    user_id = request.session.get("UserId")

    if not employeeshiftId:
        return Response({"error": "employeeshiftId is required"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        shift_obj = EmployeeShift.objects.get(employeeshift_id=employeeshiftId)
    except EmployeeShift.DoesNotExist:
        return Response({"error": "Shift assignment not found"}, status=status.HTTP_404_NOT_FOUND)

    shift_obj.workshift_id = workshiftId
    shift_obj.startdate = startDate
    shift_obj.enddate = endDate
    shift_obj.updatedby = request.session.get("UserId")
    shift_obj.save()

    return Response({"message": "Shift updated successfully"}, status=status.HTTP_200_OK)

class EmployementStatusListView(APIView):

    def get(self, request, format=None):
        employementstatuses = Employementstatus.objects.all()
        serializer = EmployementstatusSerializer(employementstatuses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class EmployementStatusCreateView(APIView):

    def post(self, request, format=None):
        serializer = EmployementstatusSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# # ========== GET LIST API ==========
# class WeeklyoffListView(APIView):
#     """
#     API to get all weekly off records.
#     """
#     def get(self, request, format=None):
#         weeklyattendance = AttenadanceWeekly.objects.all()
#         serializer = WeeklyAttendanceListView(weeklyattendance, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET LIST API ==========
class WeeklyAttendanceListView(APIView):
     
     def get(self, request, format=None):
        weeklyattendance = AttenadanceWeekly.objects.all()
        serializer = AttenadanceWeeklySerializer(weeklyattendance, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class WeeklyAttendanceDetailView(APIView):
    def get(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            serializer = AttenadanceWeeklySerializer(weekly_attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class WeeklyAttendanceCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            employee_code = request.session.get("EmployeeCode")

            approver = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
            data['employee_code'] = employee_code
            data['approver'] = approver
            data['status'] = "Pending"

            serializer = AttenadanceWeeklySerializer(data=data)
            if serializer.is_valid():
                weekly_attendance = serializer.save()
                weekly_attendance.createdby = request.session.get('UserId')
                weekly_attendance.attendance_id = weekly_attendance.id
                weekly_attendance.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Approver not found"}, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Attendance record already exists"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class WeeklyAttendanceUpdateView(APIView):
    def get(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            serializer = AttenadanceWeeklySerializer(weekly_attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def put(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            data = request.data.copy()
            employee_code = request.session.get("EmployeeCode")

            approver = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
            data['employee_code'] = employee_code
            data['approver'] = approver
            data['status'] = "Pending"

            serializer = AttenadanceWeeklySerializer(weekly_attendance, data=data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class WeeklyAttendanceDeleteView(APIView):

    def get(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            serializer = AttenadanceWeeklySerializer(weekly_attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def delete(self, request, format=None):
        try:
            attendance_id = request.data.get("selectedIdsOfWeeklyAttendances")
            if not attendance_id:
                return Response({"error": "No attendance records selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = AttenadanceWeekly.objects.filter(attendance_id=attendance_id).delete()
            if deleted_count == 0:
                return Response({"error": "No matching attendance records found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Attendance records deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CHANGE STATUS API ==========
class WeeklyAttendanceStatusUpdateView(APIView):
    def patch(self, request, format=None):
        try:
            attendance_ids = request.data.get("selectedIdsOfWeeklyAttendances", [])
            status_value = request.data.get("status")

            if not attendance_ids:
                return Response({"error": "No attendance records selected for status update"}, status=status.HTTP_400_BAD_REQUEST)

            updated_count = AttenadanceWeekly.objects.filter(id__in=attendance_ids).update(status=status_value)
            if updated_count == 0:
                return Response({"error": "No matching records found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Status updated successfully"}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ========== UPDATE API ==========
class EmployementStatusUpdateView(APIView):
    def get(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========

class EmployementStatusDeleteView(APIView):

    def get(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        employementstatus.delete()
        return Response({"message": "Employement Status deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
# ========== GET SINGLE API ==========
class EmployementStatusDetailView(APIView):

    def get(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET LIST API ==========
class WeeklyoffListView(APIView):
    """
    API to get all weekly off records.
    """
    def get(self, request, format=None):
        weeklyoffs = Weeklyoff.objects.all()
        serializer = WeeklyoffSerializer(weeklyoffs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)




# ========== CREATE API ==========
class WeeklyoffCreateView(APIView):
    """
    API to create a new weekly off record.
    """
    def post(self, request, format=None):
        serializer = WeeklyoffSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# ========== DELETE API ==========
class WeeklyoffDeleteView(APIView):
    def get(self, request, weeklyoff_id, format=None):
        weeklyoff = get_object_or_404(Weeklyoff, weeklyoff_id=weeklyoff_id)
        serializer = WeeklyoffSerializer(weeklyoff)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, weeklyoff_id, format=None):
        weeklyoff = get_object_or_404(Weeklyoff, weeklyoff_id=weeklyoff_id)
        weeklyoff.delete()
        return Response({"message": "Weekly off deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    


# ========== GET LIST API ==========
class LeavedetailsListView(APIView):

    def get(self, request, format=None):
        leavedetails = Leavedetails.objects.all()
        serializer = LeavedetailsSerializer(leavedetails, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class LeavedetailsDetailView(APIView):

    def get(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        serializer = LeavedetailsSerializer(leavedetails)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== CREATE API ==========
class LeavedetailsCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto set createdby
        
        serializer = LeavedetailsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== UPDATE API ==========
class LeavedetailsUpdateView(APIView):
    def get(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        serializer = LeavedetailsSerializer(leavedetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto set updatedby

        serializer = LeavedetailsSerializer(leavedetails, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========
class LeavedetailsDeleteView(APIView):

    def get(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        serializer = LeavedetailsSerializer(leavedetails)
        return Response(serializer.data, status=status.HTTP_200_OK)    

    def delete(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        leavedetails.delete()
        return Response({"message": "Leave Details deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    


# =====================================
# ========== DEPARTMENT APIs ==========
# =====================================

class DepartmentListView(APIView):
    def get(self, request, format=None):
        departments = Department.objects.all()
        serializer = DepartmentSerializer(departments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DepartmentDetailView(APIView):
    def get(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DepartmentCreateView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = DepartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class DepartmentUpdateView(APIView):

    def get(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK) 
       
    def put(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')

        serializer = DepartmentSerializer(department, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DepartmentDeleteView(APIView):
    def get(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        department.delete()
        return Response({"message": "Department deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ==================================
# ========== DIVISION APIs ==========
# ==================================

class DivisionListView(APIView):
    def get(self, request, format=None):
        divisions = Division.objects.all()
        serializer = DivisionSerializer(divisions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DivisionDetailView(APIView):
    def get(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        serializer = DivisionSerializer(division)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DivisionCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')

        serializer = DivisionSerializer(data=data)
        if serializer.is_valid():
            division = serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, format=None):
        divisions = Division.objects.all()
        serializer = DivisionSerializer(divisions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DivisionUpdateView(APIView):
    def get(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        serializer = DivisionSerializer(division)
        return Response(serializer.data, status=status.HTTP_200_OK)
        
    def put(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')

        serializer = DivisionSerializer(division, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DivisionDeleteView(APIView):
    def get(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        serializer = DivisionSerializer(division)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        division.delete()
        return Response({"message": "Division deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# =====================================
# ========== DESIGNATION APIs ==========
# =====================================

class DesignationListView(APIView):
    def get(self, request, format=None):
        designations = Designation.objects.all()
        serializer = DesignationSerializer(designations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DesignationDetailView(APIView):
    def get(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, designation_id=designation_id)
        serializer = DesignationSerializer(designation)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DesignationCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')

        serializer = DesignationSerializer(data=data)
        if serializer.is_valid():
            designation = serializer.save()
            designation.designation_id = designation.id  # Auto-assigns ID
            designation.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DesignationUpdateView(APIView):
    def get(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, designation_id=designation_id)
        serializer = DesignationSerializer(designation)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, id=designation_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')

        serializer = DesignationSerializer(designation, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DesignationDeleteView(APIView):
    def get(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, designation_id=designation_id)
        serializer = DesignationSerializer(designation)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, id=designation_id)
        designation.delete()
        return Response({"message": "Designation deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

# ========== GET LIST API ==========
class AddloansListView(APIView):

    def get(self, request, format=None):
        loans = Addloans.objects.all()
        serializer = AddloansSerializer(loans, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class AddloansDetailView(APIView):

    def get(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        serializer = AddloansSerializer(loan)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class AddloansCreateView(APIView):
    
    def post(self, request, format=None):

        if not request.data:
            return Response({"error": "No data received"}, status=status.HTTP_400_BAD_REQUEST)

        data = request.data.copy()
        
        if Addloans.objects.filter(
            loantype_id=data.get('loantype_id'),
            loan_interestrate=data.get('loan_interestrate'),
            company_code=data.get('company_code'),  
            loan_remarks=data.get('loan_remarks'),
            financialyear_id=data.get('financialyear_id')
        ).exists():
            return Response({"error": "Loan already exists with this type and interest rate."}, status=status.HTTP_400_BAD_REQUEST)

 
        serializer = AddloansSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Print errors for debugging
        print("Serializer Errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== UPDATE API ==========
class AddloansUpdateView(APIView):
    def get(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        serializer = AddloansSerializer(loan)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = AddloansSerializer(loan, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class AddloansDeleteView(APIView):

    def get(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        serializer = AddloansSerializer(loan)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        loan.delete()
        return Response({"message": "Loan deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class EmailListView(APIView):

    def get(self, request, format=None):
        emails = Email.objects.all()
        serializer = EmailSerializer(emails, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class EmailDetailView(APIView):

    def get(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        serializer = EmailSerializer(email)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class EmailCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the email subject already exists
        if Email.objects.filter(email_subject=data.get('email_subject')).exists():
            return Response({"error": "Email with this subject already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = EmailSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class EmailUpdateView(APIView):
    def get(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        serializer = EmailSerializer(email)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = EmailSerializer(email, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# ========== DELETE API ==========

class EmailDeleteView(APIView):
    def get(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        serializer = EmailSerializer(email)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        email.delete()
        return Response({"message": "Email deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class EventtypeListView(APIView):

    def get(self, request, format=None):
        eventtypes = Eventtype.objects.all()
        serializer = EventtypeSerializer(eventtypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class EventtypeDetailView(APIView):

    def get(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        serializer = EventtypeSerializer(eventtype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class EventtypeCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the event type name already exists
        if Eventtype.objects.filter(eventtype_name=data.get('eventtype_name')).exists():
            return Response({"error": "Event Type Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = EventtypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class EventtypeUpdateView(APIView):
    def get(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        serializer = EventtypeSerializer(eventtype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = EventtypeSerializer(eventtype, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class EventtypeDeleteView(APIView):

    def get(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        serializer = EventtypeSerializer(eventtype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        eventtype.delete()
        return Response({"message": "Event Type deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class LoantypeListView(APIView):

    def get(self, request, format=None):
        loantypes = Loantype.objects.all()
        serializer = LoantypeSerializer(loantypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class LoantypeDetailView(APIView):

    def get(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        serializer = LoantypeSerializer(loantype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

# ========== CREATE API ==========
class LoantypeCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the loan type name already exists
        if Loantype.objects.filter(loantype_name=data.get('loantype_name')).exists():
            return Response({"error": "Loantype Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = LoantypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class LoantypeUpdateView(APIView):

    def get(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        serializer = LoantypeSerializer(loantype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = LoantypeSerializer(loantype, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class LoantypeDeleteView(APIView):

    def get(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        serializer = LoantypeSerializer(loantype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        loantype.delete()
        return Response({"message": "Loantype deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

# ========== GET LIST API ==========
class PayheadmasterListView(APIView):
    def get(self, request, format=None):
        payheadmasters = Payheadmaster.objects.all()
        serializer = PayheadmasterSerializer(payheadmasters, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class PayheadmasterDetailView(APIView):
    def get(self, request, payheadmaster_id, format=None):
        payheadmaster = get_object_or_404(Payheadmaster, id=payheadmaster_id)
        serializer = PayheadmasterSerializer(payheadmaster)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class PayheadmasterCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the Pay Head Name already exists
        if Payheadmaster.objects.filter(payheadname=data.get('payheadname')).exists():
            return Response({"error": "Pay Head Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = PayheadmasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class PayheadmasterUpdateView(APIView):

    def put(self, request, payheadmaster_id, format=None):
        payheadmaster = get_object_or_404(Payheadmaster, id=payheadmaster_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = PayheadmasterSerializer(payheadmaster, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
# ========== DELETE API ==========
class PayheadmasterDeleteView(APIView):

    def delete(self, request, payheadmaster_id, format=None):
        payheadmaster = get_object_or_404(Payheadmaster, id=payheadmaster_id)
        payheadmaster.delete()
        return Response({"message": "Pay Head Master deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

class TaskmanagerListView(APIView):

    def get(self, request, format=None):
        taskmanagers = Taskmanager.objects.all()
        serializer = TaskmanagerSerializer(taskmanagers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class TaskmanagerDetailView(APIView):

    def get(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        serializer = TaskmanagerSerializer(taskmanager)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== DELETE API ==========
class TaskmanagerDeleteView(APIView):

    def get(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        serializer = TaskmanagerSerializer(taskmanager)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        taskmanager.delete()
        return Response({"message": "Task deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class TodoListView(APIView):

    def get(self, request, format=None):
        todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class TodoDetailView(APIView):

    def get(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        serializer = TodoSerializer(todo)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class TodoCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Todo Subject already exists
        if Todo.objects.filter(todo_subject=data.get('todo_subject')).exists():
            return Response({"error": "Todo subject already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = TodoSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class TodoUpdateView(APIView):
    def get(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        serializer = TodoSerializer(todo)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        serializer = TodoSerializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# ========== DELETE API ==========
class TodoDeleteView(APIView):

    def get(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_idid=todo_id)
        serializer = TodoSerializer(todo)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        todo.delete()
        return Response({"message": "Todo deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class UsertypeListView(APIView):

    def get(self, request, format=None):
        usertypes = Usertype.objects.all()
        serializer = UsertypeSerializer(usertypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class UsertypeDetailView(APIView):

    def get(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class UsertypeCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Usertype Name already exists
        if Usertype.objects.filter(usertype_name=data.get('usertype_name')).exists():
            return Response({"error": "Usertype Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = UsertypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class UsertypeUpdateView(APIView):

    def get(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class UsertypeDeleteView(APIView):

    def get(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        usertype.delete()
        return Response({"message": "Usertype deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class WorkshiftListView(APIView):

    def get(self, request, format=None):
        workshifts = Workshift.objects.all()
        serializer = WorkshiftSerializer(workshifts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class WorkshiftDetailView(APIView):

    def get(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class WorkshiftCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Workshift Name already exists
        if Workshift.objects.filter(workshift_name=data.get('workshift_name')).exists():
            return Response({"error": "Workshift Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = WorkshiftSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class WorkshiftUpdateView(APIView):
    def get(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# ========== DELETE API ==========
class WorkshiftDeleteView(APIView):
    def get(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        workshift.delete()
        return Response({"message": "Workshift deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.response import Response
from rest_framework import generics
from rest_framework import status
from django.db import connection, IntegrityError, DatabaseError
from main.models import Salarydetail, Employee
from main.serializers import SalaryDetailSerializer
from django.shortcuts import get_object_or_404

class PayrollListView(generics.ListAPIView):
    queryset = Salarydetail.objects.all().order_by('-id')
    serializer_class = SalaryDetailSerializer




class PayrollCreateView(generics.CreateAPIView):
    serializer_class = SalaryDetailSerializer

    def create(self, request, *args, **kwargs):
        month = request.data.get("month")
        year = request.data.get("year")


        if Salarydetail.objects.filter(month=month, year=year).exists():
            return Response(
                {"error": f"Payroll for {month}/{year} already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            employees = Employee.objects.all()

            with connection.cursor() as cursor:
                for employee in employees:
                    sql_call = 'CALL CalculateAndInsertNew(%s, %s, %s)'
                    cursor.execute(sql_call, (employee.employee_code, month, year))

            return Response({"message": f"Payroll processing completed for {month}/{year}."}, status=status.HTTP_201_CREATED)

        except IntegrityError as e:
            return Response({"error": f"Integrity error: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)

        except DatabaseError as e:
            return Response({"error": f"Database error: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PayrollDeleteView(generics.DestroyAPIView):
    queryset = Salarydetail.objects.all()
    serializer_class = SalaryDetailSerializer

    def delete(self, request, *args, **saldetails_id):
        salary_detail = get_object_or_404(Salarydetail, saldetails_id=saldetails_id['saldetails_id'])
        salary_detail.delete()
        return Response({"message": "Payroll entry deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class PayabletypeListView(APIView):
    def get(self, request, format=None):
        payabletypes = Payabletype.objects.all()
        serializer = PayabletypeSerializer(payabletypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class PayabletypeDetailView(APIView):
    def get(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
class PayabletypeCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Payable Type Name already exists
        if Payabletype.objects.filter(payabletype_name=data.get('payabletype_name')).exists():
            return Response({"error": "Payable Type Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = PayabletypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class PayabletypeUpdateView(APIView):
    def get(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class PayabletypeDeleteView(APIView):
    def get(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        payabletype.delete()
        return Response({"message": "Payable Type deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class AssignLoanListView(APIView):
    def get(self, request, format=None):
        assignloans = Assignloan.objects.all()
        serializer = AssignloanSerializer(assignloans, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class AssignLoanDetailView(APIView):
    def get(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
class AssignLoanCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Employee ID already has a loan assigned
        if Assignloan.objects.filter(employee_code=data.get('employee_code')).exists():
            return Response({"error": "Employee ID already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = AssignloanSerializer(data=data)
        if serializer.is_valid():
            assignloan = serializer.save(createdby=request.session.get('UserId'))
            assignloan.assignloan_id = assignloan.id  # Ensure ID is set
            assignloan.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class AssignLoanUpdateView(APIView):
    def get(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class AssignLoanDeleteView(APIView):
    def get(self, request, assignloan_id, format=None): 
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        assignloan.delete()
        return Response({"message": "assignloan deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class BankDetailsListView(APIView):
    def get(self, request, format=None):
        bankdetails = Bankdetails.objects.all()
        serializer = BankdetailsSerializer(bankdetails, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class BankDetailsDetailView(APIView):
    def get(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
class BankDetailsCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        serializer = BankdetailsSerializer(data=data)
        if serializer.is_valid():
            bankdetails = serializer.save(createdby=request.session.get('UserId'))
            bankdetails.bankdetails_id = bankdetails.id  # Ensure ID is set
            bankdetails.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class BankDetailsUpdateView(APIView):
    def get(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class BankDetailsDeleteView(APIView):
    def get(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, format=None):
        bankdetails_ids = request.data.get("selectedIdsOfBankdetails", [])
        try:
            Bankdetails.objects.filter(id__in=bankdetails_ids).delete()
            return Response({"message": "Bank Details deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except:
            return Response({"error": "Cannot delete selected Bank Details"}, status=status.HTTP_400_BAD_REQUEST)

import calendar




# ========== CREATE API ==========
class EmployeeSalaryCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        employeeid = data.get('employee_code')

        if Employeesalary.objects.filter(employee_code=employeeid).exists():
            return Response({"error": "Employee salary already exists"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = EmployeesalarySerializer(data=data)
        if serializer.is_valid():
            employeesalary = serializer.save(createdby=request.session.get('UserId'))
            employeesalary.employeesalary_id = employeesalary.id  # Ensure ID is set
            employeesalary.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========
class EmployeeSalaryDeleteView(APIView):
    def get(self, request, employeesalary_id, format=None):
        employeesalary = get_object_or_404(Employeesalary, employeesalary_id=employeesalary_id)
        serializer = EmployeesalarySerializer(employeesalary)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, employeesalary_id, format=None):  
        try:
            employeesalary = get_object_or_404(Employeesalary, employeesalary_id=employeesalary_id)
            employeesalary.delete()
            return Response({"message": "Employee salary deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except:
            return Response({"error": "Cannot delete the Employee salary"}, status=status.HTTP_400_BAD_REQUEST)



# ========== GET LIST API ==========
class PfDetailsListView(APIView):
    def get(self, request, format=None):
        pfdetails = Pfdetails.objects.all()
        serializer = PfdetailsSerializer(pfdetails, many=True)
        return Response({"pfdetails": serializer.data}, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class PfDetailsDetailView(APIView):
    def get(self, request, pfdetails_id, format=None):
        pfdetails = get_object_or_404(Pfdetails, pfdetails_id=pfdetails_id)
        serializer = PfdetailsSerializer(pfdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)






# ========== CREATE API ==========
class SalaryDetailsCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        employee_code = data.get('employee_code')

        # Check if salary details already exist
        if Salarydetails.objects.filter(employee_code=employee_code).exists():
            return Response({"error": "Employee salary details already exist"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = SalaryDetailSerializer(data=data)
        if serializer.is_valid():
            salarydetails = serializer.save()
            salarydetails.salarydetails_id = salarydetails.id
            salarydetails.createdby = request.session.get('UserId')
            salarydetails.save(update_fields=['createdby'])
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class SalaryDetailsUpdateView(APIView):
    def get(self, request, salarydetails_id, format=None):
        salarydetails = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
        serializer = SalarydetailsSerializer(salarydetails)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, salarydetails_id, format=None):
        salarydetails = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
        serializer = SalarydetailsSerializer(salarydetails, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class SalaryDetailsDeleteView(APIView):

    def get(self, request, salarydetails_id, format=None):
        salarydetails = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
        serializer = SalaryDetailSerializer(salarydetails)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, salarydetails_id, format=None):
        salarydetails = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
        salarydetails.delete()
        return Response({"message": "salarydetails Type deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



# ========== GET LIST API ==========
class JobCategoryListView(APIView):
    def get(self, request, format=None):
        try:
            jobcategories = Jobcategory.objects.all()
            serializer = JobcategorySerializer(jobcategories, many=True)
            return Response({"jobcategories": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== GET SINGLE API ==========
class JobCategoryDetailView(APIView):
    def get(self, request, jobcategory_id, format=None):
        try:
            jobcategory = get_object_or_404(Jobcategory, jobcategory_id=jobcategory_id)
            serializer = JobcategorySerializer(jobcategory)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job category not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class JobCategoryCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            if Jobcategory.objects.filter(jobcategory_name=data.get("jobCategoryName")).exists():
                return Response({"error": "Job category already exists"}, status=status.HTTP_400_BAD_REQUEST)
            
            serializer = JobcategorySerializer(data=data)
            if serializer.is_valid():
                jobcategory = serializer.save()
                jobcategory.jobcategory_id = jobcategory.id  # Ensure ID is set
                jobcategory.createdby = request.session.get('UserId')
                jobcategory.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Duplicate job category entry"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class JobCategoryUpdateView(APIView):

    def get(self, request, jobcategory_id, format=None):
        try:
            jobcategory = get_object_or_404(Jobcategory, jobcategory_id=jobcategory_id)
            serializer = JobcategorySerializer(jobcategory)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job category not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, jobcategory_id, format=None):
        try:
            jobcategory = get_object_or_404(Jobcategory, jobcategory_id=jobcategory_id)
            serializer = JobcategorySerializer(jobcategory, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Job category not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class JobCategoryDeleteView(APIView):

    def get(self, request, jobcategory_id, format=None):
        try:
            jobcategory = get_object_or_404(Jobcategory, jobcategory_id=jobcategory_id)
            serializer = JobcategorySerializer(jobcategory)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job category not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, format=None):
        try:
            jobcategory_ids = request.data.get("selectedIdsOfJobcategories", [])
            if not jobcategory_ids:
                return Response({"error": "No job categories selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = Jobcategory.objects.filter(id__in=jobcategory_ids).delete()
            if deleted_count == 0:
                return Response({"error": "No matching job categories found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Job categories deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

from django.core.exceptions import ObjectDoesNotExist



class JobDetailsCreateView(APIView):
    def post(self, request, format=None):
        serializer = JobdetailsSerializer(data=request.data)
        if serializer.is_valid():
            jobdetails = serializer.save(createdby=request.session.get('UserId'))
            jobdetails.Jobdetails_id = jobdetails.id
            jobdetails.save(update_fields=['Jobdetails_id'])
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class JobDetailsUpdateView(APIView):

    def get(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class JobDetailsDeleteView(APIView):

    def get(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, jobdetails_id):  # FIXED: Changed from Jobdetails_id to jobdetails_id
        jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
        jobdetails.delete()
        return Response({"message": "Jobdetails deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



# ========== GET LIST API ==========
class JobTitleListView(APIView):
    def get(self, request, format=None):
        try:
            jobtitles = Jobtitle.objects.all()
            serializer = JobtitleSerializer(jobtitles, many=True)
            return Response({"jobtitles": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== GET SINGLE API ==========
class JobTitleDetailView(APIView):
    def get(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class JobTitleCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            if Jobtitle.objects.filter(jobtitle_title=data.get("jobtitle_title")).exists():
                return Response({"error": "Job title already exists"}, status=status.HTTP_400_BAD_REQUEST)

            serializer = JobtitleSerializer(data=data)
            if serializer.is_valid():
                jobtitle = serializer.save(createdby=request.session.get('UserId'))
                jobtitle.jobtitle_id = jobtitle.id  # Ensure ID is set
                jobtitle.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Duplicate job title entry"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class JobTitleUpdateView(APIView):

    def get(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class JobTitleDeleteView(APIView):

    def get(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, format=None):
        try:
            jobtitle_ids = request.data.get("selectedIdsOfJobtitle", [])
            if not jobtitle_ids:
                return Response({"error": "No job titles selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = Jobtitle.objects.filter(id__in=jobtitle_ids).delete()
            if deleted_count == 0:
                return Response({"error": "No matching job titles found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Job titles deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ========== GET LIST API ==========
class VacancyListView(APIView):
    def get(self, request, format=None):
        try:
            vacancies = Vacancy.objects.all()
            serializer = VacancySerializer(vacancies, many=True)
            return Response({"vacancies": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== GET SINGLE API ==========
class VacancyDetailView(APIView):
    def get(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class VacancyCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            if Vacancy.objects.filter(vacancy_name=data.get("vacancy_name")).exists():
                return Response({"error": "Vacancy name already exists"}, status=status.HTTP_400_BAD_REQUEST)

            serializer = VacancySerializer(data=data)
            if serializer.is_valid():
                vacancy = serializer.save(createdby=request.session.get('UserId'))
                vacancy.vacancy_id = vacancy.id  # Ensure ID is set
                vacancy.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Duplicate vacancy entry"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class VacancyUpdateView(APIView):


    def get(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def put(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class VacancyDeleteView(APIView):

    def get(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def delete(self, request, format=None):
        try:
            vacancy_ids = request.data.get("selectedIdsOfVacancy", [])
            if not vacancy_ids:
                return Response({"error": "No vacancies selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = Vacancy.objects.filter(id__in=vacancy_ids).delete()
            if deleted_count == 0:
                return Response({"error": "No matching vacancies found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Vacancies deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class SettingsListView(APIView):
    def get(self, request, format=None):
        settings = Settings.objects.all()
        serializer = SettingsSerializer(settings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class SettingsDetailView(APIView):
    def get(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data, status=status.HTTP_200_OK)

class SettingsCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()

        if Settings.objects.filter(
            setting_name=data.get('setting_name'),
            module_id=data.get('module_id'),
            submodule_id=data.get('submodule_id'),
            activity_id=data.get('activity_id'),
        ).exists():
            return Response({"error": "Setting already exists"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = SettingsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SettingsUpdateView(APIView):

    def get(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        data = request.data.copy()

        serializer = SettingsSerializer(setting, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SettingsDeleteView(APIView):

    def get(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def delete(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        setting.delete()
        return Response({"message": "Setting deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



class CountriesListView(APIView):
    def get(self, request, format=None):
        countries = Countries.objects.all()
        serializer = CountriesSerializer(countries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CountriesDetailView(APIView):
    def get(self, request, country_id, format=None):
        country = get_object_or_404(Countries, id=country_id)
        serializer = CountriesSerializer(country)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CountriesCreateView(APIView):
    def post(self, request, format=None):
        serializer = CountriesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CountriesUpdateView(APIView):
    def get(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        serializer = CountriesSerializer(country)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        serializer = CountriesSerializer(country, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CountriesDeleteView(APIView):
    def get(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        serializer = CountriesSerializer(country)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        country.delete()
        return Response({"message": "Country deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

class StatesListView(APIView):
    def get(self, request, format=None):
        states = States.objects.all()
        serializer = StatesSerializer(states, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class StatesDetailView(APIView):
    def get(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state)
        return Response(serializer.data, status=status.HTTP_200_OK)

class StatesCreateView(APIView):
    def post(self, request, format=None):
        serializer = StatesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StatesUpdateView(APIView):
    def get(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StatesDeleteView(APIView):
    def get(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        state.delete()
        return Response({"message": "State deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
class CitiesListView(APIView):
    def get(self, request, format=None):
        cities = Cities.objects.all()
        serializer = CitiesSerializer(cities, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CitiesDetailView(APIView):
    def get(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CitiesCreateView(APIView):
    def post(self, request, format=None):
        serializer = CitiesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CitiesUpdateView(APIView):
    def get(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CitiesDeleteView(APIView):
    def get(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        city.delete()
        return Response({"message": "City deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

class VerifyMobileNumberAPIView(APIView):
    def post(self, request):
        mobile_no = request.data.get("mobileNo")

        if not mobile_no:
            return Response({"error": "Mobile number is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = Users.objects.get(mobile_no=mobile_no)
            return Response({
                "message": "Mobile number verified",
                "username": user.username,
                "employee_code": user.employee_code
            }, status=status.HTTP_200_OK)
        except Users.DoesNotExist:
            return Response({"message": "Mobile number not found"}, status=status.HTTP_404_NOT_FOUND)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import AttendanceDailySerializer
from .models import AttendanceDaily, Employee, EmployeeShift, AttendancePhotos
import base64

# class CreateDailyAttendanceAPIView(APIView):
#     """Create a new attendance record with auto department & shift assignment"""

#     def post(self, request, *args, **kwargs):
#         # Deserialize the request data using the AttendanceDailySerializer
#         serializer = AttendanceDailySerializer(data=request.data, context={'request': request})

#         if serializer.is_valid():
#             employee_code = serializer.validated_data.get('employee_code')

#             if not employee_code:
#                 return Response({"error": "Employee code is missing or invalid."}, status=status.HTTP_400_BAD_REQUEST)

#             try:
#                 # Fetch the employee details
#                 employee = Employee.objects.get(employee_code=employee_code)
#                 department_code = employee.department_code
#             except Employee.DoesNotExist:
#                 return Response({"error": f"Employee with code {employee_code} does not exist."}, status=status.HTTP_400_BAD_REQUEST)

#             try:
#                 # Fetch the workshift details
#                 employee_shift = EmployeeShift.objects.get(employee_code=employee_code)
#                 workshift_id = employee_shift.workshift_id
#             except EmployeeShift.DoesNotExist:
#                 workshift_id = None

#             try:
#                 # Fetch company code from Employee table
#                 company_code = employee.company_code
#             except Employee.DoesNotExist:
#                 company_code = None

#             # Create the attendance record
#             instance = AttendanceDaily.objects.create(
#                 **serializer.validated_data,
#                 department_code=department_code,
#                 workshift_id=workshift_id,
#                 company_code=company_code,
#             )

#             # Refresh the instance to get the updated fields (including attendance_id)
#             instance.refresh_from_db()

#             # Set the attendance_id after creation
#             instance.attendance_id = instance.id
#             instance.save(update_fields=['attendance_id'])

#             # Handle the attendance photos if provided
#             attendance_photos_data = request.data.get('attendance_photos')
#             if attendance_photos_data:
#                 for photo_data in attendance_photos_data:
#                     photo_base64 = photo_data.get('photo')
#                     photo_binary = base64.b64decode(photo_base64) if photo_base64 else None

#                     # Create an AttendancePhotos instance
#                     AttendancePhotos.objects.create(
#                         employee_code=instance.employee_code,
#                         photo=photo_binary,
#                         address=photo_data.get('address'),
#                         attendance_id=instance.attendance_id
#                     )

#             # Return the response with the serialized data, including all fields
#             return Response(AttendanceDailySerializer(instance).data, status=status.HTTP_201_CREATED)

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


import pandas as pd
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
from rest_framework import status
from django.apps import apps

@api_view(['POST'])
@parser_classes([MultiPartParser])
def import_data_api(request):
    data = request.data
    model_name = data.get('model')

    if not model_name:
        return Response({"error": "Model name not provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        model = apps.get_model(app_label="home", model_name=model_name)
    except LookupError:
        try:
            model = apps.get_model(app_label="HMS", model_name=model_name)
        except LookupError:
            return Response({"error": "Model not found."}, status=status.HTTP_400_BAD_REQUEST)

    excel_file = request.FILES.get('excel_file')
    if not excel_file:
        return Response({"error": "No file uploaded."}, status=status.HTTP_400_BAD_REQUEST)

    if not excel_file.name.endswith(('.xlsx', '.csv')):
        return Response({"error": "Invalid file format."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        df = pd.read_excel(excel_file) if excel_file.name.endswith('.xlsx') else pd.read_csv(excel_file)
        df.columns = df.columns.str.lower().str.strip()

        model_fields = [field.name for field in model._meta.fields]
        date_fields = [field.name for field in model._meta.fields if field.get_internal_type() in ['DateField', 'DateTimeField']]

        for date_field in date_fields:
            if date_field in df.columns:
                df[date_field] = pd.to_datetime(df[date_field], errors='coerce', dayfirst=True).dt.strftime('%Y-%m-%d')

        for index, row in df.iterrows():
            kwargs = {
                field_name: row[field_name] if pd.notna(row[field_name]) else None
                for field_name in model_fields
                if field_name not in ['id', 'createdon', 'updatedon', 'createdby', 'updatedby'] and field_name in df.columns
            }

            if 'createdby' in model_fields:
                kwargs['createdby'] = request.session.get("UserId")

            model.objects.create(**kwargs)

        return Response({"message": "Data imported successfully."}, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)




# ========== GET LIST API ==========

class CurrencyListView(APIView):
    def get(self, request, format=None):
        currencies = Currency.objects.all()
        serializer = CurrencySerializer(currencies, many=True)
        return Response({"currencies": serializer.data}, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========

class CurrencyDetailView(APIView):
    def get(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========

class CurrencyCreateView(APIView):
    def post(self, request, format=None):
        serializer = CurrencySerializer(data=request.data)
        if serializer.is_valid():
            currency = serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========

class CurrencyUpdateView(APIView):
    def get(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========

class CurrencyDeleteView(APIView):
    def get(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        currency.delete()
        return Response({"message": "Currency deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Users

class DomainByMobileAPIView(APIView):
    def post(self, request):
        mobile_no = request.data.get('mobile_no')
        if not mobile_no:
            return Response({"error": "Mobile number is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = Users.objects.using('second_db').get(mobile_no=mobile_no)
            return Response({"domain": user.domain}, status=status.HTTP_200_OK)
        except Users.DoesNotExist:
            return Response({"error": "User not found with this mobile number"}, status=status.HTTP_404_NOT_FOUND)
        

# ========== GET LIST API ==========
class PfstatementListView(APIView):
    def get(self, request, format=None):
        try:
            pfstatements = Pfstatement.objects.all()
            serializer = PfstatementSerializer(pfstatements, many=True)
            return Response({"pfstatements": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

# ========== GET SINGLE API ==========
class PfstatementView(APIView):
    def get(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            serializer = PfstatementSerializer(pfstatement)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


#from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError
from .models import Pfstatement
from .serializers import PfstatementSerializer

# ========== CREATE API ==========
class PfstatementCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()

            # Example check for duplicate PF statement using 'employee_code' and 'pf_number'
            if Pfstatement.objects.filter(
                employee_code=data.get("employee_code"),
                pf_number=data.get("pf_number")
            ).exists():
                return Response(
                    {"error": "PF statement already exists for this employee and PF number."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            serializer = PfstatementSerializer(data=data)
            if serializer.is_valid():
                pfstatement = serializer.save()
                pfstatement.createdby = request.session.get('UserId')  # Optional session-based user ID
                pfstatement.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except IntegrityError:
            return Response(
                {"error": "Duplicate PF statement entry."},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Pfstatement
from .serializers import PfstatementSerializer
from django.shortcuts import get_object_or_404

# ========== UPDATE API ==========
class PfstatementUpdateView(APIView):
    def get(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            serializer = PfstatementSerializer(pfstatement)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            data = request.data.copy()

            serializer = PfstatementSerializer(pfstatement, data=data, partial=True)
            if serializer.is_valid():
                updated_pfstatement = serializer.save()
                updated_pfstatement.updatedby = request.session.get('UserId')  # Optional: track updater
                updated_pfstatement.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
# ========== DELETE API ==========
class PfstatementDeleteView(APIView):
    def get(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            serializer = PfstatementSerializer(pfstatement)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    def delete(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            pfstatement.delete()
            return Response({"message": "PF statement deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)




class FinancialyearDropdownView(APIView):
    def get(self, request, format=None):
        financial_years = Financialyear.objects.all().values('financialyear_id', 'financialyear_startyear', 'financialyear_endyear')
        return Response({"financial_years": list(financial_years)}, status=status.HTTP_200_OK)


class CompanyDropdownView(APIView):
    def get(self, request, format=None):
        companies = Company.objects.all().values('company_code', 'company_name')
        return Response({"companies": list(companies)}, status=status.HTTP_200_OK)
    

class DesignationDropdownView(APIView):
    def get(self, request, format=None):
        designations = Designation.objects.all().values('designation_id', 'designation_name')
        return Response({"designations": list(designations)}, status=status.HTTP_200_OK)
    

class DepartmentDropdownView(APIView):
    def get(self, request, format=None):
        departments = Department.objects.all().values('department_code', 'department_name')
        return Response({"departments": list(departments)}, status=status.HTTP_200_OK)
    
class UsertypeDropdownView(APIView):
    def get(self, request, format=None):
        usertypes = Usertype.objects.all().values('usertype_id', 'usertype_name')
        return Response({"usertypes": list(usertypes)}, status=status.HTTP_200_OK)

class DivisionDropdownView(APIView):
    def get(self, request, format=None):
        divisions = Division.objects.all().values('division_code', 'division_name')
        return Response({"divisions": list(divisions)}, status=status.HTTP_200_OK)


class JobcategoryDropdownView(APIView):
    def get(self, request, format=None):
        jobcategories = Jobcategory.objects.all().values('jobcategory_id', 'jobcategory_name')
        return Response({"jobcategories": list(jobcategories)}, status=status.HTTP_200_OK)
    

class LeavecategoryDropdownView(APIView):
    def get(self, request, format=None):
        leave_categories = Leavecategory.objects.all().values(
            'leavecategory_id',
            'leavecategory_name'
        )
        return Response({"leave_categories": list(leave_categories)}, status=status.HTTP_200_OK)


from .models import Department

class DepartmentDropdownView(APIView):
    def get(self, request, format=None):
        departments = Department.objects.all().values(
            'department_code',
            'department_name'
        )
        return Response({"departments": list(departments)}, status=status.HTTP_200_OK)

    
class EmployeeDropdownView(APIView):
    def get(self, request, format=None):
        employees = Employee.objects.all().values(
            'employee_code',
            'employee_firstname',
            'employee_middlename',
            'employee_lastname'
        )
        return Response({"employees": list(employees)}, status=status.HTTP_200_OK)
    


class EmployeeCreateAPIView(APIView):
    def post(self, request):
        data = request.data
        submit_type = data.get("submitType")
 
        if submit_type not in ["Save", "Update"]:
            return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)
 
        username = data.get('username')
        financialyearid = data.get('financialYearId')
        companyid = data.get('companyId')
        departmentid = data.get('departmentId')
        designationid = data.get('designationId')
        usertypeid = data.get('userTypeId')
        password = data.get('password')
        encrypted_password = make_password(password)
        divisionid = data.get('divisionId')
        employee_email = data.get('employeeEmail')
        domain = data.get('domain')
        employee_photo_data = data.get('image') or data.get('employeePhoto') or data.get('employee_photo')
        photo_binary = base64.b64decode(employee_photo_data) if employee_photo_data else None
 
        # --------- SAVE ---------
        if submit_type == "Save":
            if Employee.objects.filter(employee_email=employee_email).exists():
                return Response({"error": "Employee email already exists"}, status=status.HTTP_400_BAD_REQUEST)
 
            try:
                with transaction.atomic(): 
                    employee = Employee.objects.create(
                        employee_firstname=data.get("employeeFirstName"),
                        employee_middlename=data.get("employeeMiddleName"),
                        employee_lastname=data.get("employeeLastName"),
                        employee_joiningdate=data.get("employeeJoiningDate"),
                        employee_qualification=data.get("employeeQualification"),
                        employee_totalexperiance=data.get("employeeTotalExperience"),
                        employee_dob=data.get("employeeDob"),
                        employee_gender=data.get("employeeGender"),
                        employee_address1=data.get("employeeAddress1"),
                        employee_address2=data.get("employeeAddress2"),
                        employee_country=data.get("employeeCountry"),
                        employee_state=data.get("employeeState"),
                        employee_city=data.get("employeeCity"),
                        employee_pincode=data.get("employeePincode"),
                        employee_phone=data.get("employeePhone"),
                        employee_mobile=data.get("employeeMobile"),
                        employee_email=employee_email,
                        employee_photo=photo_binary,
                        employee_status=data.get("employeeStatus"),
                        termination_date=data.get("terminationDate"),
                        termination_reason=data.get("terminationReason"),
                        financialyear_id=financialyearid,
                        company_code=companyid,
                        department_code=departmentid,
                        designation_id=designationid,
                        division_code=divisionid,
                        usertype_id=usertypeid,
                        createdby=request.session.get('UserId'),
                    )
                    employee.employee_code = f"SAN{employee.id:07d}"
                    employee.save(update_fields=['employee_code'])
 
                    user = Users.objects.create(
                        username=username,
                        email=employee_email,
                        employee_code=employee.employee_code,
                        password=encrypted_password,
                        mobile_no=data.get("employeeMobile"),
                        superuser=1,
                        status=0,
                        usertype_id=4,
                        domain=domain
                    )
                    user.user_id = user.id
                    user.save()
 
                    contact = Contact.objects.create(
                        first_name=data.get("employeeFirstName"),
                        middle_name=data.get("employeeMiddleName"),
                        last_name=data.get("employeeLastName"),
                        email=employee_email,
                        mobile_no=data.get("employeeMobile"),
                    )
                    contact.contact_id = contact.id
                    contact.user_id = user.user_id
                    contact.save()
 
                    employee.contact_id = contact.contact_id
                    employee.save(update_fields=['contact_id'])
 
                    if photo_binary:
                        EmployeePhoto.objects.create(
                            employee_code=employee.employee_code,
                            image=photo_binary,
                            uploaded_at=timezone.now()
                        )
 
                    # -------- Save to second_db --------
                    try:
                        with transaction.atomic(using='second_db'):
                            Employee.objects.using('second_db').create(
                                employee_firstname=data.get("employeeFirstName"),
                                employee_middlename=data.get("employeeMiddleName"),
                                employee_lastname=data.get("employeeLastName"),
                                employee_joiningdate=data.get("employeeJoiningDate"),
                                employee_qualification=data.get("employeeQualification"),
                                employee_totalexperiance=data.get("employeeTotalExperience"),
                                employee_dob=data.get("employeeDob"),
                                employee_gender=data.get("employeeGender"),
                                employee_address1=data.get("employeeAddress1"),
                                employee_address2=data.get("employeeAddress2"),
                                employee_country=data.get("employeeCountry"),
                                employee_state=data.get("employeeState"),
                                employee_city=data.get("employeeCity"),
                                employee_pincode=data.get("employeePincode"),
                                employee_phone=data.get("employeePhone"),
                                employee_mobile=data.get("employeeMobile"),
                                employee_email=employee_email,
                                employee_photo=photo_binary,
                                employee_status=data.get("employeeStatus"),
                                termination_date=data.get("terminationDate"),
                                termination_reason=data.get("terminationReason"),
                                financialyear_id=financialyearid,
                                company_code=companyid,
                                department_code=departmentid,
                                designation_id=designationid,
                                division_code=divisionid,
                                usertype_id=usertypeid,
                                createdby=request.session.get('UserId'),
                                employee_code=employee.employee_code,
                                contact_id=contact.contact_id,
                            )
 
                            Users.objects.using('second_db').create(
                                username=username,
                                email=employee_email,
                                employee_code=employee.employee_code,
                                password=encrypted_password,
                                mobile_no=data.get("employeeMobile"),
                                superuser=1,
                                status=0,
                                usertype_id=4,
                                domain=domain,
                                user_id=user.user_id
                            )
 
                            Contact.objects.using('second_db').create(
                                first_name=data.get("employeeFirstName"),
                                middle_name=data.get("employeeMiddleName"),
                                last_name=data.get("employeeLastName"),
                                email=employee_email,
                                mobile_no=data.get("employeeMobile"),
                                contact_id=contact.contact_id
                            )
 
                            if photo_binary:
                                EmployeePhoto.objects.using('second_db').create(
                                    employee_code=employee.employee_code,
                                    image=photo_binary,
                                    uploaded_at=timezone.now()
                                )
 
                    except Exception as e:
                        raise Exception(f"Second DB insert failed: {str(e)}")
 
                return Response({
                    "message": "Employee created successfully in both databases",
                    "status_code": status.HTTP_201_CREATED,
                    "employee_code": employee.employee_code
                }, status=status.HTTP_201_CREATED)
 
            except Exception as e:
                return Response({"error": f"Transaction failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
 
        # --------- UPDATE ---------
        elif submit_type == "Update":
            employee_id = data.get("employeeId")
            employee = get_object_or_404(Employee, id=employee_id)
 
            update_fields = [
                "employee_firstname", "employee_middlename", "employee_lastname", "employee_joiningdate",
                "employee_qualification", "employee_totalexperiance", "employee_dob", "employee_gender",
                "employee_address1", "employee_address2", "employee_country", "employee_state",
                "employee_city", "employee_pincode", "employee_phone", "employee_mobile",
                "employee_email", "employee_status", "termination_date", "termination_reason",
                "financialyear_id", "company_code", "department_code", "designation_id",
                "division_code", "usertype_id"
            ]
 
            try:
                with transaction.atomic():
                    for field in update_fields:
                        value = data.get(field)
                        if value is not None:
                            setattr(employee, field, value)
 
                    if photo_binary:
                        employee.employee_photo = photo_binary
                        photo_obj, _ = EmployeePhoto.objects.get_or_create(employee_code=employee.employee_code)
                        photo_obj.image = photo_binary
                        photo_obj.uploaded_at = timezone.now()
                        photo_obj.save()
 
                        with transaction.atomic(using='second_db'):
                            photo_obj_2nd, _ = EmployeePhoto.objects.using('second_db').get_or_create(employee_code=employee.employee_code)
                            photo_obj_2nd.image = photo_binary
                            photo_obj_2nd.uploaded_at = timezone.now()
                            photo_obj_2nd.save()
 
                    employee.updatedby = request.user.id
                    employee.save()
 
                    with transaction.atomic(using='second_db'):
                        employee_2nd = get_object_or_404(Employee.objects.using('second_db'), id=employee.id)
                        for field in update_fields:
                            setattr(employee_2nd, field, getattr(employee, field, None))
                        if photo_binary:
                            employee_2nd.employee_photo = photo_binary
                        employee_2nd.updatedby = request.user.id
                        employee_2nd.save()
 
                return Response({
                    "message": "Employee updated successfully",
                    "status_code": status.HTTP_200_OK,
                    "employee_code": employee.employee_code
                }, status=status.HTTP_200_OK)
 
            except Exception as e:
                return Response({"error": f"Update transaction failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
 


# ========== GET LIST API ==========

class TimezonesListView(APIView):
    def get(self, request, format=None):
        timezones = Timezones.objects.all()
        serializer = TimezoneSerializer(timezones, many=True)
        return Response({"currencies": serializer.data}, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========

class TimezonesDetailView(APIView):
    def get(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========

class TimezonesCreateView(APIView):
    def post(self, request, format=None):
        serializer = CurrencySerializer(data=request.data)
        if serializer.is_valid():
            timezones = serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========

class TimezonesUpdateView(APIView):
    def get(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========

class TimezonesDeleteView(APIView):
    def get(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        timezones.delete()
        return Response({"message": "Timezones deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Taskmanager
from .serializers import TaskmanagerSerializer
from .views import send_custom_email  

class TaskmanagerCreateAPIView(APIView):

    def post(self, request, *args, **kwargs):
        request_data = request.data.copy()
        request_data.pop('task_id', None)  # Ensure task_id is not passed manually

        serializer = TaskmanagerSerializer(data=request_data)

        if serializer.is_valid():
            task_instance = serializer.save()
            task_instance.task_id = f"TK{str(task_instance.id).zfill(3)}"
            task_instance.save(update_fields=["task_id"])

            # ---------------- Email Logic Start ----------------
            assigned_to_code = request_data.get("assigned_to")
            task_description = request_data.get("task_description", "")
            deadline_date = request_data.get("deadline_date", "")

            try:
                employee = Employee.objects.filter(employee_code=assigned_to_code).first()

                if employee and employee.employee_email:
                    subject = "New Task Assigned"
                    message = (
                        f"Dear {employee.employee_firstname},\n\n"
                        f"A new task has been assigned to you.\n"
                        f"Task ID: {task_instance.task_id}\n"
                        f"Description: {task_description}\n"
                        f"Deadline: {deadline_date}\n\n"
                        f"Please log in to your dashboard to view and manage the task.\n\n"
                        f"Regards,\nYourHRMS Team"
                    )

                    sent = send_custom_email(
                        subject=subject,
                        message=message,
                        to_email=employee.employee_email,
                        company_code=None,
                        sender_user_id=request.session.get("UserId"),
                        sender_emp_code=request.session.get("EmployeeCode"),
                        receiver_user_id=None,
                        receiver_emp_code=employee.employee_code
                    )
                    print(f"📧 Email sending status: {sent}")

            except Exception as e:
                print(f"❌ Email error (caught in API view): {e}")
            # ---------------- Email Logic End ----------------

            final_serializer = TaskmanagerSerializer(task_instance)
            return Response({
                "message": "✅ New task created and email sent (if applicable)",
                "data": final_serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskmanagerStatusUpdateAPIView(APIView):
    def post(self, request, *args, **kwargs):
        request_data = request.data.copy()

        task_id = request_data.get('task_id')
        if not task_id:
            return Response({"error": "task_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        request_data['date_timestap'] = timezone.now()

        serializer = TaskmanagerSerializer(data=request_data)
        if serializer.is_valid():
            task_instance = serializer.save()

            final_serializer = TaskmanagerSerializer(task_instance)
            return Response({
                "message": "Task status updated (new record saved)",
                "data": final_serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskmanagerListAPIView(APIView):
    def get(self, request, *args, **kwargs):
        tasks = Taskmanager.objects.all().order_by('-date_timestap')
        serializer = TaskmanagerSerializer(tasks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AttendanceWeeklyCreateView(APIView):
    def post(self, request):
        serializer = AttendanceWeeklySerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@transaction.atomic
def update_weekly_attendance(request, attendance_id):
    """Update an existing weekly attendance record and optionally update punch-out photo/address."""
    try:
        attendance = AttenadanceWeekly.objects.get(attendance_id=attendance_id)
    except AttenadanceWeekly.DoesNotExist:
        return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = AttendanceWeeklySerializer(attendance, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save(updatedby=request.session.get('UserId'))

        punchout_data = request.data.get('punchout_photo_entry')
        if punchout_data and isinstance(punchout_data, dict):
            try:
                photo_entry = AttendancePhotos.objects.get(attendance_id=attendance_id)

                punchout_photo_base64 = punchout_data.get('punchout_photo')
                punchout_address = punchout_data.get('punchout_address')

                if punchout_photo_base64:
                    photo_entry.punchout_photo = base64.b64decode(punchout_photo_base64)

                if punchout_address:
                    photo_entry.punchout_address = punchout_address

                photo_entry.updatedby = request.session.get('UserId')
                photo_entry.save()

            except AttendancePhotos.DoesNotExist:
                return Response({"error": "Attendance photo entry not found for punch-out"}, status=status.HTTP_404_NOT_FOUND)

        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum
from .models import (
    Company, Employee, Salary, Salarydetail,
    Bankdetails, AttenadanceWeekly
)

class YearwiseReportAPIView(APIView):
    def post(self, request, format=None):
        year = request.data.get('year')
        company_id = request.data.get('companyId')

        if not year or not company_id:
            return Response({"error": "year and companyId are required."}, status=status.HTTP_400_BAD_REQUEST)

        # Fetch relevant salary details
        salary_details = Salarydetail.objects.filter(year=year, company_code=company_id)
        employee_codes = salary_details.values_list('employee_code', flat=True).distinct()
        employees = Employee.objects.filter(employee_code__in=employee_codes).order_by('employee_firstname', 'employee_middlename', 'employee_lastname')
        selected_company = Company.objects.filter(company_code=company_id).first()

        if not selected_company:
            return Response({"error": "Invalid company code."}, status=status.HTTP_404_NOT_FOUND)

        salarydetails = {}
        for emp in employees:
            code = emp.employee_code
            salarydetails[code] = {
                'basic': self.get_component_total(year, company_id, code, pay_allowances=1),
                'houserent': self.get_component_total(year, company_id, code, pay_allowances=2),
                'convey': self.get_component_total(year, company_id, code, pay_allowances=3),
                'cla': self.get_component_total(year, company_id, code, pay_allowances=4),
                'medical': self.get_component_total(year, company_id, code, pay_allowances=5),
                'otherall': self.get_component_total(year, company_id, code, pay_allowances=6),
                'overtime': self.get_component_total(year, company_id, code, pay_allowances=7),
                'arrears': self.get_component_total(year, company_id, code, pay_allowances=8),
                'bonus': self.get_component_total(year, company_id, code, pay_allowances=9),
                'grosstotal': self.get_component_total(year, company_id, code, pay_allowances=10),
                'pfcounter': self.get_component_total(year, company_id, code, pay_allowances=11),
                'others': self.get_component_total(year, company_id, code, deduction=12, field='amounts'),
                'totalded': self.get_component_total(year, company_id, code, deduction=13, field='amounts'),
                'pfcountbal': self.get_component_total(year, company_id, code, deduction=14, field='amounts'),
                'salarycredited': self.get_component_total(year, company_id, code, pay_allowances=15),
                'bnkname': self.get_bank_field(code, 'bank_name'),
                'bnkbranch': self.get_bank_field(code, 'bank_branch')
            }

        # Aggregates for each component
        aggregates = {
            'cla': self.get_sum(year, company_id, 4),
            'medical': self.get_sum(year, company_id, 5),
            'otherall': self.get_sum(year, company_id, 6),
            'overtime': self.get_sum(year, company_id, 7),
            'arrears': self.get_sum(year, company_id, 8),
            'bonus': self.get_sum(year, company_id, 9),
            'grosstotal': self.get_sum(year, company_id, 10),
            'pfcounter': self.get_sum(year, company_id, 11),
            'others': self.get_sum(year, company_id, 12, field='amounts', is_deduction=True),
            'totalded': self.get_sum(year, company_id, 13, field='amounts', is_deduction=True),
            'pfcountbal': self.get_sum(year, company_id, 14, field='amounts', is_deduction=True),
            'salarycredited': self.get_sum(year, company_id, 15)
        }

        # Attendance per employee
        attendance = {
            emp.employee_code: AttenadanceWeekly.objects.filter(employee_code=emp.employee_code).count()
            for emp in employees
        }

        response_data = {
            'company': selected_company.company_name,
            'year': year,
            'employees': [emp.employee_code for emp in employees],
            'salarydetails': salarydetails,
            'attendance': attendance,
            'aggregates': aggregates
        }

        return Response(response_data, status=status.HTTP_200_OK)

    def get_component_total(self, year, company_id, emp_code, pay_allowances=None, deduction=None, field='amount'):
        filters = {
            'year': year,
            'company_code': company_id,
            'employee_code': emp_code
        }
        if pay_allowances:
            filters['pay_allowances'] = pay_allowances
        if deduction:
            filters['deduction'] = deduction
        return Salarydetail.objects.filter(**filters).aggregate(total=Sum(field))['total'] or 0

    def get_sum(self, year, company_id, component_id, field='amount', is_deduction=False):
        filters = {
            'year': year,
            'company_code': company_id
        }
        if is_deduction:
            filters['deduction'] = component_id
        else:
            filters['pay_allowances'] = component_id
        return Salarydetail.objects.filter(**filters).aggregate(total=Sum(field))['total'] or 0

    def get_bank_field(self, emp_code, field_name):
        bank = Bankdetails.objects.filter(employee_code=emp_code).first()
        return getattr(bank, field_name, '-') if bank else '-'


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Users
from .serializers import UserSerializer


# ========== GET LIST API ==========
class UserListView(APIView):
    """
    API to get all user records.
    """
    def get(self, request, format=None):
        users = Users.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API (By user_id) ==========
class UserDetailView(APIView):
    """
    API to get details of a single user by user_id.
    """
    def get(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== CREATE API ==========
class UserCreateView(APIView):
    """
    API to create a new user record.
    """
    def post(self, request, format=None):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== UPDATE API ==========
class UserUpdateView(APIView):
    """
    API to update a user record by user_id.
    """
    def get(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========
class UserDeleteView(APIView):
    """
    API to delete a user record by user_id.
    """
    def get(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        user.delete()
        return Response({"message": "User deleted successfully"}, status=status.HTTP_204_NO_CONTENT)




# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Salarydetail
from .serializers import SalarydetailSerializer

# GET ALL
class SalarydetailListView(APIView):
    def get(self, request):
        salaries = Salarydetail.objects.all()
        serializer = SalarydetailSerializer(salaries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# GET ONE
class SalarydetailDetailView(APIView):
    def get(self, request, saldetails_id):
        salary = get_object_or_404(Salarydetail, saldetails_id=saldetails_id)
        serializer = SalarydetailSerializer(salary)
        return Response(serializer.data, status=status.HTTP_200_OK)

# CREATE
class SalarydetailCreateView(APIView):
    def post(self, request):
        serializer = SalarydetailSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# UPDATE
class SalarydetailUpdateView(APIView):
    def put(self, request, saldetails_id):
        salary = get_object_or_404(Salarydetail, saldetails_id=saldetails_id)
        serializer = SalarydetailSerializer(salary, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class SalarydetailDeleteView(APIView):
    def delete(self, request, saldetails_id):
        salary = get_object_or_404(Salarydetail, saldetails_id=saldetails_id)
        salary.delete()
        return Response({"message": "Salary detail deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



class BranchListView(APIView):
    def get(self, request):
        branches = Branch.objects.all()
        serializer = BranchSerializer(branches, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BranchDetailView(APIView):
    def get(self, request, branch_code):
        branch = get_object_or_404(Branch, branch_code=branch_code)
        serializer = BranchSerializer(branch)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BranchCreateView(APIView):
    def post(self, request):
        serializer = BranchSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BranchUpdateView(APIView):
    def put(self, request, branch_code):
        branch = get_object_or_404(Branch, branch_code=branch_code)
        serializer = BranchSerializer(branch, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BranchDeleteView(APIView):
    def delete(self, request, branch_code):
        branch = get_object_or_404(Branch, branch_code=branch_code)
        branch.delete()
        return Response({"message": "Branch deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from main.models import *
from main.serializers import *
from rest_framework.exceptions import NotFound
from rest_framework import status 
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth.hashers import make_password
from django.shortcuts import get_object_or_404
from .models import Users, Candidate, Contact, Usertype

# @api_view(['POST'])
# def register_user_api(request):
#     data = request.data

#     first_name = data.get('first_name')
#     middle_name = data.get('middle_name')
#     last_name = data.get('last_name')
#     email = data.get('email')
#     mobile_no = data.get('mobileNo')
#     highest_qualification = data.get('highest_qualification')
#     specialization = data.get('specialization')
#     current_position = data.get('current_position')
#     work_experience = data.get('work_experience')
#     username = data.get('username')
#     password = data.get('password')
#     encrypted_password = make_password(password)

#     superuser = 1
#     user_status = 0

#     if Users.objects.filter(username=username).exists():
#         return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

#     if Users.objects.filter(email=email).exists():
#         return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

#     if Contact.objects.filter(mobile_no=mobile_no).exists():
#         return Response({'error': 'Mobile no already exists'}, status=status.HTTP_400_BAD_REQUEST)

#     try:
#         usertype = Usertype.objects.get(usertype_name="Candidate")
#     except Usertype.DoesNotExist:
#         return Response({'error': 'Usertype "Candidate" does not exist.'}, status=status.HTTP_400_BAD_REQUEST)

#     # Save in default DB
#     candidate = Candidate.objects.create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         highest_qualification=highest_qualification,
#         specialization=specialization,
#         current_position=current_position,
#         work_experience=work_experience,
#     )
#     candidate.candidate_id = candidate.id
#     candidate.save()

#     user = Users.objects.create(
#         username=username,
#         email=email,
#         password=encrypted_password,
#         candidate_id=candidate.id,
#         superuser=superuser,
#         status=user_status,
#         usertype_id=usertype.usertype_id,
#     )
#     user.user_id = user.id
#     user.save()

#     contact = Contact.objects.create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         email=email,
#         mobile_no=mobile_no,
#         user_id=user.id,
#     )
#     contact.contact_id = contact.id
#     contact.save()

#     candidate.user_id = user.user_id
#     candidate.contact_id = contact.contact_id
#     candidate.save()

#     # ✅ Save the same data in second DB
#     Candidate.objects.using('second_db').create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         highest_qualification=highest_qualification,
#         specialization=specialization,
#         current_position=current_position,
#         work_experience=work_experience,
#     )

#     Users.objects.using('second_db').create(
#         username=username,
#         email=email,
#         password=encrypted_password,
#         superuser=superuser,
#         status=user_status,
#         usertype_id=usertype.usertype_id,
#     )

#     Contact.objects.using('second_db').create(
#         first_name=first_name,
#         middle_name=middle_name,
#         last_name=last_name,
#         email=email,
#         mobile_no=mobile_no,
#     )

#     return Response({'message': 'User registered successfully in both databases'}, status=status.HTTP_201_CREATED)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import make_password
from .models import Users, Candidate, Contact, Usertype


@api_view(['POST'])
def register_user_api(request):
    data = request.data

    # Extract fields
    first_name = data.get('first_name')
    middle_name = data.get('middle_name')
    last_name = data.get('last_name')
    email = data.get('email')
    mobile_no = data.get('mobileNo')
    highest_qualification = data.get('highest_qualification')
    specialization = data.get('specialization')
    current_position = data.get('current_position')
    work_experience = data.get('work_experience')
    username = data.get('username')
    password = data.get('password')
    domain = data.get('domain')
    encrypted_password = make_password(password)

    superuser = 1
    user_status = 0

    # Uniqueness checks in default DB
    if Users.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

    if Users.objects.filter(email=email).exists():
        return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

    if Contact.objects.filter(mobile_no=mobile_no).exists():
        return Response({'error': 'Mobile no already exists'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        usertype = Usertype.objects.get(usertype_name="Candidate")
    except Usertype.DoesNotExist:
        return Response({'error': 'Usertype "Candidate" does not exist.'}, status=status.HTTP_400_BAD_REQUEST)

    # Create in default DB
    candidate = Candidate.objects.create(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        highest_qualification=highest_qualification,
        specialization=specialization,
        current_position=current_position,
        work_experience=work_experience,
    )
    candidate.candidate_id = candidate.id
    candidate.save()

    user = Users.objects.create(
        username=username,
        email=email,
        password=encrypted_password,
        candidate_id=candidate.id,
        superuser=superuser,
        domain=domain,
        mobile_no = data.get('mobileNo'),
        status=user_status,
        usertype_id=usertype.usertype_id,
    )
    user.user_id = user.id
    user.save()

    contact = Contact.objects.create(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        email=email,
        mobile_no=mobile_no,
        user_id=user.id,
    )
    contact.contact_id = contact.id
    contact.save()

    candidate.user_id = user.user_id
    candidate.contact_id = contact.contact_id
    candidate.save()

    try:
        candidate2 = Candidate.objects.using('second_db').create(
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            highest_qualification=highest_qualification,
            specialization=specialization,
            current_position=current_position,
            work_experience=work_experience,
        )
        candidate2.candidate_id = candidate2.id
        candidate2.save(using='second_db')

        user2 = Users.objects.using('second_db').create(
            username=username,
            email=email,
            password=encrypted_password,
            candidate_id=candidate.id,
            superuser=superuser,
            domain=domain,
            mobile_no = data.get('mobileNo'),
            status=user_status,
            usertype_id=usertype.usertype_id,
        )
        user2.user_id = user2.id
        user2.save(using='second_db')

        contact2 = Contact.objects.using('second_db').create(
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            email=email,
            mobile_no=mobile_no,
            user_id=user2.id,
        )
        contact2.contact_id = contact2.id
        contact2.save(using='second_db')

        candidate2.user_id = user2.user_id
        candidate2.contact_id = contact2.contact_id
        candidate2.save(using='second_db')

    except Exception as e:
        return Response({'error': f'Failed to save to second DB: {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return Response({'message': 'User registered successfully in both databases'}, status=status.HTTP_201_CREATED)



from django.shortcuts import get_object_or_404
from django.contrib.auth.hashers import check_password
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import json
from datetime import datetime, date



@api_view(['POST'])
def login_user_api(request):
    import json
    from rest_framework import status

    print("Raw Body:", request.body)  
    if not request.body:
        return Response({"error": "Empty request body"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        data = json.loads(request.body.decode('utf-8'))  
    except json.JSONDecodeError:
        return Response({"error": "Invalid JSON format"}, status=status.HTTP_400_BAD_REQUEST)

    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return Response({"error": "Username and Password are required"}, status=status.HTTP_400_BAD_REQUEST)

    # 🔍 Step 1: Find the user
    user = Users.objects.filter(username=username).first()
    if not user:
        return Response({'error': 'User not found'}, status=status.HTTP_400_BAD_REQUEST)

    # 🔍 Step 2: Validate password
    if not check_password(password, user.password):
        return Response({'error': "Password doesn't match"}, status=status.HTTP_400_BAD_REQUEST)

    # ✅ STEP 3: First-time login check
    if user.first_login and str(user.first_login).lower() == "true":
        return Response({
            'message': 'first_login',
            'UserId': user.user_id,
            'username': username,
            'email': user.email
        }, status=status.HTTP_200_OK)

    # 🔍 Step 4: Licence validation
    licence = LicenceCompanies.objects.using('second_db').filter(company_id=user.company_code).first()
    if licence:
        today = now().date()
        if licence.date_of_expiry and licence.date_of_expiry <= today:
            return Response({
                "error": "Your company subscription has ended. Please contact admin to renew it."
            }, status=status.HTTP_403_FORBIDDEN)

    # 🔍 Step 5: Identify user type
    userType = get_object_or_404(Usertype, usertype_id=user.usertype_id).usertype_name

    if userType == "Candidate":
        candidate = Candidate.objects.filter(id=user.candidate_id).first()
        contact = get_object_or_404(Contact, contact_id=candidate.contact_id)

        response_data = {
            'UserType': user.usertype_id,
            'Username': username,
            'CandidateId': candidate.candidate_id,
            'Name': f"{candidate.first_name} {candidate.last_name}",
            'FullName': f"{candidate.first_name} {candidate.middle_name or ''} {candidate.last_name}".strip(),
            'Email': contact.email,
            'UserId': user.user_id,
            'MobileNo': contact.mobile_no,
            'CompanyCode': user.company_code,
        }
    else:
        employee = Employee.objects.filter(employee_code=user.employee_code).first()
        if not employee:
            return Response({'error': "No employee found for this user"}, status=status.HTTP_404_NOT_FOUND)

        master = Master.objects.filter(user_id=user.user_id).first()
        domain = master.domain if master else None

        response_data = {
            'UserType': userType,
            'Username': username,
            'Name': f"{employee.employee_firstname} {employee.employee_lastname}",
            'FullName': f"{employee.employee_firstname} {employee.employee_middlename or ''} {employee.employee_lastname}".strip(),
            'UserId': user.user_id,
            'EmployeeCode': employee.employee_code,
            'CompanyCode': employee.company_code,
            'Domain': domain
        }

    user.lastvisiton = datetime.now()
    user.save()

    return Response({'message': 'Successfully Logged in', 'data': response_data}, status=status.HTTP_200_OK)
            
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import base64

import base64
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def get_all_attendance(request):

    try:
        attendance_records = AttendanceDaily.objects.all().order_by('-attendance_date')

        if not attendance_records.exists():
            return Response({"message": "No attendance records found."}, status=status.HTTP_404_NOT_FOUND)

        attendance_data = []

        for attendance in attendance_records:
            photo_record = AttendancePhotos.objects.filter(
                employee_code=attendance.employee_code,
                date=attendance.attendance_date  
            ).first()

            photo_base64 = None
            if photo_record and photo_record.photo:
                photo_base64 = base64.b64encode(photo_record.photo).decode('utf-8')

            attendance_data.append({
                "employee_code": attendance.employee_code,
                "date": attendance.attendance_date.strftime('%Y-%m-%d'),
                "in_time": attendance.check_in_time.strftime('%H:%M:%S') if attendance.check_in_time else None,
                "out_time": attendance.check_out_time.strftime('%H:%M:%S') if attendance.check_out_time else None,
                "photo": photo_base64,
                "address": photo_record.address if photo_record else None
            })

        return Response(attendance_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class AttendanceListView(APIView):
    def get(self, request, format=None):
        # Fetch all attendance records
        attendance_records = AttendanceDaily.objects.all()

        if not attendance_records.exists():
            return Response({"message": "No attendance records found."}, status=status.HTTP_404_NOT_FOUND)

        # Fetch all related employee and photo records in batches
        employee_codes = attendance_records.values_list('employee_code', flat=True)

        # Batch load related data
        employees = Employee.objects.filter(employee_code__in=employee_codes)
        employees_map = {e.employee_code: e for e in employees}

        # Optional: If you still need shift info
        shifts = EmployeeShift.objects.filter(employee_code__in=employee_codes)
        shifts_map = {s.employee_code: s for s in shifts}

        # (Optional) You can skip this if photo is not needed
        # photos = AttendancePhotos.objects.filter(employee_code__in=employee_codes)
        # photos_map = {p.employee_code: p for p in photos}

        # Prepare the attendance data
        attendance_data = []
        for attendance in attendance_records:
            emp = employees_map.get(attendance.employee_code)
            shift = shifts_map.get(attendance.employee_code)
            # photo = photos_map.get(attendance.employee_code)

            attendance_data.append({
                "attendance_id": attendance.attendance_id,
                "employee_code": attendance.employee_code,
                "employee_name": emp.employee_firstname if emp else None,
                "department_code": attendance.department_code,
                "workshift_id": attendance.workshift_id,
                "date": attendance.date,
                "in_time": attendance.in_time,
                "out_time": attendance.out_time,
                "remarks": attendance.remarks,
                "work_hours": attendance.work_hours,
                "company_code": attendance.company_code,
                "createdon": attendance.createdon,
                "createdby": attendance.createdby,
                "updatedon": attendance.updatedon,
                "updatedby": attendance.updatedby,
                "employee_department": emp.department_code if emp else None,
            })

        return Response(attendance_data, status=status.HTTP_200_OK)

@api_view(['GET'])
def get_dailyattendance_by_employee(request, employee_code):
    """Fetch attendance details (date, in_time, out_time) along with photos by employee_code"""
    try:
        # Fetch attendance records for the given employee_code
        attendance_records = AttendanceDaily.objects.filter(employee_code=employee_code)

        if not attendance_records.exists():
            return Response({"message": "No records found for this employee."}, status=status.HTTP_404_NOT_FOUND)

        # Fetch corresponding AttendancePhotos for each attendance record
        attendance_data = []
        for attendance in attendance_records:
            photo_record = AttendancePhotos.objects.filter(employee_code=employee_code).first()
            
            # Convert photo binary data to Base64 for JSON response
            photo_base64 = None
            if photo_record and photo_record.photo:
                photo_base64 = base64.b64encode(photo_record.photo).decode('utf-8')

            attendance_data.append({
                "attendance_id": attendance.attendance_id,
                "date": attendance.date,  
                "work_hours": attendance.work_hours,
                "in_time": attendance.in_time,  
                "out_time": attendance.out_time,  
                "address": photo_record.address if photo_record else None,
                "department": attendance.department_code,
                "company": attendance.company_code
            })

        return Response(attendance_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)





from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from .serializers import AttendanceDailySerializer

@api_view(['POST'])
@transaction.atomic  
def create_attendance(request):
    """Create a new attendance record with auto department & shift assignment"""
    serializer = AttendanceDailySerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()  
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@transaction.atomic
def update_attendance(request, attendance_id):
    try:
        attendance = AttendanceDaily.objects.get(attendance_id=attendance_id)
    except AttendanceDaily.DoesNotExist:
        return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = AttendanceDailySerializer(attendance, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save(updatedby=request.session.get('UserId'))

        try:
            from django.db import connection
            cursor = connection.cursor()

            employee_code = attendance.employee_code
            company_code = attendance.company_code
            department_code = attendance.department_code
            workshift_id = attendance.workshift_id
            work_hours = attendance.work_hours
            attendance_date = attendance.date
            in_time = attendance.in_time
            out_time = attendance.out_time

            actual_intime = in_time
            actual_outtime = out_time
            actual_hours = work_hours
            day_name = attendance_date.strftime('%A') if attendance_date else None
            user_id = request.session.get('UserId')

            # Step 1: Insert record without attendance_id
            insert_query = """
                INSERT INTO attenadance_weekly (
                    employee_code, company_code, present, weekoff, company_holiday,
                    day_name, attendance_date, work_hours, actual_hours, intime, outtime,
                    actual_intime, actual_outtime, workshift_id, department_code, approver,
                    status, createdon, createdby, updatedon, updatedby
                ) VALUES (
                    %s, %s, 1, NULL, NULL,
                    %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, NULL,
                    'pending', NOW(), %s, NOW(), %s
                )
            """
            cursor.execute(insert_query, [
                employee_code,
                company_code,
                day_name,
                attendance_date,
                work_hours,
                actual_hours,
                str(in_time),
                str(out_time),
                actual_intime,
                actual_outtime,
                workshift_id,
                department_code,
                user_id,
                user_id
            ])

            # Step 2: Get last inserted ID
            last_id = cursor.lastrowid

            # Step 3: Update attendance_id field to match the ID
            update_query = """
                UPDATE attenadance_weekly
                SET attendance_id = %s
                WHERE id = %s
            """
            cursor.execute(update_query, [last_id, last_id])

        except Exception as e:
            return Response({"error": f"Failed to insert into weekly table: {str(e)}"}, status=500)

        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['DELETE'])
def delete_attendance(request, attendance_id):
    """Delete an attendance record"""
    try:
        attendance = AttendanceDaily.objects.get(attendance_id=attendance_id)
        attendance.delete()
        return Response({"message": "Attendance record deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    except AttendanceDaily.DoesNotExist:
        return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)




@api_view(['POST'])
def change_password_api(request):
    print("Raw Body:", request.body)
    
    if not request.body:
        return Response({"error": "Empty request body"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return Response({"error": "Invalid JSON format"}, status=status.HTTP_400_BAD_REQUEST)

    mobile_no = data.get('mobile_no')
    new_password = data.get('new_password')
    confirm_password = data.get('confirm_password')

    if not mobile_no or not new_password or not confirm_password:
        return Response({"error": "Username, New Password, and Confirm Password are required"}, status=status.HTTP_400_BAD_REQUEST)

    if new_password != confirm_password:
        return Response({"error": "New Password and Confirm Password do not match"}, status=status.HTTP_400_BAD_REQUEST)

    user = Users.objects.filter(mobile_no=mobile_no).first()
    if not user:
        return Response({'error': 'User not found'}, status=status.HTTP_400_BAD_REQUEST)

    # Update user's password
    user.password = make_password(new_password)
    user.save()

    return Response({'message': 'Password changed successfully'}, status=status.HTTP_200_OK)

from django.db import DatabaseError
    
from django.contrib.auth.hashers import make_password
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
import json
from .models import Users, Contact, Candidate

@api_view(['POST'])
def reset_password_via_mobile(request):
    print("Raw Body:", request.body)

    if not request.body:
        return Response({"error": "Empty request body"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return Response({"error": "Invalid JSON format"}, status=status.HTTP_400_BAD_REQUEST)

    mobile_no = data.get('mobile_no')
    new_password = data.get('new_password')
    confirm_password = data.get('confirm_password')

    if not mobile_no:
        return Response({"error": "Mobile No is required"}, status=status.HTTP_400_BAD_REQUEST)


    contact = Contact.objects.filter(mobile_no=mobile_no).first()
    if not contact:
        return Response({'error': 'Mobile number not found'}, status=status.HTTP_400_BAD_REQUEST)

    print(f"🟢 Found Contact: ID={contact.contact_id}, User ID={contact.user_id}")  


    if not contact.user_id:
        return Response({'error': 'No user is linked to this mobile number'}, status=status.HTTP_400_BAD_REQUEST)


    user = Users.objects.filter(user_id=int(contact.user_id)).first()

    if not user:
        return Response({'error': f'No user found for this mobile number, user_id={contact.user_id}'}, status=status.HTTP_400_BAD_REQUEST)

    print(f"🟢 Found User: ID={user.user_id}, Username={user.username}") 


    if new_password and confirm_password:
        if new_password != confirm_password:
            return Response({"error": "New Password and Confirm Password do not match"}, status=status.HTTP_400_BAD_REQUEST)

        user.password = make_password(new_password)
        user.save()
        return Response({
            'message': 'Password changed successfully',
            'mobile_no': mobile_no
        }, status=status.HTTP_200_OK)

    return Response({'message': 'Mobile number verified. Proceed to change password.'}, status=status.HTTP_200_OK)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Employee, Designation, Department

@api_view(['GET'])
def get_employee_profile(request, employee_code):
    """Fetch and return employee profile details"""
    try:

        employee = Employee.objects.filter(employee_code=employee_code).first()
        if not employee:
            return Response({"message": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)


        full_name = f"{employee.employee_firstname or ''} {employee.employee_middlename or ''} {employee.employee_lastname or ''}".strip()


        designation_name = "Not Assigned"
        if employee.designation_id:
            designation = Designation.objects.filter(designation_id=employee.designation_id).first()
            if designation:
                designation_name = designation.designation_name


        department_name = "Not Assigned"
        if employee.department_code:
            department = Department.objects.filter(department_code=employee.department_code).first()
            if department:
                department_name = department.department_name


        response_data = {
            "name": full_name,
            "designation_name": designation_name,
            "department_name": department_name,
            "employee_joiningdate": employee.employee_joiningdate,
            "employee_totalexperiance": employee.employee_totalexperiance,
            "employee_qualification": employee.employee_qualification,
            "employee_email": employee.employee_email
        }

        return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from .models import AttenadanceWeekly

class AttendanceApprovaldetailsAPI(APIView):
    def get(self, request):
        """Fetch all attendance records with pagination."""
        weekly_attendance = AttenadanceWeekly.objects.all().order_by('-createdon')

        # Pagination - Show 100 records per page
        paginator = Paginator(weekly_attendance, 100)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        data = [
            {
                "attendance_id": att.attendance_id,
                "employee_code": att.employee_code,
                "company_code": att.company_code,
                "present": att.present,
                "weekoff": att.weekoff,
                "company_holiday": att.company_holiday,
                "day_name": att.day_name,
                "attendance_date": att.attendance_date,
                "work_hours": att.work_hours,
                "actual_hours": att.actual_hours,
                "intime": att.intime,
                "outtime": att.outtime,
                "actual_intime": att.actual_intime,
                "actual_outtime": att.actual_outtime,
                "approver": att.approver,
                "status": att.status,
                "created_on": att.createdon
            }
            for att in page_obj
        ]

        return Response({
            "message": "Attendance records fetched successfully.",
            "attendance_records": data,
            "pagination": {
                "current_page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_entries": paginator.count
            }
        }, status=status.HTTP_200_OK)

    def post(self, request, attendance_id=None):
        """Admin approves or rejects attendance for a specific employee."""
        data = request.data
        employee_code = data.get("employee_code")
        admin_action = data.get("admin_action", "").strip().lower()
        user_type = request.session.get("UserType")
        admin_id = request.session.get("UserId")

        # Ensure only Admin can approve/reject attendance records
        if user_type not in ["Admin", "admin"]:
            return Response({"message": "Unauthorized: Only admins can approve or reject attendance.", "status": "error"}, status=status.HTTP_403_FORBIDDEN)

        if not employee_code:
            return Response({"message": "Missing 'employee_code'.", "status": "error"}, status=status.HTTP_400_BAD_REQUEST)

        if admin_action not in ["approve", "reject"]:
            return Response({"message": "Invalid input. Admin must type 'approve' or 'reject'.", "status": "error"}, status=status.HTTP_400_BAD_REQUEST)

        # Retrieve attendance record based on ID (if provided) or employee_code
        filter_kwargs = {"attendance_id": attendance_id} if attendance_id else {"employee_code": employee_code}
        attendance = get_object_or_404(AttenadanceWeekly, **filter_kwargs)

        # Update status based on admin action
        new_status = "Approved" if admin_action == "approve" else "Rejected"
        attendance.status = new_status
        attendance.updatedby = request.session.get('UserId')
        attendance.save()

        updated_data = {
            "attendance_id": attendance.attendance_id,
            "employee_code": attendance.employee_code,
            "company_code": attendance.company_code,
            "present": attendance.present,
            "weekoff": attendance.weekoff,
            "company_holiday": attendance.company_holiday,
            "day_name": attendance.day_name,
            "attendance_date": attendance.attendance_date,
            "work_hours": attendance.work_hours,
            "actual_hours": attendance.actual_hours,
            "intime": attendance.intime,
            "outtime": attendance.outtime,
            "actual_intime": attendance.actual_intime,
            "actual_outtime": attendance.actual_outtime,
            "approver": attendance.approver,
            "status": attendance.status,
            "updated_by": admin_id,
            "created_on": attendance.createdon
        }

        return Response({
            "message": f"Admin (User ID: {admin_id}) updated attendance for Employee {employee_code} with '{admin_action}'.",
            "updated_record": updated_data,
            "status": "success"
        }, status=status.HTTP_200_OK)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from main.models import AttenadanceWeekly  # Assuming you have an Attendance model
from main.serializers import AttendanceSerializer  # Assuming you have a serializer for Attendance

class AttendanceApprovalAPI(APIView):
    def get(self, request, attendance_id, *args, **kwargs):
        """
        Fetch attendance details by attendance_id.
        """
        attendance = get_object_or_404(AttenadanceWeekly, id=attendance_id)
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, attendance_id, *args, **kwargs):
        """
        Update approval status of attendance.
        """
        attendance = get_object_or_404(AttenadanceWeekly, id=attendance_id)
        data = request.data  # Get request body data
        serializer = AttendanceSerializer(attendance, data=data, partial=True)
        
        if serializer.is_valid():
            serializer.save(updatedby = request.session.get('UserId'))
            return Response({"message": "Attendance updated successfully"}, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, attendance_id, *args, **kwargs):
        """
        Delete an attendance record.
        """
        attendance = get_object_or_404(AttenadanceWeekly, id=attendance_id)
        attendance.delete()
        return Response({"message": "Attendance record deleted"}, status=status.HTTP_204_NO_CONTENT)


class LeavecategoryAPI(APIView):
    def get(self, request, leavecategory_id=None):
        if leavecategory_id:
            leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
            serializer = LeavecategorySerializer(leavecategory)
            return Response(serializer.data, status=status.HTTP_200_OK)

        leavecategories = Leavecategory.objects.all().order_by('-createdon')
        paginator = Paginator(leavecategories, 10)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        serializer = LeavecategorySerializer(page_obj, many=True)
        return Response({
            "leavecategories": serializer.data,
            "pagination": {
                "current_page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_entries": paginator.count
            }
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = LeavecategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category added successfully", "leavecategory": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category updated successfully", "leavecategory": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        leavecategory.delete()
        return Response({"message": "Leave Category deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

class GetLeavecategoryAPI(APIView):
    def get(self, request):
        leavecategories = Leavecategory.objects.all().order_by('-createdon')
        paginator = Paginator(leavecategories, 10)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        serializer = LeavecategorySerializer(page_obj, many=True)
        return Response({
            "leavecategories": serializer.data,
            "pagination": {
                "current_page": page_obj.number,
                "total_pages": paginator.num_pages,
                "total_entries": paginator.count
            }
        }, status=status.HTTP_200_OK)

class AddLeavecategoryAPI(APIView):
    def post(self, request):
        serializer = LeavecategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category added successfully", "leavecategory": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EditLeavecategoryAPI(APIView):
    def get(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory)
        return Response({"leavecategory": serializer.data}, status=status.HTTP_200_OK)

    def put(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Leave Category updated successfully", "leavecategory": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteLeavecategoryAPI(APIView):
    def get(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        serializer = LeavecategorySerializer(leavecategory)
        return Response({"leavecategory": serializer.data}, status=status.HTTP_200_OK)
    
    def delete(self, request, leavecategory_id):
        leavecategory = get_object_or_404(Leavecategory, leavecategory_id=leavecategory_id)
        leavecategory.delete()
        return Response({"message": "Leave Category deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Leaveapplication, Leavecategory, Leavedetails, Employee

class LeaveApplicationListAPI(APIView):
    def get(self, request):
        leave_applications = Leaveapplication.objects.all()
        print(f"Total Leave Applications: {leave_applications.count()}")  # Debugging

        response_data = []

        for application in leave_applications:
            print(f"Processing Leave Application ID: {application.leaveapplication_id}")

            # Fetch related leave category
            leave_category = Leavecategory.objects.filter(leavecategory_id=application.leavecategory_id).first()
            leave_details = Leavedetails.objects.filter(leavedetails_id=application.leavedetails_id).first()
            employee = Employee.objects.filter(employee_code=application.employee_code).first()

            if not leave_category or not leave_details or not employee:
                print(f"Skipping application {application.leaveapplication_id} due to missing data")
                continue  # Skip incomplete records

            employee_name = f"{employee.employee_firstname} {employee.employee_middlename} {employee.employee_lastname}".strip()

            response_data.append({
                "leaveapplication_id": application.leaveapplication_id,
                "name": employee_name,  # Combined Employee Name
                "employee_code": employee.employee_code,
                "leavecategory": {
                    "leavecategory_id": leave_category.leavecategory_id,
                    "leavecategory_name": leave_category.leavecategory_name
                },
                "fromdate": application.fromdate,
                "todate": application.todate,
                "financialyear_id": application.financialyear_id,
                "reason": application.reason,
                "status": application.status,
                "approver": application.approver,
                "company_code": application.company_code,
                "leavedetails": {
                    "leavedetails_id": leave_details.leavedetails_id,
                    "count": leave_details.count
                }
            })

        return Response(
            {"message": "Leave applications retrieved successfully", "leave_applications": response_data}, 
            status=status.HTTP_200_OK
        )


    from django.core.exceptions import ObjectDoesNotExist

# class LeaveApplicationCreateAPI(APIView):
#     def post(self, request):
#         try:
#             # ✅ Get session details
#             employee_code = request.session.get("EmployeeCode")
#             company_code = request.session.get("CompanyCode")
#             user_id = request.session.get("UserId")

#             # ✅ Get JSON data
#             data = request.data
#             submit_type = data.get("submitType")

#             # ✅ Validate required fields
#             if not employee_code or not company_code or not user_id:
#                 return Response({"error": "Missing session details"}, status=status.HTTP_400_BAD_REQUEST)

#             if submit_type not in ["Save", "Update", "getToDelete"]:
#                 return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)


#             employee = get_object_or_404(Employee, employee_code=employee_code)

#             try:
#                 approver = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
#             except EmployeeRmDetails.DoesNotExist:
#                 return Response({"error": "Approver not found for the employee"}, status=status.HTTP_404_NOT_FOUND)


#             from_date_str = data.get("fromDate")
#             to_date_str = data.get("toDate")

#             if not from_date_str or not to_date_str:
#                 return Response({"error": "Missing fromDate or toDate"}, status=status.HTTP_400_BAD_REQUEST)


#             try:
#                 if " " in from_date_str:  
#                     from_date_obj = datetime.strptime(from_date_str, "%Y-%m-%d %H:%M:%S").date()
#                     to_date_obj = datetime.strptime(to_date_str, "%Y-%m-%d %H:%M:%S").date()
#                 else:  
#                     from_date_obj = datetime.strptime(from_date_str, "%Y-%m-%d").date()
#                     to_date_obj = datetime.strptime(to_date_str, "%Y-%m-%d").date()
#             except ValueError:
#                 return Response(
#                     {"error": "Invalid datetime format. Use YYYY-MM-DD HH:MM:SS"},
#                     status=status.HTTP_400_BAD_REQUEST
#                 )


#             count = (to_date_obj - from_date_obj).days + 1
#             if count < 1:
#                 return Response({"error": "Invalid date range"}, status=status.HTTP_400_BAD_REQUEST)


#             leavecategory_id = data.get("leavecategoryId")

#             if not leavecategory_id:
#                 return Response({"error": "Missing leavecategory_id"}, status=status.HTTP_400_BAD_REQUEST)


#             from .models import Leavecategory 

#             try:
#                 leave_category = Leavecategory.objects.get(id=leavecategory_id)
#             except ObjectDoesNotExist:
#                 return Response({"error": "Invalid leavecategory_id. No matching category found."},
#                                 status=status.HTTP_400_BAD_REQUEST)

#             # ==================== Handle Save Operation ====================
#             if submit_type == "Save":

#                 designation_id = employee.designation_id
#                 leave_details_data = {
#                     "leavecategory_id": leavecategory_id,
#                     "designation_id": designation_id,
#                     "count": count,
#                     "financialyear_id": data.get("financialyear_id"),
#                     "company_code": company_code,
#                     "createdby": user_id
#                 }

#                 leave_details_serializer = LeavedetailsSerializer(data=leave_details_data)

#                 if leave_details_serializer.is_valid():
#                     leave_details = leave_details_serializer.save()
#                 else:
#                     return Response(leave_details_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#                 leave_application_data = {
#                     "leavecategory_id": data.get("leavecategoryId"),
#                     "fromdate": from_date_obj,    
#                     "todate": to_date_obj,        
#                     "employee_code": employee_code,
#                     "company_code": company_code,
#                     "financialyear_id": data.get("financialyear_id"),
#                     "status": "Pending",
#                     "reason": data.get("reason"),
#                     "approver": approver,
#                     "createdby": user_id,
#                     "leavedetails_id": leave_details.leavedetails_id
#                 }

#                 leave_application_serializer = LeaveApplicationSerializer(data=leave_application_data)

#                 if leave_application_serializer.is_valid():
#                     leave_application = leave_application_serializer.save()

#                     return Response({
#                         "message": "Leave applied successfully",
#                         "application_id": leave_application.leaveapplication_id,
#                         "leavedetails_id": leave_details.leavedetails_id
#                     }, status=status.HTTP_201_CREATED)

#                 return Response(leave_application_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#             return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

#         except Exception as e:
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class LeaveApplicationRetrieveAPI(APIView):
    def get(self, request, leaveapplication_id):
        leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
        serializer = LeaveApplicationSerializer(leave_application)
        return Response(serializer.data, status=status.HTTP_200_OK)

class LeaveApplicationUpdateAPI(APIView):
    def get(self, request, leaveapplication_id):
        leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
        serializer = LeaveApplicationSerializer(leave_application)
        return Response(serializer.data, status=status.HTTP_200_OK)


    def put(self, request, leaveapplication_id):
        try:
            leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
            data = request.data

            leave_application.leavecategory_id = data.get('leavecategoryId')
            leave_application.fromdate = data.get('fromDate')
            leave_application.todate = data.get('toDate')
            leave_application.financialyear_id = data.get('financialyearId')
            leave_application.reason = data.get('reason')
            leave_application.status = "Pending"
            leave_application.updatedby = request.session.get('UserId')
            leave_application.save()

            leave_details = get_object_or_404(Leavedetails, leavedetails_id=leave_application.leavedetails_id)
            from_date_obj = datetime.strptime(data.get('fromDate'), '%Y-%m-%d')
            to_date_obj = datetime.strptime(data.get('toDate'), '%Y-%m-%d')
            count = (to_date_obj - from_date_obj).days + 1
            leave_details.count = count
            leave_details.updatedby = request.session.get("UserId")
            leave_details.save()

            return Response({"message": "Leave application updated successfully"}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class LeaveApplicationDeleteAPI(APIView):
    def get(self, request, leaveapplication_id):
        leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
        serializer = LeaveApplicationSerializer(leave_application)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, leaveapplication_id):
        try:
            leave_application = get_object_or_404(Leaveapplication, leaveapplication_id=leaveapplication_id)
            leave_details_id = leave_application.leavedetails_id
            leave_application.delete()
            Leavedetails.objects.filter(leavedetails_id=leave_details_id).delete()

            return Response({"message": "Leave application deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from .models import Leaveapplication
from .serializers import LeaveApplicationSerializer



# class LeaveApprovalAPI(APIView):

#     def post(self, request):
#         """Approve or Reject a Leave Application"""
#         data = request.data
#         print("Received Request Data:", data)  # Debugging line

#         # Extract required fields
#         application_id = data.get("applicationId")
#         submit_type = data.get("submitType", "").lower()
#         user_type = data.get("userType", "").lower()
#         employee_code = data.get("employeeCode")
#         company_code = data.get("companyCode")
#         user_id = data.get("userId")

#         # ✅ Check if required fields are present
#         if not application_id or not submit_type or not user_type or not employee_code or not company_code or not user_id:
#             return Response(
#                 {"status": "error", "message": "Missing required fields"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         # ✅ Allow only specific user types to approve/reject
#         allowed_roles = ["admin", "hr", "manager", "hmsadmin"]
#         if user_type not in allowed_roles:
#             return Response(
#                 {"status": "error", "message": "Permission denied. Only Admin, HR, Manager, or HMS Admin can approve/reject."},
#                 status=status.HTTP_403_FORBIDDEN
#             )

#         # ✅ Ensure submitType is valid
#         if submit_type not in ["approve", "reject"]:
#             return Response(
#                 {"status": "error", "message": "Invalid submitType. Use 'approve' or 'reject'."},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         # ✅ Check if leave application exists
#         try:
#             leave_application = Leaveapplication.objects.get(leaveapplication_id=application_id)
#         except Leaveapplication.DoesNotExist:
#             return Response(
#                 {"status": "error", "message": "Leave application not found."},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         # ✅ Set the status based on submitType
#         new_status = "Approved" if submit_type == "approve" else "Rejected"

#         # ✅ Update only the status and updatedby fields (preserving all other data)
#         leave_application.status = new_status
#         leave_application.updatedby = user_id
#         leave_application.save(update_fields=["status", "updatedby"])  # Prevents null fields

#         # ✅ Return success response
#         return Response(
#             {
#                 "status": "success",
#                 "message": f"Leave application {new_status.lower()} successfully",
#                 "applicationId": application_id,
#                 "newStatus": new_status
#             },
#             status=status.HTTP_200_OK
#         )

class LeaveApprovalAPI(APIView):

    def post(self, request):
        """Approve or Reject a Leave Application"""
        data = request.data
        print("Received Request Data:", data)  # Debugging line

        # ✅ Extract required fields
        application_id = data.get("applicationId")
        submit_type = data.get("submitType", "").lower()
        user_type = data.get("userType", "").lower()
        updatedby = data.get("updatedby")

        # ✅ Validate required fields
        if not all([application_id, submit_type, user_type, updatedby]):
            return Response(
                {"status": "error", "message": "Missing required fields"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Restrict approval/rejection to allowed roles
        allowed_roles = ["admin", "hr", "manager", "hmsadmin"]
        if user_type not in allowed_roles:
            return Response(
                {"status": "error", "message": "Permission denied. Only Admin, HR, Manager, or HMS Admin can approve/reject."},
                status=status.HTTP_403_FORBIDDEN
            )

        # ✅ Ensure valid submitType
        if submit_type not in ["approve", "reject"]:
            return Response(
                {"status": "error", "message": "Invalid submitType. Use 'approve' or 'reject'."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Fetch the leave application
        try:
            leave_application = Leaveapplication.objects.get(leaveapplication_id=application_id)
        except Leaveapplication.DoesNotExist:
            return Response(
                {"status": "error", "message": "Leave application not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        # ✅ Update only the required fields (preserving others)
        new_status = "Approved" if submit_type == "approve" else "Rejected"
        leave_application.status = new_status
        leave_application.updatedby = request.session.get("UserId")
        leave_application.save(update_fields=["status", "updatedby"])  # ✅ Prevents null fields

        # ✅ Return success response
        return Response(
            {
                "status": "success",
                "message": f"Leave application {new_status.lower()} successfully",
                "applicationId": application_id,
                "newStatus": new_status
            },
            status=status.HTTP_200_OK
        )
    

from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

class LeaveApprovalUpdateAPI(APIView):
    def post(self, request):
        """Approve or Reject pending leave applications"""

        # Get session user type
        user_type = request.session.get("UserType")

        # Only Admin or HR can approve/reject
        if user_type not in ["Admin", "admin", "HR"]:
            return Response({"error": "Unauthorized access"}, status=status.HTTP_403_FORBIDDEN)

        # Get request data
        data = request.data
        application_ids = data.get("leaveapplication_ids", [])  # List of leave application IDs
        new_status = data.get("status")  # "Approved" or "Rejected"

        # Validate status
        if new_status not in ["Approved", "Rejected"]:
            return Response({"error": "Invalid status. Use 'Approved' or 'Rejected'."}, status=status.HTTP_400_BAD_REQUEST)

        # Filter only pending applications
        pending_applications = Leaveapplication.objects.filter(leaveapplication_id__in=application_ids, status="Pending")

        if not pending_applications.exists():
            return Response({"message": "No pending leave applications found for the given IDs."}, status=status.HTTP_404_NOT_FOUND)

        # Update status
        pending_applications.update(status=new_status, updatedby=request.session.get("UserId"))

        return Response({"message": f"Leave applications successfully {new_status.lower()}."}, status=status.HTTP_200_OK)



class FinancialyearCreateAPIView(APIView):
    def post(self, request):
        serializer = FinancialyearSerializer(data=request.data)
        if serializer.is_valid():
            financial_year = serializer.save()
            financial_year.financialyear_id = financial_year.id
            financial_year.save(update_fields=['financialyear_id'])
            return Response(FinancialyearSerializer(financial_year).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class FinancialyearListAPIView(APIView):
    def get(self, request):
        financialyears = Financialyear.objects.all()
        serializer = FinancialyearSerializer(financialyears, many=True)
        return Response(serializer.data)


class FinancialyearEditAPIView(APIView):
    def get(self, request, financialyear_id):  # Changed from financialyear_id to pk
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        serializer = FinancialyearSerializer(financial_year)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, financialyear_id):  # Changed from financialyear_id to pk
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        serializer = FinancialyearSerializer(financial_year, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FinancialyearDeleteAPIView(APIView):
    def get(self, request, financialyear_id):  
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        serializer = FinancialyearSerializer(financial_year)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, financialyear_id):  
        financial_year = get_object_or_404(Financialyear, financialyear_id=financialyear_id)
        financial_year.delete()
        return Response({"message": "Financial year deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

class CompanyCreateAPIView(APIView):
    def post(self, request):
        serializer = CompanySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompanyListAPIView(APIView):
    def get(self, request):
        companies = Company.objects.all()
        serializer = CompanySerializer(companies, many=True)
        return Response(serializer.data)


class CompanyEditAPIView(APIView):
    def get(self, request, company_code):  
        company = get_object_or_404(Company, company_code=company_code)
        serializer = CompanySerializer(company)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, company_code):
        company = get_object_or_404(Company, company_code=company_code)
        serializer = CompanySerializer(company, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompanyDeleteAPIView(APIView):
    def get(self, request, company_code): 
        company = get_object_or_404(Company, company_code=company_code)
        serializer = CompanySerializer(company)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, company_code):  
        company = get_object_or_404(Company, company_code=company_code)
        company.delete()
        return Response({"message": "Company deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

import base64    

import base64
from django.utils import timezone
from django.contrib.auth.hashers import make_password
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
        
from django.utils import timezone
from django.db import transaction

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.contrib.auth.hashers import make_password
import base64

from .models import Employee, Users, Contact, EmployeePhoto  # Adjust this based on your app structure


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.contrib.auth.hashers import make_password
import base64


from .views import (
    send_employee_welcome_email,
    send_employee_whatsapp_message,
    send_employee_sms_message
)

class EmployeeListCreateAPIView(APIView):

    def post(self, request):
        data = request.data
        submit_type = data.get("submitType")

        if submit_type not in ["Save", "Update"]:
            return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)

        username = data.get('username')
        financialyearid = data.get('financialYearId')
        companyid = data.get('companyId')
        departmentid = data.get('departmentId')
        designationid = data.get('designationId')
        usertype_id = data.get('usertype_id')
        password = data.get('password')
        encrypted_password = make_password(password)
        divisionid = data.get('divisionId')
        employee_email = data.get('employeeEmail')
        domain = data.get('domain')

        # Handle base64 image
        employee_photo_data = data.get('image') or data.get('employeePhoto') or data.get('employee_photo')
        photo_binary = base64.b64decode(employee_photo_data) if employee_photo_data else None

        if submit_type == "Save":
            if Employee.objects.filter(employee_email=employee_email).exists():
                return Response({"error": "Employee email already exists"}, status=status.HTTP_400_BAD_REQUEST)

            employee = Employee.objects.create(
                employee_firstname=data.get("employeeFirstName"),
                employee_middlename=data.get("employeeMiddleName"),
                employee_lastname=data.get("employeeLastName"),
                employee_joiningdate=data.get("employeeJoiningDate"),
                employee_qualification=data.get("employeeQualification"),
                employee_totalexperiance=data.get("employeeTotalExperience"),
                employee_dob=data.get("employeeDob"),
                employee_gender=data.get("employeeGender"),
                employee_address1=data.get("employeeAddress1"),
                employee_address2=data.get("employeeAddress2"),
                employee_country=data.get("employeeCountry"),
                employee_state=data.get("employeeState"),
                employee_city=data.get("employeeCity"),
                employee_pincode=data.get("employeePincode"),
                employee_phone=data.get("employeePhone"),
                employee_mobile=data.get("employeeMobile"),
                employee_email=employee_email,
                employee_photo=photo_binary,
                employee_status=data.get("employeeStatus"),
                termination_date=data.get("terminationDate"),
                termination_reason=data.get("terminationReason"),
                financialyear_id=financialyearid,
                company_code=companyid,
                department_code=departmentid,
                designation_id=designationid,
                division_code=divisionid,
                usertype_id=usertype_id,
                createdby=request.session.get('UserId'),
            )
            employee.employee_code = f"SAN{employee.id:07d}"
            employee.save(update_fields=['employee_code'])

            user = Users.objects.create(
                username=username,
                email=employee_email,
                employee_code=employee.employee_code,
                password=encrypted_password,
                mobile_no=data.get("employeeMobile"),
                superuser=1,
                status=0,
                usertype_id=usertype_id,
                domain=domain,
                first_login=True,
                password_created_at=timezone.now()
            )
            user.user_id = user.id
            user.save(update_fields=['user_id'])

            contact = Contact.objects.create(
                first_name=data.get("employeeFirstName"),
                middle_name=data.get("employeeMiddleName"),
                last_name=data.get("employeeLastName"),
                email=employee_email,
                mobile_no=data.get("employeeMobile"),
            )
            contact.contact_id = contact.id
            contact.save(update_fields=['contact_id'])

            employee.contact_id = contact.contact_id
            employee.save(update_fields=['contact_id'])

            if photo_binary:
                EmployeePhoto.objects.create(
                    employee_code=employee.employee_code,
                    image=photo_binary,
                    uploaded_at=timezone.now()
                )

            # Save to second DB
            try:
                with transaction.atomic(using='second_db'):
                    employee_2nd = Employee.objects.using('second_db').create(
                        employee_firstname=employee.employee_firstname,
                        employee_middlename=employee.employee_middlename,
                        employee_lastname=employee.employee_lastname,
                        employee_joiningdate=employee.employee_joiningdate,
                        employee_qualification=employee.employee_qualification,
                        employee_totalexperiance=employee.employee_totalexperiance,
                        employee_dob=employee.employee_dob,
                        employee_gender=employee.employee_gender,
                        employee_address1=employee.employee_address1,
                        employee_address2=employee.employee_address2,
                        employee_country=employee.employee_country,
                        employee_state=employee.employee_state,
                        employee_city=employee.employee_city,
                        employee_pincode=employee.employee_pincode,
                        employee_phone=employee.employee_phone,
                        employee_mobile=employee.employee_mobile,
                        employee_email=employee.employee_email,
                        employee_photo=employee.employee_photo,
                        employee_status=employee.employee_status,
                        termination_date=employee.termination_date,
                        termination_reason=employee.termination_reason,
                        financialyear_id=employee.financialyear_id,
                        company_code=employee.company_code,
                        department_code=employee.department_code,
                        designation_id=employee.designation_id,
                        division_code=employee.division_code,
                        usertype_id=employee.usertype_id,
                        createdby=employee.createdby,
                        employee_code=employee.employee_code
                    )

                    user_2nd = Users.objects.using('second_db').create(
                        username=user.username,
                        email=user.email,
                        employee_code=user.employee_code,
                        password=user.password,
                        mobile_no=user.mobile_no,
                        superuser=user.superuser,
                        status=user.status,
                        usertype_id=user.usertype_id,
                        first_login=user.first_login,
                        domain=user.domain
                    )
                    user_2nd.user_id = user_2nd.id
                    user_2nd.save(update_fields=['user_id'])

                    contact_2nd = Contact.objects.using('second_db').create(
                        first_name=contact.first_name,
                        middle_name=contact.middle_name,
                        last_name=contact.last_name,
                        email=contact.email,
                        mobile_no=contact.mobile_no,
                    )
                    contact_2nd.contact_id = contact_2nd.id
                    contact_2nd.save(update_fields=['contact_id'])

                    employee_2nd.contact_id = contact_2nd.contact_id
                    employee_2nd.save(update_fields=['contact_id'])

                    if photo_binary:
                        EmployeePhoto.objects.using('second_db').create(
                            employee_code=employee.employee_code,
                            image=photo_binary,
                            uploaded_at=timezone.now()
                        )
            except Exception as e:
                return Response({"error": f"Second DB insert failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            # ✅ Communication logic
            try:
                sender_id = request.session.get("UserId")
                sender_code = request.session.get("EmployeeCode")

                # 📧 Email
                if employee_email and username and password:
                    sent_email = send_employee_welcome_email(
                        first_name=employee.employee_firstname,
                        username=username,
                        password=password,
                        to_email=employee_email,
                        company_code=companyid,
                        sender_user_id=sender_id,
                        sender_emp_code=sender_code
                    )
                    print(f"📧 Email sent: {sent_email}")
            except Exception as e:
                print(f"❌ Email error: {e}")

            try:
                # 📲 WhatsApp
                whatsapp_msg = (
                    f"👋 Hello {employee.employee_firstname},\n"
                    f"Welcome to our company. Your username is {username}.\n"
                    f"Check your email for login details!"
                )
                send_employee_whatsapp_message(
                    mobile_number=employee.employee_mobile,
                    message_body=whatsapp_msg,
                    company_code=companyid,
                    sender_user_id=sender_id,
                    sender_emp_code=sender_code,
                    receiver_user_id=None,
                    receiver_emp_code=None
                )
            except Exception as e:
                print(f"❌ WhatsApp error: {e}")

            try:
                # 📩 SMS
                sms_msg = (
                    f"Hello {employee.employee_firstname}, welcome to our team. "
                    f"Your login is {username}. Check your email for details."
                )
                send_employee_sms_message(
                    mobile_number=employee.employee_mobile,
                    message_body=sms_msg,
                    company_code=companyid,
                    sender_user_id=sender_id,
                    sender_emp_code=sender_code,
                    receiver_user_id=None,
                    receiver_emp_code=None
                )
            except Exception as e:
                print(f"❌ SMS error: {e}")

            return Response({
                "message": "Employee created successfully in both databases. Email, WhatsApp, and SMS sent.",
                "status_code": status.HTTP_201_CREATED,
                "employee_code": employee.employee_code
            }, status=status.HTTP_201_CREATED)

        elif submit_type == "Update":
            # Unchanged update logic...
            employee_id = data.get("employeeId")
            employee = get_object_or_404(Employee, id=employee_id)

            update_fields = [
                "employee_firstname", "employee_middlename", "employee_lastname", "employee_joiningdate",
                "employee_qualification", "employee_totalexperiance", "employee_dob", "employee_gender",
                "employee_address1", "employee_address2", "employee_country", "employee_state",
                "employee_city", "employee_pincode", "employee_phone", "employee_mobile",
                "employee_email", "employee_status", "termination_date", "termination_reason",
                "financialyear_id", "company_code", "department_code", "designation_id",
                "division_code", "usertype_id"
            ]

            for field in update_fields:
                value = data.get(field)
                if value is not None:
                    setattr(employee, field, value)

            if photo_binary:
                employee.employee_photo = photo_binary
                photo_obj, _ = EmployeePhoto.objects.get_or_create(employee_code=employee.employee_code)
                photo_obj.image = photo_binary
                photo_obj.uploaded_at = timezone.now()
                photo_obj.save()

                with transaction.atomic(using='second_db'):
                    photo_obj_2nd, _ = EmployeePhoto.objects.using('second_db').get_or_create(employee_code=employee.employee_code)
                    photo_obj_2nd.image = photo_binary
                    photo_obj_2nd.uploaded_at = timezone.now()
                    photo_obj_2nd.save()

            employee.updatedby = request.user.id
            employee.save()

            with transaction.atomic(using='second_db'):
                employee_2nd = get_object_or_404(Employee.objects.using('second_db'), employee_code=employee.employee_code)
                for field in update_fields:
                    setattr(employee_2nd, field, getattr(employee, field, None))
                if photo_binary:
                    employee_2nd.employee_photo = photo_binary
                employee_2nd.updatedby = request.user.id
                employee_2nd.save()

            return Response({
                "message": "Employee updated successfully",
                "status_code": status.HTTP_200_OK,
                "employee_code": employee.employee_code
            }, status=status.HTTP_200_OK)


class EmployeeProfileAPIView(APIView):
    def get(self, request, employee_code):
        employee = get_object_or_404(Employee, employee_code=employee_code)
        
        # Fetch employee contact details
        contact = Contact.objects.filter(id=employee.contact_id).first()

        # Fetch employee photo (convert binary to base64 for API response)
        try:
            employee_photo = EmployeePhoto.objects.get(employee_code=employee_code)
            photo_base64 = base64.b64encode(employee_photo.image).decode()
        except EmployeePhoto.DoesNotExist:
            photo_base64 = None

        response_data = {
            "employee_code": employee.employee_code,
            "financial_year_id": employee.financialyear_id,
            "company_id": employee.company_code,
            "department_id": employee.department_code,
            "designation_id": employee.designation_id,
            "division_id": employee.division_code,
            "user_type_id": employee.usertype_id,
            "employee_email": employee.employee_email,
            "created_by": employee.createdby,
            "updated_by": employee.updatedby,
            "contact": {
                "first_name": contact.first_name if contact else None,
                "middle_name": contact.middle_name if contact else None,
                "last_name": contact.last_name if contact else None,
                "email": contact.email if contact else None,
                "mobile_no": contact.mobile_no if contact else None
            },
            "employee_photo": photo_base64
        }

        return Response(response_data, status=status.HTTP_200_OK)



class EmployeeUpdateAPIView(APIView):
    def get(self, request, employee_code):
        """Fetch and return details of the employee before updating."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, employee_code):
        """Update employee details."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save(createdby = request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeDeleteAPIView(APIView):
    def get(self, request, employee_code):
        """Fetch and return details of the employee before deleting."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, employee_code):
        """Delete employee details."""
        employee = get_object_or_404(Employee, employee_code=employee_code)
        employee.delete()
        return Response({"message": "Employee deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from django.utils.timezone import now

class EmployeeProfileAPIView(APIView):
    def get(self, request, employee_code):
        employee = get_object_or_404(Employee, employee_code=employee_code)
        serializer = EmployeeSerializer(employee)

        try:
            employee_photo = EmployeePhoto.objects.get(employee_code=employee_code)
            photo = base64.b64encode(employee_photo.image).decode()
        except EmployeePhoto.DoesNotExist:
            photo = None

        return Response({"employee": serializer.data, "photo": photo}, status=status.HTTP_200_OK)

    def post(self, request, employee_code):
        try:
            employee_photo = EmployeePhoto.objects.get(employee_code=employee_code)
            employee_photo.image = request.FILES['image'].read()
            employee_photo.uploaded_at = now()
            employee_photo.save()
        except EmployeePhoto.DoesNotExist:
            EmployeePhoto.objects.create(
                employee_code=employee_code,
                image=request.FILES['image'].read(),
                uploaded_at=now()
            )
        return Response({"message": "Employee photo uploaded successfully"}, status=status.HTTP_201_CREATED)


class EmployeeListAPIView(APIView):
    def get(self, request):
        """Fetch and return details of all saved employees."""
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import EmployeeRmDetails, Employee
from .serializers import EmployeeRmDetailsSerializer

# ============================ Get Details API ===============================
@api_view(['GET'])
def get_employee_assignments(request):

    er_details = EmployeeRmDetails.objects.all()
    serializer = EmployeeRmDetailsSerializer(er_details, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
def assign_employee(request):
    data = request.data
    employee_codes = data.get("selectedIdsOfEmployees", [])
    rm_code = data.get("rm_code")
    am_code = data.get("am_code")
    user_id = request.session.get("UserId")

    if not employee_codes:
        return Response({"error": "No employee codes provided"}, status=status.HTTP_400_BAD_REQUEST)

    for employee_code in employee_codes:
        # ❌ Prevent self-assignment unless rm_code == am_code
        if employee_code == rm_code or employee_code == am_code:
            if not (rm_code == am_code and employee_code == rm_code):
                return Response(
                    {
                        "error": f"Employee {employee_code} cannot be assigned as their own RM/AM unless RM and AM are the same."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

        # ✅ Create or update the assignment
        er_details, created = EmployeeRmDetails.objects.get_or_create(employee_code=employee_code)
        er_details.rm_code = rm_code
        er_details.am_code = am_code
        er_details.updatedby = user_id
        er_details.createdby = user_id
        er_details.save()

    return Response({"message": "Assignments updated successfully"}, status=status.HTTP_200_OK)

# ============================ Delete API ===============================
@api_view(['DELETE'])
def delete_employee_assignment(request, employee_code):

    try:
        employee = Employee.objects.get(employee_code=employee_code)
    except Employee.DoesNotExist:
        return Response({
            "error": "Employee not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    

    assignment = EmployeeRmDetails.objects.filter(employee_code=employee_code).first()
    if not assignment:
        return Response({
            "error": "No assignment found for the given employee",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    

    serializer = EmployeeRmDetailsSerializer(assignment)
    assignment_data_before_deletion = serializer.data
    

    assignment.delete()
    
    return Response({
        "message": "Assignment deleted successfully",
        "employee_code": employee_code,
        "assignment_before_deletion": assignment_data_before_deletion
    }, status=status.HTTP_200_OK)





# @api_view(['POST'])
# def assign_employee_shift(request):

#     data = request.data
#     employeeCodes = data.get("employeeCodes", [])
#     workshiftId = data.get("workshiftId")
#     startDate = data.get("startDate")
#     endDate = data.get("endDate")
#     user_id = request.session.get("UserId")  

#     if not employeeCodes:
#         return Response({"error": "No employee codes provided"}, status=status.HTTP_400_BAD_REQUEST)

#     for employee_code in employeeCodes:

#         if EmployeeShift.objects.filter(employee_code=employee_code).exists():
#             shift_obj = EmployeeShift.objects.get(employee_code=employee_code)
#             shift_obj.workshift_id = workshiftId
#             shift_obj.startdate = startDate
#             shift_obj.enddate = endDate
#             shift_obj.updatedby = user_id
#             shift_obj.save()
#         else:
#             shift_obj = EmployeeShift.objects.create(
#                 employee_code=employee_code,
#                 workshift_id=workshiftId,
#                 startdate=startDate,
#                 enddate=endDate,
#                 createdby = request.session.get('UserId')
#             )

#             shift_obj.employeeshift_id = shift_obj.id
#             shift_obj.save()

#     return Response({"message": "Shift assigned successfully"}, status=status.HTTP_200_OK)


@api_view(['POST'])
def assign_employee_shift(request):
    data = request.data
    employeeCodes = data.get("employeeCodes")
    workshiftId = data.get("workshiftId")
    startDate = data.get("startDate")
    endDate = data.get("endDate")
    user_id = request.session.get("UserId")  

    if not employeeCodes:
        return Response({"error": "No employee codes provided"}, status=status.HTTP_400_BAD_REQUEST)

    for employee_code in employeeCodes:
        try:

            employee = Employee.objects.get(employee_code=employee_code)
            company_code = employee.company_code
            department_code = employee.department_code
        except Employee.DoesNotExist:
            return Response({"error": f"Employee with code {employee_code} not found"}, status=status.HTTP_400_BAD_REQUEST)


        shift_obj, created = EmployeeShift.objects.get_or_create(
            employee_code=employee_code,
            defaults={
                "workshift_id": workshiftId,
                "startdate": startDate,
                "enddate": endDate,
                "company_code": company_code,
                "department_code": department_code,
                "createdby": user_id
            }
        )

        if created:

            shift_obj.employeeshift_code = f"ESF{shift_obj.id:03d}"
            shift_obj.save(update_fields=["employeeshift_code"])
        else:
            # If shift already exists, update it
            shift_obj.workshift_id = workshiftId
            shift_obj.startdate = startDate
            shift_obj.enddate = endDate
            shift_obj.company_code = company_code
            shift_obj.department_code = department_code
            shift_obj.updatedby = user_id
            shift_obj.save()

    return Response({"message": "Shift assigned successfully"}, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_employee_shift_for_edit(request, employee_code):

    try:
        employee = Employee.objects.get(employee_code=employee_code)
    except Employee.DoesNotExist:
        return Response({
            "error": "Employee not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    
    try:
        assignment = EmployeeShift.objects.get(employee_code=employee_code)
    except EmployeeShift.DoesNotExist:
        return Response({
            "error": "Shift assignment not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    
    serializer = EmployeeShiftSerializer(assignment)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def delete_employee_shift(request, employee_code):

    from .models import Employee  
    try:
        employee = Employee.objects.get(employee_code=employee_code)
    except Employee.DoesNotExist:
        return Response({
            "error": "Employee not found",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)

    assignment = EmployeeShift.objects.filter(employee_code=employee_code).first()
    if not assignment:
        return Response({
            "error": "No shift assignment found for the given employee",
            "employee_code": employee_code
        }, status=status.HTTP_404_NOT_FOUND)
    
    serializer = EmployeeShiftSerializer(assignment)
    assignment_data_before_deletion = serializer.data
    
    assignment.delete()
    
    return Response({
        "message": "Shift assignment deleted successfully",
        "employee_code": employee_code,
        "assignment_before_deletion": assignment_data_before_deletion
    }, status=status.HTTP_200_OK)


@api_view(['PUT'])
def update_employee_shift(request):

    data = request.data
    employeeshiftId = data.get("employeeshiftId")
    workshiftId = data.get("workshiftId")
    startDate = data.get("startDate")
    endDate = data.get("endDate")
    user_id = request.session.get("UserId")

    if not employeeshiftId:
        return Response({"error": "employeeshiftId is required"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        shift_obj = EmployeeShift.objects.get(employeeshift_id=employeeshiftId)
    except EmployeeShift.DoesNotExist:
        return Response({"error": "Shift assignment not found"}, status=status.HTTP_404_NOT_FOUND)

    shift_obj.workshift_id = workshiftId
    shift_obj.startdate = startDate
    shift_obj.enddate = endDate
    shift_obj.updatedby = request.session.get("UserId")
    shift_obj.save()

    return Response({"message": "Shift updated successfully"}, status=status.HTTP_200_OK)

class EmployementStatusListView(APIView):

    def get(self, request, format=None):
        employementstatuses = Employementstatus.objects.all()
        serializer = EmployementstatusSerializer(employementstatuses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class EmployementStatusCreateView(APIView):

    def post(self, request, format=None):
        serializer = EmployementstatusSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# # ========== GET LIST API ==========
# class WeeklyoffListView(APIView):
#     """
#     API to get all weekly off records.
#     """
#     def get(self, request, format=None):
#         weeklyattendance = AttenadanceWeekly.objects.all()
#         serializer = WeeklyAttendanceListView(weeklyattendance, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET LIST API ==========
class WeeklyAttendanceListView(APIView):
     
     def get(self, request, format=None):
        weeklyattendance = AttenadanceWeekly.objects.all()
        serializer = AttenadanceWeeklySerializer(weeklyattendance, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class WeeklyAttendanceDetailView(APIView):
    def get(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            serializer = AttenadanceWeeklySerializer(weekly_attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class WeeklyAttendanceCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            employee_code = request.session.get("EmployeeCode")

            approver = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
            data['employee_code'] = employee_code
            data['approver'] = approver
            data['status'] = "Pending"

            serializer = AttenadanceWeeklySerializer(data=data)
            if serializer.is_valid():
                weekly_attendance = serializer.save()
                weekly_attendance.createdby = request.session.get('UserId')
                weekly_attendance.attendance_id = weekly_attendance.id
                weekly_attendance.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Approver not found"}, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Attendance record already exists"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class WeeklyAttendanceUpdateView(APIView):
    def get(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            serializer = AttenadanceWeeklySerializer(weekly_attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def put(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            data = request.data.copy()
            employee_code = request.session.get("EmployeeCode")

            approver = EmployeeRmDetails.objects.get(employee_code=employee_code).rm_code
            data['employee_code'] = employee_code
            data['approver'] = approver
            data['status'] = "Pending"

            serializer = AttenadanceWeeklySerializer(weekly_attendance, data=data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class WeeklyAttendanceDeleteView(APIView):

    def get(self, request, attendance_id, format=None):
        try:
            weekly_attendance = get_object_or_404(AttenadanceWeekly, attendance_id=attendance_id)
            serializer = AttenadanceWeeklySerializer(weekly_attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def delete(self, request, format=None):
        try:
            attendance_id = request.data.get("selectedIdsOfWeeklyAttendances")
            if not attendance_id:
                return Response({"error": "No attendance records selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = AttenadanceWeekly.objects.filter(attendance_id=attendance_id).delete()
            if deleted_count == 0:
                return Response({"error": "No matching attendance records found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Attendance records deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CHANGE STATUS API ==========
class WeeklyAttendanceStatusUpdateView(APIView):
    def patch(self, request, format=None):
        try:
            attendance_ids = request.data.get("selectedIdsOfWeeklyAttendances", [])
            status_value = request.data.get("status")

            if not attendance_ids:
                return Response({"error": "No attendance records selected for status update"}, status=status.HTTP_400_BAD_REQUEST)

            updated_count = AttenadanceWeekly.objects.filter(id__in=attendance_ids).update(status=status_value)
            if updated_count == 0:
                return Response({"error": "No matching records found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Status updated successfully"}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ========== UPDATE API ==========
class EmployementStatusUpdateView(APIView):
    def get(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========

class EmployementStatusDeleteView(APIView):

    def get(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        employementstatus.delete()
        return Response({"message": "Employement Status deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
# ========== GET SINGLE API ==========
class EmployementStatusDetailView(APIView):

    def get(self, request, employementstatus_id, format=None):
        employementstatus = get_object_or_404(Employementstatus, employementstatus_id=employementstatus_id)
        serializer = EmployementstatusSerializer(employementstatus)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET LIST API ==========
class WeeklyoffListView(APIView):
    """
    API to get all weekly off records.
    """
    def get(self, request, format=None):
        weeklyoffs = Weeklyoff.objects.all()
        serializer = WeeklyoffSerializer(weeklyoffs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API (By weeklyoff_id) ==========
class WeeklyoffDetailView(APIView):
    """
    API to get details of a single weekly off by weeklyoff_id.
    """
    def get(self, request, weeklyoff_id, format=None):
        weeklyoff = get_object_or_404(Weeklyoff, weeklyoff_id=weeklyoff_id)
        serializer = WeeklyoffSerializer(weeklyoff)
        return Response(serializer.data, status=status.HTTP_200_OK)



# ========== UPDATE API ==========
class WeeklyoffUpdateView(APIView):
    def get(self, request, weeklyoff_id, format=None):
        weeklyoff = get_object_or_404(Weeklyoff, weeklyoff_id=weeklyoff_id)
        serializer = WeeklyoffSerializer(weeklyoff)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, weeklyoff_id, format=None):
        weeklyoff = get_object_or_404(Weeklyoff, weeklyoff_id=weeklyoff_id)
        serializer = WeeklyoffSerializer(weeklyoff, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    


# ========== GET LIST API ==========
class LeavedetailsListView(APIView):

    def get(self, request, format=None):
        leavedetails = Leavedetails.objects.all()
        serializer = LeavedetailsSerializer(leavedetails, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class LeavedetailsDetailView(APIView):

    def get(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        serializer = LeavedetailsSerializer(leavedetails)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== CREATE API ==========
class LeavedetailsCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto set createdby
        
        serializer = LeavedetailsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== UPDATE API ==========
class LeavedetailsUpdateView(APIView):
    def get(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        serializer = LeavedetailsSerializer(leavedetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto set updatedby

        serializer = LeavedetailsSerializer(leavedetails, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========
class LeavedetailsDeleteView(APIView):

    def get(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        serializer = LeavedetailsSerializer(leavedetails)
        return Response(serializer.data, status=status.HTTP_200_OK)    

    def delete(self, request, leavedetails_id, format=None):
        leavedetails = get_object_or_404(Leavedetails, leavedetails_id=leavedetails_id)
        leavedetails.delete()
        return Response({"message": "Leave Details deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    


# =====================================
# ========== DEPARTMENT APIs ==========
# =====================================

class DepartmentListView(APIView):
    def get(self, request, format=None):
        departments = Department.objects.all()
        serializer = DepartmentSerializer(departments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DepartmentDetailView(APIView):
    def get(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DepartmentCreateView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = DepartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class DepartmentUpdateView(APIView):

    def get(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK) 
       
    def put(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')

        serializer = DepartmentSerializer(department, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DepartmentDeleteView(APIView):
    def get(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, department_code, format=None):
        department = get_object_or_404(Department, department_code=department_code)
        department.delete()
        return Response({"message": "Department deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ==================================
# ========== DIVISION APIs ==========
# ==================================

class DivisionListView(APIView):
    def get(self, request, format=None):
        divisions = Division.objects.all()
        serializer = DivisionSerializer(divisions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DivisionDetailView(APIView):
    def get(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        serializer = DivisionSerializer(division)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DivisionCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')

        serializer = DivisionSerializer(data=data)
        if serializer.is_valid():
            division = serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, format=None):
        divisions = Division.objects.all()
        serializer = DivisionSerializer(divisions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DivisionUpdateView(APIView):
    def get(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        serializer = DivisionSerializer(division)
        return Response(serializer.data, status=status.HTTP_200_OK)
        
    def put(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')

        serializer = DivisionSerializer(division, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DivisionDeleteView(APIView):
    def get(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        serializer = DivisionSerializer(division)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, division_code, format=None):
        division = get_object_or_404(Division, division_code=division_code)
        division.delete()
        return Response({"message": "Division deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# =====================================
# ========== DESIGNATION APIs ==========
# =====================================

class DesignationListView(APIView):
    def get(self, request, format=None):
        designations = Designation.objects.all()
        serializer = DesignationSerializer(designations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DesignationDetailView(APIView):
    def get(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, designation_id=designation_id)
        serializer = DesignationSerializer(designation)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DesignationCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')

        serializer = DesignationSerializer(data=data)
        if serializer.is_valid():
            designation = serializer.save()
            designation.designation_id = designation.id  # Auto-assigns ID
            designation.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DesignationUpdateView(APIView):
    def get(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, designation_id=designation_id)
        serializer = DesignationSerializer(designation)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, id=designation_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')

        serializer = DesignationSerializer(designation, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DesignationDeleteView(APIView):
    def get(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, designation_id=designation_id)
        serializer = DesignationSerializer(designation)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, designation_id, format=None):
        designation = get_object_or_404(Designation, id=designation_id)
        designation.delete()
        return Response({"message": "Designation deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

# ========== GET LIST API ==========
class AddloansListView(APIView):

    def get(self, request, format=None):
        loans = Addloans.objects.all()
        serializer = AddloansSerializer(loans, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class AddloansDetailView(APIView):

    def get(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        serializer = AddloansSerializer(loan)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class AddloansCreateView(APIView):
    
    def post(self, request, format=None):

        if not request.data:
            return Response({"error": "No data received"}, status=status.HTTP_400_BAD_REQUEST)

        data = request.data.copy()
        
        if Addloans.objects.filter(
            loantype_id=data.get('loantype_id'),
            loan_interestrate=data.get('loan_interestrate'),
            company_code=data.get('company_code'),  
            loan_remarks=data.get('loan_remarks'),
            financialyear_id=data.get('financialyear_id')
        ).exists():
            return Response({"error": "Loan already exists with this type and interest rate."}, status=status.HTTP_400_BAD_REQUEST)

 
        serializer = AddloansSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Print errors for debugging
        print("Serializer Errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== UPDATE API ==========
class AddloansUpdateView(APIView):
    def get(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        serializer = AddloansSerializer(loan)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = AddloansSerializer(loan, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class AddloansDeleteView(APIView):

    def get(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        serializer = AddloansSerializer(loan)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, addloans_id, format=None):
        loan = get_object_or_404(Addloans, addloans_id=addloans_id)
        loan.delete()
        return Response({"message": "Loan deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class EmailListView(APIView):

    def get(self, request, format=None):
        emails = Email.objects.all()
        serializer = EmailSerializer(emails, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class EmailDetailView(APIView):

    def get(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        serializer = EmailSerializer(email)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class EmailCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the email subject already exists
        if Email.objects.filter(email_subject=data.get('email_subject')).exists():
            return Response({"error": "Email with this subject already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = EmailSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class EmailUpdateView(APIView):
    def get(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        serializer = EmailSerializer(email)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = EmailSerializer(email, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# ========== DELETE API ==========

class EmailDeleteView(APIView):
    def get(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        serializer = EmailSerializer(email)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, email_id, format=None):
        email = get_object_or_404(Email, id=email_id)
        email.delete()
        return Response({"message": "Email deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class EventtypeListView(APIView):

    def get(self, request, format=None):
        eventtypes = Eventtype.objects.all()
        serializer = EventtypeSerializer(eventtypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class EventtypeDetailView(APIView):

    def get(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        serializer = EventtypeSerializer(eventtype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class EventtypeCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the event type name already exists
        if Eventtype.objects.filter(eventtype_name=data.get('eventtype_name')).exists():
            return Response({"error": "Event Type Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = EventtypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class EventtypeUpdateView(APIView):
    def get(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        serializer = EventtypeSerializer(eventtype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = EventtypeSerializer(eventtype, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class EventtypeDeleteView(APIView):

    def get(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        serializer = EventtypeSerializer(eventtype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, eventtype_id, format=None):
        eventtype = get_object_or_404(Eventtype, eventtype_id=eventtype_id)
        eventtype.delete()
        return Response({"message": "Event Type deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class LoantypeListView(APIView):

    def get(self, request, format=None):
        loantypes = Loantype.objects.all()
        serializer = LoantypeSerializer(loantypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class LoantypeDetailView(APIView):

    def get(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        serializer = LoantypeSerializer(loantype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

# ========== CREATE API ==========
class LoantypeCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the loan type name already exists
        if Loantype.objects.filter(loantype_name=data.get('loantype_name')).exists():
            return Response({"error": "Loantype Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = LoantypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class LoantypeUpdateView(APIView):

    def get(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        serializer = LoantypeSerializer(loantype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = LoantypeSerializer(loantype, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class LoantypeDeleteView(APIView):

    def get(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        serializer = LoantypeSerializer(loantype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, loantype_id, format=None):
        loantype = get_object_or_404(Loantype, loantype_id=loantype_id)
        loantype.delete()
        return Response({"message": "Loantype deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

# ========== GET LIST API ==========
class PayheadmasterListView(APIView):
    def get(self, request, format=None):
        payheadmasters = Payheadmaster.objects.all()
        serializer = PayheadmasterSerializer(payheadmasters, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class PayheadmasterDetailView(APIView):
    def get(self, request, payheadmaster_id, format=None):
        payheadmaster = get_object_or_404(Payheadmaster, id=payheadmaster_id)
        serializer = PayheadmasterSerializer(payheadmaster)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class PayheadmasterCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()
        data['createdby'] = request.session.get('UserId')  # Auto-set createdby

        # Check if the Pay Head Name already exists
        if Payheadmaster.objects.filter(payheadname=data.get('payheadname')).exists():
            return Response({"error": "Pay Head Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = PayheadmasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class PayheadmasterUpdateView(APIView):

    def put(self, request, payheadmaster_id, format=None):
        payheadmaster = get_object_or_404(Payheadmaster, id=payheadmaster_id)
        data = request.data.copy()
        data['updatedby'] = request.session.get('UserId')  # Auto-set updatedby

        serializer = PayheadmasterSerializer(payheadmaster, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
# ========== DELETE API ==========
class PayheadmasterDeleteView(APIView):

    def delete(self, request, payheadmaster_id, format=None):
        payheadmaster = get_object_or_404(Payheadmaster, id=payheadmaster_id)
        payheadmaster.delete()
        return Response({"message": "Pay Head Master deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class TaskmanagerListView(APIView):

    def get(self, request, format=None):
        taskmanagers = Taskmanager.objects.all()
        serializer = TaskmanagerSerializer(taskmanagers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class TaskmanagerDetailView(APIView):

    def get(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        serializer = TaskmanagerSerializer(taskmanager)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
from .views import send_custom_email  

# ========== UPDATE API ==========
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Taskmanager
from .serializers import TaskmanagerSerializer
import copy


class TaskmanagerUpdateView(APIView):

    def get(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        serializer = TaskmanagerSerializer(taskmanager)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, task_id, format=None):
        old_task = get_object_or_404(Taskmanager, id=task_id)

        try:
            new_task = Taskmanager()
            new_task.task_id = old_task.task_id

            new_task.task_description = request.data.get("task_description")
            new_task.assigned_to = request.data.get("assigned_to")
            new_task.task_status = request.data.get("task_status")
            new_task.date_timestap = request.data.get("date_timestap")
            new_task.deadline_date = request.data.get("deadline_date")
            new_task.notes = request.data.get("notes")
            new_task.address = request.data.get("address")
            new_task.taskpriority = request.data.get("taskpriority")
            new_task.updatedon = timezone.now()
            new_task.updatedby = request.data.get("updatedby")
            new_task.createdon = timezone.now()
            new_task.createdby = request.data.get("updatedby")
            new_task.status = "Open"

            # ✅ Convert latitude and longitude safely
            latitude = request.data.get("latitude")
            longitude = request.data.get("longitude")

            try:
                new_task.latitude = float(latitude) if latitude else None
            except ValueError:
                new_task.latitude = None

            try:
                new_task.longitude = float(longitude) if longitude else None
            except ValueError:
                new_task.longitude = None

            # Save new version
            new_task.save()

            serializer = TaskmanagerSerializer(new_task)
            return Response({
                "message": "✅ Task updated by creating a new version.",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                "error": f"❌ Failed to create new task version: {str(e)}"
            }, status=status.HTTP_400_BAD_REQUEST)


class TaskmanageremployeeUpdateView(APIView):
    def put(self, request, task_id, format=None):
        task = get_object_or_404(Taskmanager, id=task_id)
        serializer = TaskmanagerSerializer(task, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(["GET"])
def task_history_view(request, task_id):
    history = Taskmanager.objects.filter(task_id=task_id).order_by("-updatedon")
    serializer = TaskmanagerSerializer(history, many=True)
    return Response(serializer.data)

# ========== DELETE API ==========
class TaskmanagerDeleteView(APIView):

    def get(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        serializer = TaskmanagerSerializer(taskmanager)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, task_id, format=None):
        taskmanager = get_object_or_404(Taskmanager, id=task_id)
        taskmanager.delete()
        return Response({"message": "Task deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class TodoListView(APIView):

    def get(self, request, format=None):
        todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class TodoDetailView(APIView):

    def get(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        serializer = TodoSerializer(todo)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class TodoCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Todo Subject already exists
        if Todo.objects.filter(todo_subject=data.get('todo_subject')).exists():
            return Response({"error": "Todo subject already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = TodoSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class TodoUpdateView(APIView):
    def get(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        serializer = TodoSerializer(todo)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        serializer = TodoSerializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# ========== DELETE API ==========
class TodoDeleteView(APIView):

    def get(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_idid=todo_id)
        serializer = TodoSerializer(todo)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, todo_id, format=None):
        todo = get_object_or_404(Todo, todo_id=todo_id)
        todo.delete()
        return Response({"message": "Todo deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class UsertypeListView(APIView):

    def get(self, request, format=None):
        usertypes = Usertype.objects.all()
        serializer = UsertypeSerializer(usertypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class UsertypeDetailView(APIView):

    def get(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class UsertypeCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Usertype Name already exists
        if Usertype.objects.filter(usertype_name=data.get('usertype_name')).exists():
            return Response({"error": "Usertype Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = UsertypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class UsertypeUpdateView(APIView):

    def get(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class UsertypeDeleteView(APIView):

    def get(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        serializer = UsertypeSerializer(usertype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, usertype_id, format=None):
        usertype = get_object_or_404(Usertype, usertype_id=usertype_id)
        usertype.delete()
        return Response({"message": "Usertype deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class WorkshiftListView(APIView):

    def get(self, request, format=None):
        workshifts = Workshift.objects.all()
        serializer = WorkshiftSerializer(workshifts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API ==========
class WorkshiftDetailView(APIView):

    def get(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# ========== CREATE API ==========
class WorkshiftCreateView(APIView):

    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Workshift Name already exists
        if Workshift.objects.filter(workshift_name=data.get('workshift_name')).exists():
            return Response({"error": "Workshift Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = WorkshiftSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class WorkshiftUpdateView(APIView):
    def get(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# ========== DELETE API ==========
class WorkshiftDeleteView(APIView):
    def get(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        serializer = WorkshiftSerializer(workshift)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, workshift_id, format=None):
        workshift = get_object_or_404(Workshift, workshift_id=workshift_id)
        workshift.delete()
        return Response({"message": "Workshift deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.response import Response
from rest_framework import generics
from rest_framework import status
from django.db import connection, IntegrityError, DatabaseError
from main.models import Salarydetail, Employee
from main.serializers import SalaryDetailSerializer
from django.shortcuts import get_object_or_404

class PayrollListView(generics.ListAPIView):
    queryset = Salarydetail.objects.all().order_by('-id')
    serializer_class = SalaryDetailSerializer




class PayrollCreateView(generics.CreateAPIView):
    serializer_class = SalaryDetailSerializer

    def create(self, request, *args, **kwargs):
        month = request.data.get("month")
        year = request.data.get("year")


        if Salarydetail.objects.filter(month=month, year=year).exists():
            return Response(
                {"error": f"Payroll for {month}/{year} already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            employees = Employee.objects.all()

            with connection.cursor() as cursor:
                for employee in employees:
                    sql_call = 'CALL CalculateAndInsertNew(%s, %s, %s)'
                    cursor.execute(sql_call, (employee.employee_code, month, year))

            return Response({"message": f"Payroll processing completed for {month}/{year}."}, status=status.HTTP_201_CREATED)

        except IntegrityError as e:
            return Response({"error": f"Integrity error: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)

        except DatabaseError as e:
            return Response({"error": f"Database error: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PayrollDeleteView(generics.DestroyAPIView):
    queryset = Salarydetail.objects.all()
    serializer_class = SalaryDetailSerializer

    def delete(self, request, *args, **saldetails_id):
        salary_detail = get_object_or_404(Salarydetail, saldetails_id=saldetails_id['saldetails_id'])
        salary_detail.delete()
        return Response({"message": "Payroll entry deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ========== GET LIST API ==========
class PayabletypeListView(APIView):
    def get(self, request, format=None):
        payabletypes = Payabletype.objects.all()
        serializer = PayabletypeSerializer(payabletypes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class PayabletypeDetailView(APIView):
    def get(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
class PayabletypeCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Payable Type Name already exists
        if Payabletype.objects.filter(payabletype_name=data.get('payabletype_name')).exists():
            return Response({"error": "Payable Type Name already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = PayabletypeSerializer(data=data)
        if serializer.is_valid():
            serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class PayabletypeUpdateView(APIView):
    def get(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class PayabletypeDeleteView(APIView):
    def get(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        serializer = PayabletypeSerializer(payabletype)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, payabletype_id, format=None):
        payabletype = get_object_or_404(Payabletype, payabletype_id=payabletype_id)
        payabletype.delete()
        return Response({"message": "Payable Type deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class AssignLoanListView(APIView):
    def get(self, request, format=None):
        assignloans = Assignloan.objects.all()
        serializer = AssignloanSerializer(assignloans, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class AssignLoanDetailView(APIView):
    def get(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
class AssignLoanCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()

        # Check if the Employee ID already has a loan assigned
        if Assignloan.objects.filter(employee_code=data.get('employee_code')).exists():
            return Response({"error": "Employee ID already exists."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = AssignloanSerializer(data=data)
        if serializer.is_valid():
            assignloan = serializer.save(createdby=request.session.get('UserId'))
            assignloan.assignloan_id = assignloan.id  # Ensure ID is set
            assignloan.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class AssignLoanUpdateView(APIView):
    def get(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class AssignLoanDeleteView(APIView):
    def get(self, request, assignloan_id, format=None): 
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        serializer = AssignloanSerializer(assignloan)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, assignloan_id, format=None):
        assignloan = get_object_or_404(Assignloan, assignloan_id=assignloan_id)
        assignloan.delete()
        return Response({"message": "assignloan deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# ========== GET LIST API ==========
class BankDetailsListView(APIView):
    def get(self, request, format=None):
        bankdetails = Bankdetails.objects.all()
        serializer = BankdetailsSerializer(bankdetails, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class BankDetailsDetailView(APIView):
    def get(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========
class BankDetailsCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        serializer = BankdetailsSerializer(data=data)
        if serializer.is_valid():
            bankdetails = serializer.save(createdby=request.session.get('UserId'))
            bankdetails.bankdetails_id = bankdetails.id  # Ensure ID is set
            bankdetails.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class BankDetailsUpdateView(APIView):
    def get(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class BankDetailsDeleteView(APIView):
    def get(self, request, bankdetails_id, format=None):
        bankdetails = get_object_or_404(Bankdetails, bankdetails_id=bankdetails_id)
        serializer = BankdetailsSerializer(bankdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, format=None):
        bankdetails_ids = request.data.get("selectedIdsOfBankdetails", [])
        try:
            Bankdetails.objects.filter(id__in=bankdetails_ids).delete()
            return Response({"message": "Bank Details deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except:
            return Response({"error": "Cannot delete selected Bank Details"}, status=status.HTTP_400_BAD_REQUEST)

import calendar

# ========== GET LIST API ==========
class EmployeeSalaryListView(APIView):
    def get(self, request, format=None):
        employeesalary = Employeesalary.objects.all()
        months = list(calendar.month_name)[1:]
        current_month = datetime.now().strftime('%B')
        serializer = EmployeesalarySerializer(employeesalary, many=True)
        return Response(
            {
                "employeesalary": serializer.data,
                "months": months,
                "current_month": current_month,
            },
            status=status.HTTP_200_OK
        )

# ========== GET SINGLE API ==========
class EmployeeSalaryDetailView(APIView):
    def get(self, request, employeesalary_id, format=None):
        employeesalary = get_object_or_404(Employeesalary, employeesalary_id=employeesalary_id)
        serializer = EmployeesalarySerializer(employeesalary)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========

# ========== UPDATE API ==========
class EmployeeSalaryUpdateView(APIView):
    def get(self, request, employeesalary_id, format=None):
        employeesalary = get_object_or_404(Employeesalary, employeesalary_id=employeesalary_id)
        serializer = EmployeesalarySerializer(employeesalary)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, employeesalary_id, format=None):
        employeesalary = get_object_or_404(Employeesalary, employeesalary_id=employeesalary_id)
        serializer = EmployeesalarySerializer(employeesalary, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# ========== CREATE API ==========
class PfDetailsCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        employee_code = data.get('employee_code')

        if Pfdetails.objects.filter(employee_code=employee_code).exists():
            return Response({"error": "Employee PF details already exist"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = PfdetailsSerializer(data=data)
        if serializer.is_valid():
            pfdetails = serializer.save()
            pfdetails.pfdetails_id = pfdetails.id  # Ensure ID is set
            pfdetails.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class PfDetailsUpdateView(APIView):
    def get(self, request, pfdetails_id, format=None):
        pfdetails = get_object_or_404(Pfdetails, pfdetails_id=pfdetails_id)
        serializer = PfdetailsSerializer(pfdetails)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, pfdetails_id, format=None):
        pfdetails = get_object_or_404(Pfdetails, pfdetails_id=pfdetails_id)
        serializer = PfdetailsSerializer(pfdetails, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========
class PfDetailsDeleteView(APIView):
    def get(self, request, pfdetails_id, format=None):
        pfdetails = get_object_or_404(Pfdetails, pfdetails_id=pfdetails_id)
        serializer = PfdetailsSerializer(pfdetails)
        return Response(serializer.data, status=status.HTTP_200_OK) 

    def delete(self, request, format=None):
        
        pfdetails_id = request.data.get("selectedIdsOfPfdetails")
        try:
            Pfdetails.objects.filter(id=pfdetails_id).delete()
            return Response({"message": "PF details deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except:
            return Response({"error": "Cannot delete selected PF details"}, status=status.HTTP_400_BAD_REQUEST)


# ========== GET LIST API ==========
class SalaryDetailsListView(APIView):
    def get(self, request, format=None):
        salarydetails = Salarydetails.objects.all()
        serializer = SalarydetailsSerializer(salarydetails, many=True)
        return Response({"salarydetails": serializer.data}, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========
class SalaryDetailsDetailView(APIView):
    def get(self, request, salarydetails_id, format=None):
        salarydetails = get_object_or_404(Salarydetails, salarydetails_id=salarydetails_id)
        serializer = SalarydetailsSerializer(salarydetails)
        return Response(serializer.data, status=status.HTTP_200_OK)




from django.core.exceptions import ObjectDoesNotExist

# ========== GET LIST API ==========
class JobDetailsListView(APIView):
    def get(self, request, format=None):
        try:
            jobdetails = Jobdetails.objects.all()
            serializer = JobdetailsSerializer(jobdetails, many=True)
            return Response({"jobdetails": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== GET SINGLE API ==========
class JobDetailsDetailView(APIView):
    def get(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class JobDetailsCreateView(APIView):
    def post(self, request, format=None):
        serializer = JobdetailsSerializer(data=request.data)
        if serializer.is_valid():
            jobdetails = serializer.save(createdby=request.session.get('UserId'))
            jobdetails.Jobdetails_id = jobdetails.id
            jobdetails.save(update_fields=['Jobdetails_id'])
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========
class JobDetailsUpdateView(APIView):

    def get(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class JobDetailsDeleteView(APIView):

    def get(self, request, jobdetails_id, format=None):
        try:
            jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
            serializer = JobdetailsSerializer(jobdetails)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job details not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, jobdetails_id):  # FIXED: Changed from Jobdetails_id to jobdetails_id
        jobdetails = get_object_or_404(Jobdetails, Jobdetails_id=jobdetails_id)
        jobdetails.delete()
        return Response({"message": "Jobdetails deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



# ========== GET LIST API ==========
class JobTitleListView(APIView):
    def get(self, request, format=None):
        try:
            jobtitles = Jobtitle.objects.all()
            serializer = JobtitleSerializer(jobtitles, many=True)
            return Response({"jobtitles": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== GET SINGLE API ==========
class JobTitleDetailView(APIView):
    def get(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class JobTitleCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            if Jobtitle.objects.filter(jobtitle_title=data.get("jobtitle_title")).exists():
                return Response({"error": "Job title already exists"}, status=status.HTTP_400_BAD_REQUEST)

            serializer = JobtitleSerializer(data=data)
            if serializer.is_valid():
                jobtitle = serializer.save(createdby=request.session.get('UserId'))
                jobtitle.jobtitle_id = jobtitle.id  # Ensure ID is set
                jobtitle.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Duplicate job title entry"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class JobTitleUpdateView(APIView):

    def get(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class JobTitleDeleteView(APIView):

    def get(self, request, jobtitle_id, format=None):
        try:
            jobtitle = get_object_or_404(Jobtitle, jobtitle_id=jobtitle_id)
            serializer = JobtitleSerializer(jobtitle)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Job title not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, format=None):
        try:
            jobtitle_ids = request.data.get("selectedIdsOfJobtitle", [])
            if not jobtitle_ids:
                return Response({"error": "No job titles selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = Jobtitle.objects.filter(id__in=jobtitle_ids).delete()
            if deleted_count == 0:
                return Response({"error": "No matching job titles found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Job titles deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ========== GET LIST API ==========
class VacancyListView(APIView):
    def get(self, request, format=None):
        try:
            vacancies = Vacancy.objects.all()
            serializer = VacancySerializer(vacancies, many=True)
            return Response({"vacancies": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== GET SINGLE API ==========
class VacancyDetailView(APIView):
    def get(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== CREATE API ==========
class VacancyCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()
            if Vacancy.objects.filter(vacancy_name=data.get("vacancy_name")).exists():
                return Response({"error": "Vacancy name already exists"}, status=status.HTTP_400_BAD_REQUEST)

            serializer = VacancySerializer(data=data)
            if serializer.is_valid():
                vacancy = serializer.save(createdby=request.session.get('UserId'))
                vacancy.vacancy_id = vacancy.id  # Ensure ID is set
                vacancy.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Duplicate vacancy entry"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== UPDATE API ==========
class VacancyUpdateView(APIView):


    def get(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def put(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updatedby=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ========== DELETE API ==========
class VacancyDeleteView(APIView):

    def get(self, request, vacancy_id, format=None):
        try:
            vacancy = get_object_or_404(Vacancy, vacancy_id=vacancy_id)
            serializer = VacancySerializer(vacancy)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Vacancy not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def delete(self, request, format=None):
        try:
            vacancy_ids = request.data.get("selectedIdsOfVacancy", [])
            if not vacancy_ids:
                return Response({"error": "No vacancies selected for deletion"}, status=status.HTTP_400_BAD_REQUEST)

            deleted_count, _ = Vacancy.objects.filter(id__in=vacancy_ids).delete()
            if deleted_count == 0:
                return Response({"error": "No matching vacancies found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"message": "Vacancies deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class SettingsListView(APIView):
    def get(self, request, format=None):
        settings = Settings.objects.all()
        serializer = SettingsSerializer(settings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class SettingsDetailView(APIView):
    def get(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data, status=status.HTTP_200_OK)

class SettingsCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()

        if Settings.objects.filter(
            setting_name=data.get('setting_name'),
            module_id=data.get('module_id'),
            submodule_id=data.get('submodule_id'),
            activity_id=data.get('activity_id'),
        ).exists():
            return Response({"error": "Setting already exists"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = SettingsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SettingsUpdateView(APIView):

    def get(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        data = request.data.copy()

        serializer = SettingsSerializer(setting, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SettingsDeleteView(APIView):

    def get(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def delete(self, request, setting_id, format=None):
        setting = get_object_or_404(Settings, setting_id=setting_id)
        setting.delete()
        return Response({"message": "Setting deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



class CountriesListView(APIView):
    def get(self, request, format=None):
        countries = Countries.objects.all()
        serializer = CountriesSerializer(countries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CountriesDetailView(APIView):
    def get(self, request, country_id, format=None):
        country = get_object_or_404(Countries, id=country_id)
        serializer = CountriesSerializer(country)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CountriesCreateView(APIView):
    def post(self, request, format=None):
        serializer = CountriesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CountriesUpdateView(APIView):
    def get(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        serializer = CountriesSerializer(country)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        serializer = CountriesSerializer(country, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CountriesDeleteView(APIView):
    def get(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        serializer = CountriesSerializer(country)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, country_code, format=None):
        country = get_object_or_404(Countries, country_code=country_code)
        country.delete()
        return Response({"message": "Country deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    

class StatesListView(APIView):
    def get(self, request, format=None):
        states = States.objects.all()
        serializer = StatesSerializer(states, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class StatesDetailView(APIView):
    def get(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state)
        return Response(serializer.data, status=status.HTTP_200_OK)

class StatesCreateView(APIView):
    def post(self, request, format=None):
        serializer = StatesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StatesUpdateView(APIView):
    def get(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StatesDeleteView(APIView):
    def get(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        serializer = StatesSerializer(state)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, state_code, format=None):
        state = get_object_or_404(States, state_code=state_code)
        state.delete()
        return Response({"message": "State deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
class CitiesListView(APIView):
    def get(self, request, format=None):
        cities = Cities.objects.all()
        serializer = CitiesSerializer(cities, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CitiesDetailView(APIView):
    def get(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CitiesCreateView(APIView):
    def post(self, request, format=None):
        serializer = CitiesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CitiesUpdateView(APIView):
    def get(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CitiesDeleteView(APIView):
    def get(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        serializer = CitiesSerializer(city)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, city_code, format=None):
        city = get_object_or_404(Cities, city_code=city_code)
        city.delete()
        return Response({"message": "City deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

class VerifyMobileNumberAPIView(APIView):
    def post(self, request):
        mobile_no = request.data.get("mobileNo")

        if not mobile_no:
            return Response({"error": "Mobile number is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = Users.objects.get(mobile_no=mobile_no)
            return Response({
                "message": "Mobile number verified",
                "username": user.username,
                "employee_code": user.employee_code
            }, status=status.HTTP_200_OK)
        except Users.DoesNotExist:
            return Response({"message": "Mobile number not found"}, status=status.HTTP_404_NOT_FOUND)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import AttendanceDailySerializer
from .models import AttendanceDaily, Employee, EmployeeShift, AttendancePhotos
import base64

# class CreateDailyAttendanceAPIView(APIView):
#     """Create a new attendance record with auto department & shift assignment"""

#     def post(self, request, *args, **kwargs):
#         # Deserialize the request data using the AttendanceDailySerializer
#         serializer = AttendanceDailySerializer(data=request.data, context={'request': request})

#         if serializer.is_valid():
#             employee_code = serializer.validated_data.get('employee_code')

#             if not employee_code:
#                 return Response({"error": "Employee code is missing or invalid."}, status=status.HTTP_400_BAD_REQUEST)

#             try:
#                 # Fetch the employee details
#                 employee = Employee.objects.get(employee_code=employee_code)
#                 department_code = employee.department_code
#             except Employee.DoesNotExist:
#                 return Response({"error": f"Employee with code {employee_code} does not exist."}, status=status.HTTP_400_BAD_REQUEST)

#             try:
#                 # Fetch the workshift details
#                 employee_shift = EmployeeShift.objects.get(employee_code=employee_code)
#                 workshift_id = employee_shift.workshift_id
#             except EmployeeShift.DoesNotExist:
#                 workshift_id = None

#             try:
#                 # Fetch company code from Employee table
#                 company_code = employee.company_code
#             except Employee.DoesNotExist:
#                 company_code = None

#             # Create the attendance record
#             instance = AttendanceDaily.objects.create(
#                 **serializer.validated_data,
#                 department_code=department_code,
#                 workshift_id=workshift_id,
#                 company_code=company_code,
#             )

#             # Refresh the instance to get the updated fields (including attendance_id)
#             instance.refresh_from_db()

#             # Set the attendance_id after creation
#             instance.attendance_id = instance.id
#             instance.save(update_fields=['attendance_id'])

#             # Handle the attendance photos if provided
#             attendance_photos_data = request.data.get('attendance_photos')
#             if attendance_photos_data:
#                 for photo_data in attendance_photos_data:
#                     photo_base64 = photo_data.get('photo')
#                     photo_binary = base64.b64decode(photo_base64) if photo_base64 else None

#                     # Create an AttendancePhotos instance
#                     AttendancePhotos.objects.create(
#                         employee_code=instance.employee_code,
#                         photo=photo_binary,
#                         address=photo_data.get('address'),
#                         attendance_id=instance.attendance_id
#                     )

#             # Return the response with the serialized data, including all fields
#             return Response(AttendanceDailySerializer(instance).data, status=status.HTTP_201_CREATED)

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class AttendanceCreateView(APIView):
    def post(self, request):
        attendance_date = request.data.get('date')
        employee_code = request.data.get('employee_code')

        if not attendance_date or not employee_code:
            return Response({"error": "Missing date or employee_code."}, status=status.HTTP_400_BAD_REQUEST)

        # ✅ Convert date string to Python date
        try:
            attendance_date_obj = datetime.strptime(attendance_date, "%Y-%m-%d").date()
        except ValueError:
            return Response({"error": "Invalid date format. Use YYYY-MM-DD."}, status=status.HTTP_400_BAD_REQUEST)

        # 1️⃣ ✅ Company Holiday Check
        if CompanyHolidayMaster.objects.filter(holiday_date=attendance_date_obj).exists():
            return Response({"error": "❌ Cannot mark attendance on a company holiday."}, status=status.HTTP_400_BAD_REQUEST)

        full_day_leave_exists = Leaveapplication.objects.filter(
            employee_code=employee_code,
            status="Approved",
            fromdate__lte=attendance_date_obj,
            todate__gte=attendance_date_obj,
            duration__iexact="full day"
        ).exists()

        if full_day_leave_exists:
            return Response({"error": "❌ Cannot mark attendance. Employee is on approved full-day leave."}, status=status.HTTP_400_BAD_REQUEST)

        weekday_name = attendance_date_obj.strftime('%A')  
        if EmpWeeklyOff.objects.filter(
            employee_code=employee_code,
            from_date__lte=attendance_date_obj,
            to_date__gte=attendance_date_obj,
            week_off__icontains=weekday_name
        ).exists():
            return Response({"error": f"❌ Cannot mark attendance on a weekly off: {weekday_name}."}, status=status.HTTP_400_BAD_REQUEST)

        # 4️⃣ ✅ Duplicate Attendance Check
        if AttendanceDaily.objects.filter(employee_code=employee_code, date=attendance_date_obj).exists():
            return Response({"error": "❌ Attendance for this date is already marked."}, status=status.HTTP_400_BAD_REQUEST)

        # 5️⃣ ✅ Save Attendance
        serializer = AttendanceDailySerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


import pandas as pd
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
from rest_framework import status
from django.apps import apps

@api_view(['POST'])
@parser_classes([MultiPartParser])
def import_data_api(request):
    data = request.data
    model_name = data.get('model')

    if not model_name:
        return Response({"error": "Model name not provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        model = apps.get_model(app_label="home", model_name=model_name)
    except LookupError:
        try:
            model = apps.get_model(app_label="HMS", model_name=model_name)
        except LookupError:
            return Response({"error": "Model not found."}, status=status.HTTP_400_BAD_REQUEST)

    excel_file = request.FILES.get('excel_file')
    if not excel_file:
        return Response({"error": "No file uploaded."}, status=status.HTTP_400_BAD_REQUEST)

    if not excel_file.name.endswith(('.xlsx', '.csv')):
        return Response({"error": "Invalid file format."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        df = pd.read_excel(excel_file) if excel_file.name.endswith('.xlsx') else pd.read_csv(excel_file)
        df.columns = df.columns.str.lower().str.strip()

        model_fields = [field.name for field in model._meta.fields]
        date_fields = [field.name for field in model._meta.fields if field.get_internal_type() in ['DateField', 'DateTimeField']]

        for date_field in date_fields:
            if date_field in df.columns:
                df[date_field] = pd.to_datetime(df[date_field], errors='coerce', dayfirst=True).dt.strftime('%Y-%m-%d')

        for index, row in df.iterrows():
            kwargs = {
                field_name: row[field_name] if pd.notna(row[field_name]) else None
                for field_name in model_fields
                if field_name not in ['id', 'createdon', 'updatedon', 'createdby', 'updatedby'] and field_name in df.columns
            }

            if 'createdby' in model_fields:
                kwargs['createdby'] = request.session.get("UserId")

            model.objects.create(**kwargs)

        return Response({"message": "Data imported successfully."}, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)




# ========== GET LIST API ==========

class CurrencyListView(APIView):
    def get(self, request, format=None):
        currencies = Currency.objects.all()
        serializer = CurrencySerializer(currencies, many=True)
        return Response({"currencies": serializer.data}, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========

class CurrencyDetailView(APIView):
    def get(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========

class CurrencyCreateView(APIView):
    def post(self, request, format=None):
        serializer = CurrencySerializer(data=request.data)
        if serializer.is_valid():
            currency = serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========

class CurrencyUpdateView(APIView):
    def get(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========

class CurrencyDeleteView(APIView):
    def get(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        serializer = CurrencySerializer(currency)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, currency_code, format=None):
        currency = get_object_or_404(Currency, currency_code=currency_code)
        currency.delete()
        return Response({"message": "Currency deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Users

class DomainByMobileAPIView(APIView):
    def post(self, request):
        mobile_no = request.data.get('mobile_no')
        if not mobile_no:
            return Response({"error": "Mobile number is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = Users.objects.using('second_db').get(mobile_no=mobile_no)
            return Response({"domain": user.domain}, status=status.HTTP_200_OK)
        except Users.DoesNotExist:
            return Response({"error": "User not found with this mobile number"}, status=status.HTTP_404_NOT_FOUND)
        

# ========== GET LIST API ==========
class PfstatementListView(APIView):
    def get(self, request, format=None):
        try:
            pfstatements = Pfstatement.objects.all()
            serializer = PfstatementSerializer(pfstatements, many=True)
            return Response({"pfstatements": serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

# ========== GET SINGLE API ==========
class PfstatementView(APIView):
    def get(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            serializer = PfstatementSerializer(pfstatement)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


#from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError
from .models import Pfstatement
from .serializers import PfstatementSerializer

# ========== CREATE API ==========
class PfstatementCreateView(APIView):
    def post(self, request, format=None):
        try:
            data = request.data.copy()

            # Example check for duplicate PF statement using 'employee_code' and 'pf_number'
            if Pfstatement.objects.filter(
                employee_code=data.get("employee_code"),
                pf_number=data.get("pf_number")
            ).exists():
                return Response(
                    {"error": "PF statement already exists for this employee and PF number."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            serializer = PfstatementSerializer(data=data)
            if serializer.is_valid():
                pfstatement = serializer.save()
                pfstatement.createdby = request.session.get('UserId')  # Optional session-based user ID
                pfstatement.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except IntegrityError:
            return Response(
                {"error": "Duplicate PF statement entry."},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Pfstatement
from .serializers import PfstatementSerializer
from django.shortcuts import get_object_or_404

# ========== UPDATE API ==========
class PfstatementUpdateView(APIView):
    def get(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            serializer = PfstatementSerializer(pfstatement)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            data = request.data.copy()

            serializer = PfstatementSerializer(pfstatement, data=data, partial=True)
            if serializer.is_valid():
                updated_pfstatement = serializer.save()
                updated_pfstatement.updatedby = request.session.get('UserId')  # Optional: track updater
                updated_pfstatement.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
# ========== DELETE API ==========
class PfstatementDeleteView(APIView):
    def get(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            serializer = PfstatementSerializer(pfstatement)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    def delete(self, request, pfid, format=None):
        try:
            pfstatement = get_object_or_404(Pfstatement, pfid=pfid)
            pfstatement.delete()
            return Response({"message": "PF statement deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)




class FinancialyearDropdownView(APIView):
    def get(self, request, format=None):
        financial_years = Financialyear.objects.all().values('financialyear_id', 'financialyear_startyear', 'financialyear_endyear')
        return Response({"financial_years": list(financial_years)}, status=status.HTTP_200_OK)


class CompanyDropdownView(APIView):
    def get(self, request, format=None):
        companies = Company.objects.all().values('company_code', 'company_name')
        return Response({"companies": list(companies)}, status=status.HTTP_200_OK)
    

class DesignationDropdownView(APIView):
    def get(self, request, format=None):
        designations = Designation.objects.all().values('designation_id', 'designation_name')
        return Response({"designations": list(designations)}, status=status.HTTP_200_OK)
    

class DepartmentDropdownView(APIView):
    def get(self, request, format=None):
        departments = Department.objects.all().values('department_code', 'department_name')
        return Response({"departments": list(departments)}, status=status.HTTP_200_OK)
    
class UsertypeDropdownView(APIView):
    def get(self, request, format=None):
        usertypes = Usertype.objects.all().values('usertype_id', 'usertype_name')
        return Response({"usertypes": list(usertypes)}, status=status.HTTP_200_OK)

class DivisionDropdownView(APIView):
    def get(self, request, format=None):
        divisions = Division.objects.all().values('division_code', 'division_name')
        return Response({"divisions": list(divisions)}, status=status.HTTP_200_OK)


class JobcategoryDropdownView(APIView):
    def get(self, request, format=None):
        jobcategories = Jobcategory.objects.all().values('jobcategory_id', 'jobcategory_name')
        return Response({"jobcategories": list(jobcategories)}, status=status.HTTP_200_OK)
    

class LeavecategoryDropdownView(APIView):
    def get(self, request, format=None):
        leave_categories = Leavecategory.objects.all().values(
            'leavecategory_id',
            'leavecategory_name'
        )
        return Response({"leave_categories": list(leave_categories)}, status=status.HTTP_200_OK)


from .models import Department

class DepartmentDropdownView(APIView):
    def get(self, request, format=None):
        departments = Department.objects.all().values(
            'department_code',
            'department_name'
        )
        return Response({"departments": list(departments)}, status=status.HTTP_200_OK)

    
class EmployeeDropdownView(APIView):
    def get(self, request, format=None):
        employees = Employee.objects.all().values(
            'employee_code',
            'employee_firstname',
            'employee_middlename',
            'employee_lastname'
        )
        return Response({"employees": list(employees)}, status=status.HTTP_200_OK)
    


class EmployeeCreateAPIView(APIView):
    def post(self, request):
        data = request.data
        submit_type = data.get("submitType")
 
        if submit_type not in ["Save", "Update"]:
            return Response({"error": "Invalid submitType"}, status=status.HTTP_400_BAD_REQUEST)
 
        username = data.get('username')
        financialyearid = data.get('financialYearId')
        companyid = data.get('companyId')
        departmentid = data.get('departmentId')
        designationid = data.get('designationId')
        usertypeid = data.get('userTypeId')
        password = data.get('password')
        encrypted_password = make_password(password)
        divisionid = data.get('divisionId')
        employee_email = data.get('employeeEmail')
        domain = data.get('domain')
        employee_photo_data = data.get('image') or data.get('employeePhoto') or data.get('employee_photo')
        photo_binary = base64.b64decode(employee_photo_data) if employee_photo_data else None
 
        # --------- SAVE ---------
        if submit_type == "Save":
            if Employee.objects.filter(employee_email=employee_email).exists():
                return Response({"error": "Employee email already exists"}, status=status.HTTP_400_BAD_REQUEST)
 
            try:
                with transaction.atomic(): 
                    employee = Employee.objects.create(
                        employee_firstname=data.get("employeeFirstName"),
                        employee_middlename=data.get("employeeMiddleName"),
                        employee_lastname=data.get("employeeLastName"),
                        employee_joiningdate=data.get("employeeJoiningDate"),
                        employee_qualification=data.get("employeeQualification"),
                        employee_totalexperiance=data.get("employeeTotalExperience"),
                        employee_dob=data.get("employeeDob"),
                        employee_gender=data.get("employeeGender"),
                        employee_address1=data.get("employeeAddress1"),
                        employee_address2=data.get("employeeAddress2"),
                        employee_country=data.get("employeeCountry"),
                        employee_state=data.get("employeeState"),
                        employee_city=data.get("employeeCity"),
                        employee_pincode=data.get("employeePincode"),
                        employee_phone=data.get("employeePhone"),
                        employee_mobile=data.get("employeeMobile"),
                        employee_email=employee_email,
                        employee_photo=photo_binary,
                        employee_status=data.get("employeeStatus"),
                        termination_date=data.get("terminationDate"),
                        termination_reason=data.get("terminationReason"),
                        financialyear_id=financialyearid,
                        company_code=companyid,
                        department_code=departmentid,
                        designation_id=designationid,
                        division_code=divisionid,
                        usertype_id=usertypeid,
                        createdby=request.session.get('UserId'),
                    )
                    employee.employee_code = f"SAN{employee.id:07d}"
                    employee.save(update_fields=['employee_code'])
 
                    user = Users.objects.create(
                        username=username,
                        email=employee_email,
                        employee_code=employee.employee_code,
                        password=encrypted_password,
                        mobile_no=data.get("employeeMobile"),
                        superuser=1,
                        status=0,
                        usertype_id=4,
                        domain=domain
                    )
                    user.user_id = user.id
                    user.save()
 
                    contact = Contact.objects.create(
                        first_name=data.get("employeeFirstName"),
                        middle_name=data.get("employeeMiddleName"),
                        last_name=data.get("employeeLastName"),
                        email=employee_email,
                        mobile_no=data.get("employeeMobile"),
                    )
                    contact.contact_id = contact.id
                    contact.user_id = user.user_id
                    contact.save()
 
                    employee.contact_id = contact.contact_id
                    employee.save(update_fields=['contact_id'])
 
                    if photo_binary:
                        EmployeePhoto.objects.create(
                            employee_code=employee.employee_code,
                            image=photo_binary,
                            uploaded_at=timezone.now()
                        )
 
                    # -------- Save to second_db --------
                    try:
                        with transaction.atomic(using='second_db'):
                            Employee.objects.using('second_db').create(
                                employee_firstname=data.get("employeeFirstName"),
                                employee_middlename=data.get("employeeMiddleName"),
                                employee_lastname=data.get("employeeLastName"),
                                employee_joiningdate=data.get("employeeJoiningDate"),
                                employee_qualification=data.get("employeeQualification"),
                                employee_totalexperiance=data.get("employeeTotalExperience"),
                                employee_dob=data.get("employeeDob"),
                                employee_gender=data.get("employeeGender"),
                                employee_address1=data.get("employeeAddress1"),
                                employee_address2=data.get("employeeAddress2"),
                                employee_country=data.get("employeeCountry"),
                                employee_state=data.get("employeeState"),
                                employee_city=data.get("employeeCity"),
                                employee_pincode=data.get("employeePincode"),
                                employee_phone=data.get("employeePhone"),
                                employee_mobile=data.get("employeeMobile"),
                                employee_email=employee_email,
                                employee_photo=photo_binary,
                                employee_status=data.get("employeeStatus"),
                                termination_date=data.get("terminationDate"),
                                termination_reason=data.get("terminationReason"),
                                financialyear_id=financialyearid,
                                company_code=companyid,
                                department_code=departmentid,
                                designation_id=designationid,
                                division_code=divisionid,
                                usertype_id=usertypeid,
                                createdby=request.session.get('UserId'),
                                employee_code=employee.employee_code,
                                contact_id=contact.contact_id,
                            )
 
                            Users.objects.using('second_db').create(
                                username=username,
                                email=employee_email,
                                employee_code=employee.employee_code,
                                password=encrypted_password,
                                mobile_no=data.get("employeeMobile"),
                                superuser=1,
                                status=0,
                                usertype_id=4,
                                domain=domain,
                                user_id=user.user_id
                            )
 
                            Contact.objects.using('second_db').create(
                                first_name=data.get("employeeFirstName"),
                                middle_name=data.get("employeeMiddleName"),
                                last_name=data.get("employeeLastName"),
                                email=employee_email,
                                mobile_no=data.get("employeeMobile"),
                                contact_id=contact.contact_id
                            )
 
                            if photo_binary:
                                EmployeePhoto.objects.using('second_db').create(
                                    employee_code=employee.employee_code,
                                    image=photo_binary,
                                    uploaded_at=timezone.now()
                                )
 
                    except Exception as e:
                        raise Exception(f"Second DB insert failed: {str(e)}")
 
                return Response({
                    "message": "Employee created successfully in both databases",
                    "status_code": status.HTTP_201_CREATED,
                    "employee_code": employee.employee_code
                }, status=status.HTTP_201_CREATED)
 
            except Exception as e:
                return Response({"error": f"Transaction failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
 
        # --------- UPDATE ---------
        elif submit_type == "Update":
            employee_id = data.get("employeeId")
            employee = get_object_or_404(Employee, id=employee_id)
 
            update_fields = [
                "employee_firstname", "employee_middlename", "employee_lastname", "employee_joiningdate",
                "employee_qualification", "employee_totalexperiance", "employee_dob", "employee_gender",
                "employee_address1", "employee_address2", "employee_country", "employee_state",
                "employee_city", "employee_pincode", "employee_phone", "employee_mobile",
                "employee_email", "employee_status", "termination_date", "termination_reason",
                "financialyear_id", "company_code", "department_code", "designation_id",
                "division_code", "usertype_id"
            ]
 
            try:
                with transaction.atomic():
                    for field in update_fields:
                        value = data.get(field)
                        if value is not None:
                            setattr(employee, field, value)
 
                    if photo_binary:
                        employee.employee_photo = photo_binary
                        photo_obj, _ = EmployeePhoto.objects.get_or_create(employee_code=employee.employee_code)
                        photo_obj.image = photo_binary
                        photo_obj.uploaded_at = timezone.now()
                        photo_obj.save()
 
                        with transaction.atomic(using='second_db'):
                            photo_obj_2nd, _ = EmployeePhoto.objects.using('second_db').get_or_create(employee_code=employee.employee_code)
                            photo_obj_2nd.image = photo_binary
                            photo_obj_2nd.uploaded_at = timezone.now()
                            photo_obj_2nd.save()
 
                    employee.updatedby = request.user.id
                    employee.save()
 
                    with transaction.atomic(using='second_db'):
                        employee_2nd = get_object_or_404(Employee.objects.using('second_db'), id=employee.id)
                        for field in update_fields:
                            setattr(employee_2nd, field, getattr(employee, field, None))
                        if photo_binary:
                            employee_2nd.employee_photo = photo_binary
                        employee_2nd.updatedby = request.user.id
                        employee_2nd.save()
 
                return Response({
                    "message": "Employee updated successfully",
                    "status_code": status.HTTP_200_OK,
                    "employee_code": employee.employee_code
                }, status=status.HTTP_200_OK)
 
            except Exception as e:
                return Response({"error": f"Update transaction failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
 


# ========== GET LIST API ==========

class TimezonesListView(APIView):
    def get(self, request, format=None):
        timezones = Timezones.objects.all()
        serializer = TimezoneSerializer(timezones, many=True)
        return Response({"currencies": serializer.data}, status=status.HTTP_200_OK)

# ========== GET SINGLE API ==========

class TimezonesDetailView(APIView):
    def get(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ========== CREATE API ==========

class TimezonesCreateView(APIView):
    def post(self, request, format=None):
        serializer = CurrencySerializer(data=request.data)
        if serializer.is_valid():
            timezones = serializer.save(createdby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== UPDATE API ==========

class TimezonesUpdateView(APIView):
    def get(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones, data=request.data)
        if serializer.is_valid():
            serializer.save(updatedby=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ========== DELETE API ==========

class TimezonesDeleteView(APIView):
    def get(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        serializer = TimezoneSerializer(timezones)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, currency_code, format=None):
        timezones = get_object_or_404(Timezones, id=id)
        timezones.delete()
        return Response({"message": "Timezones deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    


class TaskmanagerStatusUpdateAPIView(APIView):
    def post(self, request, *args, **kwargs):
        request_data = request.data.copy()

        task_id = request_data.get('task_id')
        if not task_id:
            return Response({"error": "task_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        request_data['date_timestap'] = timezone.now()

        serializer = TaskmanagerSerializer(data=request_data)
        if serializer.is_valid():
            task_instance = serializer.save()

            final_serializer = TaskmanagerSerializer(task_instance)
            return Response({
                "message": "Task status updated (new record saved)",
                "data": final_serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskmanagerListAPIView(APIView):
    def get(self, request, *args, **kwargs):
        tasks = Taskmanager.objects.all().order_by('-date_timestap')
        serializer = TaskmanagerSerializer(tasks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AttendanceWeeklyCreateView(APIView):
    def post(self, request):
        serializer = AttendanceWeeklySerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@transaction.atomic
def update_weekly_attendance(request, attendance_id):
    """Update an existing weekly attendance record and optionally update punch-out photo/address."""
    try:
        attendance = AttenadanceWeekly.objects.get(attendance_id=attendance_id)
    except AttenadanceWeekly.DoesNotExist:
        return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = AttendanceWeeklySerializer(attendance, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save(updatedby=request.session.get('UserId'))

        punchout_data = request.data.get('punchout_photo_entry')
        if punchout_data and isinstance(punchout_data, dict):
            try:
                photo_entry = AttendancePhotos.objects.get(attendance_id=attendance_id)

                punchout_photo_base64 = punchout_data.get('punchout_photo')
                punchout_address = punchout_data.get('punchout_address')

                if punchout_photo_base64:
                    photo_entry.punchout_photo = base64.b64decode(punchout_photo_base64)

                if punchout_address:
                    photo_entry.punchout_address = punchout_address

                photo_entry.updatedby = request.session.get('UserId')
                photo_entry.save()

            except AttendancePhotos.DoesNotExist:
                return Response({"error": "Attendance photo entry not found for punch-out"}, status=status.HTTP_404_NOT_FOUND)

        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Salary

class SalaryReportView(APIView):
    def post(self, request, format=None):
        company_code = request.data.get('company_code')
        employee_code = request.data.get('employee_code')
        year = request.data.get('year')
        month = request.data.get('month')

        if not all([company_code, employee_code, year, month]):
            return Response(
                {"error": "Missing required fields: company_code, employee_code, year, month"},
                status=status.HTTP_400_BAD_REQUEST
            )

        employee = Employee.objects.filter(
            employee_code=employee_code,
            company_code=company_code
        ).first()

        if not employee:
            return Response(
                {"error": "Employee not found under given company code"},
                status=status.HTTP_404_NOT_FOUND
            )

        salary = Salary.objects.filter(
            employee_code=employee_code,
            year=year,
            month=month
        ).first()

        if not salary:
            return Response(
                {"error": "Salary data not found for this employee for the specified month/year"},
                status=status.HTTP_404_NOT_FOUND
            )

        salary_data = {
            "salaryid": salary.salaryid,
            "employee_code": salary.employee_code,
            "employee_name": salary.employee_name,
            "month": salary.month,
            "year": salary.year,
            "basic": salary.basic,
            "houserent": salary.houserent,
            "conveyance": salary.conveyance,
            "c_l_a": salary.c_l_a,
            "medical": salary.medical,
            "otherall": salary.otherall,
            "overtime": salary.overtime,
            "arrears": salary.arrears,
            "bonus": salary.bonus,
            "grosstotal": salary.grosstotal,
            "total_standard_salary": salary.total_standard_salary,
            "pfcounter": salary.pfcounter,
            "others": salary.others,
            "totalded": salary.totalded,
            "pfcountbal": salary.pfcountbal,
            "salarycredited": salary.salarycredited,
            "bankname": salary.bankname,
            "branch": salary.branch,
            "taxable_amount": salary.taxable_amount,
            "income_tax": salary.income_tax,
            "advance_cutting": salary.advance_cutting,
            "paid_amount": salary.paid_amount,
            "loan_amount": salary.loan_amount
        }

        return Response(salary_data, status=status.HTTP_200_OK)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum
from .models import (
    Company, Employee, Salary, Salarydetail,
    Bankdetails, AttenadanceWeekly
)

class YearwiseReportAPIView(APIView):
    def post(self, request, format=None):
        year = request.data.get('year')
        company_id = request.data.get('companyId')

        if not year or not company_id:
            return Response({"error": "year and companyId are required."}, status=status.HTTP_400_BAD_REQUEST)

        # Fetch relevant salary details
        salary_details = Salarydetail.objects.filter(year=year, company_code=company_id)
        employee_codes = salary_details.values_list('employee_code', flat=True).distinct()
        employees = Employee.objects.filter(employee_code__in=employee_codes).order_by('employee_firstname', 'employee_middlename', 'employee_lastname')
        selected_company = Company.objects.filter(company_code=company_id).first()

        if not selected_company:
            return Response({"error": "Invalid company code."}, status=status.HTTP_404_NOT_FOUND)

        salarydetails = {}
        for emp in employees:
            code = emp.employee_code
            salarydetails[code] = {
                'basic': self.get_component_total(year, company_id, code, pay_allowances=1),
                'houserent': self.get_component_total(year, company_id, code, pay_allowances=2),
                'convey': self.get_component_total(year, company_id, code, pay_allowances=3),
                'cla': self.get_component_total(year, company_id, code, pay_allowances=4),
                'medical': self.get_component_total(year, company_id, code, pay_allowances=5),
                'otherall': self.get_component_total(year, company_id, code, pay_allowances=6),
                'overtime': self.get_component_total(year, company_id, code, pay_allowances=7),
                'arrears': self.get_component_total(year, company_id, code, pay_allowances=8),
                'bonus': self.get_component_total(year, company_id, code, pay_allowances=9),
                'grosstotal': self.get_component_total(year, company_id, code, pay_allowances=10),
                'pfcounter': self.get_component_total(year, company_id, code, pay_allowances=11),
                'others': self.get_component_total(year, company_id, code, deduction=12, field='amounts'),
                'totalded': self.get_component_total(year, company_id, code, deduction=13, field='amounts'),
                'pfcountbal': self.get_component_total(year, company_id, code, deduction=14, field='amounts'),
                'salarycredited': self.get_component_total(year, company_id, code, pay_allowances=15),
                'bnkname': self.get_bank_field(code, 'bank_name'),
                'bnkbranch': self.get_bank_field(code, 'bank_branch')
            }

        # Aggregates for each component
        aggregates = {
            'cla': self.get_sum(year, company_id, 4),
            'medical': self.get_sum(year, company_id, 5),
            'otherall': self.get_sum(year, company_id, 6),
            'overtime': self.get_sum(year, company_id, 7),
            'arrears': self.get_sum(year, company_id, 8),
            'bonus': self.get_sum(year, company_id, 9),
            'grosstotal': self.get_sum(year, company_id, 10),
            'pfcounter': self.get_sum(year, company_id, 11),
            'others': self.get_sum(year, company_id, 12, field='amounts', is_deduction=True),
            'totalded': self.get_sum(year, company_id, 13, field='amounts', is_deduction=True),
            'pfcountbal': self.get_sum(year, company_id, 14, field='amounts', is_deduction=True),
            'salarycredited': self.get_sum(year, company_id, 15)
        }

        # Attendance per employee
        attendance = {
            emp.employee_code: AttenadanceWeekly.objects.filter(employee_code=emp.employee_code).count()
            for emp in employees
        }

        response_data = {
            'company': selected_company.company_name,
            'year': year,
            'employees': [emp.employee_code for emp in employees],
            'salarydetails': salarydetails,
            'attendance': attendance,
            'aggregates': aggregates
        }

        return Response(response_data, status=status.HTTP_200_OK)

    def get_component_total(self, year, company_id, emp_code, pay_allowances=None, deduction=None, field='amount'):
        filters = {
            'year': year,
            'company_code': company_id,
            'employee_code': emp_code
        }
        if pay_allowances:
            filters['pay_allowances'] = pay_allowances
        if deduction:
            filters['deduction'] = deduction
        return Salarydetail.objects.filter(**filters).aggregate(total=Sum(field))['total'] or 0

    def get_sum(self, year, company_id, component_id, field='amount', is_deduction=False):
        filters = {
            'year': year,
            'company_code': company_id
        }
        if is_deduction:
            filters['deduction'] = component_id
        else:
            filters['pay_allowances'] = component_id
        return Salarydetail.objects.filter(**filters).aggregate(total=Sum(field))['total'] or 0

    def get_bank_field(self, emp_code, field_name):
        bank = Bankdetails.objects.filter(employee_code=emp_code).first()
        return getattr(bank, field_name, '-') if bank else '-'


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Users
from .serializers import UserSerializer


# ========== GET LIST API ==========
class UserListView(APIView):
    """
    API to get all user records.
    """
    def get(self, request, format=None):
        users = Users.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== GET SINGLE API (By user_id) ==========
class UserDetailView(APIView):
    """
    API to get details of a single user by user_id.
    """
    def get(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ========== CREATE API ==========
class UserCreateView(APIView):
    """
    API to create a new user record.
    """
    def post(self, request, format=None):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== UPDATE API ==========
class UserUpdateView(APIView):
    """
    API to update a user record by user_id.
    """
    def get(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ========== DELETE API ==========
class UserDeleteView(APIView):
    """
    API to delete a user record by user_id.
    """
    def get(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, user_id, format=None):
        user = get_object_or_404(Users, user_id=user_id)
        user.delete()
        return Response({"message": "User deleted successfully"}, status=status.HTTP_204_NO_CONTENT)




# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Salarydetail
from .serializers import SalarydetailSerializer

# GET ALL
class SalarydetailListView(APIView):
    def get(self, request):
        salaries = Salarydetail.objects.all()
        serializer = SalarydetailSerializer(salaries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# GET ONE
class SalarydetailDetailView(APIView):
    def get(self, request, saldetails_id):
        salary = get_object_or_404(Salarydetail, saldetails_id=saldetails_id)
        serializer = SalarydetailSerializer(salary)
        return Response(serializer.data, status=status.HTTP_200_OK)

# CREATE
class SalarydetailCreateView(APIView):
    def post(self, request):
        serializer = SalarydetailSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# UPDATE
class SalarydetailUpdateView(APIView):
    def put(self, request, saldetails_id):
        salary = get_object_or_404(Salarydetail, saldetails_id=saldetails_id)
        serializer = SalarydetailSerializer(salary, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class SalarydetailDeleteView(APIView):
    def delete(self, request, saldetails_id):
        salary = get_object_or_404(Salarydetail, saldetails_id=saldetails_id)
        salary.delete()
        return Response({"message": "Salary detail deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



class BranchListView(APIView):
    def get(self, request):
        branches = Branch.objects.all()
        serializer = BranchSerializer(branches, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BranchDetailView(APIView):
    def get(self, request, branch_code):
        branch = get_object_or_404(Branch, branch_code=branch_code)
        serializer = BranchSerializer(branch)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BranchCreateView(APIView):
    def post(self, request):
        serializer = BranchSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BranchUpdateView(APIView):
    def put(self, request, branch_code):
        branch = get_object_or_404(Branch, branch_code=branch_code)
        serializer = BranchSerializer(branch, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BranchDeleteView(APIView):
    def delete(self, request, branch_code):
        branch = get_object_or_404(Branch, branch_code=branch_code)
        branch.delete()
        return Response({"message": "Branch deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



# GET ALL
class CustomerListView(APIView):
    def get(self, request):
        customers = Customer.objects.all()
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# GET ONE
class CustomerDetailView(APIView):
    def get(self, request, customer_code):
        customer = get_object_or_404(Customer, customer_code=customer_code)
        serializer = CustomerSerializer(customer)
        return Response(serializer.data, status=status.HTTP_200_OK)

class CustomerCreateView(APIView):
    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            customer = serializer.save()
            return Response(CustomerSerializer(customer).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# UPDATE
class CustomerUpdateView(APIView):
    
    def get(self, request, customer_code):
        customer = get_object_or_404(Customer, customer_code=customer_code)
        serializer = CustomerSerializer(customer)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, customer_code):
        customer = get_object_or_404(Customer, customer_code=customer_code)
        serializer = CustomerSerializer(customer, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class CustomerDeleteView(APIView):
    def get(self, request, customer_code):
        customer = get_object_or_404(Customer, customer_code=customer_code)
        serializer = CustomerSerializer(customer)
        return Response(serializer.data, status=status.HTTP_200_OK)


    def delete(self, request, customer_code):
        customer = get_object_or_404(Customer, customer_code=customer_code)
        customer.delete()
        return Response({"message": "Customer deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Product

# GET ALL
class ProductListView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# GET ONE
class ProductDetailView(APIView):
    def get(self, request, product_id):
        product = get_object_or_404(Product, product_id=product_id)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)

# CREATE
class ProductCreateView(APIView):
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            if not product.product_id:
                product.product_id = product.id
                product.save()
            return Response(ProductSerializer(product).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# UPDATE
class ProductUpdateView(APIView):
    def get(self, request, product_id):
        product = get_object_or_404(Product, product_id=product_id)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, product_id):
        product = get_object_or_404(Product, product_id=product_id)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class ProductDeleteView(APIView):

    def get(self, request, product_id):
        product = get_object_or_404(Product, product_id=product_id)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, product_id):
        product = get_object_or_404(Product, product_id=product_id)
        product.delete()
        return Response({"message": "Product deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Unit
from .serializers import UnitSerializer

# GET ALL
class UnitListView(APIView):
    def get(self, request):
        units = Unit.objects.all()
        serializer = UnitSerializer(units, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# GET ONE
class UnitDetailView(APIView):
    def get(self, request, id):
        unit = get_object_or_404(Unit, id=id)
        serializer = UnitSerializer(unit)
        return Response(serializer.data, status=status.HTTP_200_OK)

# CREATE
class UnitCreateView(APIView):
    def post(self, request):
        serializer = UnitSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# UPDATE
class UnitUpdateView(APIView):
    def get(self, request, id):
        unit = get_object_or_404(Unit, id=id)
        serializer = UnitSerializer(unit)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, id):
        unit = get_object_or_404(Unit, id=id)
        serializer = UnitSerializer(unit, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class UnitDeleteView(APIView):
    def get(self, request, id):
        unit = get_object_or_404(Unit, id=id)
        serializer = UnitSerializer(unit)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, id):
        unit = get_object_or_404(Unit, id=id)
        unit.delete()
        return Response({"message": "Unit deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# GET ALL
class GstListView(APIView):
    def get(self, request):
        gst_entries = Gst.objects.all()
        serializer = GstSerializer(gst_entries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# GET ONE
class GstDetailView(APIView):
    def get(self, request, gst_id):
        gst_entry = get_object_or_404(Gst, gst_id=gst_id)
        serializer = GstSerializer(gst_entry)
        return Response(serializer.data, status=status.HTTP_200_OK)

# CREATE
class GstCreateView(APIView):
    def post(self, request):
        serializer = GstSerializer(data=request.data)
        if serializer.is_valid():
            gst_entry = serializer.save()
            # Auto-set gst_id = id
            if not gst_entry.gst_id:
                gst_entry.gst_id = str(gst_entry.id)
                gst_entry.save()
            return Response(GstSerializer(gst_entry).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# UPDATE
class GstUpdateView(APIView):
    def get(self, request, gst_id):
        gst_entry = get_object_or_404(Gst, gst_id=gst_id)
        serializer = GstSerializer(gst_entry)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, gst_id):
        gst_entry = get_object_or_404(Gst, gst_id=gst_id)
        serializer = GstSerializer(gst_entry, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class GstDeleteView(APIView):
    def get(self, request, gst_id):
        gst_entry = get_object_or_404(Gst, gst_id=gst_id)
        serializer = GstSerializer(gst_entry)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, gst_id):
        gst_entry = get_object_or_404(Gst, gst_id=gst_id)
        gst_entry.delete()
        return Response({"message": "GST entry deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Billing
from .serializers import BillingSerializer

class BillingCreateView(APIView):
    def post(self, request):
        billing_data = request.data

        if not isinstance(billing_data, list):
            billing_data = [billing_data]

        provided_bill_no = billing_data[0].get('bill_no')
        if not provided_bill_no:
            last_entry = Billing.objects.order_by('-id').first()
            if last_entry and last_entry.bill_no and last_entry.bill_no.startswith('BN'):
                last_number = int(last_entry.bill_no[2:])
                new_number = last_number + 1
            else:
                new_number = 1
            generated_bill_no = f"BN{str(new_number).zfill(3)}"
        else:
            generated_bill_no = provided_bill_no

        for entry in billing_data:
            if not entry.get('bill_no'):
                entry['bill_no'] = generated_bill_no
            if not entry.get('created_on'):
                entry['created_on'] = timezone.now()

        serializer = BillingSerializer(data=billing_data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
import calendar
from .models import Employee, Department, Designation, Company, Leaveapplication, Leavedetails, Leavecategory

class LeaveReportAPIView(APIView):
    def post(self, request):
        employee_code = request.data.get('employee_code')
        year = request.data.get('year')
        month = request.data.get('month')

        if not all([employee_code, year, month]):
            return Response(
                {"error": "Fields 'employee_code', 'year', and 'month' are required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            employee = Employee.objects.get(employee_code=employee_code)
            designation = Designation.objects.filter(designation_id=employee.designation_id).first()
            department = Department.objects.filter(department_code=employee.department_code).first()
            company = Company.objects.filter(company_code=employee.company_code).first()

            leave_applications = Leaveapplication.objects.filter(
                employee_code=employee_code,
                fromdate__year=year,
                fromdate__month=month
            )

            leave_application = leave_applications.first()

            leave_details = None
            if leave_application:
                start_date = datetime(int(year), int(month), 1)
                _, last_day = calendar.monthrange(int(year), int(month))
                end_date = datetime(int(year), int(month), last_day)
                leave_details = Leavedetails.objects.filter(
                    leavedetails_id=leave_application.leavedetails_id,
                    createdon__range=(start_date, end_date)
                ).first()

            total_days = (
                (leave_application.todate - leave_application.fromdate).days + 1
                if leave_application else 0
            )

            response_data = {
                "employee": {
                    "employee_code": employee.employee_code,
                    "employee_name": f"{employee.employee_firstname} {employee.employee_middlename} {employee.employee_lastname}"
                },
                "designation": designation.designation_name if designation else "",
                "department": department.department_name if department else "",
                "company": {
                    "company_code": company.company_code if company else "",
                    "company_name": company.company_name if company else ""
                },
                "year": year,
                "month": month,
                "total_leave_days": total_days,
                "leave_applications": [
                    {
                        "fromdate": str(app.fromdate),
                        "todate": str(app.todate),
                        "reason": app.reason,
                        "leave_category": app.leavecategory_id,
                        "status": app.status
                    }
                    for app in leave_applications
                ],
                "leave_details": {
                    "leavedetails_id": leave_details.leavedetails_id,
                    "createdon": str(leave_details.createdon),
                } if leave_details else {}
            }

            return Response(response_data, status=status.HTTP_200_OK)

        except Employee.DoesNotExist:
            return Response({"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PFStatementAPIView(APIView):
    def post(self, request):
        employee_code = request.data.get('employee_code')
        year = request.data.get('year')

        if not employee_code or not year:
            return Response(
                {"error": "Both 'employee_code' and 'year' are required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            employee = Employee.objects.get(employee_code=employee_code)
            company = Company.objects.get(company_code=employee.company_code)
            salary = Salary.objects.filter(employee_code=employee_code, year=year)
            pfstate = Pfstatement.objects.filter(employee_code=employee_code)

            sum_pfstatement1 = sum(float(entry.earned_wages or 0) for entry in pfstate)
            sum_pfstatement2 = sum(float(entry.pf or 0) for entry in pfstate)
            sum_pfstatement3 = sum(float(entry.vpf or 0) for entry in pfstate)
            sum_pfstatement4 = sum(float(entry.total or 0) for entry in pfstate)
            sum_pfstatement5 = sum(float(entry.eps or 0) for entry in pfstate)
            sum_pfstatement6 = sum(float(entry.epf or 0) for entry in pfstate)
            sum_pfstatement7 = sum(float(entry.totals or 0) for entry in pfstate)

            salary_data = [
                {
                    "month": s.month,
                    "basic": s.basic,
                    "houserent": s.houserent,
                    "conveyance": s.conveyance,
                    "grosstotal": s.grosstotal
                } for s in salary
            ]

            pfstatement_data = [
                {
                    "earned_wages": entry.earned_wages,
                    "pf": entry.pf,
                    "vpf": entry.vpf,
                    "total": entry.total,
                    "eps": entry.eps,
                    "epf": entry.epf,
                    "totals": entry.totals
                } for entry in pfstate
            ]

            response_data = {
                "employee": {
                    "employee_code": employee.employee_code,
                    "employee_name": f"{employee.employee_firstname} {employee.employee_middlename or ''} {employee.employee_lastname}".strip(),
                },
                "company": {
                    "company_code": company.company_code,
                    "company_name": company.company_name,
                },
                "year": year,
                "salary_details": salary_data,
                "pfstatement_details": pfstatement_data,
                "totals": {
                    "sum_earned_wages": sum_pfstatement1,
                    "sum_pf": sum_pfstatement2,
                    "sum_vpf": sum_pfstatement3,
                    "sum_total": sum_pfstatement4,
                    "sum_eps": sum_pfstatement5,
                    "sum_epf": sum_pfstatement6,
                    "sum_totals": sum_pfstatement7,
                }
            }

            return Response(response_data, status=status.HTTP_200_OK)

        except Employee.DoesNotExist:
            return Response({"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)
        except Company.DoesNotExist:
            return Response({"error": "Company not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class MonthwiseReportAPIView(APIView):
    def post(self, request):
        month = request.data.get("month")
        year = request.data.get("year")
        companyId = request.data.get("companyId")

        if not all([month, year, companyId]):
            return Response({"error": "Fields 'month', 'year', and 'companyId' are required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            month = int(month)
            year = int(year)

            salarydetail = Salarydetail.objects.filter(month=month, year=year, company_code=companyId)
            employee_codes = [sd.employee_code for sd in salarydetail]

            employees = Employee.objects.filter(employee_code__in=employee_codes).order_by('employee_firstname', 'employee_middlename', 'employee_lastname')
            selected_company = Company.objects.get(company_code=companyId)
            payheadmaster = Payheadmaster.objects.exclude(payheadmaster_id__in=[16, 17])

            bankdetails = {}
            for emp in employees:
                bank = Bankdetails.objects.filter(employee_code=emp.employee_code).first()
                bankdetails[emp.employee_code] = {
                    "bank_name": bank.bank_name if bank else "-",
                    "bank_branch": bank.bank_branch if bank else "-"
                }

            start_date = datetime(year, month, 1)
            _, last_day = calendar.monthrange(year, month)
            end_date = datetime(year, month, last_day)

            attendance_counts = {
                emp.employee_code: AttenadanceWeekly.objects.filter(
                    employee_code=emp.employee_code,
                    attendance_date__range=(start_date, end_date)
                ).count()
                for emp in employees
            }

            sums = {}
            keys = {
                "sum_salary": 4, "sum_salary1": 5, "sum_salary2": 6, "sum_salary3": 7,
                "sum_salary4": 8, "sum_salary5": 9, "sum_salary6": 10, "sum_salary7": 11,
                "sum_salary11": 15
            }

            for key, val in keys.items():
                sums[key] = Salarydetail.objects.filter(month=month, year=year, company_code=companyId, pay_allowances=val).aggregate(Sum("amount"))["amount__sum"] or 0

            for i, val in enumerate([12, 13, 14], start=8):
                sums[f"sum_salary{i}"] = Salarydetail.objects.filter(month=month, year=year, company_code=companyId, deduction=val).aggregate(Sum("amounts"))["amounts__sum"] or 0

            data = {
                "company": {
                    "company_code": selected_company.company_code,
                    "company_name": selected_company.company_name
                },
                "month": month,
                "year": year,
                "employees": [
                    {
                        "employee_code": emp.employee_code,
                        "name": f"{emp.employee_firstname} {emp.employee_middlename or ''} {emp.employee_lastname}".strip(),
                        "bank_details": bankdetails[emp.employee_code],
                        "attendance_days": attendance_counts[emp.employee_code]
                    }
                    for emp in employees
                ],
                "payheads": list(payheadmaster.values("payheadmaster_id", "payheadname")),

                "totals": sums
            }

            return Response(data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Salarydetail
from .serializers import SalarydetailSerializer

class LatestMonthSalarydetailsView(APIView):
    def get(self, request):
        latest_entry = (
            Salarydetail.objects
            .order_by('-year', '-month')
            .first()
        )
        
        if not latest_entry:
            return Response(
                {"detail": "No salary details found."},
                status=status.HTTP_404_NOT_FOUND
            )
        
        latest_year = latest_entry.year
        latest_month = latest_entry.month
        
        latest_salaries = Salarydetail.objects.filter(
            year=latest_year,
            month=latest_month
        )
        
        serializer = SalarydetailSerializer(latest_salaries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BioEventListView(APIView):
    def get(self, request):
        bioevent = BioEvent.objects.all()
        serializer = BioEventSerializer(bioevent, many=True)
        return Response(serializer.data)


class BioEventCreateView(APIView):
    def post(self, request):
        serializer = BioEventSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BioEventEditView(APIView):
    def get(self, request, id):  
        bioevent = get_object_or_404(BioEvent, id=id)
        serializer = BioEventSerializer(bioevent)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        bioevent = get_object_or_404(BioEvent, id=id)
        serializer = BioEventSerializer(bioevent, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BioEventDeleteView(APIView):
    def get(self, request, id):  
        bioevent = get_object_or_404(BioEvent, id=id)
        serializer = BioEventSerializer(bioevent)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, id):  
        bioevent = get_object_or_404(BioEvent, id=id)
        bioevent.delete()
        return Response({"message": "Bio Event deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
class EmpWeeklyOffListView(APIView):
    def get(self, request):
        data = EmpWeeklyOff.objects.all()
        serializer = EmpWeeklyOffSerializer(data, many=True)
        return Response(serializer.data)


class EmpWeeklyOffCreateView(APIView):
    def post(self, request):
        data = request.data.copy()
        data['created_on'] = timezone.now()
        data['updated_on'] = timezone.now()
        data['created_by_id'] = request.user.id if request.user.is_authenticated else None
        data['updated_by_id'] = request.user.id if request.user.is_authenticated else None

        serializer = EmpWeeklyOffSerializer(data=data)
        if serializer.is_valid():
            EmpWeeklyOff.objects.create(**serializer.validated_data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmpWeeklyOffEditView(APIView):
    def get(self, request, id):
        obj = get_object_or_404(EmpWeeklyOff, id=id)
        serializer = EmpWeeklyOffSerializer(obj)
        return Response(serializer.data)

    def put(self, request, id):
        instance = get_object_or_404(EmpWeeklyOff, id=id)
        data = request.data.copy()
        data['updated_on'] = timezone.now()
        data['updated_by_id'] = request.user.id if request.user.is_authenticated else None

        serializer = EmpWeeklyOffSerializer(instance, data=data)
        if serializer.is_valid():
            for attr, value in serializer.validated_data.items():
                setattr(instance, attr, value)
            instance.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmpWeeklyOffDeleteView(APIView):
    def get(self, request, id):
        obj = get_object_or_404(EmpWeeklyOff, id=id)
        serializer = EmpWeeklyOffSerializer(obj)
        return Response(serializer.data)

    def delete(self, request, id):
        obj = get_object_or_404(EmpWeeklyOff, id=id)
        obj.delete()
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
    
class CompanyHolidayListView(APIView):
    def get(self, request, format=None):
        holidays = CompanyHolidayMaster.objects.all()
        serializer = CompanyHolidayMasterSerializer(holidays, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ===== DETAIL =====
class CompanyHolidayDetailView(APIView):
    def get(self, request, pk, format=None):
        holiday = get_object_or_404(CompanyHolidayMaster, pk=pk)
        serializer = CompanyHolidayMasterSerializer(holiday)
        return Response(serializer.data, status=status.HTTP_200_OK)

# ===== CREATE =====
from datetime import datetime

class CompanyHolidayCreateView(APIView):
    def post(self, request, format=None):
        data = request.data.copy()
        data['createdon'] = datetime.now()  # Fix: full datetime
        data['created_by'] = request.session.get('UserId')

        if CompanyHolidayMaster.objects.filter(holiday_date=data.get('holiday_date')).exists():
            return Response({"error": "Holiday already exists on this date."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = CompanyHolidayMasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ===== UPDATE =====
from datetime import datetime  # 👈 use datetime, not date

class CompanyHolidayUpdateView(APIView):
    def get(self, request, pk, format=None):
        holiday = get_object_or_404(CompanyHolidayMaster, pk=pk)
        serializer = CompanyHolidayMasterSerializer(holiday)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk, format=None):
        holiday = get_object_or_404(CompanyHolidayMaster, pk=pk)
        data = request.data.copy()
        data['updatedon'] = datetime.now()  # ✅ correct format
        data['updated_by'] = request.session.get('UserId')

        serializer = CompanyHolidayMasterSerializer(holiday, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ===== DELETE =====
class CompanyHolidayDeleteView(APIView):
    def get(self, request, id, format=None):
        holiday = get_object_or_404(CompanyHolidayMaster, id=id)
        serializer = CompanyHolidayMasterSerializer(holiday)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, id, format=None):
        holiday = get_object_or_404(CompanyHolidayMaster, id=id)
        holiday.delete()
        return Response({"message": "Holiday deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CompanyHolidayMaster
from .serializers import CompanyHolidayMasterSerializer
from django.utils.timezone import get_current_timezone

class CompanyHolidayLatestView(APIView):
    def get(self, request, format=None):
        tz = get_current_timezone()  # Use timezone-aware ordering
        holidays = CompanyHolidayMaster.objects.all().order_by('-createdon')
        serializer = CompanyHolidayMasterSerializer(holidays, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from django.contrib.auth.hashers import make_password
from django.db import transaction
from .models import Employee, Users, Settings, Contact
import logging


logger = logging.getLogger(__name__)


class SimpleEmployeeCreateAPIView(APIView):

    def post(self, request):
        data = request.data

        if data.get("submitType") != "Save":
            return Response({"error": "Only 'Save' operation is supported in this API"}, status=status.HTTP_400_BAD_REQUEST)

        # Required fields
        employee_firstname = data.get("employee_firstname")
        employee_middlename = data.get("employee_middlename")
        employee_lastname = data.get("employee_lastname")
        employee_mobile = data.get("employee_mobile")
        employee_email = data.get("employee_email")
        employee_dob = data.get("employee_dob")
        employee_joiningdate = data.get("employee_joiningdate")
        usertype_id = data.get("usertype_id")
        username = data.get("username")
        password = data.get("password")
        domain = data.get("domain")
        created_by = request.session.get("UserId") or 0

        # Sender info
        sender_emp_code = request.session.get("EmployeeCode")

        # Get company_code from Settings
        try:
            company_code = Settings.objects.first().company_code
        except Exception as e:
            logger.exception("Failed to fetch company code from Settings")
            return Response({"error": "Internal error. Please contact admin."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        if Employee.objects.filter(employee_email=employee_email).exists():
            return Response({ "Employee email already exists"}, status=status.HTTP_400_BAD_REQUEST)
        
        if Users.objects.filter(username=username).exists():
            return Response({"Employee username already exists"}, status=status.HTTP_400_BAD_REQUEST)
        
        encrypted_password = make_password(password)

        # Create main employee record
        employee = Employee.objects.create(
            employee_firstname=employee_firstname,
            employee_middlename=employee_middlename,
            employee_lastname=employee_lastname,
            employee_mobile=employee_mobile,
            employee_email=employee_email,
            employee_dob=employee_dob,
            employee_joiningdate=employee_joiningdate,
            usertype_id=usertype_id,
            company_code=company_code,
            createdby=created_by
        )
        employee.employee_code = f"SAN{employee.id:07d}"
        employee.save(update_fields=["employee_code"])

        user = Users.objects.create(
            username=username,
            email=employee_email,
            employee_code=employee.employee_code,
            password=encrypted_password,
            mobile_no=employee_mobile,
            superuser=1,
            status=0,
            usertype_id=usertype_id,
            domain=domain,
            password_created_at=timezone.now(),
            first_login=True  # ✅ First login flag
        )
        user.user_id = user.id
        user.save(update_fields=["user_id"])


        # Create Contact
        contact = Contact.objects.create(
            first_name=employee_firstname,
            middle_name=employee_middlename,
            last_name=employee_lastname,
            email=employee_email,
            mobile_no=employee_mobile
        )
        contact.contact_id = contact.id
        contact.save(update_fields=["contact_id"])

        employee.contact_id = contact.contact_id
        employee.save(update_fields=["contact_id"])

        # Second DB entry
        try:
            with transaction.atomic(using="second_db"):
                employee_2nd = Employee.objects.using("second_db").create(
                    employee_firstname=employee_firstname,
                    employee_middlename=employee_middlename,
                    employee_lastname=employee_lastname,
                    employee_mobile=employee_mobile,
                    employee_email=employee_email,
                    employee_dob=employee_dob,
                    employee_joiningdate=employee_joiningdate,
                    usertype_id=usertype_id,
                    company_code=company_code,
                    createdby=created_by,
                    employee_code=employee.employee_code
                )

                user_2nd = Users.objects.using("second_db").create(
                    username=username,
                    email=employee_email,
                    employee_code=employee.employee_code,
                    password=encrypted_password,
                    mobile_no=employee_mobile,
                    superuser=1,
                    status=0,
                    usertype_id=usertype_id,
                    domain=domain,
                    password_created_at=timezone.now(),
                    first_login=True  
                )
                user_2nd.user_id = user_2nd.id
                user_2nd.save(update_fields=["user_id"])

                contact_2nd = Contact.objects.using("second_db").create(
                    first_name=employee_firstname,
                    middle_name=employee_middlename,
                    last_name=employee_lastname,
                    email=employee_email,
                    mobile_no=employee_mobile
                )
                contact_2nd.contact_id = contact_2nd.id
                contact_2nd.save(update_fields=["contact_id"])

                employee_2nd.contact_id = contact_2nd.contact_id
                employee_2nd.save(update_fields=["contact_id"])
        except Exception as e:
            logger.exception("Failed to insert employee data into second database")

        # Communication Integration — silent fail, log only
        try:
            if employee_email and username and password:
                sent = send_employee_welcome_email(
                    employee_firstname, username, password, employee_email, company_code,
                    sender_user_id=created_by,
                    sender_emp_code=sender_emp_code
                )
                logger.info(f"Email sent: {sent}")
        except Exception as e:
            logger.exception("Error sending employee welcome email")

        try:
            whatsapp_msg = (
                f"👋 Hello {employee_firstname},\n"
                f"Welcome to our company. Your username is {username}.\n"
                f"Check your email for login details!"
            )
            send_employee_whatsapp_message(
                mobile_number=employee_mobile,
                message_body=whatsapp_msg,
                company_code=company_code,
                sender_user_id=created_by,
                sender_emp_code=sender_emp_code,
                receiver_user_id=None,
                receiver_emp_code=None
            )
        except Exception as e:
            logger.exception("Error sending WhatsApp message")

        try:
            sms_msg = (
                f"Hello {employee_firstname}, welcome to our team. "
                f"Your login is {username}. Check your email for details."
            )
            send_employee_sms_message(
                mobile_number=employee_mobile,
                message_body=sms_msg,
                company_code=company_code,
                sender_user_id=created_by,
                sender_emp_code=sender_emp_code,
                receiver_user_id=None,
                receiver_emp_code=None
            )
        except Exception as e:
            logger.exception("Error sending SMS")

        return Response({
            "message": "Employee created successfully in both databases.",
            "employee_code": employee.employee_code,
            "status_code": status.HTTP_201_CREATED
        }, status=status.HTTP_201_CREATED)

class TaskstatusmanagerCreateView(APIView):
    def post(self, request):
        serializer = TaskstatusmanagerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskstatusmanagerListView(APIView):
    def get(self, request):
        tasks = Taskstatusmanager.objects.all()
        serializer = TaskstatusmanagerSerializer(tasks, many=True)
        return Response(serializer.data)

class TaskstatusmanagerEditView(APIView):
    def get(self, request, id):  
        task = get_object_or_404(Taskstatusmanager, id=id)
        serializer = TaskstatusmanagerSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        task = get_object_or_404(Taskstatusmanager, id=id)
        serializer = TaskstatusmanagerSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskstatusmanagerDeleteView(APIView):
    def get(self, request, id):  
        task = get_object_or_404(Taskstatusmanager, id=id)
        serializer = TaskstatusmanagerSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, id):  
        task = get_object_or_404(Taskstatusmanager, id=id)
        task.delete()
        return Response({"message": "Task status deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Employee, Salary, Company, Months


class SalarySlipAPIView(APIView):
    def post(self, request, format=None):
        employee_code = request.data.get('employee_code')
        company_code = request.data.get('company_code')
        month = request.data.get('month')
        year = request.data.get('year')

        if not all([employee_code, company_code, month, year]):
            return Response(
                {"error": "Missing required fields: employee_code, company_code, month, year"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Get salary data
        salary = Salary.objects.filter(
            employee_code=employee_code,
            month=month,
            year=year
        ).first()

        if not salary:
            return Response({"error": "Salary record not found."}, status=status.HTTP_404_NOT_FOUND)

        # Get employee and company info
        employee = Employee.objects.filter(
            employee_code=employee_code,
            company_code=company_code
        ).first()

        if not employee:
            return Response({"error": "Employee not found for given code and company."}, status=status.HTTP_404_NOT_FOUND)

        company = Company.objects.filter(company_code=company_code).first()

        # Month name
        try:
            month_obj = Months.objects.get(month_id=month)
            month_name = month_obj.month_name
        except Months.DoesNotExist:
            month_name = f"Month-{month}"

        # Employee Full Name
        employee_name = f"{employee.employee_firstname} {employee.employee_middlename} {employee.employee_lastname}"

        # Response data with full details
        response_data = {
            "employee_code": employee_code,
            "employee_name": employee_name,
            "designation": employee.designation if hasattr(employee, 'designation') else "",
            "company_code": company_code,
            "company_name": company.company_name if company else "",
            "bank_name": salary.bankname,
            "bank_branch": salary.branch,
            "month": month,
            "month_name": month_name,
            "year": year,

            "salary_details": {
                "basic": salary.basic,
                "houserent": salary.houserent,
                "conveyance": salary.conveyance,
                "c_l_a": salary.c_l_a,
                "medical": salary.medical,
                "otherall": salary.otherall,
                "overtime": salary.overtime,
                "arrears": salary.arrears,
                "bonus": salary.bonus,
                "grosstotal": salary.grosstotal,

                "pfcounter": salary.pfcounter,
                "pfcountbal": salary.pfcountbal,
                "others": salary.others,
                "loan_amount": salary.loan_amount,
                "income_tax": salary.income_tax,
                "advance_cutting": salary.advance_cutting,
                "totalded": salary.totalded,

                "net_pay": salary.salarycredited,
                "paid_amount": salary.paid_amount,
                "taxable_amount": salary.taxable_amount,
                "total_standard_salary": salary.total_standard_salary,
            }
        }

        return Response(response_data, status=status.HTTP_200_OK)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import LocationTracking
from .serializers import LocationTrackingSerializer
from django.shortcuts import get_object_or_404
import random


class LocationTrackingCreateView(APIView):
    def post(self, request):
        data = request.data.copy()
        employee_code = data.get('employee_code')
        company_code = data.get('company_code')
        createdby = data.get('createdby')

        if not employee_code or not company_code:
            return Response({"error": "Missing employee_code or company_code."}, status=status.HTTP_400_BAD_REQUEST)

        # Auto-set current datetime and day
        current_time = now()
        data['date'] = current_time
        data['day'] = current_time.strftime('%A')

        # Check if a tracking_id already exists for the employee on this date
        existing_entry = LocationTracking.objects.filter(
            employee_code=employee_code,
            date__date=current_time.date()
        ).order_by('id').first()

        if existing_entry:
            tracking_id = existing_entry.tracking_id
        else:
            # Generate new tracking_id like TRACK0001 per day per employee
            today_str = current_time.strftime("%Y%m%d")  # e.g., 20250730
            random_number = random.randint(1000, 9999)
            tracking_id = f"TRACK{today_str}{employee_code[-3:]}{random_number}"  # unique per day/employee

        data['tracking_id'] = tracking_id
        data['created_on'] = current_time
        data['createdby'] = createdby
        data['updatedon'] = current_time
        data['updatedby'] = createdby

        serializer = LocationTrackingSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LocationTrackingListView(APIView):
    def get(self, request):
        trackings = LocationTracking.objects.all().order_by('-created_on')
        serializer = LocationTrackingSerializer(trackings, many=True)
        return Response(serializer.data)

class LocationTrackingDetailView(APIView):
    def get(self, request, pk):
        tracking = get_object_or_404(LocationTracking, pk=pk)
        serializer = LocationTrackingSerializer(tracking)
        return Response(serializer.data)

    def put(self, request, pk):
        tracking = get_object_or_404(LocationTracking, pk=pk)
        serializer = LocationTrackingSerializer(tracking, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updatedby=request.data.get('updatedby'))
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        tracking = get_object_or_404(LocationTracking, pk=pk)
        tracking.delete()
        return Response({'message': 'Deleted'}, status=status.HTTP_204_NO_CONTENT)


class LocationTrackingUpdateView(APIView):
    def post(self, request):
        employee_code = request.data.get('employee_code')
        company_code = request.data.get('company_code')

        if not employee_code or not company_code:
            return Response({"error": "employee_code and company_code are required"}, status=status.HTTP_400_BAD_REQUEST)

        # Get today's date in timezone-aware format
        today = localtime().date()

        # Reuse tracking_id if exists
        existing_track = LocationTracking.objects.filter(employee_code=employee_code, date__date=today).first()
        if existing_track:
            tracking_id = existing_track.tracking_id
        else:
            # New tracking_id if first record of the day
            count_today = LocationTracking.objects.filter(date__date=today).count() + 1
            tracking_id = f'TRACK{str(count_today).zfill(4)}'

        # Add tracking_id, date, day, created_on automatically
        now = localtime()
        data = request.data.copy()
        data['tracking_id'] = tracking_id
        data['date'] = now
        data['day'] = now.strftime('%A')

        serializer = LocationTrackingSerializer(data=data)
        if serializer.is_valid():
            serializer.save(createdby=data.get('createdby'))
            return Response({
                "message": "Location update logged successfully",
                "tracking_id": tracking_id,
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
 
from collections import defaultdict   
    
class TaskGroupedByTaskIdAPIView(APIView):
    def get(self, request):
        tasks = Taskmanager.objects.all().order_by('-date_timestap')
        grouped = defaultdict(list)

        for task in tasks:
            grouped[task.task_id].append(task)

        response_data = []
        for task_id, task_entries in grouped.items():
            serializer = TaskmanagerSerializer(task_entries, many=True)
            response_data.append({
                "task_id": task_id,
                "entries": serializer.data
            })

        return Response(response_data, status=status.HTTP_200_OK)
    
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import EngineActivity, EngineModule, EngineSubmodule
from .serializers import EngineActivitySerializer, EngineModuleSerializer, EngineSubmoduleSerializer


# ==================== ENGINE ACTIVITY ====================
class EngineActivityListView(APIView):
    def get(self, request):
        try:
            activities = EngineActivity.objects.all()
            serializer = EngineActivitySerializer(activities, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineActivityDetailView(APIView):
    def get(self, request, id):
        try:
            activity = get_object_or_404(EngineActivity, id=id)
            serializer = EngineActivitySerializer(activity)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineActivityCreateView(APIView):
    def post(self, request):
        try:
            serializer = EngineActivitySerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineActivityUpdateView(APIView):
    def put(self, request, id):
        try:
            activity = get_object_or_404(EngineActivity, id=id)
            serializer = EngineActivitySerializer(activity, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineActivityDeleteView(APIView):
    def delete(self, request, id):
        try:
            activity = get_object_or_404(EngineActivity, id=id)
            activity.delete()
            return Response({"message": "EngineActivity deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ==================== ENGINE MODULE ====================
class EngineModuleListView(APIView):
    def get(self, request):
        try:
            modules = EngineModule.objects.all()
            serializer = EngineModuleSerializer(modules, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineModuleDetailView(APIView):
    def get(self, request, id):
        try:
            module = get_object_or_404(EngineModule, id=id)
            serializer = EngineModuleSerializer(module)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineModuleCreateView(APIView):
    def post(self, request):
        try:
            serializer = EngineModuleSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineModuleUpdateView(APIView):
    def put(self, request, id):
        try:
            module = get_object_or_404(EngineModule, id=id)
            serializer = EngineModuleSerializer(module, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineModuleDeleteView(APIView):
    def delete(self, request, id):
        try:
            module = get_object_or_404(EngineModule, id=id)
            module.delete()
            return Response({"message": "EngineModule deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ==================== ENGINE SUBMODULE ====================
class EngineSubmoduleListView(APIView):
    def get(self, request):
        try:
            submodules = EngineSubmodule.objects.all()
            serializer = EngineSubmoduleSerializer(submodules, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineSubmoduleDetailView(APIView):
    def get(self, request, id):
        try:
            submodule = get_object_or_404(EngineSubmodule, id=id)
            serializer = EngineSubmoduleSerializer(submodule)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineSubmoduleCreateView(APIView):
    def post(self, request):
        try:
            serializer = EngineSubmoduleSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineSubmoduleUpdateView(APIView):
    def put(self, request, id):
        try:
            submodule = get_object_or_404(EngineSubmodule, id=id)
            serializer = EngineSubmoduleSerializer(submodule, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EngineSubmoduleDeleteView(APIView):
    def delete(self, request, id):
        try:
            submodule = get_object_or_404(EngineSubmodule, id=id)
            submodule.delete()
            return Response({"message": "EngineSubmodule deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def get_weekly_attendance(request):
    employee_code = request.GET.get("employee_code")
    from_date = request.GET.get("from_date")
    to_date = request.GET.get("to_date")

    if employee_code and from_date and to_date:
        attendance = AttenadanceWeekly.objects.filter(
            employee_code=employee_code,
            attendance_date__range=[from_date, to_date]
        ).order_by("attendance_date")
        serializer = AttendanceWeeklySerializer(attendance, many=True)
        return Response(serializer.data)
    return Response([])


# views.py
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.db.models import Max
from datetime import datetime as dt
import json
from .models import AttenadanceWeekly

@csrf_exempt
def save_bulk_attendance(request):
    if request.method != "POST":
        return JsonResponse({"message": "Invalid request method"}, status=405)

    try:
        data = json.loads(request.body)
        records = data.get("records", [])
        if not records:
            return JsonResponse({"message": "No records to save"}, status=400)

        messages_list = []
        saved_count = 0
        max_id = AttenadanceWeekly.objects.aggregate(max_id=Max('attendance_id'))['max_id'] or 0

        for rec in records:
            emp_code = rec.get("employee_code")
            company_code = rec.get("company_code")
            date = rec.get("attendance_date")
            status = rec.get("status", "Pending")
            intime_str = rec.get("intime")
            outtime_str = rec.get("outtime")

            if not (emp_code and company_code and date):
                messages_list.append(f"⚠️ Skipped {date} — missing fields")
                continue

            if AttenadanceWeekly.objects.filter(employee_code=emp_code, attendance_date=date).exists():
                messages_list.append(f"❌ Cannot save for {date} — already exists")
                continue

            try:
                intime_obj = dt.strptime(intime_str, "%H:%M").time() if intime_str else None
                outtime_obj = dt.strptime(outtime_str, "%H:%M").time() if outtime_str else None

                work_hours = None
                if intime_obj and outtime_obj:
                    in_dt = dt.combine(dt.today(), intime_obj)
                    out_dt = dt.combine(dt.today(), outtime_obj)
                    work_hours = round((out_dt - in_dt).total_seconds() / 3600, 2)

                max_id += 1
                AttenadanceWeekly.objects.create(
                    attendance_id=max_id,
                    employee_code=emp_code,
                    company_code=company_code,
                    attendance_date=date,
                    status=status,
                    intime=intime_str or None,
                    outtime=outtime_str or None,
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

    except Exception as e:
        return JsonResponse({"message": f"Error parsing request: {str(e)}"}, status=500)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import AdvanceCutting, AdvancePaid
from .serializers import AdvanceCuttingSerializer, AdvancePaidSerializer

# ==================== ADVANCE CUTTING ====================

class AdvanceCuttingListView(APIView):
    def get(self, request):
        try:
            records = AdvanceCutting.objects.all()
            serializer = AdvanceCuttingSerializer(records, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvanceCuttingDetailView(APIView):
    def get(self, request, id):
        try:
            record = get_object_or_404(AdvanceCutting, id=id)
            serializer = AdvanceCuttingSerializer(record)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvanceCuttingCreateView(APIView):
    def post(self, request):
        try:
            serializer = AdvanceCuttingSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvanceCuttingUpdateView(APIView):
    def put(self, request, id):
        try:
            record = get_object_or_404(AdvanceCutting, id=id)
            serializer = AdvanceCuttingSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvanceCuttingDeleteView(APIView):
    def delete(self, request, id):
        try:
            record = get_object_or_404(AdvanceCutting, id=id)
            record.delete()
            return Response({"message": "AdvanceCutting deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ==================== ADVANCE PAID ====================

class AdvancePaidListView(APIView):
    def get(self, request):
        try:
            records = AdvancePaid.objects.all()
            serializer = AdvancePaidSerializer(records, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvancePaidDetailView(APIView):
    def get(self, request, id):
        try:
            record = get_object_or_404(AdvancePaid, id=id)
            serializer = AdvancePaidSerializer(record)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvancePaidCreateView(APIView):
    def post(self, request):
        try:
            serializer = AdvancePaidSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvancePaidUpdateView(APIView):
    def put(self, request, id):
        try:
            record = get_object_or_404(AdvancePaid, id=id)
            serializer = AdvancePaidSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class AdvancePaidDeleteView(APIView):
    def delete(self, request, id):
        try:
            record = get_object_or_404(AdvancePaid, id=id)
            record.delete()
            return Response({"message": "AdvancePaid deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



# views_api.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Employee, AttendanceDaily, EmployeeShift, AttendancePhotos, Leaveapplication
import base64

@api_view(["POST"])
@permission_classes([AllowAny])
def punchin_api(request):
    try:
        employee_code = request.data.get("employee_code")
        user_id = request.data.get("user_id")
        photo_data = request.data.get("photo")
        address = request.data.get("address")
        now = timezone.now()

        if not employee_code or not user_id:
            return Response({"message": "Session expired or invalid request"}, status=400)

        employee = Employee.objects.filter(employee_code=employee_code).first()
        if not employee:
            return Response({"message": "Employee not found"}, status=404)

        # Check holiday/weekoff
        from .views import is_holiday_or_weekoff  # Make sure this is importable
        if is_holiday_or_weekoff(employee_code, now.date()):
            return Response({"message": "Today is a holiday or weekly off"}, status=400)

        # Check leave
        leave_exists = Leaveapplication.objects.filter(
            employee_code=employee_code,
            status__iexact='Approved',
            fromdate__lte=now.date(),
            todate__gte=now.date(),
            duration__iexact='full day'
        ).exists()

        if leave_exists:
            return Response({"message": "Cannot punch in. You are on full day leave"}, status=400)

        if AttendanceDaily.objects.filter(employee_code=employee_code, date=now.date()).exists():
            return Response({"message": "Already punched in today"}, status=200)

        employeeshift = EmployeeShift.objects.filter(employee_code=employee_code).first()
        workshift_id = employeeshift.workshift_id if employeeshift else None

        attendance = AttendanceDaily.objects.create(
            employee_code=employee_code,
            date=now.date(),
            in_time=now.time(),
            remarks='Present',
            company_code=employee.company_code,
            department_code=employee.department_code,
            workshift_id=workshift_id,
            createdby=user_id,
            createdon=now
        )
        attendance.attendance_id = attendance.id
        attendance.save(update_fields=['attendance_id'])

        if photo_data:
            AttendancePhotos.objects.create(
                employee_code=employee_code,
                attendance_id=attendance.attendance_id,
                photo=base64.b64decode(photo_data.split(',')[1]),
                address=address,
                createdby=user_id,
                createdon=now
            )

        return Response({
            "message": f"Punched in at {now.strftime('%I:%M %p')}",
            "time": now.strftime('%I:%M %p')
        }, status=201)

    except Exception as e:
        return Response({"message": f"Error: {str(e)}"}, status=500)


# ==================== EMPLOYEE RM DETAILS ====================

class EmployeeRmDetailsListView(APIView):
    def get(self, request):
        try:
            records = EmployeeRmDetails.objects.all()
            serializer = EmployeeRmDetailsSerializer(records, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeeRmDetailsDetailView(APIView):
    def get(self, request, id):
        try:
            record = get_object_or_404(EmployeeRmDetails, id=id)
            serializer = EmployeeRmDetailsSerializer(record)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeeRmDetailsCreateView(APIView):
    def post(self, request):
        try:
            serializer = EmployeeRmDetailsSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeeRmDetailsUpdateView(APIView):
    def put(self, request, id):
        try:
            record = get_object_or_404(EmployeeRmDetails, id=id)
            serializer = EmployeeRmDetailsSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeeRmDetailsDeleteView(APIView):
    def delete(self, request, id):
        try:
            record = get_object_or_404(EmployeeRmDetails, id=id)
            record.delete()
            return Response({"message": "EmployeeRmDetails deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status
from .models import AttendanceDaily, Leaveapplication
from .serializers import AttendanceDailySerializer, LeaveApplicationSerializer
from datetime import datetime

@api_view(['GET'])
@permission_classes([AllowAny])
def get_attendance(request):
    employee_code = request.GET.get("employee_code")
    start = request.GET.get("start")
    end = request.GET.get("end")

    if not (employee_code and start and end):
        return Response({"error": "Missing parameters"}, status=400)

    records = AttendanceDaily.objects.filter(
        employee_code=employee_code,
        date__range=[start, end]
    )
    serializer = AttendanceDailySerializer(records, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_approved_leaves(request):
    employee_code = request.GET.get("employee_code")
    month = request.GET.get("month")

    if not (employee_code and month):
        return Response({"error": "Missing parameters"}, status=400)

    records = Leaveapplication.objects.filter(
        employee_code=employee_code,
        status__iexact='Approved',
        fromdate__month=month
    )
    serializer = LeaveApplicationSerializer(records, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_pending_leaves(request):
    employee_code = request.GET.get("employee_code")
    if not employee_code:
        return Response({"error": "Missing employee_code"}, status=400)

    records = Leaveapplication.objects.filter(
        employee_code=employee_code,
        status__iexact='Pending'
    )
    serializer = LeaveApplicationSerializer(records, many=True)
    return Response(serializer.data)


# ==================== PF DIVISIONAL OFFICE ====================

class PfDivisionalOfficeListView(APIView):
    def get(self, request):
        try:
            records = PfDivisionalOffice.objects.all()
            serializer = PfDivisionalOfficeSerializer(records, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PfDivisionalOfficeDetailView(APIView):
    def get(self, request, id):
        try:
            record = get_object_or_404(PfDivisionalOffice, id=id)
            serializer = PfDivisionalOfficeSerializer(record)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PfDivisionalOfficeCreateView(APIView):
    def post(self, request):
        try:
            serializer = PfDivisionalOfficeSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PfDivisionalOfficeUpdateView(APIView):
    def put(self, request, id):
        try:
            record = get_object_or_404(PfDivisionalOffice, id=id)
            serializer = PfDivisionalOfficeSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PfDivisionalOfficeDeleteView(APIView):
    def delete(self, request, id):
        try:
            record = get_object_or_404(PfDivisionalOffice, id=id)
            record.delete()
            return Response({"message": "PfDivisionalOffice deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        

class TaskstatusmanagerCreateView(APIView):
    def post(self, request):
        serializer = TaskstatusmanagerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskstatusmanagerListView(APIView):
    def get(self, request):
        tasks = Taskstatusmanager.objects.all()
        serializer = TaskstatusmanagerSerializer(tasks, many=True)
        return Response(serializer.data)

class TaskstatusmanagerEditView(APIView):
    def get(self, request, id):  
        task = get_object_or_404(Taskstatusmanager, id=id)
        serializer = TaskstatusmanagerSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        task = get_object_or_404(Taskstatusmanager, id=id)
        serializer = TaskstatusmanagerSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskstatusmanagerDeleteView(APIView):
    def get(self, request, id):  
        task = get_object_or_404(Taskstatusmanager, id=id)
        serializer = TaskstatusmanagerSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, id):  
        task = get_object_or_404(Taskstatusmanager, id=id)
        task.delete()
        return Response({"message": "Task status deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

# ==================== EMP LEAVES ALLOCATION ====================
class EmpLeavesAllocationListView(APIView):
    def get(self, request):
        try:
            leaves = EmpLeavesAllocation.objects.all()
            serializer = EmpLeavesAllocationSerializer(leaves, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmpLeavesAllocationDetailView(APIView):
    def get(self, request, id):
        try:
            leave = get_object_or_404(EmpLeavesAllocation, id=id)
            serializer = EmpLeavesAllocationSerializer(leave)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmpLeavesAllocationCreateView(APIView):
    def post(self, request):
        try:
            data = request.data.copy()
            data['createdby'] = request.session.get('UserId')  # Optionally set createdby
            serializer = EmpLeavesAllocationSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmpLeavesAllocationUpdateView(APIView):
    def put(self, request, id):
        try:
            leave = get_object_or_404(EmpLeavesAllocation, id=id)
            data = request.data.copy()
            data['updatedby'] = request.session.get('UserId')  # Optionally set updatedby
            serializer = EmpLeavesAllocationSerializer(leave, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmpLeavesAllocationDeleteView(APIView):
    def delete(self, request, id):
        try:
            leave = get_object_or_404(EmpLeavesAllocation, id=id)
            leave.delete()
            return Response({"message": "EmpLeavesAllocation deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils.timezone import now as tz_now
from .models import EmployeeBreakLog

@api_view(['POST'])
def break_in_api(request):
    employee_code = request.data.get('employee_code')
    user_id = request.data.get('user_id')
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
        return Response({'status': 'success', 'message': 'Break-in recorded'}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'status': 'error', 'message': f'Break-in error: {str(e)}'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def break_out_api(request):
    employee_code = request.data.get('employee_code')
    user_id = request.data.get('user_id')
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
            return Response({'status': 'success', 'message': 'Break-out recorded'}, status=status.HTTP_200_OK)
        else:
            return Response({'status': 'error', 'message': 'No active break-in found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'status': 'error', 'message': f'Break-out error: {str(e)}'}, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import EmployeeBreakLog

@api_view(['GET'])
def break_log_list(request):
    try:
        logs = EmployeeBreakLog.objects.all().order_by('-id')
        data = []

        for log in logs:
            data.append({
                'id': log.id,
                'employee_code': log.employee_code,
                'break_in': log.break_in,
                'break_out': log.break_out,
                'date': log.date,
                'day': log.day,
                'created_on': log.created_on,
                'created_by': log.created_by,
                'updated_on': log.updated_on,
                'updated_by': log.updated_by,
            })

        return Response({'status': 'success', 'data': data}, status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



@api_view(['GET'])
def break_log_list(request):
    try:
        employee_code = request.GET.get('employee_code')
        logs = EmployeeBreakLog.objects.all().order_by('-id')
        
        if employee_code:
            logs = logs.filter(employee_code=employee_code)

        data = [{
            'id': log.id,
            'employee_code': log.employee_code,
            'break_in': log.break_in,
            'break_out': log.break_out,
            'date': log.date,
            'day': log.day,
            'created_on': log.created_on,
            'created_by': log.created_by,
            'updated_on': log.updated_on,
            'updated_by': log.updated_by,
        } for log in logs]

        return Response({'status': 'success', 'data': data}, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({'status': 'error', 'message': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    

# ==================== EEmployeebiometric ====================
class EmployeebiometricListView(APIView):
    def get(self, request):
        try:
            bio = Employeebiometric.objects.all()
            serializer = EmployeeBiometricSerializer(bio, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeebiometricDetailView(APIView):
    def get(self, request, id):
        try:
            leave = get_object_or_404(Employeebiometric, id=id)
            serializer = EmployeeBiometricSerializer(leave)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeebiometricCreateView(APIView):
    def post(self, request):
        try:
            data = request.data.copy()
            data['createdby'] = request.session.get('UserId')  # Optionally set createdby
            serializer = EmployeeBiometricSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeebiometricUpdateView(APIView):
    def get(self, request, id):
        try:
            leave = get_object_or_404(Employeebiometric, id=id)
            serializer = EmployeeBiometricSerializer(leave)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put(self, request, id):
        try:
            bio = get_object_or_404(Employeebiometric, id=id)
            data = request.data.copy()
            data['updatedby'] = request.session.get('UserId')  
            serializer = EmployeeBiometricSerializer(bio, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class EmployeebiometricDeleteView(APIView):
    def get(self, request, id):
        try:
            leave = get_object_or_404(Employeebiometric, id=id)
            serializer = EmployeeBiometricSerializer(leave)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    def delete(self, request, id):
    
        try:
            bio = get_object_or_404(Employeebiometric, id=id)
            bio.delete()
            return Response({"message": "Employeebiometric deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction, connection
from datetime import datetime

WORKSHIFT_ID = 1
CREATED_BY = 1

def combine_date_time(date_str, time_str):
    if time_str:
        return datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M:%S")
    return None

def get_next_attendance_id():
    with connection.cursor() as cursor:
        cursor.execute("SELECT COALESCE(MAX(attendance_id), 0) + 1 FROM attendance_daily")
        return cursor.fetchone()[0]

@api_view(['POST'])
def save_attendance_records_api(request):
    """
    Expects JSON:
    {
        "records": [
            {
                "emp_id": "...",         # biometricemp_id from Employeebiometric
                "date": "YYYY-MM-DD",
                "check_in": "HH:MM:SS" or null,
                "break_in": "HH:MM:SS" or null,
                "break_out": "HH:MM:SS" or null,
                "check_out": "HH:MM:SS" or null,
                "work_hours": float,
                "overtime": string
            },
            ...
        ]
    }
    """

    records = request.data.get("records")
    if not records or not isinstance(records, list):
        return Response({"error": "Invalid or missing 'records' list."}, status=status.HTTP_400_BAD_REQUEST)


    try:
        with transaction.atomic():
            for rec in records:
                biometric_emp_id = rec.get("emp_id")
                date_val_str = rec.get("date")
                ci_str = rec.get("check_in")
                bi_str = rec.get("break_in")
                bo_str = rec.get("break_out")
                co_str = rec.get("check_out")
                work_hours = rec.get("work_hours", 0)
                overtime = rec.get("overtime", "0")

                # Lookup employee_code from biometric_emp_id
                try:
                    emp_bio = Employeebiometric.objects.get(biometricemp_id=biometric_emp_id)
                except Employeebiometric.DoesNotExist:
                    continue  # skip if no mapping

                emp_code = emp_bio.employee_code

                # Lookup company_code, department_code from employee_code
                try:
                    emp = Employee.objects.get(employee_code=emp_code)
                    comp_code = emp.company_code
                    dept_code = emp.department_code
                except Employee.DoesNotExist:
                    comp_code = None
                    dept_code = None

                date_val = datetime.strptime(date_val_str, "%Y-%m-%d").date()

                # Parse datetime fields or None
                ci = combine_date_time(date_val_str, ci_str)
                co = combine_date_time(date_val_str, co_str)

                # Get next attendance_id for daily
                next_attendance_id = get_next_attendance_id()

                # Save AttendanceDaily with manual attendance_id
                attendance_daily = AttendanceDaily(
                    attendance_id=next_attendance_id,
                    employee_code=emp_code,
                    date=date_val,
                    in_time=ci,
                    out_time=co,
                    work_hours=work_hours,
                    remarks=None,
                    workshift_id=WORKSHIFT_ID,
                    company_code=comp_code,
                    department_code=dept_code,
                    createdby=CREATED_BY,
                )
                attendance_daily.save()

                # Get next attendance_id for weekly (if separate ID needed)
                # Or reuse the same ID depending on your DB design
                # I assume weekly attendance_id is different, so get new one:
                next_attendance_id_weekly = get_next_attendance_id()  # or use different logic if different table

                attendance_weekly = AttenadanceWeekly(
                    attendance_id=next_attendance_id_weekly,
                    employee_code=emp_code,
                    company_code=comp_code,
                    present=1,
                    weekoff=0,
                    attendance_date=date_val,
                    work_hours=work_hours,
                    actual_hours=work_hours,
                    intime=ci,
                    outtime=co,
                    actual_intime=ci,
                    actual_outtime=co,
                    approver=None,
                    status="pending",
                    workshift_id=WORKSHIFT_ID,
                    department_code=dept_code,
                    createdby=CREATED_BY,
                )
                attendance_weekly.save()

                # Break log - always insert with possible None for break_in/out
                bi = combine_date_time(date_val_str, bi_str)
                bo = combine_date_time(date_val_str, bo_str)

                EmployeeBreakLog.objects.create(
                    employee_code=emp_code,
                    break_in=bi,
                    break_out=bo,
                    date=date_val,
                    created_by=CREATED_BY,
                )

        return Response({"message": f"Successfully saved {len(records)} attendance records."}, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    
from datetime import datetime as dt

@api_view(['GET'])
def monthwise_report_api(request):
    # Get query parameters
    month_param = request.GET.get("month")
    year_param = request.GET.get("year")
    companyId = request.GET.get("companyId")
    employee_code = request.GET.get("employeeId")  # optional

    # Validate required params
    if not month_param or not year_param or not companyId:
        return Response(
            {"error": "month, year, and companyId are required parameters"},
            status=400
        )

    try:
        month = int(month_param)
        year = int(year_param)
    except ValueError:
        return Response(
            {"error": "month and year must be integers"},
            status=400
        )

    try:
        # Fetch company
        company_qs = Company.objects.filter(company_code=companyId)

        # Filter salary details
        salary_qs = Salarydetail.objects.filter(
            month=month, year=year, company_code=companyId
        )
        if employee_code:
            salary_qs = salary_qs.filter(employee_code=employee_code)

        # Get employees with salary data
        employeeAvailable = salary_qs.values_list('employee_code', flat=True).distinct()
        employees = Employee.objects.filter(
            employee_code__in=employeeAvailable
        ).order_by('employee_firstname', 'employee_middlename', 'employee_lastname')

        # Payhead master lookup
        payheadmaster = Payheadmaster.objects.exclude(payheadmaster_id__in=[20])
        payhead_lookup = {ph.payheadmaster_id: ph.payheadname for ph in Payheadmaster.objects.all()}

        # Attendance date range
        start_date = dt(year, month, 1)
        _, last_day = calendar.monthrange(year, month)
        end_date = dt(year, month, last_day)

        # Prepare salary by employee & column totals
        salary_by_employee = {}
        column_totals = {
            "Basic Salary": 0.0, "House Rent": 0.0, "Conveyance": 0.0, "CLA": 0.0,
            "Medical": 0.0, "Other All": 0.0, "Over Time": 0.0, "Arrears": 0.0,
            "Bonus": 0.0, "Gross Total": 0.0, "travelling allowa": 0.0, "Others": 0.0,
            "Total DED": 0.0, "PF Count Bal": 0.0, "net_pay": 0.0,
        }

        for sd in salary_qs:
            emp_code = sd.employee_code
            if emp_code not in salary_by_employee:
                salary_by_employee[emp_code] = {}

            if sd.pay_allowances:
                ph_id = sd.payheadmaster_id
                key = payhead_lookup.get(ph_id, f"pay_{ph_id}")
                amount = float(sd.amount or 0.0)
                salary_by_employee[emp_code][key] = amount
                if key in column_totals:
                    column_totals[key] += amount
            elif sd.deduction:
                ph_id = sd.deduction
                key = payhead_lookup.get(ph_id, f"ded_{ph_id}")
                amount = float(sd.amounts or 0.0)
                salary_by_employee[emp_code][key] = amount
                if key in column_totals:
                    column_totals[key] += amount

        # Attendance counts
        empattendance = {}
        for employee in employees:
            attendance_count = AttenadanceWeekly.objects.filter(
                employee_code=employee.employee_code,
                attendance_date__range=(start_date, end_date)
            ).count()
            empattendance[employee.employee_code] = attendance_count

        # Response data
        return Response({
            "company": list(company_qs.values()),
            "employees": list(employees.values()),
            "payheadmaster": list(payheadmaster.values()),
            "salarydetail": list(salary_qs.values()),
            "salary_by_employee": salary_by_employee,
            "empattendance": empattendance,
            "column_totals": column_totals
        })

    except Exception as e:
        return Response({"error": str(e)}, status=400)


# views_api.py
from collections import defaultdict
from django.db.models import Sum


@api_view(['GET'])
def yearwise_report_api(request):
    # Get query params
    year_param = request.GET.get("year")
    companyId = request.GET.get("companyId")
    employeeId = request.GET.get("employeeId")  # optional

    # Validate required params
    if not year_param or not companyId:
        return Response(
            {"error": "year and companyId are required parameters"},
            status=400
        )

    try:
        year = int(year_param)
    except ValueError:
        return Response({"error": "year must be an integer"}, status=400)

    try:
        # Filter salarydetail
        salarydetail_qs = Salarydetail.objects.filter(
            year=year, company_code=companyId
        )

        selected_employee = None
        if employeeId:
            salarydetail_qs = salarydetail_qs.filter(employee_code=employeeId)
            selected_employee = Employee.objects.filter(employee_code=employeeId).first()

        # Distinct employees
        employeeAvailable = salarydetail_qs.values_list('employee_code', flat=True).distinct()
        employees = Employee.objects.filter(employee_code__in=employeeAvailable).order_by(
            'employee_firstname', 'employee_middlename', 'employee_lastname'
        )

        # Company info
        company_qs = Company.objects.filter(company_code=companyId).first()
        payheadmaster = Payheadmaster.objects.exclude(payheadmaster_id__in=[16, 17])
        salary = Salary.objects.filter(year=year)

        # Month names
        month_names = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]

        # Prepare monthwise data & totals
        monthwise_data = defaultdict(lambda: defaultdict(int))
        total_row = defaultdict(int)

        pay_ids_map = [
            (1, 'basic'), (2, 'houserent'), (3, 'convey'), (4, 'cla'),
            (5, 'medical'), (6, 'otherall'), (7, 'overtime'),
            (8, 'arrears'), (9, 'bonus'), (10, 'grosstotal'),
            (11, 'pfcounter'), (12, 'others'), (13, 'totalded'),
            (14, 'pfcountbal'), (15, 'salarycredited')
        ]

        for month in range(1, 13):
            for pay_id, key_name in pay_ids_map:
                total = salarydetail_qs.filter(month=month, pay_allowances=pay_id).aggregate(
                    total=Sum('amount')
                )['total'] or 0
                monthwise_data[month_names[month-1]][key_name] = total
                total_row[key_name] += total

        # Response
        return Response({
            "company": company_qs and company_qs.__dict__ or None,
            "employees": list(employees.values()),
            "selected_employee": selected_employee and selected_employee.__dict__ or None,
            "payheadmaster": list(payheadmaster.values()),
            "salary": list(salary.values()),
            "year": year,
            "monthwise_data": dict(monthwise_data),
            "total_row": dict(total_row),
        })

    except Exception as e:
        return Response({"error": str(e)}, status=400)

class UserActivityLogListView(generics.ListAPIView):
    queryset = UserActivityLog.objects.all()
    serializer_class = UserActivityLogSerializer

class NotificationLogListAPIView(generics.ListAPIView):
    queryset = NotificationLog.objects.all().order_by('-created_on')
    serializer_class = NotificationLogSerializer

# =================== LEDGER MASTER ===================
class LedgerListView(APIView):
    def get(self, request, format=None):
        try:
            data = LedgerMaster.objects.all()
            return Response({"ledgers": LedgerMasterSerializer(data, many=True).data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LedgerDetailView(APIView):
    def get(self, request, ledger_id, format=None):
        try:
            obj = get_object_or_404(LedgerMaster, ledger_id=ledger_id)
            return Response(LedgerMasterSerializer(obj).data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({"error": "Ledger not found"}, status=status.HTTP_404_NOT_FOUND)


class LedgerCreateView(APIView):
    def post(self, request, format=None):
        try:
            serializer = LedgerMasterSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(created_by=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError:
            return Response({"error": "Duplicate Ledger entry"}, status=status.HTTP_400_BAD_REQUEST)


class LedgerUpdateView(APIView):
    def put(self, request, ledger_id, format=None):
        try:
            obj = get_object_or_404(LedgerMaster, ledger_id=ledger_id)
            serializer = LedgerMasterSerializer(obj, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save(updated_by=request.session.get('UserId'))
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({"error": "Ledger not found"}, status=status.HTTP_404_NOT_FOUND)


class LedgerDeleteView(APIView):
    def delete(self, request, format=None):
        ids = request.data.get("selectedIdsOfLedger", [])
        if not ids:
            return Response({"error": "No Ledgers selected"}, status=status.HTTP_400_BAD_REQUEST)
        deleted_count, _ = LedgerMaster.objects.filter(ledger_id__in=ids).delete()
        if deleted_count == 0:
            return Response({"error": "No matching Ledgers found"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# =================== PURCHASE ===================
class PurchaseListView(APIView):
    def get(self, request, format=None):
        data = Purchase.objects.all()
        return Response({"purchases": PurchaseSerializer(data, many=True).data}, status=status.HTTP_200_OK)


class PurchaseDetailView(APIView):
    def get(self, request, purchase_id, format=None):
        obj = get_object_or_404(Purchase, purchase_id=purchase_id)
        return Response(PurchaseSerializer(obj).data, status=status.HTTP_200_OK)


class PurchaseCreateView(APIView):
    def post(self, request, format=None):
        serializer = PurchaseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PurchaseUpdateView(APIView):
    def put(self, request, purchase_id, format=None):
        obj = get_object_or_404(Purchase, purchase_id=purchase_id)
        serializer = PurchaseSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updated_by=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PurchaseDeleteView(APIView):
    def delete(self, request, format=None):
        ids = request.data.get("selectedIdsOfPurchase", [])
        deleted_count, _ = Purchase.objects.filter(purchase_id__in=ids).delete()
        if deleted_count == 0:
            return Response({"error": "No matching Purchases found"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# =================== SALES ===================
class SalesListView(APIView):
    def get(self, request, format=None):
        data = Sales.objects.all()
        return Response({"sales": SalesSerializer(data, many=True).data}, status=status.HTTP_200_OK)


class SalesDetailView(APIView):
    def get(self, request, sales_id, format=None):
        obj = get_object_or_404(Sales, sales_id=sales_id)
        return Response(SalesSerializer(obj).data, status=status.HTTP_200_OK)


class SalesCreateView(APIView):
    def post(self, request, format=None):
        serializer = SalesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SalesUpdateView(APIView):
    def put(self, request, sales_id, format=None):
        obj = get_object_or_404(Sales, sales_id=sales_id)
        serializer = SalesSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updated_by=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SalesDeleteView(APIView):
    def delete(self, request, format=None):
        ids = request.data.get("selectedIdsOfSales", [])
        deleted_count, _ = Sales.objects.filter(sales_id__in=ids).delete()
        if deleted_count == 0:
            return Response({"error": "No matching Sales found"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


# =================== SUPPLIERS ===================
class SuppliersListView(APIView):
    def get(self, request, format=None):
        data = Suppliers.objects.all()
        return Response({"suppliers": SuppliersSerializer(data, many=True).data}, status=status.HTTP_200_OK)


class SuppliersDetailView(APIView):
    def get(self, request, supplier_id, format=None):
        obj = get_object_or_404(Suppliers, supplier_id=supplier_id)
        return Response(SuppliersSerializer(obj).data, status=status.HTTP_200_OK)


class SuppliersCreateView(APIView):
    def post(self, request, format=None):
        serializer = SuppliersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SuppliersUpdateView(APIView):
    def put(self, request, supplier_id, format=None):
        obj = get_object_or_404(Suppliers, supplier_id=supplier_id)
        serializer = SuppliersSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updated_by=request.session.get('UserId'))
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SuppliersDeleteView(APIView):
    def delete(self, request, format=None):
        ids = request.data.get("selectedIdsOfSuppliers", [])
        deleted_count, _ = Suppliers.objects.filter(supplier_id__in=ids).delete()
        if deleted_count == 0:
            return Response({"error": "No matching Suppliers found"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



class TransactionListView(APIView):
    def get(self, request, format=None):
        data = Transactions.objects.all()
        return Response({"transactions": TransactionsSerializer(data, many=True).data}, status=status.HTTP_200_OK)


class TransactionDetailView(APIView):
    def get(self, request, transaction_id, format=None):
        obj = get_object_or_404(Transactions, transaction_id=transaction_id)
        return Response(TransactionsSerializer(obj).data, status=status.HTTP_200_OK)


class TransactionCreateView(APIView):
    def post(self, request, format=None):
        serializer = TransactionsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.session.get('UserId'),
                created_on=timezone.now()
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TransactionUpdateView(APIView):
    def put(self, request, transaction_id, format=None):
        obj = get_object_or_404(Transactions, transaction_id=transaction_id)
        serializer = TransactionsSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(
                updated_by=request.session.get('UserId'),
                updated_on=timezone.now()
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TransactionDeleteView(APIView):
    def delete(self, request, format=None):
        ids = request.data.get("selectedIdsOfTransactions", [])
        deleted_count, _ = Transactions.objects.filter(transaction_id__in=ids).delete()
        if deleted_count == 0:
            return Response({"error": "No matching Transactions found"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


class EmployeePayheadList(APIView):
    def get (self, request):
        employeepahead = EmployeePayhead.objects.all()
        serializer = EmployeePayheadSerializer(employeepahead, many=True)
        return Response(serializer.data)


class EmployeeheadCreateview(APIView):
    def post (self, request):
        serializer = EmployeePayheadSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeheadEditView(APIView):
    def get(self, request, id):  
        employeepahead = get_object_or_404(EmployeePayhead, id=id)
        serializer = EmployeePayheadSerializer(employeepahead)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        employeepahead = get_object_or_404(EmployeePayhead, id=id)
        serializer = EmployeePayheadSerializer(employeepahead, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeheadDeleteView(APIView):
    def get(self, request, id):  
        employeepahead = get_object_or_404(EmployeePayhead, id=id)
        serializer = EmployeePayheadSerializer(employeepahead)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, id):  
        employeepahead = get_object_or_404(EmployeePayhead, id=id)
        employeepahead.delete()
        return Response({"message": "Employee Payhead status deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from django.db.models import Max
def generate_appraisal_code():
    last = EmployeeAppraisal.objects.aggregate(last_code=Max("appriasal_code"))["last_code"]
    if last:
        num = int(last.replace("APR", "")) + 1
    else:
        num = 1
    return f"APR{num:04d}"

from itertools import zip_longest

class EmployeePayheadAPIView(APIView):
    def post(self, request, employee_id):
        try:
            employee = get_object_or_404(Employee, employee_code=employee_id)

            # ✅ Collect lists from request (form-data with multiple values)
            payhead_ids = request.data.getlist("payhead_id[]")
            payhead_types = request.data.getlist("payhead_type[]")
            amounts = request.data.getlist("amount[]")
            percentages = request.data.getlist("percentage[]")

            appraisal_from = request.data.get("appraisal_from")
            appraisal_to = request.data.get("appraisal_to")

            # Compute appraisal year range
            year_range = (
                f"{appraisal_from[:4]}-{appraisal_to[:4]}"
                if appraisal_from and appraisal_to
                else None
            )

            # ✅ Create EmployeeAppraisal record
            appraisal = EmployeeAppraisal.objects.create(
                appriasal_code=generate_appraisal_code(),
                employee_code=employee.employee_code,
                appraisal_year=year_range,
                appraisal_from=appraisal_from,
                appraisal_to=appraisal_to,
                createdon=timezone.now(),
                createdby=request.session.get("UserId") or "system",
                updatedon=timezone.now(),
                updatedby=request.session.get("UserId") or "system",
            )

            saved_count = 0

            # ✅ Loop through all rows and create EmployeePayhead entries
            for pid, salary_type, amt, perc in zip(payhead_ids, payhead_types, amounts, percentages):
                if pid and (amt or perc):
                    try:
                        payhead_master = Payheadmaster.objects.get(payheadmaster_id=pid)
                        EmployeePayhead.objects.create(
                            employee_code=employee.employee_code,
                            payhead_name=payhead_master.payheadmaster_id,
                            appriasal_code=appraisal.appriasal_code,
                            salary_type=salary_type,
                            unit=amt if amt else None,
                            percentage=perc if salary_type == "2" else None,
                            created_on=timezone.now(),
                            created_by=request.session.get("UserId") or None,
                        )
                        saved_count += 1
                    except Payheadmaster.DoesNotExist:
                        continue  # Skip invalid payhead IDs

            return Response(
                {
                    "message": f"✅ {saved_count} Payheads & Appraisal {appraisal.appriasal_code} saved successfully."
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class ExpensesReimburseCreateView(APIView):
    def post(self, request):
        serializer =ExpensesReimburseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ExpensesReimburseListView(APIView):
    def get(self, request):
        exp_reimburse =ExpensesReimburse.objects.all()
        serializer =ExpensesReimburseSerializer(exp_reimburse, many=True)
        return Response(serializer.data)

class ExpensesReimburseEditView(APIView):
    def get(self, request, sr_no):  
        exp_reimburse = get_object_or_404(ExpensesReimburse, sr_no=sr_no)
        serializer =ExpensesReimburseSerializer(exp_reimburse)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, sr_no):
        exp_reimburse = get_object_or_404(ExpensesReimburse, sr_no=sr_no)
        serializer =ExpensesReimburseSerializer(exp_reimburse, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ExpensesReimburseDeleteView(APIView):
    def get(self, request, sr_no):  
        exp_reimburse = get_object_or_404(ExpensesReimburse, sr_no=sr_no)
        serializer =ExpensesReimburseSerializer(exp_reimburse)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, sr_no):  
        exp_reimburse = get_object_or_404(ExpensesReimburse, sr_no=sr_no)
        exp_reimburse.delete()
        return Response({"message": "Expenses Reimburse status deleted successfully"}, status=status.HTTP_204_NO_CONTENT)



# ---------------- EmployeeMonthlyReport APIs ----------------

class EmployeeMonthlyReportCreateView(APIView):
    def post(self, request):
        serializer = EmployeeMonthlyReportSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeMonthlyReportListView(APIView):
    def get(self, request):
        reports = EmployeeMonthlyReport.objects.all().order_by("-year", "-month")
        serializer = EmployeeMonthlyReportSerializer(reports, many=True)
        return Response(serializer.data)


class EmployeeMonthlyReportEditView(APIView):
    def get(self, request, employee_code, month, year):
        report = get_object_or_404(
            EmployeeMonthlyReport,
            employee_code=employee_code,
            month=month,
            year=year,
        )
        serializer = EmployeeMonthlyReportSerializer(report)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, employee_code, month, year):
        report = get_object_or_404(
            EmployeeMonthlyReport,
            employee_code=employee_code,
            month=month,
            year=year,
        )
        serializer = EmployeeMonthlyReportSerializer(report, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeMonthlyReportDeleteView(APIView):
    def delete(self, request, employee_code, month, year):
        report = get_object_or_404(
            EmployeeMonthlyReport,
            employee_code=employee_code,
            month=month,
            year=year,
        )
        report.delete()
        return Response(
            {"message": "Employee monthly report deleted successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )

# ---------------- EmployeeSalaryDetailsMonthly APIs ----------------

class EmployeeSalaryDetailsMonthlyCreateView(APIView):
    def post(self, request):
        serializer = EmployeeSalaryDetailsMonthlySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeSalaryDetailsMonthlyListView(APIView):
    def get(self, request):
        salary_details = EmployeeSalaryDetailsMonthly.objects.all().order_by("-year", "-month")
        serializer = EmployeeSalaryDetailsMonthlySerializer(salary_details, many=True)
        return Response(serializer.data)


class EmployeeSalaryDetailsMonthlyEditView(APIView):
    def get(self, request, employee_code, month, year, payheadmaster_id):
        detail = get_object_or_404(
            EmployeeSalaryDetailsMonthly,
            employee_code=employee_code,
            month=month,
            year=year,
            payheadmaster_id=payheadmaster_id,
        )
        serializer = EmployeeSalaryDetailsMonthlySerializer(detail)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, employee_code, month, year, payheadmaster_id):
        detail = get_object_or_404(
            EmployeeSalaryDetailsMonthly,
            employee_code=employee_code,
            month=month,
            year=year,
            payheadmaster_id=payheadmaster_id,
        )
        serializer = EmployeeSalaryDetailsMonthlySerializer(detail, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeSalaryDetailsMonthlyDeleteView(APIView):
    def delete(self, request, employee_code, month, year, payheadmaster_id):
        detail = get_object_or_404(
            EmployeeSalaryDetailsMonthly,
            employee_code=employee_code,
            month=month,
            year=year,
            payheadmaster_id=payheadmaster_id,
        )
        detail.delete()
        return Response(
            {"message": "Employee salary details deleted successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )

# List all expenses
class ExpensesMasterList(APIView):
    def get(self, request):
        expenses = ExpensesMaster.objects.all()
        serializer = ExpensesMasterSerializer(expenses, many=True)
        return Response(serializer.data)


# Create a new expense
class ExpensesMasterCreateView(APIView):
    def post(self, request):
        # Get the max ID and increment
        max_id = ExpensesMaster.objects.aggregate(max_id=models.Max("expenses_master_id"))["max_id"]
        next_id = (max_id or 0) + 1  

        data = request.data.copy()
        data["expenses_master_id"] = next_id  

        serializer = ExpensesMasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Get or Update a specific expense
class ExpensesMasterEditView(APIView):
    def get(self, request, id):
        expense = get_object_or_404(ExpensesMaster, id=id)
        serializer = ExpensesMasterSerializer(expense)
        return Response(serializer.data)

    def put(self, request, id):
        expense = get_object_or_404(ExpensesMaster, id=id)
        serializer = ExpensesMasterSerializer(expense, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Get or Delete a specific expense
class ExpensesMasterDeleteView(APIView):
    def get(self, request, id):
        expense = get_object_or_404(ExpensesMaster, pk=id)
        serializer = ExpensesMasterSerializer(expense)
        return Response(serializer.data)

    def delete(self, request, id):
        expense = get_object_or_404(ExpensesMaster, pk=id)
        expense.delete()
        return Response({"message": "Expense deleted successfully"}, status=status.HTTP_204_NO_CONTENT)