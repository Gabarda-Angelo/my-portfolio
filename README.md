# Django Portfolio

A content-managed personal portfolio for a Deep Learning Engineer profile. The public site presents your portfolio, blog posts, resources, videos, CV, certificates, training, contact form, profile, skills, projects, achievements, experience, education, and references. The private dashboard lets you log in and create, read, update, and delete content without editing source code.

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_portfolio
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the portfolio and `http://127.0.0.1:8000/dashboard/` for the content dashboard.

## Content Areas

- Personal information and headline
- Multiple About page sections with text, images, and links
- Skills grouped by category
- Deep learning and software projects
- Achievements, awards, certifications, and publications
- Blog posts and learning notes
- Reusable Content Media for multiple images/videos on posts and pages
- Resources, books, papers, tools, datasets, and useful links
- YouTube videos and project films
- CV/resume download and structured resume sections
- Contact form messages saved to the dashboard
- On the job training
- Experience and education
- References and testimonials

## Notes

This workspace does not currently expose Python on PATH, so the project files were created directly. After installing Python locally, run the setup commands above to initialize the database.
