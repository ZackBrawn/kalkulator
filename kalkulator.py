import streamlit as st
import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import plotly.graph_objects as go

# Konfigurasi halaman
st.set_page_config(page_title="Kalkulator", page_icon="📐", layout="centered")

# State
if 'history' not in st.session_state:
    st.session_state.history = []

def add_to_history(bangun, detail, hasil):
    st.session_state.history.append({
        "bangun": bangun,
        "detail": detail,
        "hasil": hasil
    })

# Konversi satuan
def format_result(val, unit):
    res = f"{val:.2f} {unit}"
    if unit == "cm":
        res += f" | {val/100:.4f} m | {val/2.54:.2f} in"
    elif unit == "m":
        res += f" | {val*100:.2f} cm | {val*39.37:.2f} in"
    elif unit == "in":
        res += f" | {val*2.54:.2f} cm | {val*0.0254:.4f} m"
    return res

def format_area(val, unit):
    res = f"{val:.2f} {unit}²"
    if unit == "cm":
        res += f" | {val/10000:.6f} m² | {val/6.4516:.2f} in²"
    elif unit == "m":
        res += f" | {val*10000:.2f} cm² | {val*1550:.2f} in²"
    elif unit == "in":
        res += f" | {val*6.4516:.2f} cm² | {val*0.000645:.6f} m²"
    return res

def format_volume(val, unit):
    res = f"{val:.2f} {unit}³"
    if unit == "cm":
        res += f" | {val/1000000:.6f} m³ | {val/16.387:.2f} in³"
    elif unit == "m":
        res += f" | {val*1000000:.2f} cm³ | {val*61023.7:.2f} in³"
    elif unit == "in":
        res += f" | {val*16.387:.2f} cm³ | {val*0.0000163:.6f} m³"
    return res

# CSS
st.markdown("""
<style>
    .stButton>button { width: 100%; background-color: #0083B8; color: white; font-weight: bold; }
    .hasil-box { padding: 20px; background-color: #e8f4f8; border-radius: 10px; border-left: 5px solid #0083B8; font-size: 16px; margin-bottom: 20px; color: black; }
    .unit-label { font-size: 0.8em; color: gray; }
</style>
""", unsafe_allow_html=True)

st.title("Kalkulator")

# Sidebar
with st.sidebar:
    st.title("Navigasi")
    mode = st.radio("Mode:", ("Luas (2D)", "Volume (3D)", "Pythagoras & Trigonometri", "Komparasi (3D)", "Jaring-Jaring (Visual)"))
    
    st.divider()

    satuan = "cm" 
    
    st.header("Riwayat Perhitungan")
    if st.session_state.history:
        for i, item in enumerate(reversed(st.session_state.history)):
            with st.expander(f"{item['bangun']} (#{len(st.session_state.history)-i})"):
                st.write(f"**Input:** {item['detail']}")
                st.markdown(f"**Hasil:** {item['hasil']}")
        
        if st.button("Hapus Riwayat"):
            st.session_state.history = []
            st.rerun()
    else:
        st.info("Belum ada riwayat.")

