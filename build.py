import sys, pathlib

out = pathlib.Path(sys.argv[1])

SIDEBAR = """<aside>
  <a href="index.html" class="photo" aria-label="Home"></a>
  <h1><a href="index.html">Luca Hechenblaikner</a></h1>
  <p class="role">BSc Management and Economics<br>University of Innsbruck</p>
  <ul>
    <li><svg viewBox="0 0 24 24"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg><a href="mailto:luca.hechenblaikner@gmail.com">Email</a></li>
    <li><svg viewBox="0 0 24 24"><path d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.6-1.4-1.4-1.8-1.4-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.6 18.3 5 18.3 5c.7 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5z"/></svg><a href="https://github.com/lucahechenblaikner-code">GitHub</a></li>
    <li><svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg><span>Tyrol, Austria</span></li>
  </ul>
</aside>"""

ACTIVE = ' class="active"'
MENU = [("index.html", "About"), ("projects.html", "Projects"), ("cv.html", "CV")]

DESC = {
    "index.html": "Luca Hechenblaikner, BSc in Management and Economics, University of Innsbruck.",
    "projects.html": "Bachelor's thesis and apps by Luca Hechenblaikner.",
    "cv.html": "CV of Luca Hechenblaikner.",
    "imprint.html": "Imprint of the private website of Luca Hechenblaikner.",
}

def page(fname, title, body):
    menu = "\n".join(
        f'    <a href="{h}"{ACTIVE if h == fname else ""}>{t}</a>' for h, t in MENU)
    t = "Luca Hechenblaikner" if fname == "index.html" else f"{title} - Luca Hechenblaikner"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{DESC[fname]}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="page">

{SIDEBAR}

<main>
  <nav class="menu">
{menu}
  </nav>
{body}
</main>

<footer>Last updated: December 2026 &nbsp;·&nbsp; <a href="imprint.html">Imprint</a></footer>

</div>
</body>
</html>
"""
    (out / fname).write_text(html, encoding="utf-8")

page("index.html", "About", """
  <p class="intro-text">
    Hi, I'm Luca. I recently finished my bachelor's in Management and Economics at the
    University of Innsbruck, with a major in economics.
  </p>
  <p>
    I'm interested in how people form their views on redistribution and the welfare state,
    and I like working with survey data, econometrics and some machine learning. For my
    <a href="projects.html#thesis">bachelor's thesis</a> I ran a small survey experiment on this topic.
  </p>
  <p>
    In my free time I'm often in the mountains, climbing or hiking, or playing chess.
  </p>

  <h2>Some projects</h2>
  <div class="teasers">
    <a class="teaser" href="projects.html#thesis">
      <img src="img/project1.png" alt="Figure from the bachelor's thesis" loading="lazy">
      <b>Bachelor's thesis</b><span>Survey experiment on immigration and redistribution</span>
    </a>
    <a class="teaser" href="projects.html#apps">
      <img src="img/app_res.jpg" alt="Calendar view of the reservation tool" loading="lazy">
      <b>Reservation tool</b><span>Shiny app for small guesthouses</span>
    </a>
    <a class="teaser" href="projects.html#apps">
      <img src="img/app_price.jpg" alt="Price index view of the price dashboard" loading="lazy">
      <b>Price dashboard</b><span>Shiny app for price and sales data</span>
    </a>
  </div>

