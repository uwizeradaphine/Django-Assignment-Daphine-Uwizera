from django.shortcuts import render

# Create your views here.
def index_view(request):

    students_list = [
        {
            'No': 1,
            'id': 101,  
            'Name': 'Daphine',
            'course': 'Certificate in software engineering with Python',
            'year_of_study': 2022, 
            'tagline': 'Aspiring Django Developer',
        },

        {
            'No': 2,
            'id': 400,  
            'Name': 'Pretty',
            'course': 'Certificate in software engineering with Javascript',
            'year_of_study': 2010, 
            'tagline': 'Aspiring Data Scientist',
        }
    ]
    
    context = {
        'students': students_list,
    }
    return render(request, 'index.html', context)

def education_view(request):
    students_list = [
        {
            'No': 1,
            'id': 201, 
            'Name': 'Recheal',
            'school': 'Refactory Academy',
            'year_of_graduation': 2026,
        },

        {
            'No': 2,
            'id': 301, 
            'Name': 'Samson',
            'school': 'Women in technology',
            'year_of_graduation': 2017,
        }
    ]
    
    context = {
        'students': students_list,
    }
    return render(request, 'education.html', context)