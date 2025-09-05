from django.db import models
from main.models import *


class Addloans(models.Model):
    addloans_id = models.IntegerField(blank=True, null=True)
    loantype_id = models.CharField(max_length=45,blank=True, null=True)
    loan_interestrate = models.CharField(max_length=45, blank=True, null=True)
    loan_remarks = models.CharField(max_length=256, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'addloans'




class AttendancePhotos(models.Model):
    attendance_id = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=255, blank=True, null=True)
    photo = models.BinaryField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    punchout_photo = models.BinaryField(blank=True, null=True)
    punchout_address = models.CharField(max_length=255, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'attendance_photos'

class Announcement(models.Model):
    to_usertypeid = models.IntegerField(blank=True, null=True)
    to_userid = models.IntegerField(blank=True, null=True)
    from_usertypeid = models.IntegerField(blank=True, null=True)
    from_userid = models.IntegerField(blank=True, null=True)
    announcement_subject = models.CharField(max_length=100, blank=True, null=True)
    announcement_message = models.CharField(max_length=256, blank=True, null=True)
    financialyearid = models.IntegerField(blank=True, null=True)
    companyid = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'announcement'


class Assignloan(models.Model):
    assignloan_id = models.IntegerField(primary_key=True)
    addloans_id = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    designation_id = models.IntegerField(blank=True, null=True)
    interest_rate = models.CharField(max_length=45, blank=True, null=True)
    duration = models.CharField(max_length=45, blank=True, null=True)
    amount = models.CharField(max_length=45, blank=True, null=True)
    deduction_period = models.CharField(max_length=45, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'assignloan'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Authassignment(models.Model):
    itemname = models.CharField(max_length=64)
    userid = models.CharField(max_length=64)
    bizrule = models.TextField(blank=True, null=True)
    data = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'authassignment'


class Authitem(models.Model):
    name = models.CharField(max_length=64)
    type = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    bizrule = models.TextField(blank=True, null=True)
    data = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'authitem'


class Authitemchild(models.Model):
    parent = models.CharField(max_length=64)
    child = models.CharField(max_length=64)

    class Meta:
        managed = False
        db_table = 'authitemchild'


class Bankdetails(models.Model):
    bankdetails_id = models.IntegerField(blank=True, null=True)
    bank_name = models.CharField(max_length=100, blank=True, null=True)
    employee_code = models.CharField(max_length=45,blank=True, null=True)
    bank_address = models.CharField(max_length=45, blank=True, null=True)
    bank_phone = models.CharField(max_length=45, blank=True, null=True)
    bank_branch = models.CharField(max_length=45, blank=True, null=True)
    bank_ifsc = models.CharField(max_length=45, blank=True, null=True)
    bank_accountno = models.CharField(max_length=45, blank=True, null=True)
    bank_ddpayableaddress = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45,blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)


    class Meta:
        managed = False
        db_table = 'bankdetails'


class Candidate(models.Model):
    candidate_id = models.IntegerField(unique=True, blank=True, null=True);
    first_name = models.CharField(max_length=60, blank=True, null=True)
    middle_name = models.CharField(max_length=60, blank=True, null=True)
    last_name = models.CharField(max_length=60, blank=True, null=True)
    highest_qualification = models.CharField(max_length=60, blank=True, null=True)
    specialization = models.CharField(max_length=60, blank=True, null=True)
    current_position = models.CharField(max_length=60, blank=True, null=True)
    work_experience = models.CharField(db_column='Work_experience', max_length=60, blank=True, null=True) 
    resume = models.FileField('static/candidates/resume')
    contact_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'candidate'


class Circular(models.Model):
    circular_id = models.IntegerField(blank=True, null=True)
    circular_subject = models.CharField(max_length=256, blank=True, null=True)
    circular_refferenceno = models.CharField(max_length=256, blank=True, null=True)
    circular_contents = models.TextField(blank=True, null=True)
    circular_date = models.DateTimeField(blank=True, null=True)
    circular_status = models.CharField(max_length=45, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'circular'


class Company(models.Model):
    company_code = models.CharField(max_length=45, blank=True, null=True)
    company_name = models.CharField(max_length=45, blank=True, null=True)
    company_address = models.CharField(max_length=256, blank=True, null=True)
    company_email = models.CharField(max_length=45, blank=True, null=True)
    company_phone = models.CharField(max_length=15, blank=True, null=True)
    company_mobile = models.CharField(max_length=15, blank=True, null=True)
    company_contactperson = models.CharField(max_length=45, blank=True, null=True)
    company_country = models.CharField(max_length=45, blank=True, null=True)
    company_state = models.CharField(max_length=45, blank=True, null=True)
    company_currency = models.CharField(max_length=60, blank=True, null=True)
    company_registrationNumber = models.CharField(max_length=45, blank=True, null=True)
    company_gstnumber = models.CharField(db_column='company_GSTNumber', unique=True, max_length=45, blank=True, null=True)  # Field name made lowercase.

    company_timezone = models.CharField(max_length=60, blank=True, null=True)
    company_logo = models.CharField(max_length=60, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'company'


class Contact(models.Model):
    contact_id = models.IntegerField(blank=True, null=True)
    first_name = models.CharField(max_length=60, blank=True, null=True)
    middle_name = models.CharField(max_length=60, blank=True, null=True)
    last_name = models.CharField(max_length=60, blank=True, null=True)
    email = models.CharField(max_length=128, blank=True, null=True)
    mobile_no = models.IntegerField(blank=True, null=True)
    adhaar_no = models.CharField(max_length=20, blank=True, null=True)
    pancard_no = models.CharField(max_length=20, blank=True, null=True)
    instagram = models.CharField(max_length=100, blank=True, null=True)
    twitter = models.CharField(max_length=100, blank=True, null=True)
    linkedin = models.CharField(max_length=100, blank=True, null=True)
    facebook = models.CharField(max_length=100, blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    candidateid = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'contact'


class Currency(models.Model):
    currency_code = models.CharField(max_length=30)
    name = models.CharField(max_length=50)
    symbol = models.CharField(max_length=10)
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'currency'


class Department(models.Model):
    department_code = models.CharField(max_length=45, blank=True, null=True)
    department_name = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'department'


class Designation(models.Model):
    designation_id = models.IntegerField()
    designation_name = models.CharField(max_length=60, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    department_code = models.CharField(max_length=45, blank=True, null=True)
    division_code = models.CharField(max_length=45, blank=True, null=True)
    jobcategory_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'designation'


class Division(models.Model):
    division_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    division_name = models.CharField(max_length=60, blank=True, null=True)
    department_code = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'division'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class Months(models.Model):
    month_id = models.AutoField(primary_key=True)
    month_name = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'months'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Email(models.Model):
    financialyearid = models.IntegerField(blank=True, null=True)
    to_userid = models.IntegerField(blank=True, null=True)
    companyid = models.IntegerField(blank=True, null=True)
    from_userid = models.IntegerField(blank=True, null=True)
    email_subject = models.CharField(max_length=100, blank=True, null=True)
    email_content = models.CharField(max_length=256, blank=True, null=True)
    email_attachment_path = models.CharField(max_length=45, blank=True, null=True)
    email_status = models.CharField(max_length=20, blank=True, null=True, db_comment='0=>waiting,1=>unread,2=>read,3=>purge')
    email_time = models.TimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'email'


class Employee(models.Model):
    employee_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    employee_firstname = models.CharField(max_length=45, blank=True, null=True)
    employee_middlename = models.CharField(max_length=45, blank=True, null=True)
    employee_lastname = models.CharField(max_length=45, blank=True, null=True)
    employee_joiningdate = models.DateField(blank=True, null=True)
    employee_qualification = models.CharField(max_length=45, blank=True, null=True)
    employee_totalexperiance = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    department_code = models.CharField(max_length=256, blank=True, null=True)
    designation_id = models.IntegerField(blank=True, null=True)
    usertype_id = models.IntegerField(blank=True, null=True)
    division_code = models.CharField(max_length=256, blank=True, null=True)
    employee_dob = models.DateField(blank=True, null=True)
    employee_gender = models.CharField(max_length=10, blank=True, null=True, db_comment='1=>Male,2=>Female')
    employee_address1 = models.CharField(max_length=256, blank=True, null=True)
    employee_address2 = models.CharField(max_length=256, blank=True, null=True)
    employee_country = models.CharField(max_length=45, blank=True, null=True)
    employee_state = models.CharField(max_length=45, blank=True, null=True)
    employee_city = models.CharField(max_length=45, blank=True, null=True)
    employee_pincode = models.CharField(max_length=45, blank=True, null=True)
    employee_phone = models.CharField(max_length=15, blank=True, null=True)
    employee_mobile = models.CharField(max_length=15, blank=True, null=True)
    employee_email = models.CharField(max_length=45, blank=True, null=True)
    employee_photo = models.BinaryField()
    employee_status = models.CharField(max_length=45, blank=True, null=True, db_comment='1=>existing,2=>resigned,3=>terminated')
    contact_id = models.CharField(max_length=45,blank=True, null=True)
    termination_date = models.DateField(blank=True, null=True)
    termination_reason = models.CharField(max_length=256, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employee'

class EmployeePhoto(models.Model):
    image = models.BinaryField()
    uploaded_at = models.DateTimeField()
    employee_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'employee_photo'



class Employeeattendance(models.Model):
    employeeattendance_id = models.IntegerField(unique=True, blank=True, null=True)
    employee_code = models.CharField(max_length=45,blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    in_time = models.TimeField(blank=True, null=True)
    out_time = models.TimeField(blank=True, null=True)
    remarks = models.CharField(max_length=256, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employeeattendance'


class Employeesalary(models.Model):
    employeesalary_id = models.IntegerField(blank=True, null=True)
    designation_id = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    month = models.CharField(max_length=45, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    year = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employeesalary'


class Employeesalarydetails(models.Model):
    payhead = models.CharField(max_length=45, blank=True, null=True)
    amount = models.CharField(max_length=45, blank=True, null=True)
    employeesalaryid = models.ForeignKey(Employeesalary, models.DO_NOTHING, db_column='employeesalaryid', blank=True, null=True)
    additionordeduction = models.CharField(max_length=45, blank=True, null=True)
    financialyearid = models.ForeignKey('Financialyear', models.DO_NOTHING, db_column='financialyearid', blank=True, null=True)
    companyid = models.ForeignKey(Company, models.DO_NOTHING, db_column='companyid', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employeesalarydetails'


class Employeetraining(models.Model):
    departmentid = models.ForeignKey(Department, models.DO_NOTHING, db_column='departmentid', blank=True, null=True)
    jobcategoryid = models.ForeignKey('Jobcategory', models.DO_NOTHING, db_column='jobcategoryid', blank=True, null=True)
    employeetraining_title = models.CharField(max_length=100, blank=True, null=True)
    training_provider = models.CharField(max_length=60, blank=True, null=True)
    employeeid = models.ForeignKey(Employee, models.DO_NOTHING, db_column='employeeid', blank=True, null=True)
    employeetraining_location = models.CharField(max_length=60, blank=True, null=True)
    employeetraining_time = models.TimeField(blank=True, null=True)
    status = models.CharField(max_length=45, blank=True, null=True)
    financialyearid = models.ForeignKey('Financialyear', models.DO_NOTHING, db_column='financialyearid', blank=True, null=True)
    companyid = models.ForeignKey(Company, models.DO_NOTHING, db_column='companyid', blank=True, null=True)
    employeetraining_startdate = models.DateField(blank=True, null=True)
    employeetraining_enddate = models.DateField(blank=True, null=True)
    divisionid = models.ForeignKey(Division, models.DO_NOTHING, db_column='divisionid', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employeetraining'


class Employementstatus(models.Model):
    employementstatus_id = models.IntegerField(blank=True, null=True)
    employementstatus_name = models.CharField(max_length=60, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=60,blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    class Meta: 
        managed = False
        db_table = 'employementstatus'


class EngineActivity(models.Model):
    activityname = models.CharField(db_column='ActivityName', max_length=60, blank=True, null=True)  # Field name made lowercase.
    module_id = models.IntegerField(blank=True, null=True)  # Field name made lowercase.
    submodule_id = models.IntegerField(blank=True, null=True)  # Field name made lowercase.
    url = models.CharField(max_length=600, blank=True, null=True)  # Field renamed because it was a Python reserved word.
    icon = models.CharField(max_length=1000, blank=True, null=True)
    status= models.IntegerField(blank=True, null=True)


    class Meta:
        managed = False
        db_table = 'engine_activity'


class EngineModule(models.Model):
    modulename = models.CharField(db_column='ModuleName', max_length=60, blank=True, null=True)  # Field name made lowercase.
    url = models.CharField(max_length=60, blank=True, null=True)
    icon = models.CharField(max_length=1000, blank=True, null=True)
    status= models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'engine_module'


class EngineSubmodule(models.Model):
    submodulename = models.CharField(db_column='SubModuleName', max_length=60, blank=True, null=True)  # Field name made lowercase.
    module_id = models.IntegerField(blank=True, null=True)  # Field name made lowercase.
    url = models.CharField(max_length=60, blank=True, null=True)
    icon = models.CharField(max_length=1000, blank=True, null=True)
    status= models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'engine_submodule'


class Event(models.Model):
    event_id = models.IntegerField(blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    eventtype_id = models.IntegerField(blank=True, null=True)
    event_name = models.CharField(max_length=60, blank=True, null=True)
    event_startdate = models.DateField(blank=True, null=True)
    event_enddate = models.DateField(blank=True, null=True)
    event_description = models.CharField(max_length=256, blank=True, null=True)
    event_created_on = models.DateField(blank=True, null=True)
    usertype_id = models.IntegerField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    isholiday = models.IntegerField(blank=True, null=True)
    event_for = models.IntegerField(blank=True, null=True)
    department_code = models.CharField(max_length=45, blank=True, null=True)
    employee_code = models.CharField(max_length=45,  blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'event'


class Eventtype(models.Model):
    eventtype_id= models.IntegerField(blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    eventtype_name = models.CharField(max_length=60, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45,blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'eventtype'


class Financialyear(models.Model):
    financialyear_id = models.IntegerField()
    financialyear_startyear = models.CharField(max_length=45, blank=True, null=True)
    financialyear_endyear = models.CharField(max_length=45, blank=True, null=True)
    status = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'financialyear'


class Jobcategory(models.Model):
    jobcategory_id = models.IntegerField()
    jobcategory_name = models.CharField(max_length=60, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    division_code = models.CharField(max_length=45, blank=True, null=True)
    department_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'jobcategory'


class Jobdetails(models.Model):
    id = models.AutoField(primary_key=True)
    Jobdetails_id = models.IntegerField(blank=True, null=True)
    jobdetails_subunit = models.CharField(max_length=45, blank=True, null=True)
    jobdetails_location = models.CharField(max_length=60, blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    workshift_id = models.IntegerField(blank=True, null=True)
    jobcategory_id = models.IntegerField(blank=True, null=True)
    jobtitle_id = models.IntegerField(blank=True, null=True)
    job_specification = models.CharField(max_length=60, blank=True, null=True)
    employementstatus_id = models.IntegerField(blank=True, null=True)
    contract_startdate = models.DateField(blank=True, null=True)
    contract_enddate = models.DateField(blank=True, null=True)
    contract_description = models.TextField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'jobdetails'


class Jobtitle(models.Model):
    jobtitle_id = models.IntegerField(blank=True, null=True)
    jobtitle_title = models.CharField(max_length=100, blank=True, null=True)
    jobtitle_description = models.CharField(max_length=256, blank=True, null=True)
    jobtitle_specification = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45,blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)


    class Meta:
        managed = False
        db_table = 'jobtitle'


class Leaveapplication(models.Model):
    leaveapplication_id = models.IntegerField(unique=True, blank=True, null=True)
    leavedetails_id = models.IntegerField(blank=True, null=True)
    leavecategory_id = models.IntegerField(blank=True, null=True)
    fromdate = models.DateField(blank=True, null=True)
    todate = models.DateField(blank=True, null=True)
    reason = models.CharField(max_length=256, blank=True, null=True)
    approver = models.CharField(max_length=45, blank=True, null=True)
    status = models.CharField(max_length=45, blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    duration = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True,blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True,blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'leaveapplication'


class Leavecategory(models.Model):
    leavecategory_id = models.IntegerField(blank=True, null=True)
    leavecategory_name = models.CharField(max_length=60, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    total_leaves = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'leavecategory'


class Leavedetails(models.Model):
    leavedetails_id = models.IntegerField(blank=True, null=True)
    leavecategory_id = models.IntegerField(blank=True, null=True)
    designation_id = models.IntegerField(blank=True, null=True)
    count = models.IntegerField(blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'leavedetails'


class Loantype(models.Model):
    loantype_id = models.IntegerField(blank=True, null=True)
    loantype_name = models.CharField(max_length=60, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'loantype'


class Payabletype(models.Model):
    payabletype_id = models.IntegerField(blank=True, null=True)
    payabletype_name = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45,blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'payabletype'


class Payheadmaster(models.Model):
    payheadmaster_id = models.IntegerField(blank=True, null=True)
    payheadname = models.CharField(max_length=45, blank=True, null=True)
    description = models.CharField(max_length=45, blank=True, null=True)
    isadditionordeduction = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45,blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'payheadmaster'


class Privilege(models.Model):
    privilege_id = models.IntegerField(blank=True, null=True)
    usertype_id = models.IntegerField(blank=True, null=True)
    privilege_link = models.CharField(max_length=45, blank=True, null=True)
    enable_disable = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'privilege'


class Profiles(models.Model):
    id = models.OneToOneField('Users', models.DO_NOTHING, db_column='id', primary_key=True)
    lastname = models.CharField(max_length=50)
    firstname = models.CharField(max_length=50)
    
    class Meta:
        managed = False
        db_table = 'profiles'


class ProfilesFields(models.Model):
    varname = models.CharField(max_length=50)
    title = models.CharField(max_length=255)
    field_type = models.CharField(max_length=50)
    field_size = models.CharField(max_length=15)
    field_size_min = models.CharField(max_length=15)
    required = models.IntegerField()
    match = models.CharField(max_length=255)
    range = models.CharField(max_length=255)
    error_message = models.CharField(max_length=255)
    other_validator = models.CharField(max_length=5000)
    default = models.CharField(max_length=255)
    widget = models.CharField(max_length=255)
    widgetparams = models.CharField(max_length=5000)
    position = models.IntegerField()
    visible = models.IntegerField()
   

    class Meta:
        managed = False
        db_table = 'profiles_fields'


class Recruitment(models.Model):
    recruitment_id = models.IntegerField(unique=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    vacancy_id = models.IntegerField(blank=True, null=True)
    contact_id = models.IntegerField(blank=True, null=True)
    candidate_id = models.IntegerField(blank=True, null=True)
    candidate_name = models.CharField(max_length=45, blank=True, null=True)
    date_of_application = models.DateField(blank=True, null=True)
    emailid = models.CharField(max_length=45, blank=True, null=True)
    highest_qualification = models.CharField(max_length=60, blank=True, null=True)
    specialization = models.CharField(max_length=60, blank=True, null=True)
    experience = models.CharField(max_length=60,blank=True, null=True)
    status = models.CharField(max_length=45, blank=True, null=True)
    resume = models.FileField(upload_to="static/recruitment/resume")
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'recruitment'



class Rights(models.Model):
    rights_id = models.IntegerField(blank=True, null=True)
    itemname = models.CharField(max_length=64)
    type = models.IntegerField()
    weight = models.IntegerField()
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'rights'


class Salarydetails(models.Model):
    salarydetails_id = models.IntegerField(blank=True, null=True)
    designation_id = models.IntegerField( blank=True, null=True)
    payheadmaster_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45,blank=True, null=True)
    employee_code = models.CharField(max_length=45,blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    unit = models.CharField(max_length=45, blank=True, null=True)
    type = models.CharField(max_length=45, blank=True, null=True)
    bank_name = models.CharField(max_length=45, blank=True, null=True)
    branch = models.CharField(max_length=45, blank=True, null=True)
    payment_mode = models.CharField(max_length=45, blank=True, null=True)
    applicable_from = models.DateTimeField(blank=True, null=True)
    applicable_to = models.DateTimeField(blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'salarydetails'


class Smsnotificationsettings(models.Model):
    smsnotificationsettings_id = models.IntegerField(blank=True, null=True)
    url = models.CharField(max_length=256, blank=True, null=True)
    joining = models.CharField(max_length=45, blank=True, null=True)
    event = models.CharField(max_length=45, blank=True, null=True)
    absent = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    joining_msg = models.CharField(max_length=45, blank=True, null=True)
    event_msg = models.CharField(max_length=45, blank=True, null=True)
    absent_msg = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'smsnotificationsettings'  


class Timezones(models.Model):
    timezones_name = models.CharField(max_length=100,blank=True, null=True)
    offset = models.CharField(max_length=10,blank=True, null=True)
    region = models.CharField(max_length=50,blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'timezones'

         
   
class Taskmanager(models.Model):
    task_id = models.CharField(max_length=45, blank=True, null=True)
    task_description = models.CharField(max_length=255, blank=True, null=True)
    assigned_to = models.CharField(max_length=45, blank=True, null=True)
    task_status = models.CharField(max_length=45, blank=True, null=True)  # if it's a string like '8'
    date_timestap = models.DateTimeField(blank=True, null=True)
    taskpriority = models.CharField(max_length=45, blank=True, null=True)
    notes = models.CharField(db_column='Notes', max_length=555, blank=True, null=True)  # Field name made lowercase.
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    deadline_date = models.DateTimeField(db_column='deadline date', blank=True, null=True)  # Field renamed to remove unsuitable characters.
    reason = models.CharField(max_length=45, blank=True, null=True)
    status = models.CharField(max_length=45, blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'taskmanager'
 

class Todo(models.Model):
    todo_id = models.IntegerField(blank=True, null=True)
    todo_subject = models.CharField(max_length=60, blank=True, null=True)
    todo_content = models.CharField(max_length=256, blank=True, null=True)
    todo_date = models.DateField(blank=True, null=True)
    usertype_id = models.IntegerField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'todo'


class Users(models.Model):
    user_id = models.IntegerField(unique=True, blank=True, null=True)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=128)
    email = models.CharField(max_length=128)
    activkey = models.CharField(max_length=128)
    superuser = models.IntegerField(blank=True, null=True)
    status = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    mobile_no = models.CharField(max_length=15, blank=True, null=True)
    candidate_id = models.IntegerField(blank=True, null=True)
    usertype_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    lastvisiton = models.DateTimeField(auto_now=True, blank=True, null=True)
    domain = models.CharField(max_length=255, blank=True, null=True)
    new_password_set = models.CharField(max_length=45, blank=True, null=True)
    password_created_at = models.DateTimeField(blank=True, null=True)
    password_changed_at = models.DateTimeField(blank=True, null=True)
    password_updated_at = models.DateTimeField(blank=True, null=True)
    first_login = models.CharField(max_length=45, blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'users'


class Usertype(models.Model):
    usertype_id= models.IntegerField(blank=True, null=True)
    usertype_name = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'usertype'


class Vacancy(models.Model):
    vacancy_id = models.IntegerField(blank=True, null=True)
    jobcategory_id = models.IntegerField(blank=True, null=True)
    vacancy_name = models.CharField(max_length=60, blank=True, null=True)
    vacancy_description = models.CharField(max_length=100, blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    status = models.CharField(max_length=45, blank=True, null=True, db_comment='1=>active,2=>closed')
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    no_vacancy = models.IntegerField(blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True)
    ctc = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    experience = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'vacancy'


class Workshift(models.Model):
    workshift_id = models.IntegerField(blank=True, null=True)
    workshift_name = models.CharField(max_length=60, blank=True, null=True)
    workshift_starttime = models.TimeField(blank=True, null=True)
    workshift_endtime = models.TimeField(blank=True, null=True)
    workshift_hoursperday = models.CharField(max_length=45, blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'workshift'

class Permissions(models.Model):
    usertype_id = models.IntegerField(blank=True, null=True)
    module_id = models.IntegerField(blank=True, null=True)
    submodule_id = models.IntegerField(blank=True, null=True)
    activity_id = models.IntegerField(blank=True, null=True)
    e_read = models.CharField(max_length=10, blank=True, null=True)
    e_write = models.CharField(max_length=10, blank=True, null=True)
    e_update = models.CharField(max_length=10, blank=True, null=True)

    
    class Meta:
        managed = False
        db_table = 'permissions'



class Salary(models.Model):
    salaryid = models.AutoField(primary_key=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    employee_name = models.CharField(max_length=200, blank=True, null=True)
    month = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    basic = models.IntegerField(blank=True, null=True)
    houserent = models.IntegerField(blank=True, null=True)
    conveyance = models.IntegerField(blank=True, null=True)
    c_l_a = models.IntegerField(blank=True, null=True)
    medical = models.IntegerField(blank=True, null=True)
    otherall = models.IntegerField(blank=True, null=True)
    overtime = models.IntegerField(blank=True, null=True)
    arrears = models.IntegerField(blank=True, null=True)
    bonus = models.IntegerField(blank=True, null=True)
    grosstotal = models.IntegerField(blank=True, null=True)
    total_standard_salary = models.CharField(max_length=45, blank=True, null=True)
    pfcounter = models.IntegerField(blank=True, null=True)
    others = models.IntegerField(blank=True, null=True)
    totalded = models.IntegerField(blank=True, null=True)
    pfcountbal = models.IntegerField(blank=True, null=True)
    salarycredited = models.IntegerField(blank=True, null=True)
    bankname = models.CharField(max_length=255, blank=True, null=True)
    branch = models.CharField(max_length=255, blank=True, null=True)
    taxable_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    income_tax = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    advance_cutting = models.CharField(max_length=45, blank=True, null=True)
    paid_amount = models.CharField(max_length=45, blank=True, null=True)
    loan_amount = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'salary'
        
class Pfstatement(models.Model):
    employee_code = models.CharField(max_length=45)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    month = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    da_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    pf_percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    pf_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'pfstatement'
 


class States(models.Model):
    state_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    state_name = models.CharField(max_length=255)
    country_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True,blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True,blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'states'


class Cities(models.Model):
    city_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    city_name = models.CharField(max_length=255)
    state_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True,blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True,blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cities'


class Countries(models.Model):
    country_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    country_name = models.CharField(max_length=255)
    createdon = models.DateTimeField(auto_now_add=True,blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True,blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'countries'


class Pfdetails(models.Model):
    pfdetails_id = models.IntegerField(unique=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    pf_number = models.CharField(max_length=50, blank=True, null=True)
    u_a_n = models.CharField(max_length=50, blank=True, null=True)
    division_code = models.CharField(max_length=45, blank=True, null=True)
    state_code = models.CharField(max_length=50, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'pfdetails'


 
class PfDivisionalOffice(models.Model):
    divisional_office_code = models.CharField(max_length=45, blank=True, null=True)
    office = models.CharField(max_length=255, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    state = models.CharField(max_length=45, blank=True, null=True)
    district = models.CharField(max_length=45, blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'pf_divisional_office'
  

class Settings(models.Model):
    setting_id = models.IntegerField(unique=True, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    setting_name = models.CharField(max_length=60, blank=True, null=True)
    module_id = models.IntegerField(blank=True, null=True)
    submodule_id = models.IntegerField(blank=True, null=True)
    activity_id = models.IntegerField(blank=True, null=True)
    setting_value = models.CharField(max_length=60, blank=True, null=True)
    setting_value2 = models.CharField(max_length=60, blank=True, null=True)
    used_for = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'settings'
        
class Branch(models.Model):
    branchid = models.AutoField(primary_key=True)
    branch_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    branch_name = models.CharField(max_length=50, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'branch'
        

class Salarydetail(models.Model):
    saldetails_id = models.IntegerField(unique=True)
    employee_code = models.CharField(max_length=45, db_collation='utf8mb4_unicode_ci', blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    month = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    pay_allowances = models.IntegerField(blank=True, null=True)
    amount = models.IntegerField(blank=True, null=True)
    deduction = models.CharField(max_length=255, db_collation='utf8mb4_unicode_ci', blank=True, null=True)
    amounts = models.IntegerField(blank=True, null=True)
    other_details = models.CharField(max_length=255, db_collation='utf8mb4_unicode_ci', blank=True, null=True)
    payheadmaster_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'salarydetail'


class Weeklyoff(models.Model):
    weeklyoff_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=100)
    day = models.CharField(max_length=150)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'weeklyoff'


class Automation(models.Model):
    firm_name = models.CharField(max_length=255, null=True, blank=True)
    user_name = models.CharField(max_length=255, null=True, blank=True)
    mobile_no = models.IntegerField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    text_message = models.TextField(null=True, blank=True)
    whatsapp_message = models.TextField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'automation'

class AttenadanceWeekly(models.Model):
    attendance_id = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    present = models.IntegerField(blank=True, null=True)
    weekoff = models.IntegerField(blank=True, null=True)
    company_holiday = models.IntegerField(blank=True, null=True) 
    day_name = models.CharField(db_column='day_Name', max_length=10, blank=True, null=True)
    attendance_date = models.DateField(blank=True, null=True)
    work_hours = models.FloatField(blank=True, null=True)
    actual_hours = models.FloatField(blank=True, null=True)
    intime = models.CharField(max_length=30, blank=True, null=True)
    outtime = models.CharField(max_length=30,blank=True, null=True)
    actual_intime = models.TimeField( blank=True, null=True)
    actual_outtime = models.TimeField(max_length=10, blank=True, null=True)
    approver = models.CharField(max_length=45, blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    createdon = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'attenadance_weekly'

class AttendanceDaily(models.Model):
    attendance_id = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=45 ,blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    in_time = models.TimeField(blank=True, null=True)
    out_time = models.TimeField(blank=True, null=True)
    remarks = models.CharField(max_length=256, blank=True, null=True)
    work_hours = models.FloatField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    workshift_id = models.IntegerField(blank=True, null=True)
    department_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField( auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'attendance_daily'


class EmployeeRmDetails(models.Model):
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    rm_code = models.CharField(max_length=45, blank=True, null=True)
    am_code = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField( auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employee_rm_details'

class EmployeeShift(models.Model):
    employeeshift_code = models.CharField(unique=True,max_length=10,db_collation='utf8mb4_0900_ai_ci',blank=True,       null=True
    )
    workshift_id = models.IntegerField(blank=True, null=True)
    employee_code = models.CharField(max_length=20, blank=True, null=True)
    company_code = models.CharField(max_length=10, blank=True, null=True)
    department_code = models.CharField(max_length=10, blank=True, null=True)
    startdate = models.DateField(blank=True, null=True)
    enddate = models.DateField(blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employee_shift'


class MedicineList(models.Model):
    name = models.CharField(max_length=200, blank=True, null=True)
    manufacturer_name = models.CharField(max_length=100, blank=True, null=True)
    pack_size_label = models.CharField(max_length=100, blank=True, null=True)
    short_composition1 = models.CharField(max_length=100, blank=True, null=True)
    short_composition2 = models.CharField(max_length=100, blank=True, null=True)
         
    class Meta:
        managed = False
        db_table = 'medicine_list'
        

class Query(models.Model):
    relationship_manager = models.CharField(max_length=60, blank=True, null=True)
    customer_name = models.CharField(max_length=60, blank=True, null=True)
    mobile_number = models.CharField(max_length=15, blank=True, null=True)
    mail_id = models.CharField(max_length=45, blank=True, null=True)
    query = models.CharField(max_length=60, blank=True, null=True)
    query_raisedate = models.DateField(blank=True, null=True)
    completion_date = models.DateField(blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    particulars = models.CharField(max_length=60, blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.ForeignKey('Users', models.DO_NOTHING, db_column='createdby', blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.ForeignKey('Users', models.DO_NOTHING, db_column='updatedby', related_name='query_updatedby_set', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'query'
        

        
class CasePaper(models.Model):
    case_paper_id = models.IntegerField(unique=True, blank=True, null=True)
    customer_name = models.CharField(max_length=60, blank=True, null=True)
    city = models.CharField(max_length=45, blank=True, null=True)
    mobile_number = models.CharField(max_length=15, blank=True, null=True)
    referred_by = models.CharField(max_length=45, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    family_membername = models.CharField(max_length=45, blank=True, null=True)
    health_insurance = models.CharField(max_length=45, blank=True, null=True)
    premium = models.CharField(max_length=45, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    particulars = models.CharField(max_length=60, blank=True, null=True)
    remark = models.CharField(max_length=60, blank=True, null=True)
    createdon = models.DateTimeField( auto_now_add=True, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True, blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'case_paper'
        

class Plandetails(models.Model):
    plan_details_id = models.IntegerField(unique=True, blank=True, null=True)
    planname = models.CharField(max_length=45)
    product = models.CharField(max_length=45)
    tenure = models.IntegerField()
    quatationamount = models.IntegerField()
    description = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'plandetails'
        

class FinancialYearRange(models.Model):
    id = models.BigAutoField(primary_key=True)
    year_range = models.CharField(unique=True, max_length=50)

    class Meta:
        managed = False
        db_table = 'financial_year_range'

class Customer(models.Model):
    customer_code = models.CharField(max_length=50, blank=True, null=True)
    customer_name = models.CharField(max_length=100, blank=True, null=True)
    state_code = models.CharField(max_length=45, blank=True, null=True)
    city_code = models.CharField(max_length=45, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    gstnumber = models.CharField(db_column='gstNumber', max_length=45, blank=True, null=True)  # Field name made lowercase.     
    created_on = models.DateTimeField(blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    created_by = models.IntegerField(blank=True, null=True)
    updated_by = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'customer'


class Product(models.Model):
    product_id = models.IntegerField(blank=True, null=True)
    type = models.CharField(max_length=50, blank=True, null=True)
    category = models.CharField(max_length=50, blank=True, null=True)
    product_name = models.CharField(max_length=45, blank=True, null=True)
    hsn_number = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'product'


class Unit(models.Model):
    product_name = models.CharField(max_length=100)
    unit_of_product = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'unit'

class Gst(models.Model):
    gst_id = models.CharField(max_length=45, blank=True, null=True)
    product_name = models.CharField(max_length=100, blank=True, null=True)
    cgst = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    sgst = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'gst'

class Billing(models.Model):
    customer_code = models.CharField(max_length=45, blank=True, null=True)
    product_id = models.CharField(max_length=100, blank=True, null=True)
    unit_id = models.CharField(max_length=20, blank=True, null=True)
    rate = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    total = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)    
    toat_count = models.CharField(max_length=45, blank=True, null=True)
    g_gst = models.CharField(max_length=45, blank=True, null=True)
    s_gst = models.CharField(max_length=45, blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    created_by = models.IntegerField(blank=True, null=True)
    updated_by = models.IntegerField(blank=True, null=True)
    bill_no = models.CharField(max_length=45, blank=True, null=True)
    hsn_no = models.CharField(max_length=45, blank=True, null=True)
    gst_number = models.CharField(max_length=45, blank=True, null=True)
    total_in_words = models.CharField(max_length=300, blank=True, null=True)
    amount = models.CharField(max_length=45, blank=True, null=True) 
       
    class Meta:
        managed = False
        db_table = 'billing'


 
class AdvanceCutting(models.Model):
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    month = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    cutting = models.CharField(max_length=45, blank=True, null=True)
    type = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'advance_cutting'
 
class AdvancePaid(models.Model):
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    date = models.DateTimeField(blank=True, null=True)
    paid_amount = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'advance_paid'
 
class Taskstatusmanager(models.Model):
    status_id = models.CharField(unique=True, max_length=45, blank=True, null=True)
    status_name = models.CharField(max_length=255, blank=True, null=True)
    sequence = models.IntegerField(blank=True, null=True, db_comment='1=Open, 2=Waiting, 3=In Progress, 4=Reassign, 5=Closed')
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'taskstatusmanager' 



from django.db import models

class UserActivityLog(models.Model):
    user_id = models.IntegerField()
    employee_code = models.CharField(max_length=45, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    action = models.CharField(max_length=255)
    details = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'useractivity_log'
        ordering = ['-timestamp']

    def __str__(self):
        return f'{self.user_id} - {self.action} - {self.timestamp}'


class NotificationLog(models.Model):
    sender_user_id = models.IntegerField()
    sender_employee_code = models.CharField(max_length=45, blank=True, null=True)
    receiver_user_id = models.IntegerField()
    receiver_employee_code = models.CharField(max_length=45, blank=True, null=True)
    channel = models.CharField(max_length=8)
    recipient = models.CharField(max_length=255)
    subject = models.CharField(max_length=255, blank=True, null=True)
    message = models.TextField()
    status = models.CharField(max_length=7, blank=True, null=True)
    created_on = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'notification_log'
        
        
class BioEvent(models.Model):
    ipaddress = models.CharField(db_column='ipAddress', max_length=39, blank=True, null=True)  # Field name made lowercase.
    portno = models.IntegerField(db_column='portNo', blank=True, null=True)  # Field name made lowercase.
    protocol = models.CharField(max_length=10, blank=True, null=True)
    macaddress = models.CharField(db_column='macAddress', max_length=50, blank=True, null=True)  # Field name made lowercase.
    channelid = models.IntegerField(db_column='channelID', blank=True, null=True)  # Field name made lowercase.
    datetime = models.DateTimeField(db_column='dateTime', blank=True, null=True)  # Field name made lowercase.
    eventtype = models.CharField(db_column='eventType', max_length=100, blank=True, null=True)  # Field name made lowercase.
    eventstate = models.CharField(db_column='eventState', max_length=50, blank=True, null=True)  # Field name made lowercase.
    eventdescription = models.CharField(db_column='eventDescription', max_length=255, blank=True, null=True)  # Field name made lowercase.
    deviceid = models.CharField(db_column='deviceID', max_length=10, blank=True, null=True)  # Field name made lowercase.
    devicename = models.CharField(db_column='deviceName', max_length=100, blank=True, null=True)  # Field name made lowercase.
    majoreventtype = models.IntegerField(db_column='majorEventType', blank=True, null=True)  # Field name made lowercase.
    subeventtype = models.IntegerField(db_column='subEventType', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=255, blank=True, null=True)
    cardreaderkind = models.IntegerField(db_column='cardReaderKind', blank=True, null=True)  # Field name made lowercase.
    cardreaderno = models.IntegerField(db_column='cardReaderNo', blank=True, null=True)  # Field name made lowercase.
    verifyno = models.IntegerField(db_column='verifyNo', blank=True, null=True)  # Field name made lowercase.
    employeenostring = models.CharField(db_column='employeeNoString', max_length=50, blank=True, null=True)  # Field name made lowercase.
    serialno = models.IntegerField(db_column='serialNo', blank=True, null=True)  # Field name made lowercase.
    usertype = models.CharField(db_column='userType', max_length=50, blank=True, null=True)  # Field name made lowercase.
    currentverifymode = models.CharField(db_column='currentVerifyMode', max_length=50, blank=True, null=True)  # Field name made lowercase.
    currentevent = models.IntegerField(db_column='currentEvent', blank=True, null=True)  # Field name made lowercase.
    frontserialno = models.IntegerField(db_column='frontSerialNo', blank=True, null=True)  # Field name made lowercase.
    attendancestatus = models.CharField(db_column='attendanceStatus', max_length=50, blank=True, null=True)  # Field name made lowercase.
    label = models.CharField(max_length=255, blank=True, null=True)
    statusvalue = models.IntegerField(db_column='statusValue', blank=True, null=True)  # Field name made lowercase.
    mask = models.CharField(max_length=10, blank=True, null=True)
    picturesnumber = models.IntegerField(db_column='picturesNumber', blank=True, null=True)  # Field name made lowercase.
    purepwdverifyenable = models.IntegerField(db_column='purePwdVerifyEnable', blank=True, null=True)  # Field name made lowercase.
    facerect_height = models.FloatField(db_column='faceRect_height', blank=True, null=True)  # Field name made lowercase.
    facerect_width = models.FloatField(db_column='faceRect_width', blank=True, null=True)  # Field name made lowercase.
    facerect_x = models.FloatField(db_column='faceRect_x', blank=True, null=True)  # Field name made lowercase.
    facerect_y = models.FloatField(db_column='faceRect_y', blank=True, null=True)  # Field name made lowercase.
    image = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'bio_event' 
        
class EmpWeeklyOff(models.Model):
    employee_code = models.CharField(max_length=20)  # Removed FK
    from_date = models.DateField()
    to_date = models.DateField()
    week_off = models.CharField(max_length=20)    
    created_by_id = models.CharField(max_length=150, null=True, blank=True)  # Store username or user ID as string
    created_on = models.DateTimeField()
    updated_by_id = models.CharField(max_length=150, null=True, blank=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = 'emp_weekly_off'   
        
        


class CompanyHolidayMaster(models.Model):
    holiday_name = models.CharField(max_length=100, blank=True, null=True)
    holiday_date = models.DateField(blank=True, null=True)
    day_of_week = models.CharField(max_length=20, blank=True, null=True)
    year = models.CharField(max_length=45, blank=True, null=True)
    is_national_holiday = models.CharField(max_length=45, blank=True, null=True)
    is_optional = models.CharField(max_length=45, blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    created_by = models.IntegerField(blank=True, null=True)
    updated_by = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'company_holiday_master'

        
        
class Master(models.Model):
    company_code = models.CharField(max_length=45, blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    domain = models.CharField(max_length=45, blank=True, null=True)
    created_by = models.IntegerField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.IntegerField(blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'master'
        
from django.db import models
from django.utils.timezone import now
import datetime

class LocationTracking(models.Model):
    tracking_id = models.CharField(max_length=45, blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    date = models.DateTimeField(default=now)
    day = models.CharField(max_length=45, blank=True, null=True)
    longitude = models.CharField(max_length=100, blank=True, null=True)
    latitude = models.CharField(max_length=100, blank=True, null=True)
    location = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    area = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    imei_no = models.CharField(max_length=100, blank=True, null=True)
    mobile_no = models.CharField(max_length=20, blank=True, null=True)
    created_on = models.DateTimeField(auto_now_add=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(auto_now=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = 'location_tracking'


class EmpLeavesAllocation(models.Model):
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    leavecategory_id = models.IntegerField(blank=True, null=True)
    financialyear_id = models.IntegerField(blank=True, null=True)
    company_code = models.CharField(max_length=45, blank=True, null=True)
    total_leaves = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'emp_leaves_allocation'
        
 
class EmployeeBreakLog(models.Model):
    employee_code = models.CharField(max_length=20)
    break_in = models.DateTimeField(blank=True, null=True)
    break_out = models.DateTimeField(blank=True, null=True)
    day = models.CharField(max_length=10, blank=True, null=True)
    date = models.DateField()
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)
 
    class Meta:
        managed = False
        db_table = 'employee_break_log'
         
        
        
        
class LicenceCompanies(models.Model):
    company_id = models.CharField(max_length=50, blank=True, null=True)
    enrolled_date = models.DateField(blank=True, null=True)
    date_of_expiry = models.DateField(blank=True, null=True)
    renew_date = models.DateField(blank=True, null=True)
    createdby = models.CharField(max_length=100, blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    updatedby = models.CharField(max_length=100, blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    activation_key = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=255, blank=True, null=True)
    renewed_on = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'licence_companies'
        
class NewOrganisationSetup(models.Model):
    org_code = models.CharField(max_length=45, blank=True, null=True)
    company_name = models.CharField(max_length=45, blank=True, null=True)
    admin_code = models.CharField(max_length=45, blank=True, null=True)
    mobile_no = models.CharField(max_length=45, blank=True, null=True)
    company_shortname = models.CharField(max_length=45, blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    database_name = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'new_organisation_setup'
        
        
class Employeebiometric(models.Model):
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    biometricemp_id = models.IntegerField(blank=True, null=True)
    createdon = models.DateTimeField(blank=True, null=True)
    createdby = models.IntegerField(blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updatedby = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employeebiometric'


class LedgerMaster(models.Model):
    ledger_name = models.CharField(max_length=100)
    ledger_type = models.CharField(max_length=9)
    gst_applicable = models.IntegerField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ledger_master'


class Purchase(models.Model):
    purchase_date = models.DateField()
    reference_no = models.CharField(max_length=50, blank=True, null=True)
    supplier_name = models.CharField(max_length=255)
    item_name = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    taxable_value = models.DecimalField(max_digits=15, decimal_places=2)
    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    igst_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)
    remarks = models.TextField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'purchase'


class Sales(models.Model):
    sales_id = models.AutoField(primary_key=True)
    sales_date = models.DateField(blank=True, null=True)
    reference_no = models.CharField(max_length=50, blank=True, null=True)
    customer_code = models.CharField(max_length=50, blank=True, null=True)
    item_name = models.CharField(max_length=255, blank=True, null=True)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    taxable_value = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    igst_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    paid_amount = models.CharField(max_length=45, blank=True, null=True)
    pending_amount = models.CharField(max_length=45, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sales'


class Suppliers(models.Model):
    supplier_id = models.IntegerField(blank=True, null=True)
    supplier_name = models.CharField(max_length=100)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    gstin = models.CharField(max_length=15, blank=True, null=True)
    state = models.CharField(max_length=50, blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'suppliers'


class Transactions(models.Model):
    transaction_id = models.IntegerField(blank=True, null=True)
    transaction_type = models.CharField(max_length=50, blank=True, null=True)
    transaction_date = models.DateField(blank=True, null=True)
    customer_code = models.CharField(max_length=50, blank=True, null=True)
    supplier_id = models.IntegerField(blank=True, null=True)
    ledger_id = models.IntegerField(blank=True, null=True)
    invoice_no = models.CharField(max_length=50, blank=True, null=True)
    payment_mode = models.CharField(max_length=50, blank=True, null=True)
    taxable_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    gst_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)
    paid_amount = models.CharField(max_length=45, blank=True, null=True)
    pending_amount = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'transactions'




class EmployeePayhead(models.Model):
    employee_code = models.CharField(max_length=50, blank=True, null=True)
    payhead_name = models.CharField(max_length=100, blank=True, null=True)
    salary_type = models.CharField(max_length=50, blank=True, null=True)
    unit = models.CharField(max_length=100, blank=True, null=True)
    percentage = models.CharField(max_length=45, blank=True, null=True)
    appriasal_code = models.CharField(max_length=45, blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employee_payhead'
        
class EmployeeAppraisal(models.Model):
    appriasal_code = models.CharField(unique=True, max_length=45, blank=True, null=True)
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    appraisal_year = models.CharField(max_length=45, blank=True, null=True)
    appraisal_from = models.DateTimeField(blank=True, null=True)
    appraisal_to = models.DateTimeField(blank=True, null=True)
    createdon = models.DateTimeField()
    createdby = models.CharField(max_length=100)
    updatedon = models.DateTimeField()
    updatedby = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'employee_appraisal'
        

class EmployeeMonthlyReport(models.Model):
    employee_code = models.CharField(max_length=100)
    month = models.IntegerField()
    year = models.IntegerField()

    # Attendance
    approved_attendance = models.IntegerField(default=0)
    holidays_count = models.IntegerField(default=0)
    weekly_off_count = models.IntegerField(default=0)
    total_attended_days = models.IntegerField(default=0)

    # Leave Summary
    total_leaves = models.IntegerField(default=0)
    pending_leaves = models.IntegerField(default=0)
    approved_leaves = models.IntegerField(default=0)
    rejected_leaves = models.IntegerField(default=0)

    # Work Hours
    days_in_month = models.IntegerField(default=0)
    work_holidays = models.IntegerField(default=0)
    work_weekly_offs = models.IntegerField(default=0)
    total_working_days = models.IntegerField(default=0)
    daily_shift_hours = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    expected_hours = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    actual_hours = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    overtime_hours = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Late Marks
    late_marks_days = models.IntegerField(default=0)
    concession_days = models.IntegerField(default=0)
    deduction_rule = models.CharField(max_length=100, blank=True, null=True)
    deducted_days = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Salary
    appriasal_code = models.CharField(max_length=100, blank=True, null=True)
    monthly_standard_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    yearly_package = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    attended_based_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    monthly_deduction = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # JSON salary breakup
    salary_breakup = models.JSONField(blank=True, null=True)

    created_on = models.DateTimeField(auto_now_add=True)


    class Meta:
        managed = False
        db_table = 'employeemonthlyreport'
        unique_together = ('employee_code', 'month', 'year') 




class EmployeeSalaryDetailsMonthly(models.Model):
    employee_code = models.CharField(max_length=100, blank=True, null=True)
    month = models.IntegerField(blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    payheadmaster_id = models.IntegerField(blank=True, null=True)
    actual_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    per_day = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    expected_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    isadditionordeduction = models.IntegerField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employeesalarydetailsmonthly'



class PasswordResetOTP(models.Model):
    email = models.CharField(max_length=254)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField()
    expires_at = models.DateTimeField()
    attempts = models.PositiveSmallIntegerField()
    is_used = models.IntegerField()
    verified_at = models.DateTimeField(blank=True, null=True)
    verify_token = models.CharField(max_length=64, blank=True, null=True)
    token_expires_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'main_passwordresetotp'



class ExpensesReimburse(models.Model):
    sr_no = models.AutoField(primary_key=True)
    exp_reimcode = models.CharField(max_length=50, blank=True, null=True)
    employee_code = models.CharField(max_length=50, blank=True, null=True)
    exp_type = models.CharField(max_length=100, blank=True, null=True)
    reimburse_required = models.CharField(max_length=50, blank=True, null=True)
    amount = models.IntegerField(blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    approver = models.CharField(max_length=50, blank=True, null=True)
    claim_approved = models.CharField(max_length=50, blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=50, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'expenses_reimburse'


class ExpensesMaster(models.Model):
    expenses_master_id = models.IntegerField(unique=True, blank=True, null=True)
    expenses_name = models.TextField()

    class Meta:
        managed = False
        db_table = 'expenses_master'


class ExpensesBills(models.Model):
    expense_code = models.CharField(max_length=45, blank=True, null=True)
    bill = models.BinaryField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=45, blank=True, null=True)
    updatedon = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'expenses_bills'


class Notifications(models.Model):
    employee_code = models.CharField(max_length=45, blank=True, null=True)
    from_emp = models.CharField(max_length=45, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    notification_date = models.DateField(blank=True, null=True)
    created_on = models.DateTimeField(blank=True, null=True)
    created_by = models.CharField(max_length=45, blank=True, null=True)
    updated_on = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'notifications'