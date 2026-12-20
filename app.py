import streamlit as st
import cv2
import tempfile
import os
import html
import pandas as pd

from collections import Counter
from modules.detector import detect_objects


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="NightGuard AI",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "results": None,
    "annotated_frames": [],
    "video_name": "",
    "navigation": "Dashboard"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# CYBERPUNK THEME
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Rajdhani:wght@400;500;600;700&display=swap');

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #050b14 !important;
    color: #e8faff !important;
    font-family: 'Rajdhani', sans-serif !important;
}

/* Main content text visibility */

[data-testid="stMarkdownContainer"] {
    color: #e8faff !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] em {
    color: #e8faff !important;
    opacity: 1 !important;
    visibility: visible !important;
}

/* Headings */

h1, h2, h3 {
    color: #00e5ff !important;
    font-family: 'Orbitron', sans-serif !important;
}

h4, h5, h6 {
    color: #a6ff00 !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #081522 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #e8faff !important;
}

/* Metrics */

[data-testid="stMetric"] {
    background: #0d1c2b !important;
    border: 1px solid #00e5ff66 !important;
    border-radius: 12px !important;
    padding: 18px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #a6ff00 !important;
}

[data-testid="stMetricValue"] {
    color: #00e5ff !important;
}

/* Alerts */

[data-testid="stAlert"] {
    background: #102235 !important;
    border: 1px solid #00e5ff66 !important;
    border-radius: 10px !important;
    color: #e8faff !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #e8faff !important;
    opacity: 1 !important;
    visibility: visible !important;
}

/* Cyber cards */

