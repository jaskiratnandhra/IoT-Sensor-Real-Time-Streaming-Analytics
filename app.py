import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="IoT → Real-Time Streaming Analytics (AWS)",
    page_icon="📡",
    layout="wide",
)

# -----------------------------
# Configuration
# -----------------------------
PIPELINE_DIAGRAM_PATH = r"diagram.png"  # put image next to app.py (or update path)

# -----------------------------
# Helpers
# -----------------------------
def img_exists(p: str) -> bool:
    return Path(p).exists()

def st_image_full_width(img, caption=None):
    """Compatible across Streamlit versions (use_container_width vs use_column_width)."""
    try:
        st.image(img, caption=caption, use_container_width=True)
    except TypeError:
        st.image(img, caption=caption, use_column_width=True)

# -----------------------------
# Styling (responsive + animations)
# -----------------------------
st.markdown(
    """
<style>
/* ---------- Global ---------- */
:root {
  --card-bg: rgba(255,255,255,0.06);
  --card-bd: rgba(255,255,255,0.12);
  --muted: rgba(255,255,255,0.72);
  --muted2: rgba(255,255,255,0.60);
  --shadow: 0 10px 30px rgba(0,0,0,0.35);
}

main .block-container {
  padding-top: 1.2rem;
  padding-bottom: 2.5rem;
  max-width: 1200px;
}

/* Sticky sidebar */
section[data-testid="stSidebar"] {
  position: sticky;
  top: 0;
  height: 100vh;
  overflow: auto;
}

/* Hide Streamlit default menu/footer for a cleaner product feel */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ---------- Animations ---------- */
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(14px); }
  to   { opacity: 1; transform: translateY(0px); }
}
@keyframes slideIn {
  from { opacity: 0; transform: translateX(-16px); }
  to   { opacity: 1; transform: translateX(0px); }
}

.fade-up { animation: fadeUp 0.6s ease-out both; }
.slide-in { animation: slideIn 0.55s ease-out both; }

/* ---------- Hero ---------- */
.hero {
  border: 1px solid var(--card-bd);
  background: linear-gradient(135deg, rgba(255,255,255,0.06), rgba(255,255,255,0.03));
  border-radius: 18px;
  padding: 1.25rem 1.25rem;
  box-shadow: var(--shadow);
}
.hero h1 {
  font-size: 2.05rem;
  margin: 0 0 0.25rem 0;
  letter-spacing: -0.02em;
}
.hero p {
  margin: 0.15rem 0 0 0;
  color: var(--muted);
  line-height: 1.45;
}

/* ---------- Chips ---------- */
.chips { margin-top: 0.75rem; }
.chip {
  display: inline-block;
  padding: 0.28rem 0.65rem;
  margin: 0.25rem 0.35rem 0 0;
  border-radius: 999px;
  border: 1px solid var(--card-bd);
  background: rgba(255,255,255,0.05);
  font-size: 0.85rem;
  color: rgba(255,255,255,0.86);
}

/* ---------- Cards ---------- */
.grid {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: 12px;
  margin-top: 0.85rem;
}
.card {
  grid-column: span 3;
  border: 1px solid var(--card-bd);
  background: var(--card-bg);
  border-radius: 16px;
  padding: 0.95rem 0.95rem;
  box-shadow: 0 8px 22px rgba(0,0,0,0.25);
  min-height: 92px;
}
.card .k { font-size: 0.85rem; color: var(--muted2); margin-bottom: 0.35rem; }
.card .v { font-size: 1.1rem; font-weight: 650; }
.card .s { font-size: 0.85rem; color: var(--muted); margin-top: 0.3rem; line-height: 1.35; }

/* Responsive grid for small screens */
@media (max-width: 900px) {
  .card { grid-column: span 6; }
  .hero h1 { font-size: 1.7rem; }
}
@media (max-width: 560px) {
  main .block-container { padding-left: 0.85rem; padding-right: 0.85rem; }
  .card { grid-column: span 12; }
}

/* ---------- Section headers ---------- */
.section-title {
  font-size: 1.25rem;
  font-weight: 750;
  margin-top: 0.4rem;
  margin-bottom: 0.2rem;
  letter-spacing: -0.01em;
}
.section-sub {
  color: var(--muted);
  margin-bottom: 0.75rem;
}

/* Make images look crisp */
img { border-radius: 14px; }

/* Nicer expander spacing */
div[data-testid="stExpander"] {
  border: 1px solid rgba(255,255,255,0.10);
  border-radius: 14px;
}
</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Sections")
page = st.sidebar.radio(
    "Go to",
    [
        "Overview",
        "Architecture",
        "Technical Details",
        "Dashboard Views",
    ],
)

st.sidebar.markdown("---")


# -----------------------------
# Hero
# -----------------------------
st.markdown(
    """
<div class="hero fade-up">
  <h1>📡 IoT Sensor → Real-Time Streaming Analytics</h1>
  <p>
    A scalable AWS streaming architecture for ingesting high-frequency telemetry, computing real-time metrics and anomalies,
    and powering a low-latency dashboard with alerting and replayable storage.
  </p>
  <div class="chips">
    <span class="chip">AWS IoT Core (MQTT)</span>
    <span class="chip">Kinesis Data Streams</span>
    <span class="chip">Lambda</span>
    <span class="chip">Kinesis Data Analytics (Flink)</span>
    <span class="chip">Timestream</span>
    <span class="chip">S3</span>
    <span class="chip">SNS</span>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

# KPI cards (responsive)
st.markdown(
    """
<div class="grid fade-up">
  <div class="card">
    <div class="k">Primary Outcome</div>
    <div class="v">Live KPIs + Alerts</div>
    <div class="s">Operational visibility with immediate detection.</div>
  </div>
  <div class="card">
    <div class="k">Latency Target</div>
    <div class="v">Seconds</div>
    <div class="s">Low-latency ingestion and streaming windows.</div>
  </div>
  <div class="card">
    <div class="k">Storage Strategy</div>
    <div class="v">Raw + Curated</div>
    <div class="s">Immutable archive + time-series query layer.</div>
  </div>
  <div class="card">
    <div class="k">Scales To</div>
    <div class="v">Thousands of Devices</div>
    <div class="s">Partitioning, buffering, and stateful stream processing.</div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.write("")

# -----------------------------
# Page content
# -----------------------------
if page == "Overview":
    st.markdown('<div class="section-title slide-in">Overview</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub slide-in">What this system solves and what it delivers.</div>',
        unsafe_allow_html=True,
    )

    colA, colB = st.columns([1.1, 1])
    with colA:
        st.markdown(
            """
**Problem**  
IoT devices emit continuous telemetry (temperature, vibration, RPM). Teams need:
- **Real-time monitoring** across sites and devices  
- **Immediate alerting** for abnormal behavior  
- **Historical traceability** for investigations and compliance  

**Solution**  
A streaming pipeline that securely ingests events, normalizes them, computes windowed KPIs and anomalies,
and stores results for low-latency dashboards and long-term replay.
"""
        )

    with colB:
        st.markdown(
            """
**Key outcomes**
- Faster detection of equipment issues  
- Reduced downtime through timely alerts  
- Replayable raw archive for backfills and root-cause analysis  
- Clear data contract and operational visibility  
"""
        )

    st.markdown("#### What’s included in this blueprint")
    st.markdown(
        """
- Correct AWS service selection and end-to-end data flow  
- Data contract + processing logic (KPIs and anomaly signals)  
- Storage model for raw + time-series query patterns  
- Dashboard views aligned to operational workflows  
"""
    )

elif page == "Architecture":
    st.markdown('<div class="section-title slide-in">Architecture</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub slide-in">Pipeline diagram and high-level flow.</div>',
        unsafe_allow_html=True,
    )

    if img_exists(PIPELINE_DIAGRAM_PATH):
        st_image_full_width(PIPELINE_DIAGRAM_PATH, caption="IoT telemetry → streaming processing → time-series analytics")
    else:
        st.warning(
            f"Diagram not found at: {PIPELINE_DIAGRAM_PATH}\n\n"
            "Place the image in the same folder as app.py named 'pipeline_diagram.png' (recommended), "
            "or update PIPELINE_DIAGRAM_PATH."
        )

    st.markdown("### High-Level Flow")
    st.markdown(
        """
1) **Devices publish telemetry** to MQTT topics  
2) **AWS IoT Core** authenticates devices and routes messages  
3) **Kinesis Data Streams** buffers and scales ingestion  
4) **Lambda** validates, normalizes, and enriches events  
5) **Flink (Kinesis Data Analytics)** computes:
   - windowed KPIs (avg/max/stddev/p95)
   - anomaly signals and alert triggers  
