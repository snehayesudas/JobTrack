
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
from html import escape

from src.operations import (
    add_application,
    view_applications,
    update_application,
    delete_application,
    get_dashboard_stats,
    get_monthly_applications,
    get_upcoming_interviews
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="JobTrack | Career Workspace",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# THEME AND CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F8F6FB;
    color: #30243D;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #251936 0%, #34234A 100%);
    border-right: 1px solid #4C3763;
}

section[data-testid="stSidebar"] * {
    color: #F7F0FF;
}

section[data-testid="stSidebar"] .stRadio label {
    background: transparent;
    padding: 12px 14px;
    border-radius: 10px;
    margin-bottom: 7px;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] .stRadio label:hover {
    background: #49345F;
}

/* Sidebar radio selection */
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
    gap: 7px;
}

section[data-testid="stSidebar"] .stRadio label p {
    font-size: 14px;
    font-weight: 500;
}

/* Typography */
h1, h2, h3 {
    color: #342344 !important;
    font-weight: 700 !important;
}

p, label, span {
    letter-spacing: 0.1px;
}

/* Hero */
.hero {
    background: linear-gradient(115deg, #2C1D40 0%, #553C72 60%, #765A91 100%);
    padding: 32px 36px;
    border-radius: 20px;
    margin-bottom: 28px;
    color: white;
    box-shadow: 0 10px 28px rgba(48, 30, 65, 0.14);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 210px;
    height: 210px;
    right: -45px;
    top: -85px;
    border: 1px solid rgba(224, 197, 143, 0.4);
    border-radius: 50%;
    box-shadow: 0 0 0 24px rgba(224, 197, 143, 0.05),
                0 0 0 48px rgba(224, 197, 143, 0.04);
}

.hero-kicker {
    color: #E4CB91;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 12px;
}

.hero h1 {
    color: white !important;
    font-size: 34px;
    margin: 0 0 9px 0;
}

.hero p {
    color: #E6DCEC;
    font-size: 14px;
    margin: 0;
}

/* Section headings */
.section-heading {
    color: #38264C;
    font-size: 20px;
    font-weight: 700;
    margin: 24px 0 15px 0;
}

.section-caption {
    color: #897C96;
    font-size: 13px;
    margin-top: -10px;
    margin-bottom: 18px;
}

/* Metric cards */
.metric-card {
    background: #FFFFFF;
    border: 1px solid #EAE3F0;
    border-radius: 16px;
    padding: 21px 21px 19px 21px;
    min-height: 133px;
    box-shadow: 0 5px 18px rgba(48, 30, 65, 0.045);
    position: relative;
    overflow: hidden;
}

.metric-card:before {
    content: "";
    position: absolute;
    left: 0;
    top: 0;
    width: 100%;
    height: 4px;
    background: linear-gradient(90deg, #8061A5, #D1B477);
}

.metric-label {
    color: #85778F;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.metric-value {
    color: #3C2852;
    font-size: 32px;
    font-weight: 750;
    line-height: 1.1;
}

.metric-note {
    color: #A196AA;
    font-size: 11px;
    margin-top: 9px;
}

/* General containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #EAE3F0;
    border-radius: 16px;
}

/* Buttons */
.stButton button {
    background: linear-gradient(110deg, #6B4A8B, #8766A5);
    color: white !important;
    border: 0;
    border-radius: 10px;
    padding: 9px 20px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton button:hover {
    background: linear-gradient(110deg, #4F356B, #70518D);
    border: 0;
    box-shadow: 0 4px 12px rgba(80, 53, 107, 0.2);
}

/* Inputs */
.stTextInput input,
.stTextArea textarea,
.stDateInput input,
.stNumberInput input {
    background: #FFFFFF;
    border: 1px solid #E5DDEA;
    border-radius: 9px;
    color: #38264C;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stDateInput input:focus {
    border-color: #8A6BAB;
    box-shadow: 0 0 0 1px #8A6BAB;
}

div[data-baseweb="select"] > div {
    background: #FFFFFF;
    border-radius: 9px;
    border-color: #E5DDEA;
}

/* Form */
[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #EAE3F0;
    border-radius: 16px;
    padding: 23px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 15px;
    border-bottom: 1px solid #E7DFED;
}

.stTabs [data-baseweb="tab"] {
    color: #81718F;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #704E91 !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #EAE3F0;
    border-radius: 12px;
    overflow: hidden;
}

/* Divider */
hr {
    border-color: #E9E1EE;
}

/* Interview cards */
.interview-card {
    background: #FFFFFF;
    border: 1px solid #EAE3F0;
    border-left: 4px solid #C7A76C;
    border-radius: 12px;
    padding: 15px 17px;
    margin-bottom: 11px;
}

.interview-date {
    color: #9A7A43;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.interview-company {
    color: #3C2852;
    font-size: 16px;
    font-weight: 700;
    margin-top: 5px;
}

.interview-role {
    color: #82758C;
    font-size: 12px;
    margin-top: 3px;
}

/* Status labels */
.status-pill {
    display: inline-block;
    border-radius: 20px;
    padding: 5px 11px;
    font-size: 11px;
    font-weight: 700;
    background: #F0EAF7;
    color: #674A83;
}

/* Small footer */
.footer {
    color: #A79BAE;
    text-align: center;
    font-size: 11px;
    padding: 25px 0 5px 0;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def show_hero(title, subtitle, kicker="YOUR CAREER WORKSPACE"):
    st.markdown(f"""
        <div class="hero">
            <div class="hero-kicker">{escape(kicker)}</div>
            <h1>{escape(title)}</h1>
            <p>{escape(subtitle)}</p>
        </div>
    """, unsafe_allow_html=True)


def show_section(title, caption=None):
    st.markdown(
        f'<div class="section-heading">{escape(title)}</div>',
        unsafe_allow_html=True
    )
    if caption:
        st.markdown(
            f'<div class="section-caption">{escape(caption)}</div>',
            unsafe_allow_html=True
        )


def metric_card(label, value, note=""):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{escape(str(label))}</div>
            <div class="metric-value">{escape(str(value))}</div>
            <div class="metric-note">{escape(str(note))}</div>
        </div>
    """, unsafe_allow_html=True)


def clean_dataframe(rows):
    if not rows:
        return pd.DataFrame()
    return pd.DataFrame(rows)


def format_date(value):
    if value is None or pd.isna(value):
        return "Not scheduled"
    return pd.to_datetime(value).strftime("%d %b %Y")


def show_footer():
    st.markdown(
        '<div class="footer">JOBTRACK &nbsp; • &nbsp; YOUR CAREER, ORGANIZED</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
        <div style="padding: 15px 5px 28px 5px;">
            <div style="
                width:43px;
                height:43px;
                background:linear-gradient(135deg,#D9BD80,#A98950);
                border-radius:13px;
                display:flex;
                align-items:center;
                justify-content:center;
                color:#2D1E3F;
                font-size:23px;
                font-weight:800;
                margin-bottom:15px;">
                J
            </div>
            <div style="
                font-size:23px;
                font-weight:750;
                letter-spacing:0.3px;
                color:#FFFFFF;">
                JobTrack
            </div>
            <div style="
                font-size:11px;
                color:#C5B5D2;
                letter-spacing:1.5px;
                margin-top:5px;">
                CAREER MANAGEMENT
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div style="color:#BDAACB;font-size:10px;'
        'font-weight:700;letter-spacing:2px;margin-bottom:12px;">'
        'WORKSPACE MENU</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Add Application",
            "My Applications",
            "Manage Applications"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
        <div style="
            background:#39294D;
            border:1px solid #59456E;
            padding:15px;
            border-radius:12px;
            margin-top:15px;">
            <div style="font-size:11px;color:#D7C49B;
                        font-weight:700;letter-spacing:1px;">
                YOUR NEXT CHAPTER
            </div>
            <div style="font-size:13px;color:#F3EAF9;
                        margin-top:8px;line-height:1.5;">
                Every application is one more step towards your next opportunity.
            </div>
        </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    show_hero(
        "Make your next move count.",
        "A clearer view of your applications, progress and upcoming opportunities."
    )

    stats = get_dashboard_stats()

    total = stats.get("total_applications", 0) or 0
    applied = stats.get("applied", 0) or 0
    interviews = stats.get("interviews", 0) or 0
    selected = stats.get("selected", 0) or 0
    rejected = stats.get("rejected", 0) or 0

    selection_rate = (
        round((selected / total) * 100, 1)
        if total > 0 else 0
    )

    # KPI cards
    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        metric_card("Total Applications", total, "All-time applications")

    with c2:
        metric_card("Applied", applied, "Awaiting a response")

    with c3:
        metric_card("Interviews", interviews, "Interview stage")

    with c4:
        metric_card("Selected", selected, "Successful applications")

    with c5:
        metric_card("Selection Rate", f"{selection_rate}%", "Selected / total")

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts
    show_section(
        "Application Insights",
        "Understand your progress at a glance."
    )

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        with st.container(border=True):

            st.markdown("**Application Status**")
            st.caption("Distribution of your job applications")

            status_data = pd.DataFrame({
                "Status": ["Applied", "Interview", "Selected", "Rejected"],
                "Count": [applied, interviews, selected, rejected]
            })

            status_data = status_data[status_data["Count"] > 0]

            if not status_data.empty:

                fig = px.pie(
                    status_data,
                    names="Status",
                    values="Count",
                    hole=0.68,
                    color="Status",
                    color_discrete_map={
                        "Applied": "#9278B5",
                        "Interview": "#BBA1D4",
                        "Selected": "#C7A76C",
                        "Rejected": "#D58E9B"
                    }
                )

                fig.update_traces(
                    textposition="inside",
                    textinfo="percent",
                    marker=dict(line=dict(color="white", width=3))
                )

                fig.update_layout(
                    height=320,
                    margin=dict(t=15, b=15, l=10, r=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=-0.12,
                        xanchor="center",
                        x=0.5
                    ),
                    font=dict(color="#62536F")
                )

                st.plotly_chart(fig, use_container_width=True)

            else:
                st.info("Your application status chart will appear here once you add applications.")

    with chart_col2:

        with st.container(border=True):

            st.markdown("**Monthly Application Trend**")
            st.caption("Track how consistently you are applying")

            monthly = get_monthly_applications()
            monthly_df = clean_dataframe(monthly)

            if not monthly_df.empty:

                monthly_df["month"] = pd.to_datetime(monthly_df["month"])
                monthly_df = monthly_df.sort_values("month")
                monthly_df["month_label"] = monthly_df["month"].dt.strftime("%b %Y")

                fig = px.area(
                    monthly_df,
                    x="month_label",
                    y="total",
                    markers=True
                )

                fig.update_traces(
                    line=dict(color="#79579D", width=3),
                    marker=dict(color="#C7A76C", size=8),
                    fillcolor="rgba(121,87,157,0.14)"
                )

                fig.update_layout(
                    height=320,
                    margin=dict(t=15, b=15, l=10, r=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    xaxis_title="Month",
                    yaxis_title="Applications",
                    font=dict(color="#62536F"),
                    xaxis=dict(showgrid=False),
                    yaxis=dict(
                        gridcolor="#EEE8F2",
                        rangemode="tozero"
                    )
                )

                st.plotly_chart(fig, use_container_width=True)

            else:
                st.info("Your monthly trend will appear here once you add applications.")

    # Lower dashboard section
    st.markdown("<br>", unsafe_allow_html=True)

    bottom_left, bottom_right = st.columns([1, 1.25])

    with bottom_left:

        show_section("Upcoming Interviews", "Your next scheduled opportunities")

        upcoming = get_upcoming_interviews()

        if upcoming:

            for interview in upcoming:

                st.markdown(f"""
                    <div class="interview-card">
                        <div class="interview-date">
                            {escape(format_date(interview.get("interview_date")))}
                        </div>
                        <div class="interview-company">
                            {escape(str(interview.get("company_name", "")))}
                        </div>
                        <div class="interview-role">
                            {escape(str(interview.get("job_role", "")))}
                            &nbsp; • &nbsp;
                            {escape(str(interview.get("location") or "Location not specified"))}
                        </div>
                    </div>
                """, unsafe_allow_html=True)

        else:
            with st.container(border=True):
                st.info("No upcoming interviews scheduled. Keep applying!")

    with bottom_right:

        show_section("Recent Applications", "Your latest application activity")

        recent = view_applications()
        recent_df = clean_dataframe(recent)

        if not recent_df.empty:

            recent_df = recent_df.head(5)

            display_columns = [
                col for col in [
                    "company_name",
                    "job_role",
                    "applied_date",
                    "status"
                ]
                if col in recent_df.columns
            ]

            recent_display = recent_df[display_columns].copy()

            if "applied_date" in recent_display.columns:
                recent_display["applied_date"] = pd.to_datetime(
                    recent_display["applied_date"]
                ).dt.strftime("%d %b %Y")

            recent_display.columns = [
                col.replace("_", " ").title()
                for col in recent_display.columns
            ]

            st.dataframe(
                recent_display,
                use_container_width=True,
                hide_index=True
            )

        else:
            with st.container(border=True):
                st.info("Your recent applications will appear here.")

    show_footer()


# --------------------------------------------------
# ADD APPLICATION
# --------------------------------------------------

elif page == "Add Application":

    show_hero(
        "Add a new opportunity.",
        "Keep every application organized. Record the details and stay one step ahead.",
        "NEW APPLICATION"
    )

    show_section(
        "Application Details",
        "Enter the information about the job you applied for."
    )

    with st.form("add_application_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            company_name = st.text_input(
                "Company Name *",
                placeholder="e.g. Google"
            )

            job_role = st.text_input(
                "Job Role *",
                placeholder="e.g. Data Analyst"
            )

            job_type = st.selectbox(
                "Job Type",
                ["Full-time", "Part-time", "Internship", "Contract", "Remote", "Other"]
            )

            location = st.text_input(
                "Location",
                placeholder="e.g. Bangalore / Remote"
            )

        with col2:

            applied_date = st.date_input(
                "Applied Date *",
                value=date.today()
            )

            status = st.selectbox(
                "Application Status",
                ["Applied", "Interview", "Selected", "Rejected"]
            )

            interview_date = st.date_input(
                "Interview Date",
                value=None
            )

            job_link = st.text_input(
                "Job Link",
                placeholder="https://..."
            )

        notes = st.text_area(
            "Notes",
            placeholder="Add important details, recruiter information or reminders...",
            height=110
        )

        st.markdown("<br>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "＋  Save Application",
            use_container_width=True
        )

        if submitted:

            if not company_name.strip() or not job_role.strip():

                st.error("Please enter both Company Name and Job Role.")

            elif status == "Interview" and interview_date is None:

                st.error("Please provide an interview date for an interview-stage application.")

            else:

                result = add_application(
                    company_name.strip(),
                    job_role.strip(),
                    job_type,
                    location.strip(),
                    applied_date,
                    status,
                    interview_date,
                    job_link.strip(),
                    notes.strip()
                )

                if result:

                    st.success("Application added successfully!")
                    st.balloons()

                else:

                    st.error("Unable to save the application. Please check your database connection.")

    show_footer()


# --------------------------------------------------
# MY APPLICATIONS
# --------------------------------------------------

elif page == "My Applications":

    show_hero(
        "Your applications, all in one place.",
        "Search, filter and review every opportunity you have applied for.",
        "APPLICATION TRACKER"
    )

    applications = view_applications()
    df = clean_dataframe(applications)

    if not df.empty:

        show_section(
            "Application Records",
            "Use the filters below to find a specific application."
        )

        # Search and filters
        with st.container(border=True):

            search_col, status_col, type_col = st.columns([2, 1, 1])

            with search_col:
                search = st.text_input(
                    "Search",
                    placeholder="Search company or job role..."
                )

            with status_col:
                status_filter = st.selectbox(
                    "Status",
                    ["All", "Applied", "Interview", "Selected", "Rejected"]
                )

            with type_col:
                types = ["All"] + sorted(
                    df["job_type"].dropna().unique().tolist()
                ) if "job_type" in df.columns else ["All"]

                type_filter = st.selectbox(
                    "Job Type",
                    types
                )

        filtered_df = df.copy()

        if search:

            filtered_df = filtered_df[
                filtered_df["company_name"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                ) |
                filtered_df["job_role"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        if status_filter != "All":
            filtered_df = filtered_df[
                filtered_df["status"] == status_filter
            ]

        if type_filter != "All":
            filtered_df = filtered_df[
                filtered_df["job_type"] == type_filter
            ]

        st.markdown("<br>", unsafe_allow_html=True)

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.markdown(
                f"**{len(filtered_df)} applications found**"
            )

        with result_col2:
            st.markdown(
                f"<div style='text-align:right;color:#95869F;font-size:12px;'>"
                f"Total records: {len(df)}</div>",
                unsafe_allow_html=True
            )

        # Prepare display
        display_df = filtered_df.copy()

        if "applied_date" in display_df.columns:
            display_df["applied_date"] = pd.to_datetime(
                display_df["applied_date"]
            ).dt.strftime("%d %b %Y")

        if "interview_date" in display_df.columns:
            display_df["interview_date"] = pd.to_datetime(
                display_df["interview_date"],
                errors="coerce"
            ).dt.strftime("%d %b %Y").fillna("-")

        display_df = display_df.rename(columns={
            "application_id": "Application ID",
            "company_name": "Company",
            "job_role": "Job Role",
            "job_type": "Job Type",
            "location": "Location",
            "applied_date": "Applied Date",
            "status": "Status",
            "interview_date": "Interview Date",
            "job_link": "Job Link",
            "notes": "Notes"
        })

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # CSV download
        st.markdown("<br>", unsafe_allow_html=True)

        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="↓  Download Applications as CSV",
            data=csv,
            file_name="JobTrack_Applications.csv",
            mime="text/csv"
        )

    else:

        with st.container(border=True):
            st.markdown("### No applications yet")
            st.write("Start building your application tracker by adding your first opportunity.")

            if st.button("＋ Add Your First Application"):
                st.session_state["page"] = "Add Application"
                st.rerun()

    show_footer()


# --------------------------------------------------
# MANAGE APPLICATIONS
# --------------------------------------------------

elif page == "Manage Applications":

    show_hero(
        "Manage your progress.",
        "Update application statuses, revise interview dates or remove old records.",
        "APPLICATION MANAGEMENT"
    )

    applications = view_applications()
    df = clean_dataframe(applications)

    if not df.empty:

        show_section(
            "Select an Application",
            "Choose a record to view or update its details."
        )

        application_options = {
            f'{row["company_name"]} — {row["job_role"]} (ID: {row["application_id"]})':
            row["application_id"]
            for _, row in df.iterrows()
        }

        selected_label = st.selectbox(
            "Choose Application",
            list(application_options.keys())
        )

        selected_id = application_options[selected_label]

        selected_rows = df[df["application_id"] == selected_id]

        if not selected_rows.empty:

            selected_app = selected_rows.iloc[0].to_dict()

            st.markdown("<br>", unsafe_allow_html=True)

            # Application summary
            with st.container(border=True):

                st.markdown("### Application Overview")

                info1, info2, info3 = st.columns(3)

                with info1:
                    st.caption("COMPANY")
                    st.markdown(f"**{selected_app.get('company_name', '')}**")

                with info2:
                    st.caption("JOB ROLE")
                    st.markdown(f"**{selected_app.get('job_role', '')}**")

                with info3:
                    st.caption("CURRENT STATUS")
                    st.markdown(
                        f'<span class="status-pill">'
                        f'{escape(str(selected_app.get("status", "")))}</span>',
                        unsafe_allow_html=True
                    )

                st.divider()

                info4, info5, info6 = st.columns(3)

                with info4:
                    st.caption("JOB TYPE")
                    st.write(selected_app.get("job_type") or "-")

                with info5:
                    st.caption("LOCATION")
                    st.write(selected_app.get("location") or "-")

                with info6:
                    st.caption("APPLIED DATE")
                    st.write(format_date(selected_app.get("applied_date")))

                if selected_app.get("job_link"):
                    st.markdown(
                        f"[View Job Posting]({selected_app['job_link']})"
                    )

                if selected_app.get("notes"):
                    st.caption("NOTES")
                    st.write(selected_app["notes"])

            # Edit application
            show_section("Update Application", "Modify the status or update your interview details.")

            current_status = selected_app.get("status", "Applied")

            status_options = [
                "Applied",
                "Interview",
                "Selected",
                "Rejected"
            ]

            if current_status not in status_options:
                status_options.append(current_status)

            status_index = status_options.index(current_status)

            existing_interview_date = selected_app.get("interview_date")

            if existing_interview_date is not None and not pd.isna(existing_interview_date):
                existing_interview_date = pd.to_datetime(
                    existing_interview_date
                ).date()
            else:
                existing_interview_date = None

            existing_notes = selected_app.get("notes") or ""

            with st.form("update_application_form"):

                edit_col1, edit_col2 = st.columns(2)

                with edit_col1:

                    new_status = st.selectbox(
                        "Application Status",
                        status_options,
                        index=status_index
                    )

                    new_interview_date = st.date_input(
                        "Interview Date",
                        value=existing_interview_date
                    )

                with edit_col2:

                    new_notes = st.text_area(
                        "Notes",
                        value=existing_notes,
                        height=120
                    )

                update_submitted = st.form_submit_button(
                    "Save Changes",
                    use_container_width=True
                )

                if update_submitted:

                    if new_status == "Interview" and new_interview_date is None:

                        st.error("Please provide an interview date.")

                    else:

                        result = update_application(
                            selected_id,
                            new_status,
                            new_interview_date,
                            new_notes
                        )

                        if result:

                            st.success("Application updated successfully!")
                            st.rerun()

                        else:

                            st.error("Unable to update application.")

            # Delete application
            st.markdown("<br>", unsafe_allow_html=True)

            with st.container(border=True):

                st.markdown("### Delete Application")

                st.warning(
                    "Deleting an application is permanent. "
                    "This action cannot be undone."
                )

                confirm_delete = st.checkbox(
                    "I confirm that I want to delete this application."
                )

                if st.button(
                    "Delete Application",
                    type="primary",
                    disabled=not confirm_delete
                ):

                    result = delete_application(selected_id)

                    if result:
                        st.success("Application deleted successfully!")
                        st.rerun()

                    else:
                        st.error("Unable to delete application.")

    else:

        with st.container(border=True):
            st.info("There are no applications available to manage yet.")

    show_footer()
