"""Readable local dashboard and JSON report export for fictional incidents."""

import json
from html import escape
from pathlib import Path
from typing import Any


def render_dashboard(incidents: list[dict[str, Any]]) -> str:
    """Create a compact text dashboard suitable for a local terminal."""
    lines = ["School CyberWatch - Local Incident Dashboard", "=" * 47]
    if not incidents:
        lines.append("No incidents were found in the fictional local data.")
        return "\n".join(lines)

    for incident in incidents:
        lines.extend(
            [
                f"{incident['id']} | {incident['risk_level']} risk "
                f"({incident['risk_score']}/100)",
                f"Source: {incident['source']}",
                "Why: " + "; ".join(incident["risk_explanation"]),
                "Timeline:",
            ]
        )
        lines.extend(
            f"  - {entry['timestamp']}: {entry['description']}"
            for entry in incident["timeline"]
        )
        lines.append("-" * 47)
    return "\n".join(lines)


def export_report(incidents: list[dict[str, Any]], report_path: Path) -> None:
    """Write the current fictional incidents as an easy-to-read JSON report."""
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "title": "School CyberWatch Local Incident Report",
        "scope": "Fictional local sample data only",
        "incident_count": len(incidents),
        "incidents": incidents,
    }
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def export_html_dashboard(incidents: list[dict[str, Any]], dashboard_path: Path) -> None:
    """Write a local, dependency-free HTML view of fictional incidents."""
    dashboard_path.parent.mkdir(parents=True, exist_ok=True)
    cards: list[str] = []
    for incident in incidents:
        timeline = "".join(
            "<li><strong>{timestamp}</strong> — {description}</li>".format(
                timestamp=escape(str(entry["timestamp"])),
                description=escape(str(entry["description"])),
            )
            for entry in incident["timeline"]
        )
        reasons = "".join(
            f"<li>{escape(str(reason))}</li>"
            for reason in incident["risk_explanation"]
        )
        risk_level = escape(str(incident["risk_level"])).lower()
        cards.append(
            """
            <article class="incident {risk_level}" data-risk="{risk_level}" data-search="{search_text}">
              <div class="card-heading">
                <h2>{identifier}</h2>
                <p class="score">{score}/100 · {level} risk</p>
              </div>
              <p><strong>Source:</strong> {source}</p>
              <h3>Why it was flagged</h3>
              <ul>{reasons}</ul>
              <button class="timeline-toggle" type="button" aria-expanded="false">Show timeline</button>
              <section class="timeline" hidden>
                <h3>Timeline</h3>
                <ol>{timeline}</ol>
              </section>
            </article>
            """.format(
                risk_level=risk_level,
                identifier=escape(str(incident["id"])),
                score=escape(str(incident["risk_score"])),
                level=escape(str(incident["risk_level"])),
                source=escape(str(incident["source"])),
                reasons=reasons,
                timeline=timeline,
                search_text=escape(
                    " ".join(
                        [
                            str(incident["id"]),
                            str(incident["source"]),
                            str(incident["risk_level"]),
                            *[str(reason) for reason in incident["risk_explanation"]],
                        ]
                    ).lower()
                ),
            )
        )

    body = "\n".join(cards) or "<p>No incidents were found in the fictional local data.</p>"
    high_count = sum(incident["risk_level"] == "High" for incident in incidents)
    medium_count = sum(incident["risk_level"] == "Medium" for incident in incidents)
    low_count = sum(incident["risk_level"] == "Low" for incident in incidents)
    report_json = json.dumps(
        {
            "title": "School CyberWatch Local Incident Report",
            "scope": "Fictional local sample data only",
            "incident_count": len(incidents),
            "incidents": incidents,
        },
        indent=2,
    ).replace("</", "<\\/")
    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>School CyberWatch Dashboard</title>
  <style>
    body {{ background: #f4f7fb; color: #172033; font-family: Arial, sans-serif; line-height: 1.5; margin: 0; }}
    main {{ max-width: 960px; margin: auto; padding: 32px 20px 48px; }}
    header {{ background: #102a43; color: white; border-radius: 14px; padding: 24px; }}
    header p {{ margin-bottom: 0; }}
    .notice {{ background: #e7f3ff; border-left: 5px solid #2573b8; padding: 14px; margin: 24px 0; }}
    .summary-grid {{ display: grid; grid-template-columns: repeat(4, minmax(120px, 1fr)); gap: 14px; margin: 24px 0; }}
    .summary-card {{ background: white; border-radius: 10px; box-shadow: 0 2px 10px #102a4315; padding: 16px; }}
    .summary-card strong {{ display: block; font-size: 1.7rem; }}
    .controls {{ background: white; border-radius: 12px; box-shadow: 0 2px 10px #102a4315; padding: 16px; margin: 20px 0; }}
    input {{ border: 1px solid #9fb3c8; border-radius: 7px; box-sizing: border-box; font: inherit; margin-bottom: 12px; padding: 10px; width: 100%; }}
    button {{ background: #1d5f96; border: 0; border-radius: 7px; color: white; cursor: pointer; font: inherit; margin: 2px 4px 2px 0; padding: 9px 12px; }}
    button:hover, button.active {{ background: #102a43; }}
    .timeline-toggle {{ background: #52606d; margin-top: 8px; }}
    .incident {{ background: white; border-radius: 12px; box-shadow: 0 2px 10px #102a4320; margin: 18px 0; padding: 22px; border-left: 7px solid #4c6b8a; }}
    .incident.high {{ border-color: #c53030; }}
    .incident.medium {{ border-color: #d69e2e; }}
    .incident.low {{ border-color: #3182ce; }}
    .card-heading {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; }}
    h1, h2, h3 {{ margin-top: 0; }}
    .score {{ font-weight: bold; white-space: nowrap; }}
    .empty {{ background: white; border-radius: 10px; display: none; padding: 18px; text-align: center; }}
    footer {{ color: #52606d; font-size: .9rem; margin-top: 28px; }}
    @media (max-width: 620px) {{ .summary-grid {{ grid-template-columns: repeat(2, 1fr); }} .card-heading {{ align-items: flex-start; flex-direction: column; }} }}
  </style>
</head>
<body>
  <main>
    <header>
      <h1>School CyberWatch</h1>
      <p>Local Incident Dashboard</p>
    </header>
    <p class="notice"><strong>Classroom prototype:</strong> This dashboard shows fictional local data only. Alerts are prompts for review, not proof of malicious activity.</p>
    <section class="summary-grid" aria-label="Incident summary">
      <div class="summary-card"><strong>{len(incidents)}</strong>Total incidents</div>
      <div class="summary-card"><strong>{high_count}</strong>High risk</div>
      <div class="summary-card"><strong>{medium_count}</strong>Medium risk</div>
      <div class="summary-card"><strong>{low_count}</strong>Low risk</div>
    </section>
    <section class="controls" aria-label="Dashboard controls">
      <label for="incident-search">Find an incident</label>
      <input id="incident-search" type="search" placeholder="Search by incident, source, risk, or rule">
      <div>
        <button type="button" class="filter active" data-filter="all">All risks</button>
        <button type="button" class="filter" data-filter="high">High</button>
        <button type="button" class="filter" data-filter="medium">Medium</button>
        <button type="button" class="filter" data-filter="low">Low</button>
        <button type="button" id="reload">Reload dashboard</button>
        <button type="button" id="download-report">Download JSON report</button>
      </div>
    </section>
    <p id="empty" class="empty">No fictional incidents match this filter.</p>
    {body}
    <footer>Generated locally by School CyberWatch. No network connection, real account, or real device was used.</footer>
  </main>
  <script id="report-data" type="application/json">{report_json}</script>
  <script>
    const search = document.querySelector('#incident-search');
    const cards = [...document.querySelectorAll('.incident')];
    const filters = [...document.querySelectorAll('.filter')];
    const empty = document.querySelector('#empty');
    let selectedRisk = 'all';

    function updateVisibleIncidents() {{
      const term = search.value.trim().toLowerCase();
      let visible = 0;
      cards.forEach((card) => {{
        const matchesRisk = selectedRisk === 'all' || card.dataset.risk === selectedRisk;
        const matchesSearch = !term || card.dataset.search.includes(term);
        const show = matchesRisk && matchesSearch;
        card.hidden = !show;
        if (show) visible += 1;
      }});
      empty.style.display = visible ? 'none' : 'block';
    }}

    search.addEventListener('input', updateVisibleIncidents);
    filters.forEach((button) => {{
      button.addEventListener('click', () => {{
        selectedRisk = button.dataset.filter;
        filters.forEach((item) => item.classList.toggle('active', item === button));
        updateVisibleIncidents();
      }});
    }});
    document.querySelectorAll('.timeline-toggle').forEach((button) => {{
      button.addEventListener('click', () => {{
        const timeline = button.nextElementSibling;
        const isHidden = timeline.hidden;
        timeline.hidden = !isHidden;
        button.textContent = isHidden ? 'Hide timeline' : 'Show timeline';
        button.setAttribute('aria-expanded', String(isHidden));
      }});
    }});
    document.querySelector('#reload').addEventListener('click', () => location.reload());
    document.querySelector('#download-report').addEventListener('click', () => {{
      const report = document.querySelector('#report-data').textContent;
      const file = new Blob([report], {{ type: 'application/json' }});
      const link = document.createElement('a');
      link.href = URL.createObjectURL(file);
      link.download = 'school_cyberwatch_incident_report.json';
      link.click();
      URL.revokeObjectURL(link.href);
    }});
  </script>
</body>
</html>
"""
    dashboard_path.write_text(page, encoding="utf-8")
