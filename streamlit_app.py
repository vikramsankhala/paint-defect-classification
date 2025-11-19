import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

st.set_page_config(page_title="Automated Paint Defect Classification Taxonomy", layout="wide")

# Try to load image, but don't fail if URL is broken
try:
    st.image("https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png", width=120)
except:
    pass

st.title("Advanced Automotive Paint Defect Classification Taxonomy 🚗")

st.markdown("""
This taxonomy presents a unified and advanced approach to defect detection, AI analysis, and robotic remediation in automotive paint inspection systems. Each defect is described along with detection sensors, data representation, AI technique used, and an outline of the robotic or manual repair process.

---
""")

# Data – summarized from the attached MD file
taxonomy_data = [
    ["Scratch", "Linear surface damage, depth 5–500μm; can be critical. Often caused by contact, material handling, or abrasive particles.",
     "3D scanner, camera", "Mesh curvature, RGB", "MeshCNN/PointNet (mesh), CNN (2D image)",
     "Robotic sanding/polishing; fine abrasive refinement; verify removal via profilometry"],
    ["Dent", "Localized depression, smooth boundary. Typically from impact, handling error, or process anomaly.",
     "3D scanner, stereo vision", "Mesh topology, curvature", "MeshCNN/PointNet",
     "Controlled filling and robotic sanding, polishing to restore original contour"],
    ["Waviness", "Long-wavelength undulations, visible as “rippling.” Process-induced, e.g., improper curing or coating thickness.",
     "3D scanner", "Mesh spectrum analysis", "MeshCNN, Fourier/deep learning",
     "Automated sanding over broad region to flatten; verify by curvature map"],
    ["Orange Peel", "Rough texture resembling fruit skin; micro-roughness on finished surface.",
     "3D scanner, gloss meter", "Mesh frequency analysis, gloss profile", "MeshCNN, CNN (texture)",
     "Robotic micro-sanding followed by polishing; check gloss and roughness"],
    ["Bubble/Blister", "Small, raised dome caused by trapped air/solvent; defects may be surface or sub-surface.",
     "3D scanner, hyperspectral", "Mesh 3D, spectral vector", "MeshCNN + Spectral CNN",
     "Sand through blister, clean, respray affected area, verify via 3D measurement"],
    ["Crack", "Thin, elongated separation in paint or substrate; can propagate.",
     "3D scanner, camera", "Mesh edges, pixel feature", "MeshCNN, GNN (for mapping spread)",
     "Fill and recoat (spot repair); sanding if shallow, bodywork if deep"],
    ["Pigment Issue (Color Mismatch)", "Color not matching spec, visible in Delta-E color space. Batch variation or poor mixing.",
     "Hyperspectral camera", "Spectral vector, 2D projection", "Spectral CNN, Transformer",
     "Color match analysis, micro-spray touch-up and blending; verify via colorimeter"],
    ["Metallic Flake Issue", "Irregular sparkle or orientation of metallic pigment in coating.",
     "Hyperspectral camera", "Spectral signature, texture", "Spectral CNN, Transformer",
     "Recoat or blend; adjust spray angle or process parameters"],
    ["Dirt/Nib Inclusion", "Small raised particles (dust, debris) embedded or on surface.",
     "3D scanner, camera", "Mesh bump, RGB/local area", "MeshCNN, CNN",
     "Micro-sanding to remove; clean area, recoat or polish as needed"],
    ["Contamination", "Foreign material not part of paint system—oil, silicone, fibers.",
     "Hyperspectral, 3D scanner", "Spectral anomaly, mesh region", "Spectral CNN, anomaly detection",
     "Removal by sanding/wipe; area cleaning, localized repaint"],
    ["Fisheye", "Circular crater, often due to oil/silicone/water contamination.",
     "Camera, spectral", "2D/3D crater geometry, spectral dip", "CNN, MeshCNN",
     "Spot sanding, cleaning, fill, touch-up spray; verify with 3D profile"],
    ["Run/Sag", "Gravity-induced, uneven paint flow; visible as ‘drips’ or thick trails.",
     "3D scanner, camera", "Depth/curvature profile, 2D", "MeshCNN/PointNet, CNN",
     "Localized sanding, releveling, polishing, painting to smooth out area"],
    ["Dry Spray", "Powdery matte texture due to poor atomization or excessive air flow.",
     "Gloss meter, spectral, camera", "Gloss loss, 2D texture", "CNN, spectral analysis",
     "Light sanding and reclear, re-spray with optimized parameters"],
    ["Overspray", "Paint outside target area, causing undesired texture/color.",
     "Camera, spectral", "RGB/spectral area region", "CNN, anomaly detection/Transformer",
     "Clean/remove, polish, possibly light sanding; micro-blending if needed"],
    ["Water Spot", "Circular stain from water evaporation, leaves residue.",
     "Camera, spectral", "2D projection, spectral", "CNN, spectral anomaly",
     "Polishing, cleaning, spot blending"],
    ["Polishing Residue", "Residual compound left behind after surface polishing.",
     "Camera, gloss meter", "Gloss/2D pattern", "CNN, gloss thresholding",
     "Cleaning/buffing with clean pad, verify via gloss meter"],
    ["Adhesion Failure", "Peeling or delamination of coating layers.",
     "3D scanner, camera, spectral", "Mesh separation, spec. delta", "MeshCNN, Transformer",
     "Remove loose paint, surface prep, refinish and cure, verify bond by probe"]
]
df = pd.DataFrame(taxonomy_data, columns=[
    "Defect Category", "Description & Nature", "Sensor(s)", "Representation", "AI Technique", "Repair Algorithm Summary"
])

