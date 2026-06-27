from django.db import migrations


def create_admin_user(apps, schema_editor):
    User = apps.get_model("auth", "User")
    if not User.objects.filter(username="admin").exists():
        User.objects.create_superuser("admin", "admin@example.com", "elvis2026")


class Migration(migrations.Migration):
    dependencies = [
        ("kovi_app", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_admin_user, migrations.RunPython.noop),
    ]