# Visualisasi 2D
def plot_2d_shape(jenis, p=0, l=0, r=0, a=0, t=0, s_miring=0, d1=0, d2=0, s_atas=0):
    fig, ax = plt.subplots(figsize=(4, 4))
    
    # Warna utama teks
    text_color = "#0083B8"

    if jenis == "Persegi" or jenis == "Persegi Panjang":
        rect = patches.Rectangle((0, 0), p, l, linewidth=2, edgecolor='blue', facecolor='skyblue', alpha=0.5)
        ax.add_patch(rect)
        ax.set_xlim(-1, p + 1)
        ax.set_ylim(-1, l + 1)
        ax.text(p/2, -0.5, f"p={p}", ha='center', color=text_color)
        if jenis == "Persegi":
            ax.text(-0.5, l/2, f"s={l}", va='center', rotation=90, color=text_color)
        else:
            ax.text(-0.5, l/2, f"l={l}", va='center', rotation=90, color=text_color)
        
    elif jenis == "Lingkaran":
        circle = patches.Circle((r, r), r, linewidth=2, edgecolor='red', facecolor='salmon', alpha=0.5)
        ax.add_patch(circle)
        ax.set_xlim(-1, 2*r + 1)
        ax.set_ylim(-1, 2*r + 1)
        ax.set_aspect('equal')
        ax.plot([r, 2*r], [r, r], 'k--')
        ax.text(1.5*r, r+0.1, f"r={r}", color=text_color)

    elif jenis == "Segitiga":
        pts = np.array([[0, 0], [a, 0], [0, t]])
        poly = patches.Polygon(pts, closed=True, linewidth=2, edgecolor='green', facecolor='lightgreen', alpha=0.5)
        ax.add_patch(poly)
        ax.set_xlim(-1, a + 1)
        ax.set_ylim(-1, t + 1)
        ax.text(a/2, -0.5, f"a={a}", ha='center', color=text_color)
        ax.text(-0.5, t/2, f"t={t}", va='center', rotation=90, color=text_color)

    elif jenis == "Jajar Genjang":
        shift = 0
        if s_miring > t:
            shift = math.sqrt(s_miring**2 - t**2)
        else:
            shift = t * 0.577
            
        pts = np.array([[0, 0], [a, 0], [a + shift, t], [shift, t]])
        poly = patches.Polygon(pts, closed=True, linewidth=2, edgecolor='orange', facecolor='navajowhite', alpha=0.5)
        ax.add_patch(poly)
        ax.set_xlim(-1, a + shift + 1)
        ax.set_ylim(-1, t + 1)
        ax.text(a/2, -0.5, f"a={a}", ha='center', color=text_color)
        ax.plot([shift, shift], [0, t], 'k--', linewidth=1)
        ax.text(shift - 0.5, t/2, f"t={t}", va='center', rotation=90, color=text_color)
        
    elif jenis == "Trapesium":
        gap = (p - s_atas) / 2
        pts = np.array([[0, 0], [p, 0], [p - gap, t], [gap, t]])
        poly = patches.Polygon(pts, closed=True, linewidth=2, edgecolor='purple', facecolor='violet', alpha=0.5)
        ax.add_patch(poly)
        ax.set_xlim(-1, p + 1)
        ax.set_ylim(-1, t + 1)
        ax.text(p/2, -0.5, f"bawah={p}", ha='center', color=text_color)
        ax.text(p/2, t + 0.2, f"atas={s_atas}", ha='center', color=text_color)
        ax.plot([gap, gap], [0, t], 'k--', linewidth=1)
        ax.text(gap - 0.5, t/2, f"t={t}", va='center', rotation=90, color=text_color)

    elif jenis == "Belah Ketupat":
        pts = np.array([[0, d2/2], [d1/2, 0], [d1, d2/2], [d1/2, d2]])
        poly = patches.Polygon(pts, closed=True, linewidth=2, edgecolor='teal', facecolor='turquoise', alpha=0.5)
        ax.add_patch(poly)
        ax.set_xlim(-1, d1 + 1)
        ax.set_ylim(-1, d2 + 1)
        ax.plot([0, d1], [d2/2, d2/2], 'k--', linewidth=1)
        ax.plot([d1/2, d1/2], [0, d2], 'k--', linewidth=1)
        ax.text(d1 + 0.2, d2/2, f"d1={d1}", color=text_color)
        ax.text(d1/2, d2 + 0.2, f"d2={d2}", ha='center', color=text_color)

    elif jenis == "Layang-layang":
        cross_y = d2 * 0.35
        pts = np.array([[d1/2, 0], [d1, cross_y], [d1/2, d2], [0, cross_y]])
        poly = patches.Polygon(pts, closed=True, linewidth=2, edgecolor='magenta', facecolor='pink', alpha=0.5)
        ax.add_patch(poly)
        ax.set_xlim(-1, d1 + 1)
        ax.set_ylim(-1, d2 + 1)
        ax.plot([0, d1], [cross_y, cross_y], 'k--', linewidth=1)
        ax.plot([d1/2, d1/2], [0, d2], 'k--', linewidth=1)

    ax.set_aspect('equal')
    ax.axis('off') 
    st.pyplot(fig, transparent=True)

def plot_triangle_trig(a, b, c, angle_deg=None):
    fig, ax = plt.subplots(figsize=(5, 5))
    
    text_color = "#0083B8"
    
    pts = np.array([[0, 0], [b, 0], [0, a]])
    poly = patches.Polygon(pts, closed=True, linewidth=2, edgecolor='blue', facecolor='lightblue', alpha=0.3)
    ax.add_patch(poly)
    
    scale = max(a, b)
    
    sq_size = scale * 0.1
    rect = patches.Rectangle((0, 0), sq_size, sq_size, linewidth=1, edgecolor='black', facecolor='none')
    ax.add_patch(rect)
    
    ax.text(b/2, -0.15 * scale, f"b={b:.2f}", ha='center', color=text_color, fontsize=12)
    ax.text(-0.15 * scale, a/2, f"a={a:.2f}", va='center', rotation=90, color=text_color, fontsize=12)
    
    ax.text(b/2 + 0.05*scale, a/2 + 0.05*scale, f"c={c:.2f}", ha='left', va='bottom', color=text_color, fontsize=12)
    
    if angle_deg is not None:
        wedge_r = scale * 0.25
        wedge = patches.Wedge((b, 0), wedge_r, 180-angle_deg, 180, color='red', alpha=0.5)
        ax.add_patch(wedge)
        
        ax.text(b - 1.2*wedge_r, 0.3*wedge_r, f"{angle_deg:.1f}°", color='red', fontsize=12, fontweight='bold')
    
    margin = scale * 0.4
    ax.set_xlim(-margin, b + margin)
    ax.set_ylim(-margin, a + margin)
    
    ax.set_aspect('equal')
    ax.axis('off')
    st.pyplot(fig, transparent=True)

