ds_students = ["abin","hari","revin","helvin","sreerag"]
da_students = ["kishore","jiny","hari","jhon","revin"]

ds_students_set = set(ds_students)
da_students_set = set(da_students)

intersection_set = ds_students_set.intersection(da_students_set)
print("Common students:",intersection_set)