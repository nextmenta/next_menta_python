from django.urls import path
from . import views

app_name = "careers"

urlpatterns = [

    # Main Careers Page
    path("", views.careers_home, name="home"),

    # Job Listings
    path("jobs/", views.jobs_list, name="jobs"),
    path("jobs/<slug:job_slug>/", views.job_detail, name="job_detail"),  # dynamic job page
    path("jobs/<slug:job_slug>/apply/", views.job_apply, name="job_apply"),  # job application form

    # Career Paths
    path("career-paths/", views.career_paths, name="career_paths"),
    path("engineering-careers/", views.engineering_careers, name="engineering_careers"),
    path("design-careers/", views.design_careers, name="design_careers"),
    path("consulting-careers/", views.consulting_careers, name="consulting_careers"),

    # Internship & Early Careers
    path("internships/", views.internships, name="internships"),
    path("graduate-programs/", views.graduate_programs, name="graduate_programs"),
    path("student-opportunities/", views.student_opportunities, name="student_opportunities"),

    # Relocation & Global Hiring Support
    path("relocation/", views.relocation, name="relocation"),
    path("global-hiring/", views.global_hiring, name="global_hiring"),

    # Our Culture & Work-Life
    path("life-at-company/", views.life_at_company, name="life_at_company"),
    path("benefits/", views.benefits, name="benefits"),
    path("remote-work/", views.remote_work, name="remote_work"),
    path("hybrid-work/", views.hybrid_work, name="hybrid_work"),

    # How We Hire
    path("how-we-hire/", views.how_we_hire, name="how_we_hire"),
    path("interview-tips/", views.interview_tips, name="interview_tips"),
    path("application-process/", views.application_process, name="application_process"),

    # Employee Development
    path("learning-development/", views.learning_development, name="learning_development"),
    path("certification-programs/", views.certification_programs, name="certification_programs"),
    path("leadership-programs/", views.leadership_programs, name="leadership_programs"),

    # Employee Programs
    path("referral-program/", views.referral_program, name="referral_program"),
    path("volunteer-programs/", views.volunteer_programs, name="volunteer_programs"),

    # Hiring Events
    path("hiring-events/", views.hiring_events, name="hiring_events"),
    path("career-fairs/", views.career_fairs, name="career_fairs"),
    path("webinars/", views.career_webinars, name="career_webinars"),
]
