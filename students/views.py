
from django.shortcuts import render
from .forms import StudentForm


def registration(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            student_data = form.cleaned_data

            return render(
                request,
                'students/results.html',
                {'student': student_data}
            )

    else:
        form = StudentForm()

    return render(
        request,
        'students/registration.html',
        {'form': form}
    )