st.dataframe(df, use_container_width=True)

st.markdown("---")
st.header("Comparison: State-of-the-Art in Premium Automotive Global Companies")

st.markdown("""
- **BMW, Mercedes-Benz, Audi, Porsche:**  
  Use multi-modal sensor arrays—3D laser/structured-light scanners, hyperspectral & multispectral cameras, gloss/texture sensors. Pixel-to-mesh data fusion is combined with high-frequency inline inspection.
- **AI/ML Methods:**  
  Employ CNNs, MeshCNN/PointNet for segmentation, transformers for global context, and stacking/ensemble learning for maximum accuracy.
- **Digital Twin Integration:**  
  Premium OEMs maintain high-resolution digital twins with per-panel defect histories directly linked into MES and plant traceability systems.
- **Repair Automation:**  
  Robotic sanding, multi-axis polishing, precise spot coating, and AR/digital overlays for human-in-the-loop repair verification.
- **Process Analytics:**  
  Real-time defect heatmaps, predictive quality analytics, and closed-loop feedback to painting robots and process parameters.
- **Competitive Edge:**  
  This taxonomy and approach are fully aligned with (and in some aspects ahead of) the most advanced, fully automated inspection and rework pipelines now deployed in premium segment plants globally.

---
""")

st.success("This taxonomy and architecture enable AI-driven, explainable, and actionable paint quality control on par with the best global practices, while providing fine-grained defect detection, reasoning, and robust integration with modern MES and robotics technologies.")

st.markdown("---")
st.header("3D Defect Visualizations & Simulations")

# Sidebar for defect selection
selected_defect = st.sidebar.selectbox(
    "Select Defect Type to Visualize",
    options=[row[0] for row in taxonomy_data],
    index=0
)

# Get selected defect details
defect_info = next((row for row in taxonomy_data if row[0] == selected_defect), None)

if defect_info:
    st.subheader(f"3D Visualization: {selected_defect}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"**Description:** {defect_info[1]}")
        st.markdown(f"**Sensor(s):** {defect_info[2]}")
        st.markdown(f"**Representation:** {defect_info[3]}")
        st.markdown(f"**AI Technique:** {defect_info[4]}")
        st.markdown(f"**Repair:** {defect_info[5]}")
    
    with col2:
        # Generate 3D surface based on defect type
        x = np.linspace(-5, 5, 50)
        y = np.linspace(-5, 5, 50)
        X, Y = np.meshgrid(x, y)
        
        # Create different 3D surfaces based on defect type
        if "Scratch" in selected_defect:
            Z = 0.1 * np.exp(-((X-1)**2 + (Y-1)**2)) - 0.3 * np.exp(-((X-1)**2 + (Y-1)**2)/0.5) * (np.abs(X-1) < 0.5)
            title_3d = "3D Scratch Profile (Depth: 5-500μm)"
        elif "Dent" in selected_defect:
            Z = -0.5 * np.exp(-((X)**2 + (Y)**2)/2)
            title_3d = "3D Dent Depression"
        elif "Waviness" in selected_defect:
            Z = 0.3 * np.sin(0.8*X) * np.cos(0.8*Y)
            title_3d = "3D Waviness Pattern (Long-wavelength Undulations)"
        elif "Orange Peel" in selected_defect:
            Z = 0.1 * (np.sin(5*X) * np.sin(5*Y) + np.random.randn(50, 50) * 0.05)
            title_3d = "3D Orange Peel Texture (Micro-roughness)"
        elif "Bubble" in selected_defect or "Blister" in selected_defect:
            Z = 0.4 * np.exp(-((X)**2 + (Y)**2)/1.5)
            title_3d = "3D Bubble/Blister Dome"
        elif "Crack" in selected_defect:
            Z = np.zeros_like(X)
            # Create crack pattern
            mask = np.abs(Y) < 0.2
            Z[mask] = -0.2
            title_3d = "3D Crack Separation"
        elif "Run" in selected_defect or "Sag" in selected_defect:
            Z = 0.3 * np.exp(-((X)**2)/2) * (Y > 0) * np.exp(-Y/2)
            title_3d = "3D Run/Sag Profile (Gravity-induced Flow)"
        elif "Fisheye" in selected_defect:
            Z = -0.4 * np.exp(-((X)**2 + (Y)**2)/1.2)
            title_3d = "3D Fisheye Crater"
        else:
            # Default surface with some variation
            Z = 0.2 * np.sin(X) * np.cos(Y) + 0.1 * np.random.randn(50, 50) * 0.1
            title_3d = f"3D {selected_defect} Surface Profile"
        
        # Create 3D surface plot
        fig_3d = go.Figure(data=[go.Surface(
            z=Z,
            x=X,
            y=Y,
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Height (μm)")
        )])
        
        fig_3d.update_layout(
            title=title_3d,
            scene=dict(
                xaxis_title="X (mm)",
                yaxis_title="Y (mm)",
                zaxis_title="Height (μm)",
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.2))
            ),
            height=500,
            margin=dict(l=0, r=0, t=50, b=0)
        )
        
        st.plotly_chart(fig_3d, use_container_width=True)

