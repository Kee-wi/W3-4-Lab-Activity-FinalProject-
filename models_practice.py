
class StudentPortfolio:
    def __init__(self, student_name, course, skills, projects):
        self.student_name = student_name
        self.course = course
        self.skills = skills
        self.projects = projects

    def portfolio_summary(self):
        return f"{self.student_name} has {len(self.skills)} skills and {len(self.projects)} projects."

    def is_complete(self):
        # Business rule: At least one skill and one project are required.
        return len(self.skills) >= 1 and len(self.projects) >= 1

    def __str__(self):
        return f"Student: {self.student_name} | Course: {self.course}"

    def to_dict(self):
        return {
            "student_name": self.student_name,
            "course": self.course,
            "skills": self.skills,
            "projects": self.projects
        }


# Create three StudentPortfolio objects
portfolios = [
    StudentPortfolio(
        "Alex",
        "BSIT",
        ["Python", "HTML", "CSS"],
        ["CareerLaunch", "Portfolio Website"]
    ),
    StudentPortfolio(
        "Jamie",
        "BSIT",
        ["Java", "SQL"],
        ["Student Management System"]
    ),
    StudentPortfolio(
        "Taylor",
        "BSIT",
        ["Python"],
        []
    )
]

# Display portfolio information
print("===== CAREERLAUNCH STUDENT PORTFOLIOS =====")

for portfolio in portfolios:
    print(f"\n{portfolio}")
    print(f"Summary: {portfolio.portfolio_summary()}")
    print(f"Dictionary: {portfolio.to_dict()}")


# Test the business rule
print("\n===== BUSINESS RULE TESTING =====")

valid_portfolio = portfolios[0]
invalid_portfolio = portfolios[2]

print(f"Valid portfolio: {valid_portfolio.is_complete()}")
print(f"Invalid portfolio: {invalid_portfolio.is_complete()}")


# CHALLENGE TASK 2: SEARCH AND FILTER

def filter_complete_portfolios(portfolios):
    return [portfolio for portfolio in portfolios if portfolio.is_complete()]


print("\n===== CHALLENGE TASK: COMPLETE PORTFOLIOS =====")

complete_portfolios = filter_complete_portfolios(portfolios)

for portfolio in complete_portfolios:
    print(f"Filtered Result: {portfolio}")
