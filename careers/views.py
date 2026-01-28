from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import (
    Job, JobCategory, JobLocation,
    Benefit, BenefitCategory,
    CareerPath, LearningProgram,
    HiringStage, EmployeeTestimonial,
    CareerEvent, CareerFAQ, CareerFAQCategory,
    DiversityInitiative, CultureValue, OfficePhoto,
    JobApplication
)

# ============================================
# MAIN CAREERS PAGE
# ============================================
def careers_home(request):
    """Main careers landing page"""
    context = {
        'page_title': 'Careers - NextMenta',
        'featured_jobs': Job.objects.filter(is_active=True, is_featured=True)[:6],
        'job_categories': JobCategory.objects.filter(is_active=True),
        'testimonials': EmployeeTestimonial.objects.filter(is_active=True, is_featured=True)[:3],
        'culture_values': CultureValue.objects.filter(is_active=True)[:4],
        'upcoming_events': CareerEvent.objects.filter(is_active=True)[:3],
    }
    return render(request, 'careers/careers_home.html', context)


# ============================================
# JOB LISTINGS
# ============================================
def jobs_list(request):
    """Job listings with filters"""
    jobs = Job.objects.filter(is_active=True)
    
    # Filters
    category_slug = request.GET.get('category')
    location_id = request.GET.get('location')
    employment_type = request.GET.get('type')
    experience_level = request.GET.get('level')
    
    if category_slug:
        jobs = jobs.filter(category__slug=category_slug)
    if location_id:
        jobs = jobs.filter(location_id=location_id)
    if employment_type:
        jobs = jobs.filter(employment_type=employment_type)
    if experience_level:
        jobs = jobs.filter(experience_level=experience_level)
    
    context = {
        'page_title': 'Job Openings - NextMenta',
        'jobs': jobs,
        'categories': JobCategory.objects.filter(is_active=True),
        'locations': JobLocation.objects.filter(is_active=True),
        'total_jobs': jobs.count(),
    }
    return render(request, 'careers/jobs_list.html', context)


def job_detail(request, job_slug):
    """Individual job detail page"""
    job = get_object_or_404(Job, slug=job_slug, is_active=True)
    
    # Increment view count
    job.views_count += 1
    job.save(update_fields=['views_count'])
    
    # Related jobs
    related_jobs = Job.objects.filter(
        category=job.category,
        is_active=True
    ).exclude(id=job.id)[:3]
    
    context = {
        'page_title': f'{job.title} - NextMenta Careers',
        'job': job,
        'related_jobs': related_jobs,
    }
    return render(request, 'careers/job_detail.html', context)


# ============================================
# CAREER PATHS
# ============================================
def career_paths(request):
    """All career paths"""
    context = {
        'page_title': 'Career Paths - NextMenta',
        'career_paths': CareerPath.objects.filter(is_active=True),
        'categories': JobCategory.objects.filter(is_active=True),
    }
    return render(request, 'careers/career_paths.html', context)


def engineering_careers(request):
    """Engineering career paths"""
    try:
        category = JobCategory.objects.get(slug='engineering')
        career_paths = CareerPath.objects.filter(category=category, is_active=True)
        jobs = Job.objects.filter(category=category, is_active=True)[:6]
    except JobCategory.DoesNotExist:
        category = None
        career_paths = []
        jobs = []
    
    context = {
        'page_title': 'Engineering Careers - NextMenta',
        'category': category,
        'career_paths': career_paths,
        'jobs': jobs,
    }
    return render(request, 'careers/engineering_careers.html', context)


def design_careers(request):
    """Design career paths"""
    try:
        category = JobCategory.objects.get(slug='design')
        career_paths = CareerPath.objects.filter(category=category, is_active=True)
        jobs = Job.objects.filter(category=category, is_active=True)[:6]
    except JobCategory.DoesNotExist:
        category = None
        career_paths = []
        jobs = []
    
    context = {
        'page_title': 'Design Careers - NextMenta',
        'category': category,
        'career_paths': career_paths,
        'jobs': jobs,
    }
    return render(request, 'careers/design_careers.html', context)


