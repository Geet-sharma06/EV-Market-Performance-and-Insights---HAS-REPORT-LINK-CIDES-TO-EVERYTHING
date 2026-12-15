from flask import Flask, render_template

app = Flask(__name__)

# Paste your Tableau Public links between the quotes.
DASHBOARD_URL = "https://public.tableau.com/views/ELECTRICVEHICLEANDMARKETINSIGHTSSTORYADDEDALSO_/ElectricVehicleMarketPerformanceInsights?:language=en-US&:sid=&:display_count=n&:origin=viz_share_link"
STORY_URL = "https://public.tableau.com/views/ELECTRICVEHICLEANDMARKETINSIGHTSSTORYADDEDALSO_/Story1"


def clean(url):
    """Drop the ?:language=... part that Tableau adds to shared links."""
    return url.split("?")[0].strip()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("viz.html", title="Dashboard", url=clean(DASHBOARD_URL))


@app.route("/story")
def story():
    return render_template("viz.html", title="Story", url=clean(STORY_URL))


if __name__ == "__main__":
    app.run(debug=True)