# Simulation section
st.markdown("---")
st.header("Defect Detection & Repair Simulation")

sim_col1, sim_col2 = st.columns([1, 2])

with sim_col1:
    simulation_type = st.selectbox(
        "Simulation Type",
        ["Detection Process", "Repair Process", "Quality Verification"],
        index=0
    )
    
    if simulation_type == "Detection Process":
        detection_speed = st.slider("Scanning Speed (mm/s)", 10, 100, 50)
        sensor_resolution = st.slider("Sensor Resolution (μm)", 1, 50, 10)
    elif simulation_type == "Repair Process":
        repair_speed = st.slider("Repair Speed (mm/s)", 5, 50, 20)
        repair_passes = st.slider("Number of Passes", 1, 5, 2)
    else:
        quality_threshold = st.slider("Quality Threshold (%)", 80, 100, 95)

with sim_col2:
    if simulation_type == "Detection Process":
        # Simulate detection process
        time_steps = np.linspace(0, 10, 100)
        detection_progress = 1 - np.exp(-time_steps * detection_speed / 50)
        sensor_accuracy = 100 - (sensor_resolution / 50) * 20
        
        fig_detection = go.Figure()
        fig_detection.add_trace(go.Scatter(
            x=time_steps,
            y=detection_progress * 100,
            mode='lines',
            name='Detection Progress',
            line=dict(color='blue', width=3)
        ))
        fig_detection.add_hline(
            y=sensor_accuracy,
            line_dash="dash",
            line_color="red",
            annotation_text=f"Accuracy: {sensor_accuracy:.1f}%"
        )
        fig_detection.update_layout(
            title="Real-time Defect Detection Simulation",
            xaxis_title="Time (seconds)",
            yaxis_title="Progress / Accuracy (%)",
            height=400
        )
        st.plotly_chart(fig_detection, use_container_width=True)
        
        st.info(f"**Simulation Results:** Detection completed in {time_steps[-1]:.1f}s with {sensor_accuracy:.1f}% accuracy at {sensor_resolution}μm resolution.")
    
    elif simulation_type == "Repair Process":
        # Simulate repair process
        time_steps = np.linspace(0, 20, 100)
        repair_progress = np.minimum(1.0, time_steps / (20 / repair_passes))
        surface_quality = 100 * (1 - np.exp(-repair_progress * repair_speed / 20))
        
        fig_repair = go.Figure()
        fig_repair.add_trace(go.Scatter(
            x=time_steps,
            y=repair_progress * 100,
            mode='lines',
            name='Repair Progress',
            line=dict(color='green', width=3)
        ))
        fig_repair.add_trace(go.Scatter(
            x=time_steps,
            y=surface_quality,
            mode='lines',
            name='Surface Quality',
            line=dict(color='orange', width=3, dash='dash')
        ))
        fig_repair.update_layout(
            title="Robotic Repair Process Simulation",
            xaxis_title="Time (seconds)",
            yaxis_title="Progress / Quality (%)",
            height=400
        )
        st.plotly_chart(fig_repair, use_container_width=True)
        
        final_quality = surface_quality[-1]
        st.info(f"**Simulation Results:** Repair completed in {time_steps[-1]:.1f}s with {final_quality:.1f}% surface quality after {repair_passes} passes.")
    
    else:
        # Simulate quality verification
        verification_steps = np.linspace(0, 5, 50)
        quality_measurements = quality_threshold + (100 - quality_threshold) * (1 - np.exp(-verification_steps)) + np.random.randn(50) * 2
        
        fig_quality = go.Figure()
        fig_quality.add_trace(go.Scatter(
            x=verification_steps,
            y=quality_measurements,
            mode='lines+markers',
            name='Quality Measurement',
            line=dict(color='purple', width=2),
            marker=dict(size=4)
        ))
        fig_quality.add_hline(
            y=quality_threshold,
            line_dash="dash",
            line_color="red",
            annotation_text=f"Threshold: {quality_threshold}%"
        )
        fig_quality.update_layout(
            title="Post-Repair Quality Verification",
            xaxis_title="Measurement Point",
            yaxis_title="Quality Score (%)",
            height=400
        )
        st.plotly_chart(fig_quality, use_container_width=True)
        
        avg_quality = np.mean(quality_measurements)
        passed = avg_quality >= quality_threshold
        status = "✅ PASSED" if passed else "❌ FAILED"
        st.info(f"**Verification Results:** Average quality: {avg_quality:.1f}% - {status}")