def consulting_careers(request):
    """Consulting career paths"""
    try:
        category = JobCategory.objects.get(slug='consulting')
        career_paths = CareerPath.objects.filter(category=category, is_active=True)
        jobs = Job.objects.filter(category=category, is_active=True)[:6]
    except JobCategory.DoesNotExist:
        category = None
        career_paths = []
        jobs = []
    
    context = {
        'page_title': 'Consulting Careers - NextMenta',
        'category': category,
        'career_paths': career_paths,
        'jobs': jobs,
    }
    return render(request, 'careers/consulting_careers.html', context)


# ============================================
# STUDENT PROGRAMS
# ============================================
def internships(request):
    """Internship opportunities"""
    context = {
        'page_title': 'Internships - NextMenta',
        'internships': Job.objects.filter(employment_type='internship', is_active=True),
        'programs': LearningProgram.objects.filter(program_type='onboarding', is_active=True),
    }
    return render(request, 'careers/internships.html', context)


def graduate_programs(request):
    """Graduate programs"""
    context = {
        'page_title': 'Graduate Programs - NextMenta',
        'graduate_jobs': Job.objects.filter(employment_type='graduate', is_active=True),
        'programs': LearningProgram.objects.filter(is_active=True),
    }
    return render(request, 'careers/graduate_programs.html', context)


def student_opportunities(request):
    """All student opportunities"""
    context = {
        'page_title': 'Student Opportunities - NextMenta',
        'internships': Job.objects.filter(employment_type='internship', is_active=True),
        'graduate_programs': Job.objects.filter(employment_type='graduate', is_active=True),
        'events': CareerEvent.objects.filter(is_active=True, event_type__in=['career_fair', 'info_session'])[:5],
    }
    return render(request, 'careers/student_opportunities.html', context)


# ============================================
# WORK OPTIONS
# ============================================
def relocation(request):
    """Relocation support"""
    context = {
        'page_title': 'Relocation Support - NextMenta',
        'international_locations': JobLocation.objects.filter(is_active=True).exclude(is_remote=True),
    }
    return render(request, 'careers/relocation.html', context)


def global_hiring(request):
    """Global hiring information"""
    context = {
        'page_title': 'Global Hiring - NextMenta',
        'locations': JobLocation.objects.filter(is_active=True),
        'remote_jobs': Job.objects.filter(location__is_remote=True, is_active=True)[:6],
    }
    return render(request, 'careers/global_hiring.html', context)


def life_at_company(request):
    """Life at company"""
    context = {
        'page_title': 'Life at NextMenta',
        'culture_values': CultureValue.objects.filter(is_active=True),
        'testimonials': EmployeeTestimonial.objects.filter(is_active=True)[:6],
        'office_photos': OfficePhoto.objects.filter(is_active=True)[:12],
        'diversity_initiatives': DiversityInitiative.objects.filter(is_active=True),
    }
    return render(request, 'careers/life_at_company.html', context)


def benefits(request):
    """Employee benefits"""
    context = {
        'page_title': 'Benefits & Perks - NextMenta',
        'benefit_categories': BenefitCategory.objects.all(),
        'benefits_by_category': {
            category: category.benefits.filter(is_active=True)
            for category in BenefitCategory.objects.all()
        },
    }
    return render(request, 'careers/benefits.html', context)


def remote_work(request):
    """Remote work opportunities"""
    context = {
        'page_title': 'Remote Work - NextMenta',
        'remote_jobs': Job.objects.filter(location__is_remote=True, is_active=True),
    }
    return render(request, 'careers/remote_work.html', context)


def hybrid_work(request):
    """Hybrid work model"""
    context = {
        'page_title': 'Hybrid Work - NextMenta',
        'hybrid_locations': JobLocation.objects.filter(is_active=True).exclude(is_remote=True),
    }
    return render(request, 'careers/hybrid_work.html', context)


# ============================================
# HIRING PROCESS
# ============================================
def how_we_hire(request):
    """Hiring process overview"""
    context = {
        'page_title': 'How We Hire - NextMenta',
        'hiring_stages': HiringStage.objects.filter(is_active=True),
        'faqs': CareerFAQ.objects.filter(is_active=True, category__slug='hiring-process')[:5],
    }
    return render(request, 'careers/how_we_hire.html', context)


def interview_tips(request):
    """Interview tips and preparation"""
    context = {
        'page_title': 'Interview Tips - NextMenta',
        'faqs': CareerFAQ.objects.filter(is_active=True, category__slug='interview')[:10],
    }
    return render(request, 'careers/interview_tips.html', context)


