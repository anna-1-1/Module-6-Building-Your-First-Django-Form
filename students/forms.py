
from django import forms


class StudentForm(forms.Form):

    MAJOR_CHOICES = [
        ('Computer Science', 'Computer Science'),
        ('Software Development', 'Software Development'),
        ('Business', 'Business'),
        ('Nursing', 'Nursing'),
        ('Engineering', 'Engineering'),
        ('Other', 'Other'),
    ]

    STANDING_CHOICES = [
        ('Freshman', 'Freshman'),
        ('Sophomore', 'Sophomore'),
        ('Junior', 'Junior'),
        ('Senior', 'Senior'),
    ]

    LANGUAGE_CHOICES = [
        ('Python', 'Python'),
        ('Java', 'Java'),
        ('JavaScript', 'JavaScript'),
        ('C++', 'C++'),
        ('C#', 'C#'),
        ('SQL', 'SQL'),
    ]

    student_name = forms.CharField(
        label='Student Name',
        max_length=100,
        required=True,
        error_messages={
            'required': 'Student Name cannot be blank.'
        }
    )

    student_id = forms.CharField(
        label='Student ID',
        max_length=20,
        required=True,
        error_messages={
            'required': 'Student ID cannot be blank.'
        }
    )

    major = forms.ChoiceField(
        label='Major',
        choices=MAJOR_CHOICES
    )

    class_standing = forms.ChoiceField(
        label='Class Standing',
        choices=STANDING_CHOICES,
        widget=forms.RadioSelect
    )

    programming_languages = forms.MultipleChoiceField(
        label='Programming Languages Known',
        choices=LANGUAGE_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    graduation_year = forms.IntegerField(
        label='Expected Graduation Year',
        min_value=2026,
        max_value=2100
    )

    comments = forms.CharField(
        label='Comments',
        widget=forms.Textarea(attrs={'rows': 4}),
        required=False
    )