# 3D Point Cloud Visualization
st.markdown("---")
st.header("3D Point Cloud Visualization")

point_cloud_type = st.selectbox(
    "Point Cloud Type",
    ["Scratch Detection", "Dent Analysis", "Surface Mesh", "Spectral Mapping"],
    index=0
)

# Generate point cloud data
n_points = 1000
if point_cloud_type == "Scratch Detection":
    x_pc = np.random.randn(n_points) * 3
    y_pc = np.random.randn(n_points) * 3
    z_pc = -0.2 * np.exp(-((x_pc-1)**2 + (y_pc-1)**2)/2) * (np.abs(x_pc-1) < 1)
    colors = np.abs(z_pc)
    title_pc = "3D Point Cloud: Scratch Detection"
elif point_cloud_type == "Dent Analysis":
    x_pc = np.random.randn(n_points) * 3
    y_pc = np.random.randn(n_points) * 3
    z_pc = -0.5 * np.exp(-((x_pc)**2 + (y_pc)**2)/2)
    colors = np.abs(z_pc)
    title_pc = "3D Point Cloud: Dent Analysis"
elif point_cloud_type == "Surface Mesh":
    x_pc = np.random.randn(n_points) * 3
    y_pc = np.random.randn(n_points) * 3
    z_pc = 0.2 * np.sin(x_pc) * np.cos(y_pc) + np.random.randn(n_points) * 0.05
    colors = z_pc
    title_pc = "3D Point Cloud: Surface Mesh"
else:
    x_pc = np.random.randn(n_points) * 3
    y_pc = np.random.randn(n_points) * 3
    z_pc = np.random.randn(n_points) * 0.1
    colors = np.sqrt(x_pc**2 + y_pc**2 + z_pc**2)
    title_pc = "3D Point Cloud: Spectral Mapping"

fig_pc = go.Figure(data=[go.Scatter3d(
    x=x_pc,
    y=y_pc,
    z=z_pc,
    mode='markers',
    marker=dict(
        size=3,
        color=colors,
        colorscale='Viridis',
        showscale=True,
        colorbar=dict(title="Intensity")
    )
)])

fig_pc.update_layout(
    title=title_pc,
    scene=dict(
        xaxis_title="X (mm)",
        yaxis_title="Y (mm)",
        zaxis_title="Z (μm)",
        camera=dict(eye=dict(x=1.5, y=1.5, z=1.2))
    ),
    height=600
)

st.plotly_chart(fig_pc, use_container_width=True)

# Statistics and Analytics
st.markdown("---")
st.header("Defect Statistics & Analytics")

# Create statistics from taxonomy data
sensor_counts = {}
ai_techniques = {}
for row in taxonomy_data:
    sensors = row[2].split(", ")
    for sensor in sensors:
        sensor_counts[sensor] = sensor_counts.get(sensor, 0) + 1
    
    techniques = row[4].split(", ")
    for tech in techniques:
        tech_clean = tech.split("(")[0].strip()
        ai_techniques[tech_clean] = ai_techniques.get(tech_clean, 0) + 1

col_stat1, col_stat2 = st.columns(2)