def application_process(request):
    """Application process"""
    context = {
        'page_title': 'Application Process - NextMenta',
        'hiring_stages': HiringStage.objects.filter(is_active=True),
        'faqs': CareerFAQ.objects.filter(is_active=True, category__slug='application')[:10],
    }
    return render(request, 'careers/application_process.html', context)


# ============================================
# DEVELOPMENT
# ============================================
def learning_development(request):
    """Learning and development programs"""
    context = {
        'page_title': 'Learning & Development - NextMenta',
        'programs': LearningProgram.objects.filter(is_active=True),
        'technical_programs': LearningProgram.objects.filter(program_type='technical', is_active=True),
        'leadership_programs': LearningProgram.objects.filter(program_type='leadership', is_active=True),
    }
    return render(request, 'careers/learning_development.html', context)


def certification_programs(request):
    """Certification programs"""
    context = {
        'page_title': 'Certification Programs - NextMenta',
        'programs': LearningProgram.objects.filter(program_type='certification', is_active=True),
    }
    return render(request, 'careers/certification_programs.html', context)


def leadership_programs(request):
    """Leadership development programs"""
    context = {
        'page_title': 'Leadership Programs - NextMenta',
        'programs': LearningProgram.objects.filter(program_type='leadership', is_active=True),
    }
    return render(request, 'careers/leadership_programs.html', context)


# ============================================
# COMMUNITY
# ============================================
def referral_program(request):
    """Employee referral program"""
    context = {
        'page_title': 'Referral Program - NextMenta',
        'faqs': CareerFAQ.objects.filter(is_active=True, category__slug='referral')[:10],
    }
    return render(request, 'careers/referral_program.html', context)


def volunteer_programs(request):
    """Volunteer and community programs"""
    context = {
        'page_title': 'Volunteer Programs - NextMenta',
        'diversity_initiatives': DiversityInitiative.objects.filter(is_active=True),
    }
    return render(request, 'careers/volunteer_programs.html', context)


# ============================================
# EVENTS
# ============================================
def hiring_events(request):
    """All hiring events"""
    context = {
        'page_title': 'Hiring Events - NextMenta',
        'events': CareerEvent.objects.filter(is_active=True),
        'upcoming_events': CareerEvent.objects.filter(is_active=True)[:10],
    }
    return render(request, 'careers/hiring_events.html', context)


def career_fairs(request):
    """Career fairs"""
    context = {
        'page_title': 'Career Fairs - NextMenta',
        'events': CareerEvent.objects.filter(event_type='career_fair', is_active=True),
    }
    return render(request, 'careers/career_fairs.html', context)


def career_webinars(request):
    """Career webinars"""
    context = {
        'page_title': 'Career Webinars - NextMenta',
        'events': CareerEvent.objects.filter(event_type='webinar', is_active=True),
    }
    return render(request, 'careers/career_webinars.html', context)


# ============================================
# JOB APPLICATION
# ============================================
def job_apply(request, job_slug):
    """Job application form"""
    job = get_object_or_404(Job, slug=job_slug, is_active=True)
    
    if request.method == 'POST':
        # Create application from form data
        application = JobApplication(
            job=job,
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            current_company=request.POST.get('current_company', ''),
            current_position=request.POST.get('current_position', ''),
            years_of_experience=int(request.POST.get('years_of_experience', 0)),
            cover_letter=request.POST.get('cover_letter', ''),
            portfolio_url=request.POST.get('portfolio_url', ''),
            linkedin_url=request.POST.get('linkedin_url', ''),
            how_did_you_hear=request.POST.get('how_did_you_hear', ''),
            salary_expectation=request.POST.get('salary_expectation', ''),
        )
        
        # Handle resume upload
        if 'resume' in request.FILES:
            application.resume = request.FILES['resume']
        
        application.save()
        
        messages.success(request, 'Your application has been submitted successfully! We will review it and get back to you soon.')
        return redirect('careers:job_detail', job_slug=job.slug)
    
    context = {
        'page_title': f'Apply for {job.title} - NextMenta',
        'job': job,
    }
    return render(request, 'careers/job_apply.html', context)
