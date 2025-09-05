from django.urls import path
from main.views import *  # Import views from the same app
from .register import *
from main.api_view import *

urlpatterns = [
    path('', home, name='home'),
    path('modulesMst/',modulesMst,name="modulesMst"),
    path('subModulesMst/',subModuleMst,name="subModulesMst"),
    path('activityMst/',activityMst,name="activityMst"),
    path('login/',login_page,name="login"),
    path('register_page/',register_page,name="register_page"),
    path('logout/',logout,name="logout"),
    path('moduleedit/<id>',moduleedit,name="moduleedit"),
    path('moduledelete/<id>',moduledelete,name="moduleedit"),
    path('subModuleEdit/<id>',subModuleEdit,name="subModuleEdit"),
    path('subModuleDelete/<id>',subModuleDelete,name="subModuleDelete"),
    path('activityEdit/<id>',activityEdit,name="activityEdit"),
    path('activityDelete/<id>',activityDelete,name="activityDelete"),
  
    path('leavecategory/', leavecategory, name='leavecategory'),
    path('leavecategoryedit/<int:leavecategory_id>', leavecategoryedit, name='leavecategoryedit'),
    path('leavecategorydelete/<int:leavecategory_id>/', leavecategorydelete, name='leavecategorydelete'),


    path('leavedetails/', leavedetails, name='leavedetails'),
    path('leavedetails/edit/<int:id>/', edit_leavedetails, name='edit_leave_details'),
    path('leavedetailsdelete/<int:leavedetails_id>/', leavedetailsdelete, name='leavedetailsdelete'),
    
    path('addloans/', addloans, name='addloans'),
    path('addloansedit/<int:addloans_id>/', addloansedit, name='addloansedit'),
    path('addloansdelete/<int:addloans_id>/', addloansdelete, name='addloansdelete'),

    
    path('department/', department, name='department'),
    path('departmentedit/<str:department_code>/', departmentedit, name='departmentedit'),
    path('departmentdelete/<str:department_code>/', departmentdelete, name='departmentdelete'),

    
    
    path('divisions/', divisions, name='divisions'),
    path('divisionsedit/<str:division_code>/',divisionsedit,name="divisionsedit"), 
    path('divisionsdelete/<str:division_code>/', divisionsdelete, name="divisionsdelete"),

    
    
    path('user-profile/', userProfile, name='userProfile'),
    path('privilegeMst/', privilegeMst, name='privilegeMst'),
    path('patientDetails/',patientDetails, name='patientDetails'),
    path('hrms/', hrms, name='hrms'),
    path('patientDetails/', patientDetails, name='patientDetails'),
    
    path('financialyeasview/', financialyear, name='financialyearview'),
    path('financialyear_edit/<int:financialyear_id>/', financialyear_edit, name='financialyear_edit'),
    
    path('workshift/', workshift, name='workshift'),
 
    path('taskmanager/', taskmanager, name='taskmanager'),
    # path('assignshift/',assignshift, name='assignshift'),
    path('assignshift/<str:employee_code>/', assignshift, name='assignshift'),


    path('loantype/', loantype, name='loantype'),
    path('loantypeedit/<int:loantype_id>/',loantypeedit, name='loantypeedit'),
    path('loantypedelete/<int:loantype_id>/', loantypedelete, name='loantypedelete'),
 
    path('todo/', todo, name='todo'),
    path('usertype/', usertype, name='usertype'),
    path('eventtype/', eventtype, name='eventtype'),
    path('eventtypeedit/<int:eventtype_id>/', eventtypeedit, name='eventtypeedit'),
    path('eventtypedelete/<int:eventtype_id>/', eventtypedelete, name='eventtypedelete'),    path('api/eventtype/', EventtypeListView.as_view(), name='eventtype-list'),
    path('states/', states, name='states'),
    
  

    path('employeeshift/', employee_shift, name='employee_shift'),
    path('attendanceapproval/', attendanceapproval, name='attendanceapproval'),

    path('jobtitle/', jobtitle, name='jobtitle'),
    path('payheadmaster/', payheadmaster, name='payheadmaster'),
    path('rights/', rights, name='rights'),
    path('assigntask/', assigntask, name='assigntask'),
    path('mytask/', mytask, name='mytask'),

    path('employees/', employee, name='employees'),
    path('edit_employee/<str:employee_code>/', edit_employee, name='edit_employee'),
    

    path('Appraisal/', Appraisal, name='Appraisal'),
    path('Attendance/', Attendance, name='Attendance'),
    path('Approval/', Approval, name='Approval'),
    path('Application/', Application, name='Application'),

    path('employementstatus/', employementstatus, name='employementstatus'),
    path('employementstatusedit/<int:employementstatus_id>/', employementstatusedit, name='employementstatusedit'),
    path('employementstatusdelete/<int:employementstatus_id>/', employementstatusdelete, name='employementstatusdelete'),
  
    #assignloan
    path('assignloan/', assignloan, name='assignloan'),
    path('assignloanedit/<int:assignloan_id>', assignloanedit, name='assignloanedit'),
    path('assignloandelete/<int:assignloan_id>', assignloandelete, name='assignloandelete'),
    path('payheadmaster/', payheadmaster, name='payheadmaster'),
    path('payheadmasteredit/<int:payheadmaster_id>/', payheadmasteredit, name='payheadmasteredit'),
    path('payheadmasterdelete/<int:payheadmaster_id>', payheadmasterdelete, name='payheadmasterdelete'),

    path('designation/', designation, name='designation'),
    path('designationedit/<int:designation_id>/', designationedit, name='designationedit'),
    path('designationdelete/<int:designation_id>/', designationdelete, name='designationdelete'),

    path('bankdetails/', bankdetails, name='bankdetails'),
    path('bankdetailsedit/<int:bankdetails_id>', bankdetailsedit, name='bankdetailsedit'),
    path('bankdetailsdelete/<int:bankdetails_id>', bankdetailsdelete, name='bankdetailsdelete'),
    
    #assignloan
   
    path('jobtitle/', jobtitle, name='jobtitle'),
    path('jobtitleedit/<int:jobtitle_id>', jobtitleedit, name='jobtitleedit'),
    path('jobtitledelete/<int:jobtitle_id>/', jobtitledelete, name='jobtitledelete'),
  
    path('vacancies/', vacancies, name='vacancies'),
    path('vacanciesedit/<int:vacancy_id>', vacanciesedit, name='vacanciesedit'),
    path('vacanciesdelete/<int:vacancy_id>/', vacanciesdelete, name='vacanciesdelete'),
    
    path('companies/', companies, name='companies'),
    path('companiesedit/<str:company_code>', companiesedit, name='companiesedit'),
    path('companiesdelete/<str:company_code>', companiesdelete, name='companiesdelete'),
    
    path('api/employeermdetails/', EmployeeRmDetailsListView.as_view(), name='employeermdetails-list'),
    path('api/employeermdetails/<int:id>/', EmployeeRmDetailsDetailView.as_view(), name='employeermdetails-detail'),
    path('api/employeermdetails/create/', EmployeeRmDetailsCreateView.as_view(), name='employeermdetails-create'),
    path('api/employeermdetails/update/<int:id>/', EmployeeRmDetailsUpdateView.as_view(), name='employeermdetails-update'),
    path('employeermdetails/delete/<int:id>/', EmployeeRmDetailsDeleteView.as_view(), name='employeermdetails-delete'),
    
    path('api/holidays/', CompanyHolidayListView.as_view()),
    path('api/holidays/<int:pk>/', CompanyHolidayDetailView.as_view()),
    path('api/holidays/create/', CompanyHolidayCreateView.as_view()),
    path('api/holidays/update/<int:pk>/', CompanyHolidayUpdateView.as_view()),
    path('api/holidays/delete/<int:id>/', CompanyHolidayDeleteView.as_view()),
    path('api/holidays/latest/', CompanyHolidayLatestView.as_view(), name='latest-holidays'),
    
    path('api/pfdivisionaloffice/', PfDivisionalOfficeListView.as_view(), name='pfdivisionaloffice-list'),
    path('api/pfdivisionaloffice/<int:id>/', PfDivisionalOfficeDetailView.as_view(), name='pfdivisionaloffice-detail'),
    path('api/pfdivisionaloffice/create/', PfDivisionalOfficeCreateView.as_view(), name='pfdivisionaloffice-create'),
    path('api/pfdivisionaloffice/update/<int:id>/', PfDivisionalOfficeUpdateView.as_view(), name='pfdivisionaloffice-update'),
    path('api/pfdivisionaloffice/delete/<int:id>/', PfDivisionalOfficeDeleteView.as_view(), name='pfdivisionaloffice-delete'),

    path('repoappraisal/', repoappraisal, name='repoappraisal'),
    path('attendance/', attendance, name='attendance'),
    path('leaveapproval/', leaveapproval, name='leaveapproval'),
    path('assignloan/', assignloan, name='assignloan'),
    
    
    
    path('todo/', todo, name='todo'),
    path('todoedit/<int:todo_id>/', todoedit, name='todoedit'),
    path('tododelete/<int:todo_id>/', tododelete, name='tododelete'),

    #task_manager
    path('taskmanager/', taskmanager, name='taskmanager'),
    path('taskmanageredit/<int:task_id>/', taskmanageredit, name='taskmanageredit'),
    path('taskmanagerdelete/<str:task_id>/', taskmanagerdelete, name='taskmanagerdelete'),
    path('taskmanager/', taskmanager, name='taskmanager'), 

    #workshift
    path('workshift/', workshift, name='workshift'),
    path('workshiftedit/<int:workshift_id>/', workshiftedit, name='workshiftedit'),
    path('workshiftdelete/<int:workshift_id>/', workshiftdelete, name='workshiftdelete'),

    #usertypemst
    path('usertype/', usertype, name='usertype'),
    path('usertypeedit/<int:usertype_id>/', usertypeedit, name='usertypeedit'),
    path('usertypedelete/<int:usertype_id>/', usertypedelete, name='usertypedelete'),
  
    path('employee_salary/', employee_salary, name='employee_salary'),
    path('employee_salaryedit/<int:employeesalary_id>/', employee_salaryedit, name='employee_salaryedit'),
    path('employee_salarydelete/<int:employeesalary_id>/', employee_salarydelete, name='employee_salarydelete'),
    
    path('payrollProcessing/', payrollProcessing, name='payrollProcessing'),

        #===================== Reports =====================
    path('salaryReports/',salaryReports,name="salaryReports"),
    path('generate_pdf/',generate_pdf,name="generate_pdf"),
    path('monthwiseReport/',monthwiseReport,name="monthwiseReport"),
    path('yearwiseReport/',yearwiseReport,name="yearwiseReport"),
    path('generate_pdf12/',generate_pdf12,name="generate_pdf12"),
    path('pfStatement/',pfStatement,name="pfStatement"),
    path('customerReport/',customerReport,name="customerReport"),
    path('leave_report_view/',leave_report_view,name="leave_report_view"),
    path('generate_pdf2/',generate_pdf2,name="generate_pdf2"),
    
    path('weeklyoff/', weeklyoff, name='weeklyoff'),
    path('weeklyoffedit/<int:weeklyoff_id>/', weeklyoffedit, name='weeklyoffedit'),
    path('weeklyoffdelete/<int:weeklyoff_id>/', weeklyoffdelete, name='weeklyoffdelete'),
    
    path('payable_type/', payable_type, name='payable_type'),
    path('payable_typeedit/<int:payabletype_id>/',payable_typeedit, name='payable_typeedit'),
    path('payable_typedelete/<int:payabletype_id>/',payable_typedelete, name='payable_typedelete'),
   
    path('dailyAttendance/', dailyattendance, name='dailyattendance'),
    path('dailyattendanceedit/<int:attendance_id>/', dailyattendanceedit, name='dailyattendanceedit'),
    path('dailyattendancedelete/<int:attendance_id>/', dailyattendancedelete, name='dailyattendancedelete'),
    
    
    #salarydetails
    path('salarydetails/', salarydetails, name='salarydetails'),
    path('salarydetailsedit/<int:salarydetails_id>/', salarydetailsedit, name='salarydetailsedit'),
    path('salarydetailsdelete/<int:salarydetails_id>/', salarydetailsdelete, name='salarydetailsdelete'),

    path('pfdetails/', pfdetails, name='pfdetails'),
    path('pfdetailsedit/<int:pfdetails_id>/', pfdetailsedit, name='pfdetailsedit'),
    path('pfdetailsdelete/<int:pfdetails_id>/', pfdetailsdelete, name='pfdetailsdelete'),


    #leaveapproval
    path('leaveapproval/', leaveapproval, name='leaveapproval'),

    #repoappraisal
    path('repoappraisal/', repoappraisal, name='repoappraisal'),
    path('repoappraisal_delete/<str:employee_code>/', repoappraisaldelete, name='repoappraisal_delete'),

      #jobdetails
    path('jobdetails/', jobDetails, name='jobdetails'),
    path('jobdetailedit/<int:jobdetails_id>/', jobdetailedit, name='jobdetailedit'),
    path('jobdetailsdelete/<int:jobdetails_id>/', jobdetailsdelete, name='jobdetailsdelete'),
  
    path('jobcategory/',jobcategory, name='jobcategory'),
    path('jobcategoryedit/<int:jobcategory_id>/',jobcategoryedit, name='jobcategoryedit'),
    path('jobcategorydelete/<int:jobcategory_id>/', jobcategorydelete, name='jobcategorydelete'),
    path('leaveapplications/',leaveapplications, name="leaveapplications"),
    path('leaveapplicationsedit/<int:leaveapplication_id>/', leaveapplicationsedit, name="leaveapplicationsedit"),
    path('leaveapplicationsdelete/<int:leaveapplication_id>/',leaveapplicationsdelete, name='leaveapplicationsdelete'),

        path('api/register/', register_user_api, name='api-register'),
    path('api/login/', login_user_api, name='api-login'),
    path('api/getdailyattendance/', AttendanceListView.as_view(), name='getdailyattendance'),
    path('api/attendance/create/', AttendanceCreateView.as_view(), name='create_attendance'),
    path('api/getdailyattendance/<str:employee_code>/', get_dailyattendance_by_employee, name='get_attendance_by_employee'),
    path('api/change_password/', change_password_api, name='change_password_api'),
    path('api/reset_password/', reset_password_via_mobile, name='reset_password_via_mobile'),
    path('api/attendancecreate/', create_attendance, name='create-attendance'),
    path('api/attendanceedit/<int:attendance_id>/', update_attendance, name='update-attendance'),
    path('api/attendancedelete/<int:attendance_id>/', delete_attendance, name='delete-attendance'),
    path('api/employeeprofile/<str:employee_code>/', get_employee_profile, name='get_employee_profile'),
    path('api/attendanceapproval/', AttendanceApprovaldetailsAPI.as_view(), name='attendance_approval_api'),
    path('api/attendanceapproval/<int:attendance_id>/', AttendanceApprovalAPI.as_view(), name='attendance_approval_api_with_id'),

    #leavemanagement
    path('api/leavecategories/', GetLeavecategoryAPI.as_view(), name='get-leavecategories'),
    path('api/leavecategories/create/', AddLeavecategoryAPI.as_view(), name='add-leavecategory'),
    path('api/leavecategories/edit/<int:leavecategory_id>/', EditLeavecategoryAPI.as_view(), name='edit-leavecategory'),
    path('api/leavecategories/delete/<int:leavecategory_id>/', DeleteLeavecategoryAPI.as_view(), name='delete-leavecategory'),
    path('api/leaveapplications/', LeaveApplicationListAPI.as_view(), name='leave-application-list'),
    path('api/leaveapplications/create/', LeaveApplicationCreateAPI.as_view(), name='leave-application-create'),
    path('api/leaveapplications/edit/<int:leaveapplication_id>/', LeaveApplicationUpdateAPI.as_view(), name='leave-application-update'),
    path('api/leaveapplications/delete/<int:leaveapplication_id>/', LeaveApplicationDeleteAPI.as_view(), name='leave-application-delete'),
    path('api/leaveapproval/', LeaveApprovalAPI.as_view(), name='leave-approval'),

    #financialyears
    path('api/financialyears/create/', FinancialyearCreateAPIView.as_view(), name='financialyear-create'),
    path('api/financialyears/', FinancialyearListAPIView.as_view(), name='financialyear-list'),
    path('api/financialyears/edit/<int:financialyear_id>/', FinancialyearEditAPIView.as_view(), name='financialyear-edit'),
    path('api/financialyears/delete/<int:financialyear_id>/', FinancialyearDeleteAPIView.as_view(), name='financialyear-delete'),

    #companies
    path('api/companies/', CompanyListAPIView.as_view(), name='company-list'),
    path('api/companies/create/', CompanyCreateAPIView.as_view(), name='company-create'),
    path('api/companies/edit/<str:company_code>/', CompanyEditAPIView.as_view(), name='company-edit'),
    path('api/companies/delete/<str:company_code>/', CompanyDeleteAPIView.as_view(), name='company-delete'),
    path('api/weekly-attendance/', get_weekly_attendance, name='api_weekly_attendance'),

    #employees
    path('api/employee/', EmployeeListAPIView.as_view(), name='employee'),
    path('api/employee/create/', EmployeeListCreateAPIView.as_view(), name='employeecreate'),
    path('api/employeelist/create/', EmployeeCreateAPIView.as_view(), name='employee/list/create'),
    path('api/employee/profile/<str:employee_code>/', EmployeeProfileAPIView.as_view(), name='employee-profile'),
    path('api/employee/edit/<str:employee_code>/', EmployeeUpdateAPIView.as_view(), name='employee-update'),
    path('api/employee/delete/<str:employee_code>/', EmployeeDeleteAPIView.as_view(), name='employee-delete'),
    path('api/addemployee/', SimpleEmployeeCreateAPIView.as_view(), name='apiaddemployee'),
    
    #repoappraisal
    path('api/repoappraisal/', get_employee_assignments, name='get_employee_assignments'),
    path('api/repoappraisal/assign/', assign_employee, name='assign_employee'),
    path('api/repoappraisal/delete/<str:employee_code>/', delete_employee_assignment, name='delete_employee_assignments'),

    #employeeshifts
    path('api/employeeshifts/', get_employee_shift_details, name='get_employee_shift_details'),
    path('api/employeeshifts/assign/', assign_employee_shift, name='assign_employee_shift'),
    path('api/employeeshifts/update/', update_employee_shift, name='update_employee_shift'),
    path('api/employeeshifts/delete/<str:employee_code>/', delete_employee_shift, name='delete_employee_shift'),
    path('api/employeeshifts/edit/<str:employee_code>/', get_employee_shift_for_edit, name='get_employee_shift_for_edit'),

    #employementstatus
    path('api/employementstatus/', EmployementStatusListView.as_view(), name='employementstatus-list'),
    path('api/employementstatus/create/', EmployementStatusCreateView.as_view(), name='employementstatus-create'),
    path('api/employementstatus/<int:employementstatus_id>/', EmployementStatusDetailView.as_view(), name='employementstatus-detail'),
    path('api/employementstatus/update/<int:employementstatus_id>/', EmployementStatusUpdateView.as_view(), name='employementstatus-update'),
    path('api/employementstatus/delete/<int:employementstatus_id>/', EmployementStatusDeleteView.as_view(), name='employementstatus-delete'),

    #weeklyoff
    path('api/weeklyoff/', WeeklyoffListView.as_view(), name='weeklyoff-list'),
    path('api/weeklyoff/create/', WeeklyoffCreateView.as_view(), name='weeklyoff-create'),
    path('api/weeklyoff/<int:weeklyoff_id>/', WeeklyoffDetailView.as_view(), name='weeklyoff-detail'),
    path('api/weeklyoff/update/<int:weeklyoff_id>/', WeeklyoffUpdateView.as_view(), name='weeklyoff-update'),
    path('api/weeklyoff/delete/<int:weeklyoff_id>/', WeeklyoffDeleteView.as_view(), name='weeklyoff-delete'),

    #leavedetails
    path('api/leavedetails/', LeavedetailsListView.as_view(), name='leavedetails-list'),
    path('api/leavedetails/create/', LeavedetailsCreateView.as_view(), name='leavedetails-create'),
    path('api/leavedetails/<int:leavedetails_id>/', LeavedetailsDetailView.as_view(), name='leavedetails-detail'),
    path('api/leavedetails/update/<int:leavedetails_id>/', LeavedetailsUpdateView.as_view(), name='leavedetails-update'),
    path('api/leavedetails/delete/<int:leavedetails_id>/', LeavedetailsDeleteView.as_view(), name='leavedetails-delete'),
    
    # Department APIs
    path('api/department/', DepartmentListView.as_view(), name='department-list'),
    path('api/department/<str:department_code>/', DepartmentDetailView.as_view(), name='department-detail'),
    path('api/department/create/', DepartmentCreateView.as_view(), name='department-create'),
    path('api/department/update/<str:department_code>/', DepartmentUpdateView.as_view(), name='department-update'),
    path('api/department/delete/<str:department_code>/', DepartmentDeleteView.as_view(), name='department-delete'),

    # Division APIs
    path('api/division/', DivisionListView.as_view(), name='division-list'),
    path('api/division/<str:division_code>/', DivisionDetailView.as_view(), name='division-detail'),
    path('api/division/create/', DivisionCreateView.as_view(), name='division-create'),
    path('api/division/update/<str:division_code>/', DivisionUpdateView.as_view(), name='division-update'),
    path('api/division/delete/<str:division_code>/', DivisionDeleteView.as_view(), name='division-delete'),

    # Designation APIs
    path('api/designation/', DesignationListView.as_view(), name='designation-list'),
    path('api/designation/<int:designation_id>/', DesignationDetailView.as_view(), name='designation-detail'),
    path('api/designation/create/', DesignationCreateView.as_view(), name='designation-create'),
    path('api/designation/update/<int:designation_id>/', DesignationUpdateView.as_view(), name='designation-update'),
    path('api/designation/delete/<int:designation_id>/', DesignationDeleteView.as_view(), name='designation-delete'),

    #addloan
    path('api/addloans/', AddloansListView.as_view(), name='loan-list'),
    path('api/addloans/<int:addloans_id>/', AddloansDetailView.as_view(), name='loan-detail'),
    path('api/addloans/create/', AddloansCreateView.as_view(), name='loan-create'),
    path('api/addloans/update/<int:addloans_id>/', AddloansUpdateView.as_view(), name='loan-update'),
    path('api/addloans/delete/<int:addloans_id>/', AddloansDeleteView.as_view(), name='loan-delete'),

    #email
    path('api/emails/', EmailListView.as_view(), name='email-list'),
    path('api/emails/<int:email_id>/', EmailDetailView.as_view(), name='email-detail'),
    path('api/emails/create/', EmailCreateView.as_view(), name='email-create'),
    path('api/emails/update/<int:email_id>/', EmailUpdateView.as_view(), name='email-update'),
    path('api/emails/delete/<int:email_id>/', EmailDeleteView.as_view(), name='email-delete'),

    #eventype
    path('api/eventtype/', EventtypeListView.as_view(), name='eventtype-list'),
    path('api/eventtype/<int:eventtype_id>/', EventtypeDetailView.as_view(), name='eventtype-detail'),
    path('api/eventtype/create/', EventtypeCreateView.as_view(), name='eventtype-create'),
    path('api/eventtype/update/<int:eventtype_id>/', EventtypeUpdateView.as_view(), name='eventtype-update'),
    path('api/eventtype/delete/<int:eventtype_id>/', EventtypeDeleteView.as_view(), name='eventtype-delete'),
        
    #loantypemst
    path('api/loantype/', LoantypeListView.as_view(), name='loantype-list'),
    path('api/loantype/<int:loantype_id>/', LoantypeDetailView.as_view(), name='loantype-detail'),
    path('api/loantype/create/', LoantypeCreateView.as_view(), name='loantype-create'),
    path('api/loantype/update/<int:loantype_id>/', LoantypeUpdateView.as_view(), name='loantype-update'),
    path('api/loantype/delete/<int:loantype_id>/', LoantypeDeleteView.as_view(), name='loantype-delete'),   

    #payheadmaster
    path('api/payheadmaster/', PayheadmasterListView.as_view(), name='payheadmaster-list'),
    path('api/payheadmaster/<int:payheadmaster_id>/', PayheadmasterDetailView.as_view(), name='payheadmaster-detail'),
    path('api/payheadmaster/create/', PayheadmasterCreateView.as_view(), name='payheadmaster-create'),
    path('api/payheadmaster/update/<int:payheadmaster_id>/', PayheadmasterUpdateView.as_view(), name='payheadmaster-update'),
    path('api/payheadmaster/delete/<int:payheadmaster_id>/', PayheadmasterDeleteView.as_view(), name='payheadmaster-delete'),

    #task_manager
    path('api/task/create/', TaskmanagerCreateAPIView.as_view(), name='taskmanager-create'),
    path('api/task/update/<int:task_id>/', TaskmanagerUpdateView.as_view(), name='task-update'),
    path("api/task/history/<str:task_id>/",task_history_view, name="task-history"),
    path('api/task/create/', TaskmanagerCreateAPIView.as_view(), name='taskmanager-create'),
    path('api/task/update/<int:task_id>/', TaskmanagerUpdateView.as_view(), name='task-update'),
    path("task/history/view/<str:task_id>/", task_history_page, name="task_history_page"),
    path("api/employeetask/update/<int:task_id>/", TaskmanageremployeeUpdateView.as_view(), name="api_task_update"),
    path('api/task/status/update/', TaskmanagerStatusUpdateAPIView.as_view(), name='taskmanager-status-update'),
    path('api/task/', TaskmanagerListAPIView.as_view(), name='task-list'),
    path('api/attendanceweekly/create/', AttendanceWeeklyCreateView.as_view(), name='attendance-weekly-create'),
    path('api/tasks/grouped/', TaskGroupedByTaskIdAPIView.as_view(), name='grouped-tasks'),
    path("api/employeetask/update/<int:task_id>/", TaskmanageremployeeUpdateView.as_view(), name="api_task_update"),
    path('api/task/status/update/', TaskmanagerStatusUpdateAPIView.as_view(), name='taskmanager-status-update'),
    path('api/task/', TaskmanagerListAPIView.as_view(), name='task-list'),
    path('api/attendanceweekly/create/', AttendanceWeeklyCreateView.as_view(), name='attendance-weekly-create'),
    path('api/tasks/grouped/', TaskGroupedByTaskIdAPIView.as_view(), name='grouped-tasks'),

    #todo
    path('api/todo/', TodoListView.as_view(), name='todo-list'),
    path('api/todo/<int:todo_id>/', TodoDetailView.as_view(), name='todo-detail'),
    path('api/todo/create/', TodoCreateView.as_view(), name='todo-create'),
    path('api/todo/update/<int:todo_id>/', TodoUpdateView.as_view(), name='todo-update'),
    path('api/todo/delete/<int:todo_id>/', TodoDeleteView.as_view(), name='todo-delete'),

    #usertypemst
    path('api/usertype/', UsertypeListView.as_view(), name='usertype-list'),
    path('api/usertype/<int:usertype_id>/', UsertypeDetailView.as_view(), name='usertype-detail'),
    path('api/usertype/create/', UsertypeCreateView.as_view(), name='usertype-create'),
    path('api/usertype/update/<int:usertype_id>/', UsertypeUpdateView.as_view(), name='usertype-update'),
    path('api/usertype/delete/<int:usertype_id>/', UsertypeDeleteView.as_view(), name='usertype-delete'),

    #workshift
    path('api/workshift/', WorkshiftListView.as_view(), name='workshift-list'),
    path('api/workshift/<int:workshift_id>/', WorkshiftDetailView.as_view(), name='workshift-detail'),
    path('api/workshift/create/', WorkshiftCreateView.as_view(), name='workshift-create'),
    path('api/workshift/update/<int:workshift_id>/', WorkshiftUpdateView.as_view(), name='workshift-update'),
    path('api/workshift/delete/<int:workshift_id>/', WorkshiftDeleteView.as_view(), name='workshift-delete'),

    #Payroll
    path('api/payroll/', PayrollListView.as_view(), name='payroll-list'),
    path('api/payroll/create/', PayrollCreateView.as_view(), name='payroll-create'),
    path('api/payroll/delete/<int:saldetails_id>/', PayrollDeleteView.as_view(), name='payroll-delete'),

    #paytype
    path('api/payabletype/', PayabletypeListView.as_view(), name='payabletype-list'),
    path('api/payabletype/<int:payabletype_id>/', PayabletypeDetailView.as_view(), name='payabletype-detail'),
    path('api/payabletype/create/', PayabletypeCreateView.as_view(), name='payabletype-create'),
    path('api/payabletype/update/<int:payabletype_id>/', PayabletypeUpdateView.as_view(), name='payabletype-update'),
    path('api/payabletype/delete/<int:payabletype_id>/', PayabletypeDeleteView.as_view(), name='payabletype-delete'),

   #assignloan
    path('api/assignloan/', AssignLoanListView.as_view(), name='assignloan-list'),
    path('api/assignloan/<int:assignloan_id>/', AssignLoanDetailView.as_view(), name='assignloan-detail'),
    path('api/assignloan/create/', AssignLoanCreateView.as_view(), name='assignloan-create'),
    path('api/assignloan/update/<int:assignloan_id>/', AssignLoanUpdateView.as_view(), name='assignloan-update'),
    path('api/assignloan/delete/<int:assignloan_id>/', AssignLoanDeleteView.as_view(), name='assignloan-delete'),

    #bankdetails
    path('api/bankdetails/', BankDetailsListView.as_view(), name='bankdetails-list'),
    path('api/bankdetails/<int:bankdetails_id>/', BankDetailsDetailView.as_view(), name='bankdetails-detail'),
    path('api/bankdetails/create/', BankDetailsCreateView.as_view(), name='bankdetails-create'),
    path('api/bankdetails/update/<int:bankdetails_id>/', BankDetailsUpdateView.as_view(), name='bankdetails-update'),
    path('api/bankdetails/delete/<int:bankdetails_id>/', BankDetailsDeleteView.as_view(), name='bankdetails-delete'),

    #employeesalary
    path('api/employeesalary/', EmployeeSalaryListView.as_view(), name='employeesalary-list'),
    path('api/employeesalary/<int:employeesalary_id>/', EmployeeSalaryDetailView.as_view(), name='employeesalary-detail'),
    path('api/employeesalary/create/', EmployeeSalaryCreateView.as_view(), name='employeesalary-create'),
    path('api/employeesalary/update/<int:employeesalary_id>/', EmployeeSalaryUpdateView.as_view(), name='employeesalary-update'),
    path('api/employeesalary/delete/<int:employeesalary_id>/', EmployeeSalaryDeleteView.as_view(), name='employeesalary-delete'),

    #pfdetails
    path('api/pfdetails/', PfDetailsListView.as_view(), name='pfdetails-list'),
    path('api/pfdetails/<int:pfdetails_id>/', PfDetailsDetailView.as_view(), name='pfdetails-detail'),
    path('api/pfdetails/create/', PfDetailsCreateView.as_view(), name='pfdetails-create'),
    path('api/pfdetails/update/<int:pfdetails_id>/', PfDetailsUpdateView.as_view(), name='pfdetails-update'),
    path('api/pfdetails/delete/<int:pfdetails_id>/', PfDetailsDeleteView.as_view(), name='pfdetails-delete'),

    #salarydetails
    path('api/salarydetails/', LatestMonthSalarydetailsView.as_view(), name='salarydetails-list'),
    path('api/salarydetails/detail/<int:salarydetails_id>/', SalaryDetailsDetailView.as_view(), name='salarydetails-detail'),
    path('api/salarydetails/create/', SalaryDetailsCreateView.as_view(), name='salarydetails-create'),
    path('api/salarydetails/update/<int:salarydetails_id>/', SalaryDetailsUpdateView.as_view(), name='salarydetails-update'),
    path('api/salarydetails/delete/<int:salarydetails_id>/', SalaryDetailsDeleteView.as_view(), name='salarydetails-delete'),

    #weeklyattendance
    path('api/weeklyattendance/', WeeklyAttendanceListView.as_view(), name='weekly-attendance-list'),
    path('api/weeklyattendance/<int:attendance_id>/', WeeklyAttendanceDetailView.as_view(), name='weekly-attendance-detail'),
    path('api/weeklyattendance/create/', WeeklyAttendanceCreateView.as_view(), name='weekly-attendance-create'),
    path('api/weeklyattendance/update/<int:attendance_id>/', WeeklyAttendanceUpdateView.as_view(), name='weekly-attendance-update'),
    path('api/weeklyattendance/delete/<int:attendance_id>/', WeeklyAttendanceDeleteView.as_view(), name='weekly-attendance-delete'),
    path('api/weeklyattendance/status/', WeeklyAttendanceStatusUpdateView.as_view(), name='weekly-attendance-status-update'),  

    #jobcategory
    path('api/jobcategories/', JobCategoryListView.as_view(), name='jobcategorylist'),
    path('api/jobcategories/<int:jobcategory_id>/', JobCategoryDetailView.as_view(), name='jobcategorydetail'),
    path('api/jobcategories/create/', JobCategoryCreateView.as_view(), name='jobcategorycreate'),
    path('api/jobcategories/update/<int:jobcategory_id>/', JobCategoryUpdateView.as_view(), name='jobcategoryupdate'),
    path('api/jobcategories/delete/<int:jobcategory_id>/', JobCategoryDeleteView.as_view(), name='jobcategorydelete'),

    #jobdetails
    path('api/jobdetails/', JobDetailsListView.as_view(), name='jobdetails-list'),
    path('api/jobdetails/<int:jobdetails_id>/', JobDetailsDetailView.as_view(), name='jobdetails-detail'),
    path('api/jobdetails/create/', JobDetailsCreateView.as_view(), name='jobdetails-create'),
    path('api/jobdetails/update/<int:jobdetails_id>/', JobDetailsUpdateView.as_view(), name='jobdetails-update'),
    path('api/jobdetails/delete/<int:jobdetails_id>/', JobDetailsDeleteView.as_view(), name='jobdetails-delete'),

    #jobtitle
    path('api/jobtitles/', JobTitleListView.as_view(), name='jobtitle-list'),
    path('api/jobtitles/<int:jobtitle_id>/', JobTitleDetailView.as_view(), name='jobtitle-detail'),
    path('api/jobtitles/create/', JobTitleCreateView.as_view(), name='jobtitle-create'),
    path('api/jobtitles/update/<int:jobtitle_id>/', JobTitleUpdateView.as_view(), name='jobtitle-update'),
    path('api/jobtitles/delete/<int:jobtitle_id>/', JobTitleDeleteView.as_view(), name='jobtitle-delete'),

    #vacancy
    path('api/vacancies/', VacancyListView.as_view(), name='vacancy-list'),
    path('api/vacancies/<int:vacancy_id>/', VacancyDetailView.as_view(), name='vacancy-detail'),
    path('api/vacancies/create/', VacancyCreateView.as_view(), name='vacancy-create'),
    path('api/vacancies/update/<int:vacancy_id>/', VacancyUpdateView.as_view(), name='vacancy-update'),
    path('api/vacancies/delete/<int:vacancy_id>/', VacancyDeleteView.as_view(), name='vacancy-delete'),

    #settings
    path('api/settings/', SettingsListView.as_view(), name='settings-list'),
    path('api/settings/<int:setting_id>/', SettingsDetailView.as_view(), name='settings-detail'),
    path('api/settings/create/', SettingsCreateView.as_view(), name='settings-create'),
    path('api/settings/update/<int:setting_id>/', SettingsUpdateView.as_view(), name='settings-update'),
    path('api/settings/delete/<int:setting_id>/', SettingsDeleteView.as_view(), name='settings-delete'),

    #contries
    path('api/countries/', CountriesListView.as_view(), name='countries-list'),
    path('api/countries/<str:country_code>/', CountriesDetailView.as_view(), name='countries-detail'),
    path('api/countries/create/', CountriesCreateView.as_view(), name='countries-create'),
    path('api/countries/update/<str:country_code>/', CountriesUpdateView.as_view(), name='countries-update'),
    path('api/countries/delete/<str:country_code>/', CountriesDeleteView.as_view(), name='countries-delete'),

    #states
    path('api/states/', StatesListView.as_view(), name='states-list'),
    path('api/states/<str:state_code>/', StatesDetailView.as_view(), name='states-detail'),
    path('api/states/create/', StatesCreateView.as_view(), name='states-create'),
    path('api/states/update/<str:state_code>/', StatesUpdateView.as_view(), name='states-update'),
    path('api/states/delete/<str:state_code>/', StatesDeleteView.as_view(), name='states-delete'),

    #cities
    path('api/cities/', CitiesListView.as_view(), name='cities-list'),
    path('api/cities/<str:city_code>/', CitiesDetailView.as_view(), name='cities-detail'),
    path('api/cities/create/', CitiesCreateView.as_view(), name='cities-create'),
    path('api/cities/update/<str:city_code>/', CitiesUpdateView.as_view(), name='cities-update'),
    path('api/cities/delete/<str:city_code>/', CitiesDeleteView.as_view(), name='cities-delete'),

    #verfy mobile no
    path('api/verify_mobile_no/', VerifyMobileNumberAPIView.as_view(), name='verify-mobile'),
    
    #import data
    path('api/import_data/', import_data_api, name='import_data_api'),

    path('api/currency/', CurrencyListView.as_view(), name='currency-list'),
    path('api/currency/create/', CurrencyCreateView.as_view(), name='currency-create'),
    path('api/currency/<str:currency_code>/', CurrencyDetailView.as_view(), name='currency-detail'),
    path('api/currency/update/<str:currency_code>/', CurrencyUpdateView.as_view(), name='currency-update'),
    path('api/currency/delete/<str:currency_code>/', CurrencyDeleteView.as_view(), name='currency-delete'),
    path('api/getdomain/', DomainByMobileAPIView.as_view(), name='getdomain'),

    #pfstatements
    path('api/pfstatements/', PfstatementListView.as_view(), name='pfstatement-list'),
    path('api/pfstatements/<int:pfid>/', PfstatementView.as_view(), name='pfstatement-detail'),
    path('api/pfstatements/create/', PfstatementCreateView.as_view(), name='pfstatement-detail'),
    path('api/pfstatements/update/<int:pfid>/', PfstatementUpdateView.as_view(), name='pfstatement-update'),
    path('api/pfstatements/delete/<int:pfid>/', PfstatementDeleteView.as_view(), name='pfstatement-delete'),

    #dropdowns
    path('api/financialyears/dropdown/', FinancialyearDropdownView.as_view(), name='financialyear-dropdown'),
    path('api/companies/dropdown/', CompanyDropdownView.as_view(), name='company-dropdown'),
    path('api/designations/dropdown/', DesignationDropdownView.as_view(), name='designation-dropdown'),
    path('api/usertypes/dropdown/', UsertypeDropdownView.as_view(), name='usertype-dropdown'),
    path('api/divisions/dropdown/', DivisionDropdownView.as_view(), name='division-dropdown'),
    path('api/jobcategories/dropdown/', JobcategoryDropdownView.as_view(), name='jobcategory-dropdown'),
    path('api/employees/dropdown/', EmployeeDropdownView.as_view(), name='employee-dropdown'),
    path('api/departments/dropdown/', DepartmentDropdownView.as_view(), name='department-dropdown'),
    path('api/leavecategories/dropdown/', LeavecategoryDropdownView.as_view(), name='leavecategory-dropdown'),

    #timezone
    path('api/timezone/', TimezonesListView.as_view(), name='timezone-list'),
    path('api/timezone/<int:id>/', TimezonesDetailView.as_view(), name='timezone-detail'),
    path('api/timezone/create/', TimezonesCreateView.as_view(), name='timezone-detail'),
    path('api/timezone/update/<int:id>/', TimezonesUpdateView.as_view(), name='timezone-update'),
    path('api/timezone/delete/<int:id>/', TimezonesDeleteView.as_view(), name='timezone-delete'),


    path('api/task/create/', TaskmanagerCreateAPIView.as_view(), name='taskmanager-create'),
    path('api/task/status/update/', TaskmanagerStatusUpdateAPIView.as_view(), name='taskmanager-status-update'),
    path('api/task/', TaskmanagerListAPIView.as_view(), name='task-list'),
    path('api/attendanceweekly/create/', AttendanceWeeklyCreateView.as_view(), name='attendance-weekly-create'),
    path(
        'api/salaryreport/<str:company_code>/<str:employee_code>/<int:year>/<int:month>/',
        SalaryReportView.as_view(),
        name='salary-report'
    ),
    path('api/yearwisereport/', YearwiseReportAPIView.as_view(), name='yearwise-report'),
    path('download-pf-report/<str:employee_code>/<int:month>/<int:year>/', download_pf_report, name='download_pf_report'),
    
    #reports
    path('api/monthwisereport/', MonthwiseReportAPIView.as_view(), name='monthwise-report'),
    path('api/leavereport/', LeaveReportAPIView.as_view(), name='leave-report'),
    path('api/pfstatement/', PFStatementAPIView.as_view(), name='pf-statement'),
    path('api/salaryreport/', SalaryReportView.as_view(), name='salary-report'),
    path('api/yearwisereport/', YearwiseReportAPIView.as_view(), name='yearwise-report'),

   #users
    path('api/users/', UserListView.as_view(), name='user-list'),
    path('api/users/create/', UserCreateView.as_view(), name='user-create'),
    path('api/users/<int:user_id>/', UserDetailView.as_view(), name='user-detail'),
    path('api/users/update/<int:user_id>/', UserUpdateView.as_view(), name='user-update'),
    path('api/users/delete/<int:user_id>/', UserDeleteView.as_view(), name='user-delete'),


     #salarydeatil
    path('api/salarydetail/', SalarydetailListView.as_view(), name='salary-list'),
    path('api/salarydetail/create/', SalarydetailCreateView.as_view(), name='salary-create'),
    path('api/salarydetail/<int:saldetails_id>/', SalarydetailDetailView.as_view(), name='salary-detail'),
    path('api/salarydetail/<int:saldetails_id>/update/', SalarydetailUpdateView.as_view(), name='salary-update'),
    path('api/salarydetail/<int:saldetails_id>/delete/', SalarydetailDeleteView.as_view(), name='salary-delete'),
    path('api/salaryslip/', SalarySlipAPIView.as_view(), name='salary-slip-api'),


    #branch
    path('api/branches/', BranchListView.as_view(), name='branch-list'),
    path('api/branches/create/', BranchCreateView.as_view(), name='branch-create'),
    path('api/branches/<str:branch_code>/', BranchDetailView.as_view(), name='branch-detail'),
    path('api/branches/update/<str:branch_code>/', BranchUpdateView.as_view(), name='branch-update'),
    path('api/branches/delete/<str:branch_code>/', BranchDeleteView.as_view(), name='branch-delete'),


    path('customer/', customer_billing_view, name='customer'),
    path('product/', product, name='product'),
    path('unit/', unit, name='unit'),
    path('gst/', gst, name='gst'),
   

    path('dashboard/', dashboard_view, name='dashboard'),
    path('punchin/', punchin_view, name='punchin'),
    path('punchout/', punchout_view, name='punchout'),

    path('home/', home_dashboard, name='home_dashboard'),
    path('billing/', billing, name='billing'),
    path('attendance_report/', attendance_report, name='attendance_report'),
    path('attendance/report/', daily_attendance_report, name='attendance_report'),
    path('attendance/report/pdf/', generate_attendance_pdf, name='generate_attendance_pdf'),

    #billing
    #customer
    path('api/customers/', CustomerListView.as_view(), name='customer-list'),
    path('api/customers/<str:customer_code>/', CustomerDetailView.as_view(), name='customer-detail'),
    path('api/customers/create/', CustomerCreateView.as_view(), name='customer-create'),
    path('api/customers/update/<str:customer_code>/', CustomerUpdateView.as_view(), name='customer-update'),
    path('api/customers/delete/<str:customer_code>/', CustomerDeleteView.as_view(), name='customer-delete'),

    path('api/products/', ProductListView.as_view(), name='product-list'),
    path('api/products/<int:product_id>/', ProductDetailView.as_view(), name='product-detail'),
    path('api/products/create/', ProductCreateView.as_view(), name='product-create'),
    path('api/products/update/<int:product_id>/', ProductUpdateView.as_view(), name='product-update'),
    path('api/products/delete/<int:product_id>/', ProductDeleteView.as_view(), name='product-delete'),
    path('invoice/<int:bill_id>/pdf/', invoice_pdf, name='invoice_pdf'),


    
    path('api/units/', UnitListView.as_view(), name='unit-list'),
    path('api/units/<int:id>/', UnitDetailView.as_view(), name='unit-detail'),
    path('api/units/create/', UnitCreateView.as_view(), name='unit-create'),
    path('api/units/update/<int:id>/', UnitUpdateView.as_view(), name='unit-update'),
    path('api/units/delete/<int:id>/', UnitDeleteView.as_view(), name='unit-delete'),

    path('api/gst/', GstListView.as_view(), name='gst-list'),
    path('api/gst/<int:gst_id>/', GstDetailView.as_view(), name='gst-detail'),
    path('api/gst/create/', GstCreateView.as_view(), name='gst-create'),
    path('api/gst/update/<int:gst_id>/', GstUpdateView.as_view(), name='gst-update'),
    path('api/gst/delete/<int:gst_id>/', GstDeleteView.as_view(), name='gst-delete'),

    path('api/billing/create/', BillingCreateView.as_view(), name='billing-create'),

    path('attendanceweekly/', weeklyattendance, name='attendanceweekly'),
    path('save-attendance/', save_attendance, name='save_attendance'),

    path('salary_slip/', salary_slip_view, name='salary_slip'),
    path('download-slip/<str:employee_code>/<int:month>/<int:year>/', download_salary_slip, name='download_salary_slip'),
    # path('advance_cutting/', advance_cutting, name='advance_cutting'),
    # path('advance_paid/', advance_paid, name='advance_paid'),

    # path('employee/tasks/', employee_task_list, name='employee_tasks'),
    # path('employee/tasks/edit/<int:task_id>/', employee_edit_task, name='edit_employee_task'),

    path('shift/', employee_shifts, name='shift'),
    path('dailyattendances/', dailyattendances, name='dailyattendances'),

    path('profile/', profile, name='profile'),
    path('timesheet/', monthly_timesheet, name='monthly_timesheet'),
    path('advance_cutting/', advance_cutting, name='advance_cutting'),
    path('advance_cuttingedit/<int:cutting_id>/', advance_cuttingedit, name='advance_cuttingedit'),
    path('advance_cuttingdelete/<int:cutting_id>/', advance_cuttingdelete, name='advance_cuttingdelete'),
    path("advance_paid/", advance_paid, name="advance_paid"),
    path('taskmanagerdashboard/', taskdashboard, name='taskmanagerdashboard'),
    path('tasks/<str:task_id>/edit/', edit_task_modal, name='edit_task_modal'),
 
    path('employee/tasks/', employee_task_list, name='employee_tasks'),
    path('employee/tasks/edit/<int:task_id>/', employee_edit_task, name='edit_employee_task'),
    path('taskstatusmanager/', taskstatusmanager, name='taskstatusmanager'),
    path("taskmanager-report/",taskmanager_report, name="taskmanager_report"),
    path("generate-task-pdf/", generate_task_pdf, name="generate_task_pdf"),
    path('employeeProfile/',employeeProfile,name="employeeProfile"),

    path('settings/', settings_view, name='settings'),
    path('settingsedit/<int:setting_id>/', settings_edit, name='settingsedit'),
    path('settingsdelete/<int:setting_id>/', settings_delete, name='settingsdelete'),
    path('pf_report/', pf_report_view, name='pf_report'),
    path('pf_div/', pf_div, name='pf_div'),
    path('pf_divedit/<int:id>/', pf_divedit, name='pf_divedit'),
    path('pf_divdelete/<int:id>/', pf_divdelete, name='pf_divdelete'),

    path('send-otp/', send_otp, name='send_otp'),
    path('verify-otp/', verify_otp, name='verify_otp'),
    path('change_password/', change_password, name='change_password'),
    path('get-username/', get_username_by_email, name='get_username_by_email'),
    path('generate_pdf22/',generate_pdf22,name="generate_pdf22"),
    path('useractivity_log/', useractivity_log_view, name='useractivity_log'),
    path('notification_logs/', notification_logs_view, name='notification_logs'),
    path('add-employee/', add_employee_view, name='add-employee'),
    path('bio-events/bulk-delete/', bulk_delete_bio_events, name='bulk_delete_bio_events'),
    path('api/bioevents/',BioEventListView.as_view(), name="bioevent_list"),
    path('api/bioeventcreate/',BioEventCreateView.as_view(), name="bioevent_create"),
    path('api/bioeventedit/<int:id>/',BioEventEditView.as_view(), name="bioevent_edit"),
    path('api/bioeventdelete/<int:id>/',BioEventDeleteView.as_view(), name="bioevent_delete"),

    path('bioevent/',bioevent_list, name="bioevent_list"),
    path('bioeventcreate/',bioevent_create, name="bioevent_create"),
    path('bioeventedit/<int:id>/',bioevent_edit, name="bioevent_edit"),
    path('bioeventdelete/<int:id>/',bioevent_delete, name="bioevent_delete"),
    path('fetch_biometric_data/', fetch_biometric_data, name='fetch_biometric_data'),
    path('repo/', repo, name='repo'),
    
    path('import_employee/', import_employee_excel, name='import_employee'),
    path("import_salary_details/", import_salarydetails_view, name="import_salary_details"),
    path("import_employeshift_details/", import_employee_shift_view, name="import_employeshift_details"),
    path("import_employee_reporting/", import_employee_reporting_view, name="import_employee_reporting"),
 
    path('get-address/', get_address_from_coords, name='get_address'),
    
    path('empweekly_off/', empweekly_off_view, name='empweekly_off'),
    path('api/weeklyoffs/', EmpWeeklyOffListView.as_view(), name='weeklyoff-list'),# GET all
    path('api/weeklyoffs/create/', EmpWeeklyOffCreateView.as_view(), name='weeklyoff-create'),  
    path('api/weeklyoffs/edit/<int:id>/', EmpWeeklyOffEditView.as_view(), name='weeklyoff-edit'),
    path('api/weeklyoffs/delete/<int:id>/', EmpWeeklyOffDeleteView.as_view(), name='weeklyoff-delete'),
 
    path('api/holidays/', CompanyHolidayListView.as_view()),
    path('api/holidays/<int:pk>/', CompanyHolidayDetailView.as_view()),
    path('api/holidays/create/', CompanyHolidayCreateView.as_view()),
    path('api/holidays/update/<int:pk>/', CompanyHolidayUpdateView.as_view()),
    path('api/holidays/delete/<int:id>/', CompanyHolidayDeleteView.as_view()),
    path('api/holidays/latest/', CompanyHolidayLatestView.as_view(), name='latest-holidays'),
    path('holidays/', holidays, name='holidays'),
    path('holidaysedit/<int:id>/', holidaysedit, name='holidaysedit'),
    path('holidaysdelete/<int:id>/', holidaysdelete, name='holidaysdelete'),
    path('multiple_shift/', multiple_shift, name='multiple_shift'),
    
    
    path('api/break-in/', break_in_api, name='break_in_api'),
    path('api/break-out/', break_out_api, name='break_out_api'),
    
    path('api/break-logs/', break_log_list, name='break_log_list'),
    
    path('break-in/', break_in, name='break_in'),
    path('break-out/', break_out, name='break_out'),
    
    path('overall/', overall, name='overall'),
    path('licence/', licence, name='licence'),
    path('licenceedit/<int:id>/', licenceedit, name='licenceedit'),
    path('licence/delete/<int:id>/', licence_delete, name='licence_delete'),
    
    path('api/employeebiometric/', EmployeebiometricListView.as_view(), name='emp_leaves_allocation_list'),
    path('api/employeebiometric/<int:id>/', EmployeebiometricDetailView.as_view(), name='emp_leaves_allocation_detail'),
    path('api/employeebiometric/create/', EmployeebiometricCreateView.as_view(), name='emp_leaves_allocation_create'),
    path('api/employeebiometric/update/<int:id>/', EmployeebiometricUpdateView.as_view(), name='emp_leaves_allocation_update'),
    path('api/employeebiometric/delete/<int:id>/', EmployeebiometricDeleteView.as_view(), name='emp_leaves_allocation_delete'),
    
    path('employeebiometric/', employeebiometric_list, name='employeebiometric_list'),
    path('employeebiometric/edit/<int:id>/', employeebiometric_edit, name='employeebiometric_edit'),
    path('employeebiometric/delete/<int:id>/', employeebiometric_delete, name='employeebiometric_delete'),
    
    path("device-attendance/", attendance_device_view, name="attendance_device"),
    
    
    path('api/save-attendance/', save_attendance_records_api, name='save_attendance_api'),
    
    path("api/monthwise_report/",monthwise_report_api, name="monthwise_report_api"),
    path("api/yearwise_report/",yearwise_report_api, name="yearwise_report_api"),


    path('api/user-activity-logs/', UserActivityLogListView.as_view(), name='user-activity-log-list'),
    path('api/notification-logs/', NotificationLogListAPIView.as_view(), name='notification-log-list'),

    # Ledger
    path('api/ledger/', LedgerListView.as_view(), name= 'ledger_list'),
    path('api/ledger/<int:ledger_id>/', LedgerDetailView.as_view(), name= 'ledger_single'),
    path('api/ledger/create/', LedgerCreateView.as_view() ,name= 'ledger_createlist'),
    path('api/ledger/update/<int:ledger_id>/', LedgerUpdateView.as_view(), name= 'ledger_updatelist'),
    path('api/ledger/delete/', LedgerDeleteView.as_view(), name= 'ledger_delete'),

    # Purchase
    path('api/purchase/', PurchaseListView.as_view(), name='purchase_list'),
    path('api/purchase/<int:purchase_id>/', PurchaseDetailView.as_view(), name='purchase_single'),
    path('api/purchase/create/', PurchaseCreateView.as_view(), name='purchase_create'),
    path('api/purchase/update/<int:purchase_id>/', PurchaseUpdateView.as_view(), name='purchase_update'),
    path('api/purchase/delete/<int:purchase_id>/', PurchaseDeleteView.as_view(), name='purchase_delete'),

    # Sales
    path('api/sales/', SalesListView.as_view(), name='sales_list'),
    path('api/sales/<int:sales_id>/', SalesDetailView.as_view(), name='sales_single'),
    path('api/sales/create/', SalesCreateView.as_view(), name='sales_create'),
    path('api/sales/update/<int:sales_id>/', SalesUpdateView.as_view(), name='sales_update'),
    path('api/sales/delete/<int:sales_id>/', SalesDeleteView.as_view(), name='sales_delete'),

    # Suppliers
    path('api/suppliers/', SuppliersListView.as_view(), name='suppliers_list'),
    path('api/suppliers/<int:supplier_id>/', SuppliersDetailView.as_view(), name='suppliers_single'),
    path('api/suppliers/create/', SuppliersCreateView.as_view(), name='suppliers_create'),
    path('api/suppliers/update/<int:supplier_id>/', SuppliersUpdateView.as_view(), name='suppliers_update'),
    path('api/suppliers/delete/<int:supplier_id>/', SuppliersDeleteView.as_view(), name='suppliers_delete'),

    path('api/transactions/', TransactionListView.as_view(), name='transaction_list'),
    path('api/transactions/<int:transaction_id>/', TransactionDetailView.as_view(), name='transaction_single'),
    path('api/transactions/create/', TransactionCreateView.as_view(), name='transaction_create'),
    path('api/transactions/update/<int:ptransaction_idk>/', TransactionUpdateView.as_view(), name='transaction_update'),
    path('api/transactions/delete/<int:transaction_id>/', TransactionDeleteView.as_view(), name='transaction_delete'),
    
    path("sales/", sales_list, name="sales_list"),
    path('purchase/', purchase_records, name='purchase_records'),  
    path('supplier_Form/', supplier_Form, name='supplier_Form'),
    path('ledger_master/',ledger_master,name='ledger_master'), 
    
    path('transactions/', transaction_success_view, name='transactions'),


    ##Employeepayhead
    path('api/employee_pahead/', EmployeePayheadList.as_view(), name='employee_pahead'),
    path('api/employee_pahead/create/', EmployeeheadCreateview.as_view(), name='employee_pahead'),
    path('api/employee_pahead/update/<int:id>/', EmployeeheadEditView.as_view(), name='transaction_update'),
    path('api/employee_pahead/delete/<int:id>/', EmployeeheadDeleteView.as_view(), name='transaction_delete'),
    
    
    path("employee/add/", add_employee_view, name="add_employee"),
    path('employee/<str:employee_id>/payhead/add/', add_employee_payhead, name='add_employee_payhead'),
    path("api/employee/<str:employee_id>/payheads/", EmployeePayheadAPIView.as_view(), name="employee_payhead_api"),  
    path("leavesummary/<str:employee_code>/<int:month>/<int:year>/", employeeleave_summary, name="employee_summary"),
    path("attendance/<str:employee_code>/<int:month>/<int:year>/", employee_attendance, name="employee_attendance"),
    path("workhours/<str:employee_code>/<int:month>/<int:year>/", employee_workhours, name="employee_workhours"),
    path("monthlysalary/<str:employee_code>/<int:month>/<int:year>/", employee_salary, name="employee_workhours"),
    path("latemarks/<str:employee_code>/<int:month>/<int:year>/", employee_late_marks, name="employee_late_marks"),
    path("employee/attendance-salary/<str:employee_code>/<int:month>/<int:year>/", employee_attendance_salary, name="employee_attendance_salary"),
    path("process_employee_monthly_report/<employee_code>/<month>/<year>/", process_employee_monthly_report, name="employee_attendance_salary"),

    path("process_salary/", process_employee_salary_page, name="process_salary_page"),
    path("process_all-employees/", process_all_employees, name="process_all_employees"),
    path('salary_dashboard/', salary_dashboard, name='salary_dashboard'),


    path('api/expenses_reimburse/', ExpensesReimburseListView.as_view()),
    path('api/expenses_reimburse/create/', ExpensesReimburseCreateView.as_view()),
    path('api/expenses_reimburse/edit/<int:sr_no>/', ExpensesReimburseEditView.as_view()),
    path('api/expenses_reimburse/delete/<int:sr_no>/', ExpensesReimburseDeleteView.as_view()),

    path("expenses_reimburse/", expenses_reimburse_view, name="expenses_reimburse"),
    path('expenses_reimburse_edit/<int:sr_no>/', expenses_reimburse_edit, name="expenses_reimburse_edit"),
    path('expenses_reimburse_delete/<int:sr_no>/', expenses_reimburse_delete, name="expenses_reimburse_delete"),

    # EmployeeMonthlyReport
    path("api/employee-monthly-report/create/", EmployeeMonthlyReportCreateView.as_view()),
    path("api/employee-monthly-report/list/", EmployeeMonthlyReportListView.as_view()),
    path("api/employee-monthly-report/<str:employee_code>/<int:month>/<int:year>/",EmployeeMonthlyReportEditView.as_view(),),
    path("api/employee-monthly-report/<str:employee_code>/<int:month>/<int:year>/delete/",EmployeeMonthlyReportDeleteView.as_view(),),

    # EmployeeSalaryDetailsMonthly
    path("api/employee-salary-details/create/", EmployeeSalaryDetailsMonthlyCreateView.as_view()),
    path("api/employee-salary-details/list/", EmployeeSalaryDetailsMonthlyListView.as_view()),
    path("api/employee-salary-details/<str:employee_code>/<int:month>/<int:year>/<int:payheadmaster_id>/",EmployeeSalaryDetailsMonthlyEditView.as_view(),),
    path("api/employee-salary-details/<str:employee_code>/<int:month>/<int:year>/<int:payheadmaster_id>/delete/",EmployeeSalaryDetailsMonthlyDeleteView.as_view(),),


    path('api/expenses/', ExpensesMasterList.as_view(), name='expenses-list'),
    path('api/expenses/create/', ExpensesMasterCreateView.as_view(), name='expenses-create'),
    path('api/expenses/edit/<int:id>/', ExpensesMasterEditView.as_view(), name='expenses-edit'),
    path('api/expenses/delete/<int:id>/', ExpensesMasterDeleteView.as_view(), name='expenses-delete'),

    path("expenses/reimburse/", expenses_reimburse_list, name="expenses_reimburse_list"),
    path("expenses/reimburse/action/", expenses_reimburse_bulk_action, name="expenses_reimburse_bulk_action"),
    path("bill/preview/<int:pk>/", bill_preview, name="bill_preview"),

    path("expenses-master/", expense_master, name="expenses-master"),
    path("expenses-master/edit/<int:id>/", expense_master_edit, name="expenses-masteredit"),
    path("expenses-master/delete/<int:id>/", expense_master_delete, name="expenses-masterdelete"),
    path('send_wish/', send_wish, name='send_wish'),
    
]



