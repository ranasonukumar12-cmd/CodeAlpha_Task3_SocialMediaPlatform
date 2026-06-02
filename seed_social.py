import os
import django
import sys
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'social_project.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Post, Profile

posts_content = [
    "Just had the most amazing coffee this morning! Starting the day right ☕",
    "Working on a new project and feeling super motivated! 💪",
    "Beautiful sunset today 🌅 Nature never disappoints.",
    "Just finished reading an amazing book. Highly recommend it!",
    "Pizza night with the family! Best way to spend Friday evening 🍕",
    "New personal record at the gym today! 3 months of hard work paying off 🏋️",
    "Exploring the city today. Found some hidden gems 🗺️",
    "Cooking experiment: Made homemade pasta for the first time. Nailed it! 🍝",
    "Rainy day = perfect excuse to stay in and watch movies 🎬",
    "Grateful for good friends and good vibes. Life is beautiful ✨",
    "Just booked my vacation! Can't wait for the trip 🌍",
    "Monday motivation: Every expert was once a beginner. Keep going! 💡",
    "Coffee, code, and good music. Perfect combo for productivity ⌨️",
    "Sometimes the best therapy is a long drive with great music 🎵",
    "Finally organized my workspace. Feeling so much more productive now!",
    "Today's workout was brutal but worth every drop of sweat 🏃",
    "Tried a new restaurant downtown. 10/10 would recommend!",
    "Nothing beats a good home-cooked meal after a long day 🍲",
    "Weekend hiking trip was absolutely breathtaking 🏔️",
    "Proud of how far I've come. Keep pushing forward! 🚀",
]

usernames = ['alex_smith', 'sarah_jones', 'mike_dev', 'emma_design', 'john_travels',
             'lisa_fitness', 'david_chef', 'anna_photo', 'tom_music', 'kate_reads']

print("Creating fake users and posts...")
for i, username in enumerate(usernames):
    if not User.objects.filter(username=username).exists():
        user = User.objects.create_user(
            username=username,
            email=username + '@example.com',
            password='password123',
            first_name=username.split('_')[0].capitalize()
        )
        Profile.objects.get_or_create(user=user)
        # Create 2 posts per user
        for j in range(2):
            Post.objects.create(
                author=user,
                content=random.choice(posts_content)
            )
        print("Created user: " + username)

print("\nDone! " + str(len(usernames)) + " fake users created with posts!")
print("Login with any username, password: password123")
