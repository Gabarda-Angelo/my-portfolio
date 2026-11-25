from django.db import migrations, models
from django.db.migrations.exceptions import IrreversibleError


def copy_certificates_to_achievements(apps, schema_editor):
    Certificate = apps.get_model("portfolio", "Certificate")
    Achievement = apps.get_model("portfolio", "Achievement")
    ContentMedia = apps.get_model("portfolio", "ContentMedia")
    database = schema_editor.connection.alias

    for certificate in Certificate.objects.using(database).all().iterator():
        achievement = Achievement.objects.using(database).create(
            title=certificate.title,
            organization=certificate.issuer,
            achievement_type="certification",
            description=certificate.description,
            date=certificate.issued_on,
            credential_url=certificate.credential_url,
            certificate_file=certificate.certificate_file.name,
            image=certificate.image.name,
            is_featured=certificate.is_featured,
            created_at=certificate.created_at,
            updated_at=certificate.updated_at,
        )
        ContentMedia.objects.using(database).filter(certificate_id=certificate.pk).update(
            achievement_id=achievement.pk
        )


def irreversible_reverse(apps, schema_editor):
    raise IrreversibleError(
        "Certificate records were consolidated into Achievements."
    )


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0005_project_repo_url_length"),
    ]

    operations = [
        migrations.AddField(
            model_name="achievement",
            name="certificate_file",
            field=models.FileField(blank=True, upload_to="certificates/"),
        ),
        migrations.AddField(
            model_name="achievement",
            name="image",
            field=models.ImageField(blank=True, upload_to="certificates/"),
        ),
        migrations.RunPython(copy_certificates_to_achievements, irreversible_reverse),
        migrations.RemoveField(
            model_name="contentmedia",
            name="certificate",
        ),
        migrations.DeleteModel(
            name="Certificate",
        ),
    ]
