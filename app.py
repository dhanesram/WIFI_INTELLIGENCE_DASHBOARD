from flask import (
    Flask,
    render_template,
    jsonify,
    send_file
)

from scanner import scan_wifi
from analyzer import analyze_networks

from database import (
    initialize_database,
    save_network,
    get_all_networks,
    get_dashboard_stats
)

from exporter import export_csv_report

app = Flask(__name__)

# Create database and tables at startup
initialize_database()


@app.route("/")
def dashboard():
    """
    Scan nearby networks,
    analyze them,
    save/update database,
    display dashboard.
    """

    raw_networks = scan_wifi()

    analyzed_networks = analyze_networks(
        raw_networks
    )

    for network in analyzed_networks:
        save_network(network)

    stats =stats = {
    "total_networks": len(analyzed_networks),
    "high_risk": len(
        [n for n in analyzed_networks
         if n["risk_level"] == "High"]
    ),
    "open_networks": len(
        [n for n in analyzed_networks
         if n["security"] == "OPEN"]
    ),
    "average_risk": round(
        sum(
            n["risk_score"]
            for n in analyzed_networks
        ) / len(analyzed_networks),
        2
    ) if analyzed_networks else 0
}

    return render_template(
        "index.html",
        networks=analyzed_networks,
        stats=stats
    )


@app.route("/history")
def history():
    """
    Display historical records
    stored in SQLite.
    """

    networks = get_all_networks()

    return render_template(
        "history.html",
        networks=networks
    )


@app.route("/api/networks")
def api_networks():
    """
    JSON API endpoint.
    """

    raw_networks = scan_wifi()

    analyzed_networks = analyze_networks(
        raw_networks
    )

    return jsonify(
        analyzed_networks
    )


@app.route("/export")
def export():
    """
    Export current scan
    as CSV report.
    """

    raw_networks = scan_wifi()

    analyzed_networks = analyze_networks(
        raw_networks
    )

    filepath = export_csv_report(
        analyzed_networks
    )

    return send_file(
        filepath,
        as_attachment=True
    )


@app.route("/stats")
def stats():
    """
    Dashboard statistics API.
    """

    return jsonify(
        get_dashboard_stats()
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )

