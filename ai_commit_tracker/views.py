from django.shortcuts import render


def index(request):
    return render(request, 'index.html')


def register(request):
    return render(request, 'register.html')


def git_instructions(request):
    return render(request, 'git_instructions.html')


def data(request):
    # Sample commit dataset
    commits = [
        {"author": "dkkundu",  "additions": 127, "deletions": 43,  "files": 5,  "day": "Mon"},
        {"author": "alice",    "additions": 84,  "deletions": 12,  "files": 3,  "day": "Tue"},
        {"author": "dkkundu",  "additions": 310, "deletions": 95,  "files": 11, "day": "Tue"},
        {"author": "bob",      "additions": 55,  "deletions": 30,  "files": 2,  "day": "Wed"},
        {"author": "alice",    "additions": 200, "deletions": 60,  "files": 7,  "day": "Wed"},
        {"author": "dkkundu",  "additions": 430, "deletions": 180, "files": 15, "day": "Thu"},
        {"author": "bob",      "additions": 90,  "deletions": 25,  "files": 4,  "day": "Fri"},
        {"author": "alice",    "additions": 145, "deletions": 55,  "files": 6,  "day": "Fri"},
        {"author": "dkkundu",  "additions": 220, "deletions": 70,  "files": 8,  "day": "Fri"},
    ]

    total_commits  = len(commits)
    total_additions = sum(c["additions"] for c in commits)
    total_deletions = sum(c["deletions"] for c in commits)
    total_files     = sum(c["files"]     for c in commits)
    net_lines       = total_additions - total_deletions

    # Per-author stats
    authors = {}
    for c in commits:
        a = c["author"]
        if a not in authors:
            authors[a] = {"commits": 0, "additions": 0, "deletions": 0, "files": 0}
        authors[a]["commits"]   += 1
        authors[a]["additions"] += c["additions"]
        authors[a]["deletions"] += c["deletions"]
        authors[a]["files"]     += c["files"]

    # Contribution % per author
    for a in authors:
        authors[a]["pct"] = round(authors[a]["commits"] / total_commits * 100)

    # Commits per day
    days_order = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    daily = {d: 0 for d in days_order}
    for c in commits:
        daily[c["day"]] += 1

    # Most active author
    top_author = max(authors, key=lambda a: authors[a]["commits"])

    ctx = {
        "tl_commit":   total_commits,
        "tl_add": total_additions,
        "tl_dlet": total_deletions,
        "tl_file":     total_files,
        "nt_ln":       net_lines,
        "aut":         authors,
        "day":           daily,
        "d_od":      days_order,
        "top_au":      top_author,
        "commit":         commits,
    }
    return render(request, 'data.html', ctx)
