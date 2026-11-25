from datetime import date

from django.core.management.base import BaseCommand

from portfolio.models import (
    Achievement,
    BlogPost,
    Education,
    Experience,
    PersonalInfo,
    Project,
    Reference,
    Resource,
    Skill,
    Training,
    Video,
)


class Command(BaseCommand):
    help = "Create starter portfolio content for a Deep Learning Engineer profile."

    def handle(self, *args, **options):
        PersonalInfo.objects.get_or_create(
            full_name="Your Name",
            defaults={
                "headline": "Deep Learning Engineer building reliable computer vision and NLP systems.",
                "sidebar_tagline": "A learner, a builder, a deep learning engineer.",
                "location": "Your City",
                "email": "you@example.com",
                "summary": (
                    "I design, train, evaluate, and deploy machine learning systems with a focus on "
                    "measurable model quality, maintainable data pipelines, and production readiness."
                ),
                "career_objective": (
                    "My goal is to build useful AI systems that connect strong model performance with "
                    "clean software engineering, thoughtful evaluation, and real user needs."
                ),
                "github_url": "https://github.com/your-username",
                "linkedin_url": "https://www.linkedin.com/in/your-profile",
                "youtube_url": "https://www.youtube.com/",
                "is_active": True,
            },
        )

        for order, (name, category) in enumerate(
            [
                ("PyTorch", "dl"),
                ("TensorFlow", "dl"),
                ("Computer Vision", "dl"),
                ("Natural Language Processing", "dl"),
                ("Python", "software"),
                ("Django", "software"),
                ("Docker", "cloud"),
                ("MLflow", "cloud"),
                ("SQL", "data"),
                ("Pandas", "data"),
            ],
            start=1,
        ):
            Skill.objects.get_or_create(
                name=name,
                defaults={"category": category, "proficiency": 85, "order": order, "is_featured": order <= 6},
            )

        Project.objects.get_or_create(
            title="Vision Model Evaluation Platform",
            defaults={
                "subtitle": "Experiment tracking and error analysis for image classifiers.",
                "summary": "Built a Django-based review workflow for comparing model versions and inspecting failure cases.",
                "problem": "Model iteration was slowed by scattered metrics and manual image review.",
                "solution": "Centralized predictions, metrics, labels, and reviewer notes in one dashboard.",
                "impact": "Reduced review time and made model regressions easier to spot before release.",
                "tech_stack": "Python, Django, PyTorch, PostgreSQL, Docker",
                "is_featured": True,
                "order": 1,
            },
        )

        Achievement.objects.get_or_create(
            title="Machine Learning Specialization",
            defaults={
                "organization": "Coursera",
                "achievement_type": "certification",
                "description": "Completed applied coursework covering supervised learning, neural networks, and model evaluation.",
                "is_featured": True,
            },
        )

        Achievement.objects.get_or_create(
            title="Deep Learning Certificate",
            defaults={
                "organization": "Example Institute",
                "achievement_type": "certification",
                "description": "Credential covering neural networks, CNNs, sequence models, and practical evaluation.",
                "date": date(2025, 1, 15),
                "is_featured": True,
            },
        )

        Experience.objects.get_or_create(
            role="Machine Learning Engineer",
            company="Example Company",
            defaults={
                "start_date": date(2024, 1, 1),
                "is_current": True,
                "description": "Developed model training pipelines and APIs for applied ML products.",
                "highlights": "Improved model monitoring coverage\nAutomated evaluation reports\nCollaborated with product teams",
            },
        )

        Education.objects.get_or_create(
            institution="Example University",
            degree="B.S. Computer Science",
            defaults={"field_of_study": "Artificial Intelligence", "description": "Relevant work in ML, algorithms, and systems."},
        )

        Training.objects.get_or_create(
            title="On the Job Training in Applied AI",
            organization="Example AI Lab",
            defaults={
                "location": "Remote",
                "start_date": date(2025, 6, 1),
                "end_date": date(2025, 8, 30),
                "description": "Completed supervised training in model evaluation, data preparation, and deployment workflows.",
                "is_featured": True,
            },
        )

        BlogPost.objects.get_or_create(
            title="How I Evaluate Deep Learning Projects",
            defaults={
                "subtitle": "A practical note on metrics, datasets, and error analysis.",
                "author": "Your Name",
                "content": (
                    "When I evaluate a model, I start with the user problem, then inspect labels, metrics, "
                    "failure cases, latency, and deployment constraints. This keeps the work grounded in impact."
                ),
                "published_on": date(2026, 1, 1),
                "is_published": True,
            },
        )

        Resource.objects.get_or_create(
            title="Deep Learning Reading List",
            defaults={
                "resource_type": "book",
                "category": "Deep Learning",
                "description": "A curated list of books, papers, and articles for neural networks, NLP, and computer vision.",
                "status": "reading",
                "is_featured": True,
                "order": 1,
            },
        )

        Resource.objects.get_or_create(
            title="Machine Learning Tools",
            defaults={
                "resource_type": "tool",
                "category": "MLOps",
                "description": "Frequently used tools for experiments, tracking, packaging, and deployment.",
                "status": "implemented",
                "is_featured": True,
                "order": 2,
            },
        )

        Video.objects.get_or_create(
            title="Project Demo Video",
            defaults={
                "description": "Replace this with your YouTube talk, project walkthrough, or portfolio film.",
                "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                "published_on": date(2026, 1, 1),
                "is_featured": True,
            },
        )

        Reference.objects.get_or_create(
            name="Reference Name",
            defaults={
                "title": "Engineering Manager",
                "company": "Example Company",
                "relationship": "Former manager",
                "testimonial": "Reliable, thoughtful, and strong at turning ML experiments into working systems.",
                "is_public": True,
            },
        )

        self.stdout.write(self.style.SUCCESS("Starter portfolio content created."))