""")

def proj(n, alt, title, meta, desc, links):
    l = "".join(f'<a href="{u}">{x}</a>' for x, u in links)
    return f"""  <div class="proj">
    <img class="img" src="img/project{n}.png" alt="{alt}" loading="lazy">
    <div>
      <h3>{title}</h3>
      <div class="meta">{meta}</div>
      <p>{desc}</p>
      <div class="l">{l}</div>
    </div>
  </div>"""

def feature(img, cap, title, meta, desc, links):
    l = "".join(f'<a href="{u}">{x}</a>' for x, u in links)
    return f"""  <div class="feature">
    <h3>{title}</h3>
    <div class="meta">{meta}</div>
    <figure><img src="{img}" alt="{cap}"><figcaption>{cap}</figcaption></figure>
    <p>{desc}</p>
    <div class="l">{l}</div>
  </div>"""

def card(img, alt, title, meta, desc, links, cls="card", note=""):
    l = "".join(f'<a href="{u}"{" class=demo" if x == "Live demo" else ""}>{x}</a>' for x, u in links)
    n = f'<span class="shot-note">{note}</span>' if note else ""
    fit = ' class="contain"' if img.endswith(".png") else ""
    lazy = "" if "wide" in cls else ' loading="lazy"'
    return f"""  <article class="{cls}">
    <div class="shot"><img src="{img}" alt="{alt}"{fit}{lazy}>{n}</div>
    <div class="body">
      <h3>{title}</h3>
      <div class="meta">{meta}</div>
      <p>{desc}</p>
      <div class="l">{l}</div>
    </div>
  </article>"""

page("projects.html", "Projects", "\n".join([
    """  <p class="lead">My bachelor's thesis and a few apps I built.</p>
  <nav class="jump"><a href="#thesis">Thesis</a> · <a href="#apps">Apps</a></nav>""",
    '  <h2 id="thesis">Bachelor\'s thesis</h2>',
    """  <div class="proj thesis">
    <a href="img/project1.png"><img class="img" src="img/project1.png" alt="Figure from the thesis: preferred share of the total tax burden by income group, control vs. treatment"></a>
    <div>
      <h3>Information about Immigration and Preferences for Redistribution: A Survey Experiment in Austria</h3>
      <div class="meta">Bachelor's thesis, University of Innsbruck, 2026. Supervisor: Prof. Dr. Florian Morath</div>
      <p>The question was whether information about immigration changes how much redistribution people want.
      I planned treatments on labor market, welfare and cultural concerns and fielded one of them: a short video,
      based on a newspaper reportage, about a refugee from Syria who built a career in Austria. I did not find an
      effect on support for immigration or redistribution, but with 87 respondents the study is small and
      underpowered. A simple Meltzer-Richard-style model is used to discuss the results.</p>
      <div class="l"><a href="files/bachelor_thesis_hechenblaikner.pdf">Thesis (PDF)</a></div>
    </div>
  </div>""",
    '  <h2 id="apps">Apps</h2>',
    card("img/app_res.jpg", "Calendar view of the reservation tool with sample bookings",
         "Reservation tool for small guesthouses",
         "R · Shiny · SQLite or MariaDB · 2026",
         "A small app to enter reservations and see them in a monthly calendar, coloured by room type. Reservations "
         "can be changed by clicking them in the calendar, and the month can be printed as a PDF overview. It also "
         "lists today's and tomorrow's arrivals and departures, calculates the price with tourist tax and can create "
         "a PDF booking confirmation. Prices are changed in the app; rooms and texts are in a config file.",
         [("Live demo", "https://01a28ee5-52b9-e37b-8b25-068fa3407837.share.connect.posit.cloud/"), ("Code on GitHub", "https://github.com/lucahechenblaikner-code/shiny-reservations")],
         cls="card wide", note="Sample data"),
    '  <div class="grid">',
    card("img/app_price.jpg", "Price index view of the price dashboard",
         "Price dashboard for a restaurant",
         "R · Shiny · Rhino",
         "Reads yearly sales exports and shows how prices developed, the product range, a simple "
         "Laspeyres price index and how prices and quantities changed together.",
         [("Live demo", "https://01a28ee6-e348-b20f-1f76-6f8a6ed354aa.share.connect.posit.cloud/"), ("Code on GitHub", "https://github.com/lucahechenblaikner-code/shiny-price-dashboard")], note="Demo version, synthetic data"),
    card("img/project5.png", "Bar chart of the probability of each throw in Paschen",
         "Paschen: simulating a Tyrolean dice game",
         "R · personal project, 2026 (work in progress)",
         "Paschen is played with three dice and beer mats. I calculated the probability of each throw and "
         "simulated the first phase of the game for two players to compare simple strategies for which throws to keep.",
         [("Code on GitHub", "https://github.com/lucahechenblaikner-code/Paschen-Simulation")]),
    '  </div>',
]))


page("cv.html", "CV", """
  <h2>Education</h2>
  <table class="cv">
    <tr><td>2023 - 2026</td><td>BSc Management and Economics, major in Economics<br><span class="org">University of Innsbruck</span>
      <p class="note">GPA 1.3 (Austrian scale, 1 = best). Focus on econometrics, data science, management accounting, machine learning and international economics.</p></td></tr>
    <tr><td>2018 - 2023</td><td>Matura and diploma, College for Business Professions (HLW)<br><span class="org">Ferrarischule Innsbruck</span>
      <p class="note">Graduated with distinction.</p></td></tr>
  </table>

  <h2>Experience</h2>
  <table class="cv">
    <tr><td>since Jun 2026</td><td>Intern, Controlling and Automation<br><span class="org">Robert Bosch AG, Hallein</span>
      <p class="note">Monthly reporting, product controlling, and automating recurring processes with Python and VBA.</p></td></tr>
    <tr><td>since 2025</td><td>Test administrator (freelance)<br><span class="org">IQS, Federal Institute for Quality Assurance in the Austrian School System</span>
      <p class="note">Running standardized assessments at schools across Tyrol.</p></td></tr>
    <tr><td>since 2019</td><td>Family business<br><span class="org">Gasthaus Vinaders, Gries am Brenner</span>
      <p class="note">Calculations for pricing and investment decisions, plus service and day-to-day operations.</p></td></tr>
    <tr><td>2022</td><td>Accounting intern<br><span class="org">Rauch Steuerberatungs GmbH, Steinach am Brenner</span></td></tr>
  </table>

  <h2>Honours</h2>
  <table class="cv">
    <tr><td>2025/26</td><td>Dean's List, Faculty of Economics and Statistics, University of Innsbruck</td></tr>
    <tr><td>2023 - 2026</td><td>Merit scholarship, University of Innsbruck (three years in a row)</td></tr>
  </table>

  <h2>Skills</h2>
  <table class="cv skills">
    <tr><td>Programming</td><td>R, R Markdown, Shiny, LaTeX (advanced), Python (good), SQL, VBA (basic)</td></tr>
    <tr><td>Tools</td><td>Git / GitLab, MS Office</td></tr>
    <tr><td>Languages</td><td>German (native), English (fluent)</td></tr>
    <tr><td>Interests</td><td>Mountaineering, climbing, chess</td></tr>
  </table>

""")

page("imprint.html", "Imprint", """
  <h2>Imprint</h2>
  <p>Luca Hechenblaikner<br>Gries am Brenner, Austria<br><a href="mailto:luca.hechenblaikner@gmail.com">luca.hechenblaikner@gmail.com</a></p>
  <p>This is a private website with personal information only.</p>
""")
print("ok")
