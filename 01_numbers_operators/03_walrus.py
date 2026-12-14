salaries = [10_000, 20_000, 30_000, 40_000]

# A version
# salary_stat = {
#     "count": len(salaries),
#     "summa": sum(salaries),
#     "avg": sum(salaries) / len(salaries),
# }

# B version
# count_salaries = len(salaries)
# summa_salaries = sum(salaries)
# salary_stat = {
#     "count": count_salaries,
#     "summa": summa_salaries,
#     "avg": summa_salaries / count_salaries,
# }

# C version
salary_stat = {
    "count": (count_salaries := len(salaries)),
    "summa": (summa_salaries := sum(salaries)),
    "avg": summa_salaries / count_salaries,
}

print(salary_stat)