with col_stat1:
    fig_sensors = px.bar(
        x=list(sensor_counts.keys()),
        y=list(sensor_counts.values()),
        title="Sensor Usage Distribution",
        labels={"x": "Sensor Type", "y": "Count"}
    )
    fig_sensors.update_layout(height=400)
    st.plotly_chart(fig_sensors, use_container_width=True)

with col_stat2:
    fig_ai = px.pie(
        values=list(ai_techniques.values()),
        names=list(ai_techniques.keys()),
        title="AI Technique Distribution"
    )
    fig_ai.update_layout(height=400)
    st.plotly_chart(fig_ai, use_container_width=True)

# Technology Comparison Section
st.markdown("---")
st.header("🏆 Technology Comparison: Top 7 Global Premium OEMs vs Advanced System")

st.markdown("""
This section provides a detailed comparison of **Automated Paint Defect Inspection and Remediation** technologies 
used by the top 7 global premium car manufacturers (**BMW, Mercedes-Benz, Audi, Lexus, Porsche, Rolls-Royce, Tesla**) 
for their flagship products, directly against our advanced technology. The comparison covers **quality, speed, efficiency, price, and ROI**.
""")

# OEM Technologies Section
st.subheader("1. Global Premium OEM Technologies and Practices (2025)")

oem_tabs = st.tabs(["BMW", "Mercedes-Benz", "Audi", "Lexus", "Porsche", "Rolls-Royce", "Tesla"])

with oem_tabs[0]:  # BMW
    st.markdown("""
    #### **BMW**
    
    - **Automated Surface Processing** uses deflectometry, large monitors projecting geometric patterns, scanned by cameras, 
      identifying microscopic paint variations. Data is processed with AI to guide robotic repairs, creating digital twins for each vehicle.
    
    - **Production throughput:** Up to 1000 vehicles/day.
    
    - **Inspection Cycle Time:** <120 seconds per car (full-surface).
    
    - **Quality:** Repeatable, objective, ~99% detection for topcoat defects.
    
    - **Representative Video:** [BMW Flagship Paint Inspection](https://www.youtube.com/watch?v=B7mMaL5feYs)
    """)
    st.info("**Key References:** [BMW Automated Surface Processing](https://www.press.bmwgroup.com/global/article/detail/T0411621EN/automated-surface-processing-at-bmw-group-plant-regensburg-%E2%80%93-trio-of-digital-paint-shop-processes?language=en) | [BMW Metrology](https://metrology.news/bmws-automated-vehicle-surface-processing/)")

with oem_tabs[1]:  # Mercedes-Benz
    st.markdown("""
    #### **Mercedes-Benz**
    
    - Combination of manual surface pre-inspection and robotic correction, high-temperature curing, electrostatic spray, 
      with authorized service centers for defect correction; gradual transition to more automated digital inspection.
    
    - **Ceramic coatings** and paint protection are added for flagship models.
    
    - **Quality:** Expert color matching, but repair latency is longer and rework is expensive.
    
    - **Representative Image:** [Mercedes S-Class Paint Inspection](https://www.carvaidya.com/mercedes-benz+s-class+pre-delivery-inspection-pdi+in-jalgaon)
    """)
    st.info("**Key Features:** High-quality manual processes with gradual automation adoption")

with oem_tabs[2]:  # Audi
    st.markdown("""
    #### **Audi**
    
    - Automated high-speed camera scanning with deep learning systems, integrated real-time monitoring for defect classification 
      (often using Cognex, Keyence, Micro-Epsilon systems). Full digital MES integration is rolling out for highest models.
    
    - **Quality/Speed:** ~99% defect detection, <150 seconds per body.
    
    - **Representative Report:** [Audi Technology Report](https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:cf406917-e533-4731-a31d-2961afd3cbb0/original/as/audi-report-2023.pdf)
    """)
    st.info("**Key Features:** Advanced vision systems with deep learning integration")

with oem_tabs[3]:  # Lexus
    st.markdown("""
    #### **Lexus**
    
    - Multistage robot-assisted paint application, seamless color changes, multi-point inspection with RGB lighting, 
      final inspection detects sub-0.5mm defects. Still reliant on expert manual judgment for critical finish.
    
    - **Unique:** Self-healing clear coat on select models.
    
    - **Representative Article:** [Lexus Paint Inspection](https://mag.lexus.co.uk/lexus-paint/)
    """)
    st.info("**Key Features:** Self-healing clear coat technology, multi-stage robotic application")