.cyber-card {
    background: linear-gradient(135deg, #0d1c2b, #102b3c) !important;
    border: 1px solid #00e5ff66 !important;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 15px;
}

.cyber-card h3 {
    color: #00e5ff !important;
    font-size: 20px;
    visibility: visible !important;
}

.cyber-card p {
    color: #e8faff !important;
    font-size: 17px;
    opacity: 1 !important;
    visibility: visible !important;
}

/* Hero */

.hero {
    background: linear-gradient(120deg, #071522, #073b4c) !important;
    border: 1px solid #00e5ff;
    border-radius: 18px;
    padding: 32px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #00e5ff !important;
}

.hero h3 {
    color: #a6ff00 !important;
}

.hero p {
    color: #e8faff !important;
    font-size: 18px;
}

/* Dataframe */

[data-testid="stDataFrame"] {
    background: #0d1c2b !important;
    border: 1px solid #00e5ff55 !important;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #007c91, #00bfa5) !important;
    color: white !important;
    border: 1px solid #00e5ff !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
}

.stButton > button p,
.stDownloadButton > button p {
    color: white !important;
}

/* Progress bar */

[data-testid="stProgressBar"] > div {
    background-color: #102b3c !important;
}

[data-testid="stProgressBar"] > div > div {
    background-color: #00e5ff !important;
}

/* Footer */

.ng-footer {
    text-align: center;
    color: #00e5ff !important;
    font-weight: 700;
    padding: 12px;
}

.ng-footer-sub {
    text-align: center;
    color: #b9d5df !important;
    padding-bottom: 10px;
}

hr {
    border-color: #00e5ff55 !important;
}
/* FIX WHITE MESSAGE BOX OVERLAY */

[data-testid="stAlert"],
[data-testid="stAlert"] > div,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    background: #102235 !important;
    background-color: #102235 !important;
    color: #e8faff !important;
    opacity: 1 !important;
    visibility: visible !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #e8faff !important;
    opacity: 1 !important;
    visibility: visible !important;
    -webkit-text-fill-color: #e8faff !important;
}

/* Remove unwanted white overlay from message content */

[data-testid="stAlert"]::before,
[data-testid="stAlert"]::after {
    background: transparent !important;
}

/* About page disclaimer */

[data-testid="stAlert"] {
    border: 1px solid #00e5ff !important;
    border-radius: 10px !important;
    padding: 12px !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# REUSABLE CYBER CARD
# ==================================================

def cyber_card(title, description):

    safe_title = html.escape(str(title))
    safe_description = html.escape(str(description))

    st.markdown(f"""
    <div class="cyber-card">
        <h3>{safe_title}</h3>
        <p>{safe_description}</p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <h1 style="text-align:center;">🌙 NIGHTGUARD</h1>

    <p style="text-align:center;color:#a6ff00 !important;font-weight:700;">
        AI SURVEILLANCE SYSTEM
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Video Detection",
            "Results",
            "Analytics",
            "About"
        ],
        key="navigation"
    )

    st.divider()

    st.markdown("""
    <div style="text-align:center;">
        <p style="color:#00e5ff !important;">SYSTEM STATUS</p>
        <h3 style="color:#a6ff00 !important;">● ONLINE</h3>
        <p style="color:#e8faff !important;">NightGuard AI v1.0</p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🌙 NIGHTGUARD AI</h1>
        <h3>ADAPTIVE LOW-LIGHT ROAD HAZARD DETECTION</h3>
        <p>
            AI-powered road video analysis system designed
            to identify people and vehicles from uploaded footage.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("SYSTEM OVERVIEW")

    result = st.session_state.results

    total = result["total"] if result else 0
    frames = result["frames"] if result else 0
    categories = len(result["counts"]) if result else 0

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Detection Count", total)
    c2.metric("Frames Analyzed", frames)
    c3.metric("Object Categories", categories)
    c4.metric("System Status", "Ready")

    st.divider()
    st.subheader("DETECTION MODULES")

    col1, col2 = st.columns(2)

    with col1:
        cyber_card(
            "🚗 Vehicle Detection",
            "Detects cars, buses, trucks and motorcycles from uploaded road videos."
        )

    with col2:
        cyber_card(
            "🧍 Human Detection",
            "Identifies people appearing in analyzed video frames."
        )

    col3, col4 = st.columns(2)

    with col3:
        cyber_card(
            "🚲 Road User Detection",
            "Identifies bicycles and supported road users."
        )

    with col4:
        cyber_card(
            "📊 Result Analysis",
            "Displays detection summaries and category-wise analytics."
        )


# ==================================================
# VIDEO DETECTION
# ==================================================

elif page == "Video Detection":

    st.title("🎥 VIDEO DETECTION")

    st.write(
        "Upload a road video to analyze people and vehicles "
        "using the NightGuard AI detection model."
    )

    cyber_card(
        "📁 Upload Road Video",
        "Supported formats: MP4, AVI, MOV"
    )

    video_file = st.file_uploader(
        "Upload Road Video",
        type=["mp4", "avi", "mov"],
        key="road_video_uploader"
    )

    if video_file is not None:

        st.success("Video uploaded successfully!")

        st.video(video_file.getvalue())

        st.divider()

        if st.button(
            "🚀 START AI DETECTION",
            use_container_width=True
        ):

            temp_path = None
            cap = None

            st.session_state.results = None
            st.session_state.annotated_frames = []

            try:

                extension = (
                    os.path.splitext(video_file.name)[1] or ".mp4"
                )

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=extension
                ) as temp_video:

                    temp_video.write(video_file.getvalue())
                    temp_path = temp_video.name

                cap = cv2.VideoCapture(temp_path)

                if not cap.isOpened():

                    st.error(
                        "Unable to open this video. Please try another video."
                    )

                else:

                    total_video_frames = int(
                        cap.get(cv2.CAP_PROP_FRAME_COUNT)
                    )

                    fps = cap.get(cv2.CAP_PROP_FPS)

                    if fps <= 0:
                        fps = 25

                    st.info(
                        f"Video: {video_file.name} | "
                        f"FPS: {fps:.1f} | "
                        f"Total frames: {total_video_frames}"
                    )

                    progress = st.progress(0)
                    status = st.empty()

                    all_detections = []
                    preview_frames = []

                    analyzed_frames = 0
                    frame_index = 0

                    while True:

                        success, frame = cap.read()

                        if not success:
                            break

                        # Analyze every second frame

                        if frame_index % 2 == 0:

                            annotated, detections = detect_objects(frame)

                            if annotated is None:
                                raise ValueError(
                                    "Detector did not return an annotated frame."
                                )

                            if not isinstance(detections, list):
                                raise ValueError(
                                    "Detector must return a list of detections."
                                )

                            for item in detections:

                                record = item.copy()

                                record["frame"] = frame_index + 1

                                record["timestamp"] = round(
                                    frame_index / fps, 2
                                )

                                all_detections.append(record)

                            analyzed_frames += 1

                            if len(preview_frames) < 6:
                                preview_frames.append(annotated.copy())

                        frame_index += 1

                        if total_video_frames > 0:

                            progress.progress(
                                min(
                                    frame_index / total_video_frames,
                                    1.0
                                )
                            )

                        if frame_index % 20 == 0:

                            status.write(
                                f"Analyzing frame {frame_index} "
                                f"of {total_video_frames}..."
                            )

                    cap.release()
                    cap = None

                    counts = Counter(
                        item["label"] for item in all_detections
                    )

                    st.session_state.results = {
                        "total": len(all_detections),
                        "frames": analyzed_frames,
                        "counts": dict(counts),
                        "detections": all_detections,
                        "video_name": video_file.name
                    }

                    st.session_state.annotated_frames = preview_frames
                    st.session_state.video_name = video_file.name

                    progress.progress(1.0)

                    status.success(
                        "Video analysis completed successfully!"
                    )

                    st.success(
                        "AI detection completed successfully!"
                    )

                    st.info(
                        f"Total detections: {len(all_detections)} | "
                        f"Frames analyzed: {analyzed_frames}"
                    )

                    if not all_detections:

                        st.warning(
                            "No supported objects were detected. "
                            "Try a clearer road video."
                        )

            except Exception as e:

                st.error(f"Detection error: {str(e)}")

            finally:

                if cap is not None:
                    cap.release()

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

    # Annotated frame preview

    if st.session_state.annotated_frames:

        st.divider()

        st.subheader("🖼️ DETECTED FRAME PREVIEW")

        st.write(
            "AI-annotated frames with bounding boxes, "
            "object labels and confidence scores."
        )

        for i, frame in enumerate(
            st.session_state.annotated_frames
        ):

            st.markdown(f"**Analyzed Frame {i + 1}**")

            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            st.image(
                rgb_frame,
                use_container_width=True
            )


# ==================================================
# RESULTS
# ==================================================

elif page == "Results":

    st.title("📋 DETECTION RESULTS")

    result = st.session_state.results

    if result is None:

        st.info(
            "No detection results available. "
            "Please upload and analyze a video first."
        )

    else:

        st.success("Analysis results are ready!")

        cyber_card(
            "📹 VIDEO INFORMATION",
            f"Video Name: {result['video_name']} | "
            f"Frames Analyzed: {result['frames']}"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Detections", result["total"])
        c2.metric("Frames Analyzed", result["frames"])
        c3.metric(
            "Object Categories",
            len(result["counts"])
        )

        st.divider()

        st.subheader("OBJECT DETECTION SUMMARY")

        if result["counts"]:

            for label, count in result["counts"].items():

                cyber_card(
                    f"🔍 {label.upper()}",
                    f"{count} frame-level detections"
                )

        else:

            st.warning(
                "No supported objects were detected in the analyzed frames."
            )

        st.divider()

        st.subheader("DETECTION RECORDS")

        if result["detections"]:

            detection_df = pd.DataFrame(
                result["detections"]
            )

            st.dataframe(
                detection_df,
                use_container_width=True,
                hide_index=True
            )

            csv_data = detection_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="⬇️ DOWNLOAD DETECTION REPORT",
                data=csv_data,
                file_name="nightguard_detection_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            st.info(
                "No detection records available to display."
            )


# ==================================================
# ANALYTICS
# ==================================================

elif page == "Analytics":

    st.title("📊 DETECTION ANALYTICS")

    result = st.session_state.results

    if result is None:

        st.info(
            "Analyze a video first to view detection analytics."
        )

    elif not result["counts"]:

        st.warning(
            "No object detections available for analytics."
        )

    else:

        st.subheader("CATEGORY-WISE DETECTION COUNT")

        chart_data = pd.DataFrame(
            list(result["counts"].items()),
            columns=["Object", "Detections"]
        )

        st.bar_chart(
            chart_data,
            x="Object",
            y="Detections",
            color="#00e5ff"
        )

        st.divider()

        st.subheader("DETECTION DATA TABLE")

        st.dataframe(
            chart_data,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("ANALYTICS SUMMARY")

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Objects Detected",
            result["total"]
        )

        col2.metric(
            "Different Categories",
            len(result["counts"])
        )

        st.divider()

        st.subheader("OBJECT DISTRIBUTION")

        for label, count in result["counts"].items():

            percentage = (
                count / result["total"] * 100
                if result["total"] > 0 else 0
            )

            st.markdown(
                f"**{label.upper()} — {percentage:.1f}%**"
            )

            st.progress(
                int(round(percentage))
            )


# ==================================================
# ABOUT
# ==================================================

elif page == "About":

    st.title("ℹ️ ABOUT NIGHTGUARD AI")

    cyber_card(
        "🌙 NightGuard AI",
        "NightGuard AI is an AI-based road video analysis "
        "prototype designed to detect people and vehicles "
        "in uploaded road footage."
    )

    st.subheader("PROJECT DESCRIPTION")

    st.write(
        "The system uses computer vision and a YOLO object "
        "detection model to identify supported road users "
        "and display annotated video frames."
    )

    st.write(
        "It processes uploaded road videos, identifies "
        "supported object categories and generates "
        "detection summaries for further analysis."
    )

    st.divider()

    st.subheader("TECHNOLOGY STACK")

    technologies = [
        "Python",
        "Streamlit",
        "OpenCV",
        "YOLOv8",
        "ByteTrack",
        "Computer Vision",
        "Pandas"
    ]

    tech_col1, tech_col2 = st.columns(2)

    midpoint = (len(technologies) + 1) // 2

    with tech_col1:

        for technology in technologies[:midpoint]:

            cyber_card(
                "⚙️ " + technology,
                "Used in the NightGuard AI application."
            )

    with tech_col2:

        for technology in technologies[midpoint:]:

            cyber_card(
                "💻 " + technology,
                "Supports video analysis and detection."
            )

    st.divider()

    st.subheader("SUPPORTED OBJECTS")

    object_col1, object_col2 = st.columns(2)

    with object_col1:

        cyber_card("🚶 Person", "Human detection")
        cyber_card("🚲 Bicycle", "Bicycle detection")
        cyber_card("🚗 Car", "Car detection")

    with object_col2:

        cyber_card("🏍️ Motorcycle", "Motorcycle detection")
        cyber_card("🚌 Bus", "Bus detection")
        cyber_card("🚚 Truck", "Truck detection")

    st.divider()

    st.subheader("PROJECT PURPOSE")

    cyber_card(
        "🎯 Our Mission",
        "The purpose of NightGuard AI is to demonstrate "
        "how computer vision can support road-scene analysis "
        "through uploaded video footage, helping identify "
        "people and vehicles in different road environments."
    )

    st.info(
        "NightGuard AI is an educational prototype. "
        "It is not a certified road-safety or real-time warning system."
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="ng-footer">
    NIGHTGUARD AI | CYBERPUNK COMMAND CENTER
</div>

<div class="ng-footer-sub">
    AI-Powered Road Video Analysis Prototype
</div>
""", unsafe_allow_html=True)