from django.shortcuts import render


def home(request):
    """トップページを表示する。"""

    context = {
        "solved_count": 0,
        "total_count": 30,
        "solve_rate": 0,
        "unsolved_challenges": [
            {
                "id": "web-001",
                "title": "SQL Injection - Login Bypass",
                "category": "Web",
                "difficulty": "初級",
            },
            {
                "id": "web-002",
                "title": "SQL Injection - UNION Based",
                "category": "Web",
                "difficulty": "初級",
            },
            {
                "id": "linux-001",
                "title": "Linux Command Basics",
                "category": "Linux",
                "difficulty": "初級",
            },
        ],
    }

    return render(request, "dashboard/home.html", context)
