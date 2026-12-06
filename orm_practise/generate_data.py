
import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "orm_practise.settings"
)

django.setup()

from faker import Faker
from student.models import Student, Teacher

fake = Faker()

# Generate 50 Students
students = []

for i in range(50):
    students.append(
        Student(
            name=fake.name()[:45],
            email=f"student{i}_{fake.unique.email()}",
            age=fake.random_int(min=18, max=25),
            gender=fake.random_element(elements=["M", "F", "O"]),
            phone=fake.numerify("9#########"),
            is_active=fake.boolean(),
            date_of_birth=fake.date_of_birth(
                minimum_age=18,
                maximum_age=25
            )
        )
    )

Student.objects.bulk_create(students)


# Generate 50 Teachers
teachers = []

for i in range(50):
    teachers.append(
        Teacher(
            name=fake.name()[:70],
            empnum=1000 + i,
            city=fake.city()[:70],
            salary=fake.random_int(min=25000, max=100000),
            join_date=fake.date_between(
                start_date="-10y",
                end_date="today"
            )
        )
    )

Teacher.objects.bulk_create(teachers)

print("50 Students and 50 Teachers created successfully!")
