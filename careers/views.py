from django.shortcuts import render

# Main Careers Page
def careers_home(request):
    return render(request, 'careers/careers_home.html')

# Job Listings
def jobs_list(request):
    return render(request, 'careers/jobs_list.html')

def job_detail(request, job_id):
    context = {'job_id': job_id}
    return render(request, 'careers/job_detail.html', context)

# Career Paths
def career_paths(request):
    return render(request, 'careers/career_paths.html')

def engineering_careers(request):
    return render(request, 'careers/engineering_careers.html')

def design_careers(request):
    return render(request, 'careers/design_careers.html')

def consulting_careers(request):
    return render(request, 'careers/consulting_careers.html')

# Student Programs
def internships(request):
    return render(request, 'careers/internships.html')

def graduate_programs(request):
    return render(request, 'careers/graduate_programs.html')

def student_opportunities(request):
    return render(request, 'careers/student_opportunities.html')

# Work Options
def relocation(request):
    return render(request, 'careers/relocation.html')

def global_hiring(request):
    return render(request, 'careers/global_hiring.html')

def life_at_company(request):
    return render(request, 'careers/life_at_company.html')

def benefits(request):
    return render(request, 'careers/benefits.html')

def remote_work(request):
    return render(request, 'careers/remote_work.html')

def hybrid_work(request):
    return render(request, 'careers/hybrid_work.html')

# Hiring Process
def how_we_hire(request):
    return render(request, 'careers/how_we_hire.html')

def interview_tips(request):
    return render(request, 'careers/interview_tips.html')

def application_process(request):
    return render(request, 'careers/application_process.html')

# Development
def learning_development(request):
    return render(request, 'careers/learning_development.html')

def certification_programs(request):
    return render(request, 'careers/certification_programs.html')

def leadership_programs(request):
    return render(request, 'careers/leadership_programs.html')

# Community
def referral_program(request):
    return render(request, 'careers/referral_program.html')

def volunteer_programs(request):
    return render(request, 'careers/volunteer_programs.html')

# Events
def hiring_events(request):
    return render(request, 'careers/hiring_events.html')

def career_fairs(request):
    return render(request, 'careers/career_fairs.html')

def career_webinars(request):
    return render(request, 'careers/career_webinars.html')
