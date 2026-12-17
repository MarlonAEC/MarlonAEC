"""Build dist/stats.svg from the GitHub contribution calendar (public + private counts)."""
import datetime as dt
import json
import os
import urllib.request

USER = os.environ.get("GH_USER", "MarlonAEC")
TOKEN = os.environ["GITHUB_TOKEN"]


def gql(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(body["errors"])
    return body["data"]


CAL = """query($u:String!,$from:DateTime!,$to:DateTime!){user(login:$u){createdAt
contributionsCollection(from:$from,to:$to){totalPullRequestContributions
contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""

now = dt.datetime.now(dt.timezone.utc)
year_ago = now - dt.timedelta(days=365)
last = gql(CAL, u=USER, **{"from": year_ago.isoformat(), "to": now.isoformat()})["user"]
created = dt.datetime.fromisoformat(last["createdAt"].replace("Z", "+00:00"))
coll = last["contributionsCollection"]
last_year = coll["contributionCalendar"]["totalContributions"]
prs_year = coll["totalPullRequestContributions"]

# All-time total and all daily counts, one calendar year at a time.
all_time, days = 0, {}
start = created.replace(hour=0, minute=0, second=0, microsecond=0)
while start < now:
    end = min(start + dt.timedelta(days=365) - dt.timedelta(seconds=1), now)
    c = gql(CAL, u=USER, **{"from": start.isoformat(), "to": end.isoformat()})["user"]["contributionsCollection"]
    all_time += c["contributionCalendar"]["totalContributions"]
    for w in c["contributionCalendar"]["weeks"]:
        for d in w["contributionDays"]:
            days[d["date"]] = d["contributionCount"]
    start = end + dt.timedelta(seconds=1)

ordered = sorted(days)
longest = run = 0
for d in ordered:
    run = run + 1 if days[d] else 0
    longest = max(longest, run)
current = 0
for i, d in enumerate(reversed(ordered)):
    if days[d]:
        current += 1
    elif i == 0:
        continue  # today may not have activity yet
    else:
        break
cutoff = (now - dt.timedelta(days=365)).date().isoformat()
active_days = sum(1 for d in ordered if d > cutoff and days[d])

stats = [
    ("Contributions, last 12 months", f"{last_year:,}"),
    ("Contributions, all time", f"{all_time:,}"),
    ("Days active, last 12 months", f"{active_days} of 365"),
    ("Current streak", f"{current} days"),
    ("Longest streak", f"{longest} days"),
    ("On GitHub since", f"{created:%B %Y}"),
]

W, H = 495, 60 + 26 * len(stats) + 22
rows = "".join(
    f'<text x="25" y="{70 + i * 26}" class="l">{label}</text>'
    f'<text x="470" y="{70 + i * 26}" class="v" text-anchor="end">{value}</text>'
    for i, (label, value) in enumerate(stats)
)
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub activity including private work">
<style>.t{{font:600 18px 'Segoe UI',Ubuntu,Sans-Serif;fill:#0891b2}}.l{{font:400 14px 'Segoe UI',Ubuntu,Sans-Serif;fill:#e7e5e4}}.v{{font:700 14px 'Segoe UI',Ubuntu,Sans-Serif;fill:#ffffff}}.n{{font:400 11px 'Segoe UI',Ubuntu,Sans-Serif;fill:#a8a29e}}</style>
<rect width="{W}" height="{H}" rx="6" fill="#1c1917"/>
<text x="25" y="36" class="t">GitHub activity (public and private)</text>
{rows}
<text x="25" y="{H - 12}" class="n">Most of my work is in private company and client repositories. Updated {now:%Y-%m-%d}.</text>
</svg>"""
os.makedirs("dist", exist_ok=True)
with open("dist/stats.svg", "w") as f:
    f.write(svg)
print(json.dumps(dict(stats)))
