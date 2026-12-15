#! /usr/bin/env python

# Load problem set
with open("data/2019/day-4.txt", "r") as f_input:
    pwd_min, pwd_max = map(int, f_input.readline().strip().split("-")[:2])

s_candidates = []
for candidate in range(pwd_min, pwd_max + 1):
    s_candidate = str(candidate)
    if not any([i == j for i, j in zip(s_candidate[:-1], s_candidate[1:])]):
        continue
    if not all([i <= j for i, j in zip(s_candidate[:-1], s_candidate[1:])]):
        continue
    s_candidates.append(s_candidate)
print("Part01: {}".format(len(s_candidates)))

s_candidates = ["112233", '123444', '111122']
for s_candidate in s_candidates:
    print(s_candidate)

