
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import imageio.v2 as imageio
import tempfile
import os

st.set_page_config(
    page_title="ANIMAZ AI STUDIO",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 ANIMAZ AI STUDIO V2")
st.subheader("Educational Animation Creator")
st.write("Create science and nature animations without API keys.")

topic = st.selectbox(
    "Choose your animation",
    [
        "🌋 Volcano Eruption",
        "☀️ Solar System",
        "🌧️ Water Cycle",
        "🌊 Ocean Waves"
    ]
)

duration = st.slider("Video Duration", 5, 15, 8)

def create_frame(topic, frame, total):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(-5, 5)
    ax.set_ylim(-3, 4)
    ax.axis("off")
    ax.set_facecolor("#071426")
    fig.patch.set_facecolor("#071426")

    t = frame / total

    if "Volcano" in topic:
        x = np.linspace(-5, 5, 300)
        y = -2 + 3.5 * np.exp(-(x / 1.8)**2)
        ax.fill_between(x, -3, y, color="#665044")
        ax.scatter(0, 1.5, color="orange", s=100)

        rng = np.random.default_rng(frame)
        for i in range(45):
            px = rng.uniform(-0.8, 0.8)
            py = 1.5 + ((t * 4 + i * 0.13) % 3)
            ax.scatter(px, py, color="orange", s=20)

        ax.set_title(
            "VOLCANO ERUPTION",
            color="white",
            fontsize=20
        )

    elif "Solar" in topic:
        ax.scatter(0, 0, s=1000, color="orange")
        colors = ["blue", "red", "green", "cyan"]
        for i, radius in enumerate([1.5, 2.5, 3.5, 4.3]):
            angle = t * 2 * np.pi + i
            ax.add_patch(plt.Circle(
                (0, 0), radius,
                fill=False, color="white",
                alpha=0.3
            ))
            ax.scatter(
                radius * np.cos(angle),
                radius * np.sin(angle),
                s=100, color=colors[i]
            )
        ax.set_title("OUR SOLAR SYSTEM", color="white", fontsize=20)

    elif "Water" in topic:
        ax.fill_between([-5, 5], -3, -1, color="#087ca7")
        ax.scatter(-3, 2, s=500, color="yellow")
        for i in range(8):
            x = -2 + i * 0.5
            y = -0.5 + ((t * 3 + i * 0.2) % 3)
            ax.annotate(
                "", xy=(x, y + 0.5),
                xytext=(x, y),
                arrowprops=dict(color="cyan", arrowstyle="->")
            )
        ax.text(-3, 2.5, "SUN", color="white")
        ax.text(0, -2, "OCEAN", color="white", fontsize=18)
        ax.set_title("THE WATER CYCLE", color="white", fontsize=20)

    else:
        x = np.linspace(-5, 5, 300)
        y = -1 + 0.5 * np.sin(x * 2 + t * 10)
        ax.fill_between(x, -3, y, color="#087ca7")
        ax.plot(x, y, color="#42d9ff", linewidth=3)
        ax.set_title("OCEAN WAVES", color="white", fontsize=20)

    fig.canvas.draw()
    img = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
    plt.close(fig)
    return img


if st.button("🚀 GENERATE VIDEO", type="primary"):
    path = None

    try:
        progress = st.progress(0)
        status = st.empty()

        fps = 12
        total = duration * fps

        with tempfile.NamedTemporaryFile(
            suffix=".mp4", delete=False
        ) as temp:
            path = temp.name

        with imageio.get_writer(
            path, fps=fps, codec="libx264"
        ) as writer:
            for i in range(total):
                writer.append_data(
                    create_frame(topic, i, total)
                )
                progress.progress((i + 1) / total)

        status.success("Your animation is ready!")

        st.video(path)

        with open(path, "rb") as f:
            st.download_button(
                "⬇️ DOWNLOAD MP4",
                f.read(),
                file_name="animaz_educational_video.mp4",
                mime="video/mp4"
            )

    except Exception as e:
        st.error(f"Generation error: {e}")

    finally:
        if path and os.path.exists(path):
            os.remove(path)

st.divider()
st.caption("ANIMAZ AI STUDIO V2 | Educational • Science • Nature")