6) Persist outputs to:
   - **S3** (raw immutable archive)
   - **Timestream** (fast time-series queries)
7) **SNS** publishes alerts for operational notifications
"""
    )

elif page == "Technical Details":
    st.markdown('<div class="section-title slide-in">Technical Details</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub slide-in">Data contract, metrics, scaling, reliability, and security notes.</div>',
        unsafe_allow_html=True,
    )

    left, right = st.columns([1, 1])

    with left:
        with st.expander("Telemetry Data Contract", expanded=True):
            st.write("Example device event:")
            st.code(
                """{
  "device_id": "ENG-0012",
  "ts": "2026-02-14T23:10:15.123Z",
  "site": "SAN_DIEGO_PLANT_1",
  "sensor_type": "vibration",
  "value": 0.83,
  "unit": "g",
  "rpm": 14120,
  "temp_c": 78.2
}""",
                language="json",
            )
            st.write("Normalized record after validation/enrichment:")
            st.code(
                """{
  "event_id": "uuid",
  "device_id": "ENG-0012",
  "event_ts": "2026-02-14T23:10:15.123Z",
  "ingest_ts": "2026-02-14T23:10:15.500Z",
  "site": "SAN_DIEGO_PLANT_1",
  "sensor_type": "vibration",
  "value_double": 0.83,
  "unit": "g",
  "rpm": 14120,
  "temp_c": 78.2,
  "quality_flags": []
}""",
                language="json",
            )

        with st.expander("Processing & KPIs", expanded=False):
            st.markdown(
                """
