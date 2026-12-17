from django import forms

from students.models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "roll_number",
            "student_name",
            "age",
            "gender",
            "department",
            "email",
            "phone",
            "marks",
        ]
        labels = {
            "roll_number": "Roll number",
            "student_name": "Student name",
            "age": "Age",
            "gender": "Gender",
            "department": "Department",
            "email": "Email address",
            "phone": "Phone number",
            "marks": "Marks",
        }
        widgets = {
            "roll_number": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "e.g. STU-001"}
            ),
            "student_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter full name"}
            ),
            "age": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "Enter age", "min": 0}
            ),
            "gender": forms.Select(attrs={"class": "form-select"}),
            "department": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter department"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "name@example.com"}
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter phone number"}
            ),
            "marks": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter marks (0-100)",
                    "min": 0,
                    "max": 100,
                    "step": "0.01",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["gender"].choices = [
            ("", "Select gender"),
            *Student.Gender.choices,
        ]