with oem_tabs[4]:  # Porsche
    st.markdown("""
    #### **Porsche**
    
    - Fully automated robotic scanning (structured light, high-res cameras) for flagship cars, AI defect categorization, 
      direct defect localization for rapid on-line rectification.
    
    - **Inspection Cycle:** <100 seconds, over 100,000 data points per body.
    
    - **Quality:** Industry-best for consistency, <0.03mm defect detection.
    
    - **Representative Video:** [Porsche Paint Shop](https://www.youtube.com/watch?v=sAB-9Bvvm0Q)
    """)
    st.info("**Key References:** [Porsche AI Paint Detection](https://newsroom.porsche.com/en/2025/company/porsche-paint-shop-automatic-defect-detection-leipzig-38411.html) | [Porsche Metrology](https://metrology.news/porsche-automates-paint-inspection-with-ai-powered-robotic-system/)")

with oem_tabs[5]:  # Rolls-Royce
    st.markdown("""
    #### **Rolls-Royce**
    
    - Extensive manual correction, showroom-level surface correction with LED/IR inspection lighting and compounding, 
      high labor cost, extreme focus on bespoke finishes.
    
    - **Paint protection:** Up to 7 layers for special models.
    
    - **Representative Image:** [Rolls-Royce Phantom Detail](https://www.instagram.com/p/DAlCVynTYuA/)
    """)
    st.info("**Key Features:** Bespoke manual processes, extreme quality focus, high labor intensity")

with oem_tabs[6]:  # Tesla
    st.markdown("""
    #### **Tesla**
    
    - Automated robot paint but known issues with consistency, thinner paint layers, and variable defect rates (Model 3/Y). 
      Newer models improving with tighter process control, but still have elevated rework and finish issues.
    
    - **Inspection:** Combination of machine-vision and human inspection in Fremont/Shanghai plants.
    
    - **Representative Video:** [Tesla Paint Inspection](https://www.youtube.com/watch?v=-FgQ5d01SmE)
    """)
    st.info("**Key Features:** High automation with ongoing quality improvements")

# Advanced System Overview
st.markdown("---")
st.subheader("2. Advanced Automated System Overview")

with st.expander("🔬 Click to view detailed system capabilities", expanded=True):
    st.markdown("""
    #### **Integrated Multi-modal Inspection**
    - Concurrent laser/scanner 3D profiling, hyperspectral imaging, gloss/texture, and thickness mapping
    - Detects sub-millimeter and appearance defects invisible to single-mode systems
    
    #### **AI Fusion (MeshCNN, PointNet, Transformers)**
    - Ensemble neural networks fuse 3D/appearance data, classify/categorize defect types, and automatically rank severity
    - **Accuracy:** 97–99% for industrial benchmarks
    
    #### **Digital Twin Models**
    - Persistent virtual replicas of each panel, mesh-based defect annotation, lifecycle traceability
    - Instant AR/VR overlay for manual stations
    
    #### **Job Generation/MES/ERP Integration**
    - Smart defect-to-work order translation, constraint-based scheduling, and resource optimization
    
    #### **Robotic Remediation**
    - 6-axis arms, precision control (<0.03mm repeatability), adaptive force/torque for sanding, polishing, spraying
    - On-arm inline verification
    
    #### **Continuous Learning**
    - Models retrain monthly using labeled production data, self-improving system accuracy and repair ROI
    
    #### **Closed-loop Feedback**
    - Inline sensors verify post-repair results, triggering instant rework/adaptive process control
    """)

# System Benchmarks
st.markdown("#### **System Benchmarks**")
benchmark_cols = st.columns(4)
with benchmark_cols[0]:
    st.metric("Quality/Detection", "97–99.5%", "All defects")
with benchmark_cols[1]:
    st.metric("Inspection Speed", "200 panels/hour", "Very High")
with benchmark_cols[2]:
    st.metric("Repair Speed", "60 panels/hour", "High")
with benchmark_cols[3]:
    st.metric("Labor Reduction", "70%", "vs Traditional")

st.markdown("""
- **Efficiency:** 70% manual labor reduction, 50% cycle time reduction vs. traditional/manual systems
- **Price/ROI:** Typical payback in 18–36 months, $2–5M/year operational savings for high volume; scalable for mid/large plants
- **Consistency:** First-pass yield 95%+, ongoing improvement
""")

# Comparative Table
st.markdown("---")
st.subheader("3. Comparative Table — Technology vs Leading OEMs")

