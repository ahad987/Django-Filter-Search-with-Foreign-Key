from django.contrib import admin
from myApp.models import *

admin.site.register(
    [DeartmentModel, DesignationModel, SubjectModel, StudentModel, TeacherModel]
)