# Visualisasi 3D
def get_3d_shape_fig(jenis, p=0, l=0, t=0, r=0):
    fig = go.Figure()

    if jenis == "Kubus" or jenis == "Balok":
        x = [0, p, p, 0, 0, p, p, 0]
        y = [0, 0, l, l, 0, 0, l, l]
        z = [0, 0, 0, 0, t, t, t, t]
        i = [7, 0, 0, 0, 4, 4, 6, 6, 4, 0, 3, 2]
        j = [3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3]
        k = [0, 7, 2, 3, 6, 7, 1, 1, 5, 5, 7, 6]

        fig.add_trace(go.Mesh3d(x=x, y=y, z=z, i=i, j=j, k=k, opacity=0.6, color='cyan', flatshading=True, name=jenis))
        
    elif jenis == "Bola":
        phi = np.linspace(0, 2*np.pi, 50)
        theta = np.linspace(0, np.pi, 50)
        phi, theta = np.meshgrid(phi, theta)
        x = r * np.sin(theta) * np.cos(phi)
        y = r * np.sin(theta) * np.sin(phi)
        z = r * np.cos(theta)
        fig.add_trace(go.Surface(x=x, y=y, z=z, colorscale='Viridis', opacity=0.8, showscale=False))

    elif jenis == "Tabung":
        z_vals = np.linspace(0, t, 50)
        theta = np.linspace(0, 2*np.pi, 50)
        theta_grid, z_grid = np.meshgrid(theta, z_vals)
        x_grid = r * np.cos(theta_grid)
        y_grid = r * np.sin(theta_grid)
        fig.add_trace(go.Surface(x=x_grid, y=y_grid, z=z_grid, colorscale='Blues', opacity=0.8, showscale=False))
        
        # Tutup
        r_disk = np.linspace(0, r, 10)
        theta_disk = np.linspace(0, 2*np.pi, 50)
        r_grid, theta_grid = np.meshgrid(r_disk, theta_disk)
        x_cap = r_grid * np.cos(theta_grid)
        y_cap = r_grid * np.sin(theta_grid)
        fig.add_trace(go.Surface(x=x_cap, y=y_cap, z=np.zeros_like(x_cap), showscale=False, opacity=0.8, colorscale='Blues'))
        fig.add_trace(go.Surface(x=x_cap, y=y_cap, z=np.full_like(x_cap, t), showscale=False, opacity=0.8, colorscale='Blues'))

    elif jenis == "Kerucut":
        # Kerucut
        h = np.linspace(0, t, 50)
        theta = np.linspace(0, 2*np.pi, 50)
        theta_grid, h_grid = np.meshgrid(theta, h)
        x_grid = (r * (t - h_grid) / t) * np.cos(theta_grid)
        y_grid = (r * (t - h_grid) / t) * np.sin(theta_grid)
        fig.add_trace(go.Surface(x=x_grid, y=y_grid, z=h_grid, colorscale='Oranges', opacity=0.8, showscale=False))
        
        # Alas
        r_disk = np.linspace(0, r, 10)
        r_grid, theta_grid = np.meshgrid(r_disk, theta)
        x_base = r_grid * np.cos(theta_grid)
        y_base = r_grid * np.sin(theta_grid)
        fig.add_trace(go.Surface(x=x_base, y=y_base, z=np.zeros_like(x_base), showscale=False, opacity=0.8, colorscale='Oranges'))

    elif jenis == "Limas Segiempat":
        # Alas
        x = [-p/2, p/2, p/2, -p/2, 0] # 4 titik alas + 1 puncak
        y = [-l/2, -l/2, l/2, l/2, 0]
        z = [0, 0, 0, 0, t]
        
        # Segitiga sisi tegak
        i = [0, 1, 2, 3, 0, 1] # Alas (2 triangles) + Sisi tegak
        j = [1, 2, 3, 0, 4, 4]
        k = [2, 3, 0, 1, 1, 2]
        
        # Alas
        fig.add_trace(go.Mesh3d(x=x[:4], y=y[:4], z=z[:4], i=[0,0], j=[1,2], k=[2,3], color='purple', opacity=0.6))
        # Sisi Tegak
        fig.add_trace(go.Mesh3d(
            x=[x[0], x[1], x[4]], y=[y[0], y[1], y[4]], z=[z[0], z[1], z[4]], color='violet', opacity=0.6
        ))
        fig.add_trace(go.Mesh3d(
            x=[x[1], x[2], x[4]], y=[y[1], y[2], y[4]], z=[z[1], z[2], z[4]], color='violet', opacity=0.6
        ))
        fig.add_trace(go.Mesh3d(
            x=[x[2], x[3], x[4]], y=[y[2], y[3], y[4]], z=[z[2], z[3], z[4]], color='violet', opacity=0.6
        ))
        fig.add_trace(go.Mesh3d(
            x=[x[3], x[0], x[4]], y=[y[3], y[0], y[4]], z=[z[3], z[0], z[4]], color='violet', opacity=0.6
        ))

    fig.update_layout(
        scene=dict(
            xaxis=dict(showbackground=False, showgrid=True, gridcolor="#0083B8", zeroline=False, title_font=dict(color="#0083B8"), tickfont=dict(color="#0083B8")),
            yaxis=dict(showbackground=False, showgrid=True, gridcolor="#0083B8", zeroline=False, title_font=dict(color="#0083B8"), tickfont=dict(color="#0083B8")),
            zaxis=dict(showbackground=False, showgrid=True, gridcolor="#0083B8", zeroline=False, title_font=dict(color="#0083B8"), tickfont=dict(color="#0083B8")),
            aspectmode='data'
        ),
        margin=dict(l=0, r=0, b=0, t=0),
        height=500,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    return fig

# Visualisasi Jaring
def plot_net_shape(jenis, p=0, l=0, t=0, r=0):
    fig, ax = plt.subplots(figsize=(6, 6))
    
    if jenis == "Kubus":
        # Pola T
        patches_list = [
            patches.Rectangle((p, p), p, p, facecolor='skyblue', edgecolor='blue', alpha=0.7), # Center
            patches.Rectangle((0, p), p, p, facecolor='skyblue', edgecolor='blue', alpha=0.7), # Left
            patches.Rectangle((2*p, p), p, p, facecolor='skyblue', edgecolor='blue', alpha=0.7), # Right
            patches.Rectangle((p, 2*p), p, p, facecolor='skyblue', edgecolor='blue', alpha=0.7), # Top
            patches.Rectangle((p, 0), p, p, facecolor='skyblue', edgecolor='blue', alpha=0.7), # Bottom
            patches.Rectangle((p, -p), p, p, facecolor='skyblue', edgecolor='blue', alpha=0.7), # Bottom 2
        ]
        for patch in patches_list:
            ax.add_patch(patch)
        
        ax.text(1.5*p, 1.5*p, f"s={p}", ha='center', va='center', color='black', fontsize=10)
        
        ax.set_xlim(-0.5*p, 3.5*p)
        ax.set_ylim(-1.5*p, 3.5*p)

    elif jenis == "Balok":
        # Center (Alas): p x l
        ax.add_patch(patches.Rectangle((t, t), p, l, facecolor='skyblue', edgecolor='blue', alpha=0.7))
        ax.text(t + p/2, t + l/2, f"Alas\n{p}x{l}", ha='center', va='center', fontsize=8)
        
        # Atas (Depan): p x t
        ax.add_patch(patches.Rectangle((t, t+l), p, t, facecolor='lightgreen', edgecolor='green', alpha=0.7))
        ax.text(t + p/2, t + l + t/2, f"Depan\n{p}x{t}", ha='center', va='center', fontsize=8)
        
        # Bawah (Belakang): p x t
        ax.add_patch(patches.Rectangle((t, 0), p, t, facecolor='lightgreen', edgecolor='green', alpha=0.7))
        ax.text(t + p/2, t/2, f"Belakang\n{p}x{t}", ha='center', va='center', fontsize=8)
        
        # Kiri (Kiri): t x l
        ax.add_patch(patches.Rectangle((0, t), t, l, facecolor='salmon', edgecolor='red', alpha=0.7))
        ax.text(t/2, t + l/2, f"Kiri\n{t}x{l}", ha='center', va='center', fontsize=8)
        
        # Kanan (Kanan): t x l
        ax.add_patch(patches.Rectangle((t+p, t), t, l, facecolor='salmon', edgecolor='red', alpha=0.7))
        ax.text(t + p + t/2, t + l/2, f"Kanan\n{t}x{l}", ha='center', va='center', fontsize=8)
        
        # Bawah lagi (Tutup): p x l
        ax.add_patch(patches.Rectangle((t, -l), p, l, facecolor='skyblue', edgecolor='blue', alpha=0.7))
        ax.text(t + p/2, -l/2, f"Tutup\n{p}x{l}", ha='center', va='center', fontsize=8)
        
        ax.set_xlim(-0.5*t, 2*t + p + 0.5*t)
        ax.set_ylim(-1.5*l, 2*t + l + 0.5*l)

    elif jenis == "Tabung":
        w = 2 * math.pi * r
        ax.add_patch(patches.Rectangle((-w/2, -t/2), w, t, facecolor='lightgreen', edgecolor='green', alpha=0.7))
        ax.text(0, 0, f"Selimut\n{w:.2f} x {t}", ha='center', va='center', fontsize=9)
        
        # Tutup Atas
        ax.add_patch(patches.Circle((0, t/2 + r), r, facecolor='skyblue', edgecolor='blue', alpha=0.7))
        ax.text(0, t/2 + r, f"r={r}", ha='center', va='center', fontsize=9)
        
        # Tutup Bawah
        ax.add_patch(patches.Circle((0, -t/2 - r), r, facecolor='skyblue', edgecolor='blue', alpha=0.7))
        ax.text(0, -t/2 - r, f"r={r}", ha='center', va='center', fontsize=9)
        
        ax.set_xlim(-w/2 - r, w/2 + r)
        ax.set_ylim(-t/2 - 2*r - 1, t/2 + 2*r + 1)

    elif jenis == "Kerucut":
        s_miring = math.sqrt(r**2 + t**2)
        angle = 360 * (r / s_miring)
        # Selimut
        wedge = patches.Wedge((0, 0), s_miring, 90 - angle/2, 90 + angle/2, facecolor='orange', edgecolor='red', alpha=0.7)
        ax.add_patch(wedge)
        ax.text(0, s_miring/2, f"s={s_miring:.2f}", ha='center', va='center', fontsize=9)
        
        # Alas (Lingkaran)
        ax.add_patch(patches.Circle((0, -r - s_miring/4), r, facecolor='skyblue', edgecolor='blue', alpha=0.7))
        ax.text(0, -r - s_miring/4, f"r={r}", ha='center', va='center', fontsize=9)
        
        ax.set_xlim(-s_miring - 1, s_miring + 1)
        ax.set_ylim(-s_miring - 2*r - 2, s_miring + 1)

    elif jenis == "Limas Segiempat":
        # Alas: p x l
        ax.add_patch(patches.Rectangle((-p/2, -l/2), p, l, facecolor='skyblue', edgecolor='blue', alpha=0.7))
        ax.text(0, 0, f"Alas\n{p}x{l}", ha='center', va='center', fontsize=9)
        
        t_segitiga_p = math.sqrt((l/2)**2 + t**2)
        t_segitiga_l = math.sqrt((p/2)**2 + t**2)
        
        # Segitiga Atas
        pts_top = [[-p/2, l/2], [p/2, l/2], [0, l/2 + t_segitiga_p]]
        ax.add_patch(patches.Polygon(pts_top, facecolor='violet', edgecolor='purple', alpha=0.7))
        ax.text(0, l/2 + t_segitiga_p/3, f"t={t_segitiga_p:.2f}", ha='center', va='center', fontsize=8)
        
        # Segitiga Bawah
        pts_bot = [[-p/2, -l/2], [p/2, -l/2], [0, -l/2 - t_segitiga_p]]
        ax.add_patch(patches.Polygon(pts_bot, facecolor='violet', edgecolor='purple', alpha=0.7))
        ax.text(0, -l/2 - t_segitiga_p/3, f"t={t_segitiga_p:.2f}", ha='center', va='center', fontsize=8)
        
        # Segitiga Kanan
        pts_right = [[p/2, -l/2], [p/2, l/2], [p/2 + t_segitiga_l, 0]]
        ax.add_patch(patches.Polygon(pts_right, facecolor='violet', edgecolor='purple', alpha=0.7))
        ax.text(p/2 + t_segitiga_l/3, 0, f"t={t_segitiga_l:.2f}", ha='center', va='center', fontsize=8)
        
        # Segitiga Kiri
        pts_left = [[-p/2, -l/2], [-p/2, l/2], [-p/2 - t_segitiga_l, 0]]
        ax.add_patch(patches.Polygon(pts_left, facecolor='violet', edgecolor='purple', alpha=0.7))
        ax.text(-p/2 - t_segitiga_l/3, 0, f"t={t_segitiga_l:.2f}", ha='center', va='center', fontsize=8)
        
        max_dim = max(p, l, t_segitiga_p, t_segitiga_l) * 1.5
        ax.set_xlim(-max_dim, max_dim)
        ax.set_ylim(-max_dim, max_dim)

    ax.set_aspect('equal')
    ax.axis('off')
    st.pyplot(fig, transparent=True)

# Hitung Rumus
def hitung_bangun_ruang(jenis, p=0, l=0, t=0, r=0):
    volume = 0
    lp = 0
    if jenis == "Kubus":
        volume = p**3
        lp = 6 * p**2
    elif jenis == "Balok":
        volume = p * l * t
        lp = 2 * (p*l + p*t + l*t)
    elif jenis == "Tabung":
        volume = math.pi * (r**2) * t
        lp = 2 * math.pi * r * (r + t)
    elif jenis == "Bola":
        volume = (4/3) * math.pi * (r**3)
        lp = 4 * math.pi * (r**2)
    elif jenis == "Kerucut":
        s_miring = math.sqrt(r**2 + t**2)
        volume = (1/3) * math.pi * (r**2) * t
        lp = math.pi * r * (r + s_miring)
    elif jenis == "Limas Segiempat":
        t_segitiga_p = math.sqrt((l/2)**2 + t**2)
        t_segitiga_l = math.sqrt((p/2)**2 + t**2)
        luas_alas = p * l
        luas_sisi_tegak = (2 * 0.5 * p * t_segitiga_p) + (2 * 0.5 * l * t_segitiga_l)
        volume = (1/3) * luas_alas * t
        lp = luas_alas + luas_sisi_tegak
    return volume, lp

def get_3d_input_ui(bentuk, satuan, key_suffix=""):
    """UI helper"""
    p, l, t, r = 0, 0, 0, 0
    k = key_suffix
    
    if bentuk == "Kubus":
        s = st.number_input(f"Sisi ({satuan})", min_value=1.0, value=5.0, key=f"s{k}")
        p, l, t = s, s, s
    elif bentuk == "Balok":
        c1, c2, c3 = st.columns(3)
        p = c1.number_input(f"Panjang ({satuan})", min_value=1.0, value=5.0, key=f"p{k}")
        l = c2.number_input(f"Lebar ({satuan})", min_value=1.0, value=3.0, key=f"l{k}")
        t = c3.number_input(f"Tinggi ({satuan})", min_value=1.0, value=4.0, key=f"t{k}")
    elif bentuk == "Tabung":
        c1, c2 = st.columns(2)
        r = c1.number_input(f"Jari-jari ({satuan})", min_value=1.0, value=4.0, key=f"r{k}")
        t = c2.number_input(f"Tinggi ({satuan})", min_value=1.0, value=8.0, key=f"t_tab{k}")
    elif bentuk == "Bola":
        r = st.number_input(f"Jari-jari ({satuan})", min_value=1.0, value=5.0, key=f"r_bola{k}")
    elif bentuk == "Kerucut":
        c1, c2 = st.columns(2)
        r = c1.number_input(f"Jari-jari ({satuan})", min_value=1.0, value=4.0, key=f"r_ker{k}")
        t = c2.number_input(f"Tinggi ({satuan})", min_value=1.0, value=8.0, key=f"t_ker{k}")
    elif bentuk == "Limas Segiempat":
        c1, c2, c3 = st.columns(3)
        p = c1.number_input(f"Panjang Alas ({satuan})", min_value=1.0, value=5.0, key=f"p_lim{k}")
        l = c2.number_input(f"Lebar Alas ({satuan})", min_value=1.0, value=5.0, key=f"l_lim{k}")
        t = c3.number_input(f"Tinggi ({satuan})", min_value=1.0, value=6.0, key=f"t_lim{k}")
        
    return p, l, t, r

if mode == "Luas (2D)":
    st.header("Luas Bangun Datar")
    bentuk = st.selectbox("Pilih:", ("Persegi", "Persegi Panjang", "Segitiga", "Lingkaran", "Jajar Genjang", "Trapesium", "Belah Ketupat", "Layang-layang"))

    if bentuk == "Persegi":
        s = st.number_input(f"Sisi ({satuan})", min_value=1.0, value=5.0)
        if st.button("Hitung"):
            st.latex(r"L = s^2 \quad | \quad K = 4 \times s")
            luas = s * s
            keliling = 4 * s
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Persegi", f"s={s} {satuan}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Persegi", p=s, l=s)

    elif bentuk == "Persegi Panjang":
        c1, c2 = st.columns(2)
        p = c1.number_input(f"Panjang ({satuan})", min_value=1.0, value=6.0)
        l = c2.number_input(f"Lebar ({satuan})", min_value=1.0, value=4.0)
        if st.button("Hitung"):
            st.latex(r"L = p \times l \quad | \quad K = 2 \times (p + l)")
            luas = p * l
            keliling = 2 * (p + l)
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Persegi Panjang", f"p={p}, l={l} {satuan}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Persegi Panjang", p=p, l=l)
            
    elif bentuk == "Lingkaran":
        r = st.number_input(f"Jari-jari ({satuan})", min_value=1.0, value=5.0)
        if st.button("Hitung"):
            st.latex(r"L = \pi \times r^2 \quad | \quad K = 2 \times \pi \times r")
            luas = math.pi * r**2
            keliling = 2 * math.pi * r
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Lingkaran", f"r={r} {satuan}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Lingkaran", r=r)

    elif bentuk == "Segitiga":
        c1, c2 = st.columns(2)
        a = c1.number_input(f"Alas ({satuan})", min_value=1.0, value=5.0)
        t = c2.number_input(f"Tinggi ({satuan})", min_value=1.0, value=7.0)
        if st.button("Hitung"):
            miring = math.sqrt(a**2 + t**2)
            st.latex(r"L = \frac{1}{2} \times a \times t \quad | \quad K = a + t + \sqrt{a^2 + t^2}")
            luas = 0.5 * a * t
            keliling = a + t + miring
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling (Siku-siku): <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Segitiga", f"a={a}, t={t} {satuan}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Segitiga", a=a, t=t)

    elif bentuk == "Jajar Genjang":
        c1, c2, c3 = st.columns(3)
        alas = c1.number_input(f"Alas ({satuan})", min_value=1.0, value=6.0)
        tinggi = c2.number_input(f"Tinggi ({satuan})", min_value=1.0, value=4.0)
        miring = c3.number_input(f"Sisi Miring ({satuan})", min_value=1.0, value=5.0)
        
        if st.button("Hitung"):
            st.latex(r"L = a \times t \quad | \quad K = 2 \times (a + b)")
            luas = alas * tinggi
            keliling = 2 * (alas + miring)
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Jajar Genjang", f"a={alas}, t={tinggi}, m={miring}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Jajar Genjang", a=alas, t=tinggi, s_miring=miring)

    elif bentuk == "Trapesium":
        st.write("Trapesium Sama Kaki / Umum")
        c1, c2, c3 = st.columns(3)
        s_atas = c1.number_input(f"Sisi Atas ({satuan})", min_value=1.0, value=4.0)
        s_bawah = c2.number_input(f"Sisi Bawah ({satuan})", min_value=1.0, value=8.0)
        tinggi = c3.number_input(f"Tinggi ({satuan})", min_value=1.0, value=5.0)
        s_miring = st.number_input(f"Panjang Sisi Miring Total (Kaki 1 + 2) ({satuan})", min_value=1.0, value=10.0, help="Jumlah panjang sisi kanan dan kiri. Jika sama kaki input = 2 x kaki.")

        if st.button("Hitung"):
            st.latex(r"L = \frac{1}{2} \times (a + b) \times t \quad | \quad K = a + b + \text{kaki}_1 + \text{kaki}_2")
            luas = 0.5 * (s_atas + s_bawah) * tinggi
            keliling = s_atas + s_bawah + s_miring
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Trapesium", f"a={s_atas}, b={s_bawah}, t={tinggi}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Trapesium", p=s_bawah, s_atas=s_atas, t=tinggi)

    elif bentuk == "Belah Ketupat":
        c1, c2 = st.columns(2)
        d1 = c1.number_input(f"Diagonal 1 ({satuan})", min_value=1.0, value=6.0)
        d2 = c2.number_input(f"Diagonal 2 ({satuan})", min_value=1.0, value=8.0)
        
        if st.button("Hitung"):
            sisi = math.sqrt((d1/2)**2 + (d2/2)**2)
            st.latex(r"L = \frac{1}{2} \times d_1 \times d_2 \quad | \quad K = 4 \times s")
            luas = 0.5 * d1 * d2
            keliling = 4 * sisi
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b><br><small>(Sisi dihitung: {sisi:.2f} {satuan})</small>"
            add_to_history("Belah Ketupat", f"d1={d1}, d2={d2}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Belah Ketupat", d1=d1, d2=d2)

    elif bentuk == "Layang-layang":
        c1, c2 = st.columns(2)
        d1 = c1.number_input(f"Diagonal 1 (Horisontal) ({satuan})", min_value=1.0, value=6.0)
        d2 = c2.number_input(f"Diagonal 2 (Vertikal) ({satuan})", min_value=1.0, value=8.0)
        
        st.write("**Opsi untuk Keliling:**")
        cc1, cc2 = st.columns(2)
        s1 = cc1.number_input(f"Sisi Atas ({satuan})", min_value=1.0, value=5.0)
        s2 = cc2.number_input(f"Sisi Bawah ({satuan})", min_value=1.0, value=7.0)

        if st.button("Hitung"):
            st.latex(r"L = \frac{1}{2} \times d_1 \times d_2 \quad | \quad K = 2 \times (s_1 + s_2)")
            luas = 0.5 * d1 * d2
            keliling = 2 * (s1 + s2)
            
            hasil_display = f"Luas: <b>{format_area(luas, satuan)}</b><br>Keliling: <b>{format_result(keliling, satuan)}</b>"
            add_to_history("Layang-layang", f"d1={d1}, d2={d2}", f"L: {luas:.2f}, K: {keliling:.2f}")
            st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
            plot_2d_shape("Layang-layang", d1=d1, d2=d2)

elif mode == "Volume (3D)":
    st.header("Volume Bangun Ruang")
    bentuk = st.selectbox("Pilih:", ("Kubus", "Balok", "Tabung", "Bola", "Kerucut", "Limas Segiempat"))
    
    p, l, t, r = get_3d_input_ui(bentuk, satuan, key_suffix="_vol")

    if st.button("Hitung"):
        volume, lp = hitung_bangun_ruang(bentuk, p, l, t, r)
        
        # rumus
        if bentuk == "Kubus": st.latex(r"V = s^3 \quad | \quad LP = 6 \times s^2")
        elif bentuk == "Balok": st.latex(r"V = p \times l \times t \quad | \quad LP = 2 \times (pl + pt + lt)")
        elif bentuk == "Tabung": st.latex(r"V = \pi r^2 t \quad | \quad LP = 2\pi r(r + t)")
        elif bentuk == "Bola": st.latex(r"V = \frac{4}{3} \pi r^3 \quad | \quad LP = 4 \pi r^2")
        elif bentuk == "Kerucut": st.latex(r"V = \frac{1}{3} \pi r^2 t \quad | \quad LP = \pi r (r + s)")
        elif bentuk == "Limas Segiempat": st.latex(r"V = \frac{1}{3} \times L_{alas} \times t \quad | \quad LP = L_{alas} + L_{sisi\_tegak}")

        hasil_display = f"Volume: <b>{format_volume(volume, satuan)}</b><br>Luas Permukaan: <b>{format_area(lp, satuan)}</b>"
        add_to_history(bentuk, f"Input: p={p}, l={l}, t={t}, r={r}", f"V: {volume:.2f}, LP: {lp:.2f}")
        st.markdown(f'<div class="hasil-box">{hasil_display}</div>', unsafe_allow_html=True)
        
        fig = get_3d_shape_fig(bentuk, p, l, t, r)
        st.plotly_chart(fig, use_container_width=True)

elif mode == "Pythagoras & Trigonometri":
    st.header("Pythagoras & Trigonometri")
    
    tab1, tab2 = st.tabs(["Pythagoras (Siku-siku)", "Trigonometri (Sin / Cos / Tan)"])
    
    with tab1:
        st.write("Segitiga Siku-siku dengan sisi $a$ (tinggi), $b$ (alas), dan $c$ (miring).")
        st.latex(r"c^2 = a^2 + b^2")
        
        calc_type = st.radio("Yang ingin dicari:", ("Sisi Miring (c)", "Sisi Tegak/Alas (a atau b)"))
        
        if calc_type == "Sisi Miring (c)":
            c1, c2 = st.columns(2)
            a = c1.number_input("Sisi Tegak (a)", min_value=1.0, value=3.0)
            b = c2.number_input("Sisi Alas (b)", min_value=1.0, value=4.0)
            
            if st.button("Hitung Sisi Miring"):
                c = math.sqrt(a**2 + b**2)
                st.success(f"Sisi Miring (c) = **{c:.4f}**")
                
                # Sudut
                angle_a = math.degrees(math.acos(b/c))
                st.info(f"Sudut alas: {angle_a:.2f}°")
                add_to_history("Pythagoras (Miring)", f"a={a}, b={b}", f"c: {c:.2f}, Sudut: {angle_a:.2f}°")
                plot_triangle_trig(a, b, c, angle_a)
                
        else:
            c1, c2 = st.columns(2)
            c = c1.number_input("Sisi Miring (c)", min_value=1.0, value=5.0)
            known_side = c2.number_input("Sisi Diketahui (a atau b)", min_value=1.0, value=4.0)
            
            if st.button("Hitung Sisi Lain"):
                if known_side >= c:
                    st.error("Sisi tegak/alas tidak boleh lebih besar atau sama dengan sisi miring!")
                else:
                    missing_side = math.sqrt(c**2 - known_side**2)
                    st.success(f"Sisi Lain = **{missing_side:.4f}**")
                    
                    b = known_side
                    a = missing_side
                    angle_a = math.degrees(math.acos(b/c))
                    st.info(f"Sudut: {angle_a:.2f}°")
                    add_to_history("Pythagoras (Sisi)", f"c={c}, known={known_side}", f"Sisi Lain: {missing_side:.2f}, Sudut: {angle_a:.2f}°")
                    plot_triangle_trig(a, b, c, angle_a)

    with tab2:
        input_type = st.radio("Input:", ("Sudut (Derajat)", "Nilai Sin / Cos / Tan (Balik ke Sudut)"))
        
        if input_type == "Sudut (Derajat)":
            deg = st.number_input("Besar Sudut (°)", value=30.0, step=1.0, min_value=0.0, max_value=360.0)
            if st.button("Hitung Nilai"):
                rad = math.radians(deg)
                val_sin = math.sin(rad)
                val_cos = math.cos(rad)
                val_tan = math.tan(rad) if abs(val_cos) > 1e-9 else float('inf')
                
                c1, c2, c3 = st.columns(3)
                c1.metric("Sin", f"{val_sin:.4f}")
                c2.metric("Cos", f"{val_cos:.4f}")
                c3.metric("Tan", f"{val_tan:.4f}")
                
                # Visualisasi segitiga satuan (jika sudut < 90)
                add_to_history("Trigonometri", f"Sudut={deg}°", f"Sin: {val_sin:.2f}, Cos: {val_cos:.2f}, Tan: {val_tan:.2f}")
                if 0 < deg < 90:
                    st.write("Visualisasi pada Segitiga Siku-siku (hypotenuse = 1):")
                    plot_triangle_trig(val_sin, val_cos, 1.0, deg)
                    
        else:
            val_type = st.selectbox("Tipe Nilai:", ("Sin", "Cos", "Tan"))
            val = st.number_input("Nilai", value=0.5, step=0.1)
            
            if st.button("Hitung Sudut"):
                deg = 0
                valid = True
                if val_type == "Sin":
                    if -1 <= val <= 1:
                        deg = math.degrees(math.asin(val))
                    else:
                        st.error("Nilai Sin harus di antara -1 dan 1")
                        valid = False
                elif val_type == "Cos":
                    if -1 <= val <= 1:
                        deg = math.degrees(math.acos(val))
                    else:
                        st.error("Nilai Cos harus di antara -1 dan 1")
                        valid = False
                elif val_type == "Tan":
                    deg = math.degrees(math.atan(val))
                
                if valid:
                    st.success(f"Sudut = **{deg:.2f}°**")
                    if 0 < deg < 90 and val_type in ["Sin", "Cos", "Tan"]:
                        c = 1.0
                        if val_type == "Tan":
                            b = 1.0
                            a = val
                            c = math.sqrt(a**2 + b**2)
                        else:
                            rad = math.radians(deg)
                            a = math.sin(rad)
                            b = math.cos(rad)
                        plot_triangle_trig(a, b, c, deg)
                    
                    add_to_history("Trigonometri (Inv)", f"Input={val_type}={val}", f"Sudut: {deg:.2f}°")

elif mode == "Komparasi (3D)":
    st.header("Komparasi Bangun Ruang")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Bangun A")
        bentuk1 = st.selectbox("Pilih:", ("Kubus", "Balok", "Tabung", "Bola", "Kerucut", "Limas Segiempat"), key="b1")
        p1, l1, t1, r1 = get_3d_input_ui(bentuk1, satuan, key_suffix="_A")

    with col2:
        st.subheader("Bangun B")
        bentuk2 = st.selectbox("Pilih:", ("Kubus", "Balok", "Tabung", "Bola", "Kerucut", "Limas Segiempat"), key="b2")
        p2, l2, t2, r2 = get_3d_input_ui(bentuk2, satuan, key_suffix="_B")

    if st.button("Bandingkan Bangun", disabled=(bentuk1 == bentuk2)):
        v1, lp1 = hitung_bangun_ruang(bentuk1, p1, l1, t1, r1)
        v2, lp2 = hitung_bangun_ruang(bentuk2, p2, l2, t2, r2)
        
        c_res1, c_res2 = st.columns(2)
        with c_res1:
            st.info(f"**{bentuk1}**")
            st.write(f"Volume: {v1:.2f} {satuan}³")
            st.write(f"Luas Permukaan: {lp1:.2f} {satuan}²")
            fig1 = get_3d_shape_fig(bentuk1, p1, l1, t1, r1)
            st.plotly_chart(fig1, use_container_width=True)
            
        with c_res2:
            st.info(f"**{bentuk2}**")
            st.write(f"Volume: {v2:.2f} {satuan}³")
            st.write(f"Luas Permukaan: {lp2:.2f} {satuan}²")
            fig2 = get_3d_shape_fig(bentuk2, p2, l2, t2, r2)
            st.plotly_chart(fig2, use_container_width=True)
            
        st.divider()
        st.subheader("Analisis Perbandingan")
        diff_v = abs(v1 - v2)
        diff_lp = abs(lp1 - lp2)
        
        if v1 > v2:
            st.success(f"Volume **{bentuk1}** lebih besar **{diff_v:.2f} {satuan}³** daripada {bentuk2}.")
        elif v2 > v1:
            st.success(f"Volume **{bentuk2}** lebih besar **{diff_v:.2f} {satuan}³** daripada {bentuk1}.")
        else:
            st.warning("Volume kedua bangun **SAMA**.")
            
        if lp1 > lp2:
            st.write(f"Luas Permukaan **{bentuk1}** lebih besar **{diff_lp:.2f} {satuan}²**.")
        elif lp2 > lp1:
            st.write(f"Luas Permukaan **{bentuk2}** lebih besar **{diff_lp:.2f} {satuan}²**.")

elif mode == "Jaring-Jaring (Visual)":
    st.header("Jaring-Jaring Bangun Ruang")
    st.info("Visualisasi bagaimana bangun ruang 'dibuka' menjadi bidang datar.")
    
    bentuk = st.selectbox("Pilih Bangun:", ("Kubus", "Balok", "Tabung", "Kerucut", "Limas Segiempat"))
    
    p, l, t, r = get_3d_input_ui(bentuk, satuan, key_suffix="_net")

    if st.button("Tampilkan Jaring-Jaring"):
        col_3d, col_net = st.columns(2)
        
        with col_3d:
            st.subheader("Bentuk 3D")
            fig_3d = get_3d_shape_fig(bentuk, p, l, t, r)
            st.plotly_chart(fig_3d, use_container_width=True)
            
        with col_net:
            st.subheader("Jaring-Jaring 2D")
            plot_net_shape(bentuk, p, l, t, r)