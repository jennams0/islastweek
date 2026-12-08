import requests
import pandas
import bs4
from urllib.parse import urljoin
from team import Team

url = "https://www.scrapethissite.com/pages/forms/"

teams = []

while url:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = bs4.BeautifulSoup(response.text, "html.parser")

    team_cards = soup.select("tr.team")

    for team in team_cards:
        name_cell = team.select_one("td.name")
        name = name_cell.get_text(strip=True)

        year_cell = team.select_one("td.year")
        year = year_cell.get_text(strip=True)

        wins_cell = team.select_one("td.wins")
        wins = wins_cell.get_text(strip=True)

        losses_cell = team.select_one("td.losses")
        losses = losses_cell.get_text(strip=True)

        otlosses_cell = team.select_one("td.ot-losses")
        otlosses = otlosses_cell.get_text(strip=True)

        winpercent_cell = team.select_one("td.pct")
        winpercent = winpercent_cell.get_text(strip=True)

        goalsfor_cell = team.select_one("td.gf")
        goalsfor = goalsfor_cell.get_text(strip=True)

        goalsagainst_cell = team.select_one("td.ga")
        goalsagainst = goalsagainst_cell.get_text(strip=True)

        team_obj = Team(
            name=name,
            year=year,
            wins=wins,
            losses=losses,
            otlosses=otlosses,
            winpercent=winpercent,
            goalsfor=goalsfor,
            goalsagainst=goalsagainst
        )

        teams.append(team_obj)

    next_link = soup.select_one('a[aria-label="Next"]')
    url = urljoin(url, next_link["href"]) if next_link else None

pandas.DataFrame([team.to_dict() for team in teams]).to_csv(
    "hockey_team_statistics.csv",
    index=False
)

print("Summary: ")
print(f"Total records scraped: {len(teams)}")
print(f"Number of team-seasons with a winning record: {sum(1 for team in teams if team.winningrecord())}")
print(f"Team-Season with the most wins: {max(teams, key=lambda team: int(team.wins)).name} {max(teams, key=lambda team: int(team.wins)).year} ({max(teams, key=lambda team: int(team.wins)).wins} wins)")
print(f"Team-Season with the highest win percentage: {max(teams, key=lambda team: float(team.winpercent)).name} {max(teams, key=lambda team: float(team.winpercent)).year} ({max(teams, key=lambda team: float(team.winpercent)).winpercent} win percentage)")
best_team = max(teams, key=lambda team: team.goaldifferential())
print(f"Greatest goal differential: {best_team.name} {best_team.year} ({best_team.goaldifferential()} goals)")