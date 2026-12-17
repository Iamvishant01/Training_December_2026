def create_profile(username, **other_details):
    profile = {"username": username}
    profile.update(other_details)
    return profile


user_profile = create_profile(
    "rahul",
    age=21,
    city="Pune",
    course="Python"
)

print(user_profile)