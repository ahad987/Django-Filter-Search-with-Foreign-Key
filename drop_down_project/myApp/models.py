from django.db import models

class DeartmentModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
    
class StudentModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    age = models.PositiveIntegerField(null=True)
    department = models.ForeignKey(DeartmentModel, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='media/std_img', null=True)

    class Meta:
        ordering = ['department']

    def __str__(self):
        return f"{self.name} == {self.age} == {self.department} == {self.photo}"
    
class DesignationModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
    
class SubjectModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class TeacherModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    department = models.ForeignKey(DeartmentModel, on_delete=models.CASCADE)
    subject = models.ForeignKey(SubjectModel, on_delete=models.CASCADE)
    designation = models.ForeignKey(DesignationModel, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='media/tech_img', null=True)

    class Meta:
        ordering = ['designation']

    def __str__(self):
        return f"{self.name} == {self.department} == {self.designation} == {self.subject} == {self.photo}"
    