**Windowed KPIs (per device + sensor type)**  
- 1-minute tumbling window: avg/min/max/stddev  
- 5-minute sliding window: avg/p95/anomaly rate  

**Detection**  
- Threshold-based (e.g., temp > 90°C, vibration > 1.2g)  
- Statistical (rolling mean/stddev, z-score)  

**Outputs**  
- Aggregates → Timestream (`telemetry_agg`)  
- Alerts → Timestream (`telemetry_alerts`) + SNS  
"""
            )

    with right:
        with st.expander("Scaling & Partitioning", expanded=True):
            st.markdown(
                """
- Partition key: **device_id** (preserves per-device ordering)  
- Kinesis scaling: increase shard count as events/sec grows  
- Flink: stateful processing with checkpointing for robust windowing  
"""
            )

        with st.expander("Storage Model", expanded=False):
            st.markdown(
                """
**S3 (raw archive)**  
- Immutable storage for audit + replay/backfill  
- Example prefix:
  - `s3://bucket/iot/raw/yyyy=YYYY/mm=MM/dd=DD/hh=HH/...`

**Timestream (time-series queries)**  
- `telemetry_raw_curated` (recent curated events)  
- `telemetry_agg` (windowed KPIs)  
- `telemetry_alerts` (anomalies)  
"""
            )

        with st.expander("Security & Reliability", expanded=False):
            st.markdown(
                """
**Security**
- Device authentication via **X.509 certificates** (IoT Core)  
- Least-privilege IAM roles per service  
- Encryption at rest for streams and storage  

**Reliability**
- Replayability: **S3 raw archive** + stream reprocessing  
- Observability: CloudWatch logs/metrics for throughput, lag, errors, alert rate  
"""
            )

elif page == "Dashboard Views":
    st.markdown('<div class="section-title slide-in">Dashboard Views</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub slide-in">What operators and analysts can monitor using this architecture.</div>',
        unsafe_allow_html=True,
    )

    a, b = st.columns(2)

    with a:
        st.markdown("### Live Telemetry")
        st.markdown(
            """
- Last 5–15 minutes per device and sensor type  
- Auto-refresh charts for operational monitoring  
- Quick filters: site, device, sensor type  
"""
        )

        st.markdown("### Real-Time Aggregates")
        st.markdown(
            """
- 1-min and 5-min KPIs (avg/max/stddev/p95)  
- Compare devices, sites, and sensor types  
"""
        )

    with b:
        st.markdown("### Alerts Feed")
        st.markdown(
            """
- Latest anomalies and threshold breaches  
- Filter by severity, device, and time window  
- Links to historical context (recent readings)  
"""
        )

        st.markdown("### Device Health Summary")
        st.markdown(
            """
- Rank devices by anomaly count or deviation score  
- Identify top-risk assets quickly  
"""
        )

st.divider()
st.caption("IoT Streaming Analytics (AWS) — Architecture & Solution Blueprint")