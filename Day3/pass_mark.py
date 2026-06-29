theory_pass_mark = 50
practical_pass_mark = 60

avail_theory_mark = int(input("Enter the available theory mark...:"))
avail_practcal_mark = int(input("Enter the practical mark ...:"))

print(avail_theory_mark>=theory_pass_mark and avail_practcal_mark>=practical_pass_mark)