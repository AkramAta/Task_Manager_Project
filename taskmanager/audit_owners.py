from django.contrib.auth.models import User
print("All users in DB:")
users = User.objects.all()
for u in users:
    print("  id=" + str(u.id) + ", username=" + u.username + ", superuser=" + str(u.is_superuser))
print("Total: " + str(users.count()) + " user(s)")