comparison_data = {
    "Brand": ["BMW", "Mercedes-Benz", "Audi", "Lexus", "Porsche", "Rolls-Royce", "Tesla", "**Your System**"],
    "Inspection Tech": [
        "AI/Deflectometry",
        "Hybrid/Manual+Robots",
        "Vision+AI",
        "RGB+Robot/Manual",
        "Structured Light+AI",
        "Manual/Bespoke",
        "Robot+Vision/Manual",
        "**Fusion Sensors+AI**"
    ],
    "Cycle Time": ["120s", ">180s", "150s", ">180s", "72–100s", ">3600s", "120–300s", "**18–30s**"],
    "Detection Quality": ["~99%", "~95%", "~99%", "~97%", "≥99%", "~99%*", "90–95%", "**97–99.5%**"],
    "Speed": ["High", "Medium", "High", "Medium", "High", "Very Low", "Medium", "**Very High**"],
    "Rework Cost": ["Low", "High", "Medium", "High", "Low", "Very High", "Medium", "**Low**"],
    "Efficiency": ["High", "Medium", "High", "Medium", "High", "Low", "Medium", "**Very High**"],
    "Price/ROI": ["High, 18–36m ROI", "High Cost", "High, 24m ROI", "Very High Labor", "High, ~24m ROI", "Very High", "Medium", "**Fast ROI, $2–5M/yr**"],
    "Digital Twin/AR/AI": ["Full/Cloud-based", "Partial", "Full/Real-time", "Partial/Manual", "Full/3D/AR", "Bespoke", "Limited", "**Full Suite**"]
}

comparison_df = pd.DataFrame(comparison_data)
st.dataframe(comparison_df, use_container_width=True, hide_index=True)

st.caption("*Rolls-Royce: Extreme labor, nearly bespoke quality for top models")

# Visual Comparison Charts
st.markdown("---")
st.subheader("4. Visual Performance Comparison")

viz_col1, viz_col2 = st.columns(2)

with viz_col1:
    # Cycle Time Comparison
    brands = comparison_data["Brand"]
    cycle_times = []
    for ct in comparison_data["Cycle Time"]:
        if ">" in ct:
            cycle_times.append(float(ct.replace(">", "").replace("s", "").split("–")[0]) if "–" not in ct else 200)
        elif "–" in ct:
            cycle_times.append(float(ct.split("–")[0].replace("s", "")))
        else:
            cycle_times.append(float(ct.replace("s", "")))
    
    fig_cycle = go.Figure()
    colors = ['#1f77b4'] * 7 + ['#ff7f0e']  # Orange for "Your System"
    fig_cycle.add_trace(go.Bar(
        x=brands,
        y=cycle_times,
        marker_color=colors,
        text=[f"{ct}s" for ct in cycle_times],
        textposition='outside'
    ))
    fig_cycle.update_layout(
        title="Inspection Cycle Time Comparison",
        xaxis_title="Manufacturer",
        yaxis_title="Time (seconds)",
        height=400,
        xaxis={'tickangle': -45}
    )
    st.plotly_chart(fig_cycle, use_container_width=True)

with viz_col2:
    # Detection Quality Comparison
    quality_values = []
    for q in comparison_data["Detection Quality"]:
        if "–" in q:
            quality_values.append(float(q.split("–")[1].replace("%", "").replace("*", "")))
        elif "≥" in q:
            quality_values.append(float(q.replace("≥", "").replace("%", "")))
        elif "~" in q:
            quality_values.append(float(q.replace("~", "").replace("%", "").replace("*", "")))
        else:
            quality_values.append(float(q.replace("%", "")))
    
    fig_quality_comp = go.Figure()
    fig_quality_comp.add_trace(go.Bar(
        x=brands,
        y=quality_values,
        marker_color=colors,
        text=[f"{q:.1f}%" for q in quality_values],
        textposition='outside'
    ))
    fig_quality_comp.update_layout(
        title="Detection Quality Comparison",
        xaxis_title="Manufacturer",
        yaxis_title="Detection Rate (%)",
        height=400,
        yaxis_range=[85, 100],
        xaxis={'tickangle': -45}
    )
    st.plotly_chart(fig_quality_comp, use_container_width=True)

# Key Differentiators
st.markdown("---")
st.subheader("5. Key Differentiators and ROI")

differentiator_cols = st.columns(2)

with differentiator_cols[0]:
    st.markdown("""
    #### **Speed Advantage**
    - **5–10x faster** inspection/repair throughput than manual or hybrid systems
    - Critical for scaling premium production
    
    #### **Quality Excellence**
    - **0.03mm detection threshold** exceeds most OEMs (except latest BMW/Porsche)
    - AI ensemble minimizes missed defects
    
    #### **Efficiency Gains**
    - **70%+ manual labor reduction**
    - Rapid inline repair and re-verification
    - Less WIP, more consistent process yields
    """)

