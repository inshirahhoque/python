# student app access manager 
#   permission values stored as binary bits (given)
camera = 2        # 0001
microphone = 3    # 0010
storage = 5       # 0100 

# app lists (given)
approved_apps = ["coding app", "math app", "reading app", "science app"]
restricted_apps = ["gaming app", "shopping app", "social media app"]

# get the requested app
requested_app = input("enter that app you would like to access: ") 

print("\n--- identify operator check---")
student_age = 13    # (given)

print("\n--- membership operator check ---")
# TODO 3a: use "in": if requested_app is in approved apps, print: <app> is an approved student app. 
if requested_app in approved_apps:
    print(f"{requested_app} is an approved student app.")

print("\n--- app permisssion settings ---") 
students_permissions = 0 

print("permissions bits:", bin(students_permissions)) 

print("\n--- bit shift demonstration ---") 
print("camera bit:", bin(camera)) 
print("storage bit:", bin(storage)) 

print("\n--- final access result ---")



