import dash
from dash import dcc, html
import pandas as pd
import plotly.express as px

# ======================
# Load Dataset
# ======================

df = pd.read_csv("appointment.csv")

# ======================
# Create App
# ======================

app = dash.Dash(__name__)

# ======================
# KPI Values
# ======================

total_appointments = len(df)
total_doctors = df["doctor_id"].nunique()
total_patients = df["patient_id"].nunique()

# ======================
# Charts
# ======================

# Appointment Status Distribution
status_chart = px.histogram(
    df,
    x="status",
    title="Appointment Status Distribution"
)

# Reasons for Visit
reason_chart = px.histogram(
    df,
    x="reason_for_visit",
    title="Reasons for Visit"
)

# Appointments per Doctor
doctor_chart = px.histogram(
    df,
    x="doctor_id",
    title="Appointments per Doctor"
)

# Appointments by Date
date_chart = px.histogram(
    df,
    x="appointment_date",
    title="Appointments by Date"
)

# ======================
# Layout
# ======================

app.layout = html.Div([

    # Dashboard Title
    html.H1(
        "Hospital Appointment Dashboard",
        style={
            "textAlign": "center",
            "marginBottom": "30px"
        }
    ),

    # KPI Cards
    html.Div([

        html.Div([
            html.H3("Total Appointments"),
            html.H2(total_appointments)
        ], className="card"),

        html.Div([
            html.H3("Total Doctors"),
            html.H2(total_doctors)
        ], className="card"),

        html.Div([
            html.H3("Total Patients"),
            html.H2(total_patients)
        ], className="card"),

    ], style={
        "display": "flex",
        "justifyContent": "space-around",
        "marginBottom": "40px"
    }),

    # Graphs
    dcc.Graph(figure=status_chart),

    dcc.Graph(figure=reason_chart),

    dcc.Graph(figure=doctor_chart),

    dcc.Graph(figure=date_chart)

])

# ======================
# Run App
# ======================

if __name__ == "__main__":
    app.run(debug=True)