with differentiator_cols[1]:
    st.markdown("""
    #### **Price/ROI Benefits**
    - **Rapid payback** (18–36 months)
    - Scalable architecture
    - **$2–5M/year operational savings** for high volume
    - Better warranty/customer satisfaction metrics
    
    #### **Innovation Leadership**
    - Persistent digital twins
    - AR/VR guidance
    - Continuous adaptive learning
    - Complete MES/ERP integration
    
    #### **Flexibility**
    - Modular architecture adapts to any paint process
    - Vehicle model or shop constraints
    """)

# ROI Visualization
st.markdown("#### **ROI Timeline Visualization**")
roi_months = np.arange(0, 48, 1)
cumulative_savings = np.maximum(0, (roi_months - 18) * 0.15)  # Starting at month 18, $150K/month
cumulative_cost = np.ones_like(roi_months) * 2.5  # $2.5M initial investment

fig_roi = go.Figure()
fig_roi.add_trace(go.Scatter(
    x=roi_months,
    y=-cumulative_cost,
    mode='lines',
    name='Initial Investment',
    line=dict(color='red', width=2, dash='dash')
))
fig_roi.add_trace(go.Scatter(
    x=roi_months,
    y=cumulative_savings - cumulative_cost,
    mode='lines',
    name='Net ROI',
    fill='tozeroy',
    line=dict(color='green', width=3)
))
fig_roi.add_hline(y=0, line_dash="dot", line_color="gray", annotation_text="Break-even")
fig_roi.update_layout(
    title="ROI Timeline: Cumulative Savings vs Investment",
    xaxis_title="Months",
    yaxis_title="Cumulative Value ($M)",
    height=400,
    hovermode='x unified'
)
st.plotly_chart(fig_roi, use_container_width=True)

# Reference Links
st.markdown("---")
st.subheader("6. Reference Links and Resources")

reference_links = {
    "BMW": [
        "[BMW Paint Technology Video](https://www.youtube.com/watch?v=B7mMaL5feYs)",
        "[BMW Automated Surface Processing](https://www.press.bmwgroup.com/global/article/detail/T0411621EN/automated-surface-processing-at-bmw-group-plant-regensburg-%E2%80%93-trio-of-digital-paint-shop-processes?language=en)",
        "[BMW Metrology News](https://metrology.news/bmws-automated-vehicle-surface-processing/)"
    ],
    "Mercedes-Benz": [
        "[Mercedes S-Class Inspection](https://www.carvaidya.com/mercedes-benz+s-class+pre-delivery-inspection-pdi+in-jalgaon)"
    ],
    "Audi": [
        "[Audi Technology Report](https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:cf406917-e533-4731-a31d-2961afd3cbb0/original/as/audi-report-2023.pdf)"
    ],
    "Lexus": [
        "[Lexus Paint Inspection](https://mag.lexus.co.uk/lexus-paint/)"
    ],
    "Porsche": [
        "[Porsche Paint Shop Video](https://www.youtube.com/watch?v=sAB-9Bvvm0Q)",
        "[Porsche AI Paint Detection](https://newsroom.porsche.com/en/2025/company/porsche-paint-shop-automatic-defect-detection-leipzig-38411.html)",
        "[Porsche Metrology](https://metrology.news/porsche-automates-paint-inspection-with-ai-powered-robotic-system/)"
    ],
    "Rolls-Royce": [
        "[Rolls-Royce Phantom Detail](https://www.instagram.com/p/DAlCVynTYuA/)"
    ],
    "Tesla": [
        "[Tesla Paint Inspection Video](https://www.youtube.com/watch?v=-FgQ5d01SmE)"
    ]
}

for brand, links in reference_links.items():
    with st.expander(f"📎 {brand} References"):
        for link in links:
            st.markdown(link)

# Conclusion
st.markdown("---")
st.subheader("7. Conclusion")

st.success("""
**Your system surpasses most leading OEM solutions in speed, detection quality, repair efficiency, and ROI**—integrating 
the best available sensor, AI, robotics, and digital twin technologies into a flexible, future-ready platform for premium 
automotive paint inspection and remediation. This platform can be positioned as a gold-standard for next-gen manufacturing, 
directly addressing every pain point in legacy/hybrid OEM solutions.
""")

st.info("""
**Key Competitive Advantages:**
- ⚡ **5–10x faster** than manual/hybrid systems
- 🎯 **0.03mm detection** threshold (industry-leading)
- 💰 **$2–5M/year savings** with 18–36 month payback
- 🤖 **70% labor reduction** with full automation
- 🔄 **Continuous learning** and adaptive improvement
- 📊 **Full digital twin** and MES/ERP integration
""")
