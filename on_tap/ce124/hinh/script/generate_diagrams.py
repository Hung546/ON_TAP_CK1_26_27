"""Generate all theory diagrams for CE124 (Các thiết bị và mạch điện tử).
Run with: /home/hung/UIT/CK1/on_tap/.venv/bin/python generate_diagrams.py
Outputs PNG files into ../ (i.e., ce124/hinh/).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False


def save_fig(fig, name, dpi=150):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {path}")


# 1. Ch01: Basic DC voltage divider / Thevenin demo circuit
def make_ch01_thevenin():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.8)
        d += elm.SourceV().up().label("$U = 12\\,\\mathrm{V}$")
        d += elm.Resistor().right().label("$R_1 = 2\\,\\Omega$")
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label("$R_2 = 4\\,\\Omega$")
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.8)
        d += elm.Dot(open=True).label("A", loc="right")
        ax_x = d.here[0]
        d += elm.Line().at((ax_x - 1.8, 0)).right().length(1.8)
        d += elm.Dot(open=True).label("B", loc="right")
        d.save(os.path.join(OUT_DIR, "ch01_thevenin_demo.png"), dpi=150)
    print("Saved: ch01_thevenin_demo.png")


# 2. Ch02: Diode V-I characteristic + 3 models + Zener breakdown
def make_ch02_diode_vi():
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))

    # Left: Real Diode V-I curve with Zener breakdown
    ax = axes[0]
    v_f = np.linspace(0, 0.92, 300)
    i_f = 1e-10 * (np.exp(v_f / 0.038) - 1) * 1e3  # mA, scaled for visual clarity
    i_f = np.clip(i_f, 0, 50)
    v_r = np.linspace(-6.5, 0, 300)
    i_r = -0.2 - 35 * (1 / (1 + np.exp((v_r + 5.6) / 0.08)))
    i_r = np.where(v_r > -5.0, -0.2, i_r)

    ax.plot(v_f, i_f, color="#1565C0", lw=2.2, label="Đặc tuyến thuận (Si)")
    ax.plot(v_r, i_r, color="#C62828", lw=2.2, label="Đặc tuyến nghịch / Zener")
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.axvline(0.7, color="#1565C0", ls="--", lw=1, alpha=0.7)
    ax.text(0.72, 30, "$V_F \\approx 0.7\\,\\mathrm{V}$", fontsize=9, color="#1565C0")
    ax.axvline(-5.6, color="#C62828", ls="--", lw=1, alpha=0.7)
    ax.text(-5.4, -22, "$V_Z = 5.6\\,\\mathrm{V}$", fontsize=9, color="#C62828")
    ax.annotate("$I_{ZK}$", xy=(-5.6, -3), xytext=(-4.2, -8),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=9)
    ax.annotate("$I_{ZM}$", xy=(-5.65, -28), xytext=(-4.2, -31),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=9)
    ax.set_xlim(-7, 1.5)
    ax.set_ylim(-38, 52)
    ax.set_xlabel("$V_D$ (V)")
    ax.set_ylabel("$I_D$ (mA)")
    ax.set_title("Đặc tuyến V–I của Diode & vùng Zener")
    ax.grid(True, ls=":", alpha=0.6)
    ax.legend(fontsize=8, loc="upper left")

    # Right: 3 diode models (Ideal, Practical, Complete)
    ax = axes[1]
    ax.plot([-2, 0, 0], [0, 0, 45], color="#2E7D32", lw=2.2, label="Lý tưởng ($V_\\gamma=0, r'_d=0$)")
    ax.plot([-2, 0.7, 0.7], [0, 0, 45], color="#EF6C00", lw=2.2, ls="--", label="Thực ($V_\\gamma=0.7\\,\\mathrm{V}, r'_d=0$)")
    ax.plot([-2, 0.7, 1.15], [0, 0, 45], color="#6A1B9A", lw=2.2, ls="-.", label="Hoàn chỉnh ($V_\\gamma=0.7\\,\\mathrm{V}, r'_d=10\\,\\Omega$)")
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-5, 50)
    ax.set_xlabel("$V_D$ (V)")
    ax.set_ylabel("$I_D$ (mA)")
    ax.set_title("So sánh 3 mô hình tuyến tính hóa Diode")
    ax.grid(True, ls=":", alpha=0.6)
    ax.legend(fontsize=8, loc="upper left")

    fig.tight_layout()
    save_fig(fig, "ch02_diode_vi.png")


# 3. Ch02: Rectifier waveforms (half-wave, full-wave, filtered ripple)
def make_ch02_chinh_luu_song():
    t = np.linspace(0, 3 * (1 / 50), 1200)  # 3 cycles of 50 Hz
    ms = t * 1e3
    vp = 12.0
    vd = 0.7
    vin = vp * np.sin(2 * np.pi * 50 * t)
    vhw = np.maximum(0, vin - vd)
    vfw = np.maximum(0, np.abs(vin) - 2 * vd)

    # Filtered full-wave approximation
    v_peak = vp - 2 * vd
    v_filt = np.zeros_like(t)
    vc = 0.0
    dt = t[1] - t[0]
    tau = 0.032  # RC time constant
    for i in range(len(t)):
        if vfw[i] >= vc:
            vc = vfw[i]
        else:
            vc = vc * np.exp(-dt / tau)
        v_filt[i] = vc

    fig, axes = plt.subplots(3, 1, figsize=(9.5, 6.2), sharex=True)
    axes[0].plot(ms, vin, color="#607D8B", lw=1.6, ls="--", label="$V_{in}$ ($V_p = 12\\,\\mathrm{V}$, 50 Hz)")
    axes[0].plot(ms, vhw, color="#1565C0", lw=2.2, label="Bán chu kỳ: $V_{p(out)} = 11.3\\,\\mathrm{V}$")
    axes[0].set_ylabel("V (V)")
    axes[0].set_title("Chỉnh lưu bán chu kỳ ($f_{out} = f_{in}$)")
    axes[0].legend(loc="upper right", fontsize=8.5)
    axes[0].grid(True, ls=":", alpha=0.6)

    axes[1].plot(ms, vin, color="#607D8B", lw=1.3, ls="--", alpha=0.7, label="$V_{in}$")
    axes[1].plot(ms, vfw, color="#2E7D32", lw=2.2, label="Cầu toàn chu kỳ: $V_{p(out)} = 10.6\\,\\mathrm{V}$")
    axes[1].set_ylabel("V (V)")
    axes[1].set_title("Chỉnh lưu cầu toàn chu kỳ ($f_{out} = 2f_{in}$)")
    axes[1].legend(loc="upper right", fontsize=8.5)
    axes[1].grid(True, ls=":", alpha=0.6)

    axes[2].plot(ms, vfw, color="#A5D6A7", lw=1.3, ls="--", label="Trước lọc tụ")
    axes[2].plot(ms, v_filt, color="#D84315", lw=2.2, label="Sau lọc tụ $C$ (gợn áp $V_{r(pp)}$)")
    vdc = np.mean(v_filt[400:])
    axes[2].axhline(vdc, color="#37474F", ls=":", lw=1.3, label=f"$V_{{DC}} \\approx {vdc:.2f}\\,\\mathrm{{V}}$")
    axes[2].set_xlabel("Thời gian $t$ (ms)")
    axes[2].set_ylabel("V (V)")
    axes[2].set_title("Mạch lọc nguồn RC (tụ song song tải)")
    axes[2].legend(loc="lower right", fontsize=8.5)
    axes[2].grid(True, ls=":", alpha=0.6)

    fig.tight_layout()
    save_fig(fig, "ch02_chinh_luu_song.png")


# 4. Ch02: Zener voltage regulator circuit
def make_ch02_zener_reg():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.9)
        d += elm.SourceV().up().label("$V_i$")
        d += elm.Resistor().right().label("$R_S$")
        node1 = d.here
        d += elm.Dot()
        d.push()
        d += elm.Zener().down().reverse().label("$V_Z$", loc="bottom")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(2.4)
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label("$R_L$")
        d += elm.Dot()
        d += elm.Line().left().length(2.4)
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Dot(open=True).label("$+$ $V_o$", loc="right")
        vx = d.here[0]
        d += elm.Line().at((vx - 1.2, 0)).right().length(1.2)
        d += elm.Dot(open=True).label("$-$", loc="right")
        d += elm.Ground().at((vx - 1.2, 0))
        # Current arrows labels
        d.add(elm.Label().at((node1[0] - 0.6, node1[1] + 0.35)).label("$I_{RS} \\rightarrow$"))
        d.add(elm.Label().at((node1[0] + 0.5, node1[1] - 0.65)).label("$I_Z \\downarrow$"))
        d.add(elm.Label().at((node1[0] + 2.95, node1[1] - 0.65)).label("$I_L \\downarrow$"))
        d.save(os.path.join(OUT_DIR, "ch02_zener_reg.png"), dpi=150)
    print("Saved: ch02_zener_reg.png")


# 5. Ch03: BJT output characteristics + DC load line + Q-point
def make_ch03_bjt_loadline():
    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    vce = np.linspace(0, 12, 400)
    beta = 100
    va = 120.0  # mild Early slope for realism

    for ib_uA in [20, 40, 60, 80, 100]:
        ic_mA = beta * (ib_uA * 1e-3) * (1 - np.exp(-vce / 0.28)) * (1 + vce / va)
        ax.plot(vce, ic_mA, color="#1565C0", lw=1.6)
        ax.text(10.1, ic_mA[-1] + 0.12, f"$I_B={ib_uA}\\,\\mu\\mathrm{{A}}$", fontsize=8.5, color="#1565C0")

    # DC Load line: VCC = 10 V, RC = 1 kOhm -> IC = (10 - VCE)/1k
    vcc = 10.0
    rc_k = 1.0
    vce_ll = np.linspace(0, vcc, 100)
    ic_ll = (vcc - vce_ll) / rc_k
    ax.plot(vce_ll, ic_ll, color="#C62828", lw=2.4, label="Đường tải DC: $I_C = (V_{CC}-V_{CE})/R_C$")

    # Q-point at IB = 50 uA -> IC = 5 mA, VCE = 5 V
    ax.plot([0, 10], [10, 0], "o", color="#C62828", ms=7)
    ax.annotate("$N$ (bão hòa)\n$I_{C(sat)}=V_{CC}/R_C=10\\,\\mathrm{mA}$",
                xy=(0, 10), xytext=(0.9, 10.3),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=8.5)
    ax.annotate("$M$ (ngưng)\n$V_{CE}=V_{CC}=10\\,\\mathrm{V}$",
                xy=(10, 0), xytext=(8.1, -1.6),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=8.5)

    ax.plot(5.0, 5.0, "o", color="#2E7D32", ms=9, zorder=5, label="Điểm tĩnh $Q$ tối ưu (5 V, 5 mA)")
    ax.plot([5, 5], [0, 5], ls="--", color="#2E7D32", lw=1.2)
    ax.plot([0, 5], [5, 5], ls="--", color="#2E7D32", lw=1.2)
    ax.text(5.15, 5.25, "$Q(V_{CEQ}, I_{CQ})$", fontsize=9.5, fontweight="bold", color="#2E7D32")

    # Shade saturation and cut-off regions
    ax.axvspan(0, 0.4, color="#FFEB3B", alpha=0.35, label="Vùng bão hòa ($V_{CE} \\leq V_{CE(sat)}$)")
    ax.axhspan(0, 0.35, color="#B0BEC5", alpha=0.35, label="Vùng ngưng ($I_B \\approx 0$)")

    ax.set_xlim(0, 12.2)
    ax.set_ylim(-2.2, 12.5)
    ax.set_xlabel("$V_{CE}$ (V)")
    ax.set_ylabel("$I_C$ (mA)")
    ax.set_title("Đặc tuyến ra BJT mắc CE, đường tải DC và điểm tĩnh Q ($V_{CC}=10\\,\\mathrm{V}, R_C=1\\,\\mathrm{k}\\Omega$)")
    ax.grid(True, ls=":", alpha=0.6)
    ax.legend(fontsize=8.2, loc="upper right")
    fig.tight_layout()
    save_fig(fig, "ch03_bjt_loadline.png")


# 6. Ch03: Voltage-divider bias BJT circuit (matching Buồi 03 p72-73!)
def make_ch03_voltage_divider():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=11.5, unit=2.6)
        # Left branch: R1, R2
        d += elm.Line().right().length(0.01)
        top_y = 5.4
        mid_y = 2.7
        # Q1 placed at (4.2, mid_y)
        q = d.add(elm.BjtNpn(circle=True).at((4.2, mid_y)).right().label("$\\beta_{DC}=100$", loc="right"))
        # Base node
        d += elm.Line().left().at(q.base).to((1.5, mid_y))
        d += elm.Dot()
        b_node = d.here
        d += elm.Resistor().at(b_node).up().to((1.5, top_y)).label("$R_1 = 10\\,\\mathrm{k}\\Omega$")
        d += elm.Resistor().at(b_node).down().to((1.5, 0)).label("$R_2 = 5.6\\,\\mathrm{k}\\Omega$")
        d += elm.Ground()
        # Collector branch
        d += elm.Resistor().at(q.collector).up().to((q.collector[0], top_y)).label("$R_C = 1.0\\,\\mathrm{k}\\Omega$")
        c_top = d.here
        # Emitter branch
        d += elm.Resistor().at(q.emitter).down().to((q.emitter[0], 0)).label("$R_E = 560\\,\\Omega$")
        d += elm.Ground()
        # VCC rail
        d += elm.Line().at((1.5, top_y)).to(c_top)
        d += elm.Dot().at(c_top)
        d += elm.Line().at(c_top).up().length(0.7).label("$V_{CC} = +10\\,\\mathrm{V}$", loc="right")
        d += elm.Dot(open=True)
        # Labels B, C, E
        d.add(elm.Label().at((b_node[0] + 0.5, b_node[1] + 0.25)).label("B"))
        d.add(elm.Label().at((q.collector[0] + 0.35, q.collector[1] + 0.15)).label("C"))
        d.add(elm.Label().at((q.emitter[0] + 0.35, q.emitter[1] - 0.15)).label("E"))
        d.save(os.path.join(OUT_DIR, "ch03_bjt_voltage_divider.png"), dpi=150)
    print("Saved: ch03_bjt_voltage_divider.png")


# 7. Ch04: BJT CE AC equivalent circuit (re model)
def make_ch04_ce_ac():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=11, unit=2.6)
        d += elm.Dot(open=True).label("$+$ $v_i$", loc="left")
        d += elm.Line().right().length(1.0)
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().length(3.0).label("$R_B$", loc="top")
        d += elm.Dot()
        gnd_y = d.here[1]
        d.pop()
        d += elm.Line().right().length(1.5)
        d += elm.Dot()
        d.add(elm.Label().at((d.here[0], d.here[1] + 0.32)).label("B"))
        d += elm.Resistor().down().length(1.5).label("$\\beta r_e$", loc="top")
        e_node = d.here
        d += elm.Dot()
        d.add(elm.Label().at((e_node[0] - 0.35, e_node[1])).label("E"))
        d += elm.Resistor().down().length(1.5).label("$R_E$\n(bỏ nếu\ncó $C_E$)", loc="bottom")
        # Return wire
        d += elm.Line().left().to((1.0, gnd_y))
        d += elm.Ground().at((1.0, gnd_y))
        # Current source beta * ib from C to E
        c_x = e_node[0] + 2.8
        c_y = e_node[1] + 1.5
        d += elm.Line().at(e_node).right().to((c_x, e_node[1]))
        d += elm.SourceControlledI().at((c_x, c_y)).down().to((c_x, e_node[1])).label("$\\beta i_b$", loc="bottom")
        d += elm.Dot().at((c_x, c_y))
        d.add(elm.Label().at((c_x, c_y + 0.32)).label("C"))
        d += elm.Line().at((c_x, c_y)).right().length(1.8)
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().to((c_x + 1.8, gnd_y)).label("$R_C$", loc="top")
        d += elm.Dot()
        d += elm.Line().left().to((e_node[0], gnd_y))
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Dot(open=True).label("$+$ $v_o$", loc="right")
        d += elm.Dot(open=True).at((c_x + 2.8, gnd_y)).label("$-$", loc="right")
        d += elm.Line().at((c_x + 1.8, gnd_y)).to((c_x + 2.8, gnd_y))
        d.save(os.path.join(OUT_DIR, "ch04_bjt_ce_ac.png"), dpi=150)
    print("Saved: ch04_bjt_ce_ac.png")


# 8. Ch05: JFET, D-MOSFET, E-MOSFET transfer curves
def make_ch05_fet_curves():
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 3.8), sharey=False)

    # JFET n-channel (Shockley): IDSS = 10 mA, VGS(off) = -4 V
    ax = axes[0]
    vgs = np.linspace(-4, 0, 200)
    id_j = 10.0 * (1 - vgs / (-4.0)) ** 2
    ax.plot(vgs, id_j, color="#1565C0", lw=2.3)
    ax.axvline(0, color="black", lw=0.8)
    ax.axhline(0, color="black", lw=0.8)
    ax.plot([-4, 0], [0, 10], "o", color="#C62828", ms=6)
    ax.text(-3.95, 0.7, "$V_{GS(off)}=-4\\,\\mathrm{V}$", fontsize=8.5, color="#C62828")
    ax.text(-1.55, 9.7, "$I_{DSS}=10\\,\\mathrm{mA}$", fontsize=8.5, color="#C62828")
    ax.set_xlabel("$V_{GS}$ (V)")
    ax.set_ylabel("$I_D$ (mA)")
    ax.set_title("JFET kênh n ($V_{GS} \\leq 0$)")
    ax.set_xlim(-4.5, 1.0)
    ax.set_ylim(-0.5, 12)
    ax.grid(True, ls=":", alpha=0.6)

    # D-MOSFET n-channel (depletion + enhancement)
    ax = axes[1]
    vgs_d = np.linspace(-4, 2, 250)
    id_d = 6.0 * (1 - vgs_d / (-4.0)) ** 2
    ax.plot(vgs_d[vgs_d <= 0], id_d[vgs_d <= 0], color="#1565C0", lw=2.3, label="Suy giảm ($V_{GS}<0$)")
    ax.plot(vgs_d[vgs_d >= 0], id_d[vgs_d >= 0], color="#EF6C00", lw=2.3, label="Tăng cường ($V_{GS}>0$)")
    ax.axvline(0, color="black", lw=0.8)
    ax.axhline(0, color="black", lw=0.8)
    ax.plot(0, 6.0, "o", color="#C62828", ms=6)
    ax.text(0.15, 5.4, "$I_{DSS}=6\\,\\mathrm{mA}$", fontsize=8.5, color="#C62828")
    ax.set_xlabel("$V_{GS}$ (V)")
    ax.set_ylabel("$I_D$ (mA)")
    ax.set_title("D-MOSFET kênh n (2 chế độ)")
    ax.set_xlim(-4.5, 2.5)
    ax.set_ylim(-0.5, 15)
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(True, ls=":", alpha=0.6)

    # E-MOSFET n-channel (VGS(th) = 2 V, K = 50 mA/V^2 -> ID(on)=200 mA at VGS=4V)
    ax = axes[2]
    vgs_e = np.linspace(0, 5, 250)
    k = 200.0 / (4.0 - 2.0) ** 2  # mA/V^2
    id_e = np.where(vgs_e > 2.0, k * (vgs_e - 2.0) ** 2, 0.0)
    ax.plot(vgs_e, id_e, color="#2E7D32", lw=2.3)
    ax.axvline(0, color="black", lw=0.8)
    ax.axhline(0, color="black", lw=0.8)
    ax.plot([2.0, 4.0], [0, 200], "o", color="#C62828", ms=6)
    ax.text(1.75, 18, "$V_{GS(th)}=2\\,\\mathrm{V}$", fontsize=8.5, color="#C62828")
    ax.text(2.45, 210, "$I_{D(on)}=200\\,\\mathrm{mA}$", fontsize=8.5, color="#C62828")
    ax.set_xlabel("$V_{GS}$ (V)")
    ax.set_ylabel("$I_D$ (mA)")
    ax.set_title("E-MOSFET kênh n ($V_{GS} > V_{GS(th)}$)")
    ax.set_xlim(0, 5.2)
    ax.set_ylim(-15, 280)
    ax.grid(True, ls=":", alpha=0.6)

    fig.tight_layout()
    save_fig(fig, "ch05_fet_curves.png")


# 9. Ch06: 3 basic Op-Amp negative feedback configurations
def make_ch06_opamp_basic():
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
    for ax in axes:
        ax.axis("off")

    # Save each via schemdraw into temp and compose cleanly
    def draw_noninv(path):
        with schemdraw.Drawing(show=False) as d:
            d.config(fontsize=11, unit=2.2)
            op = d.add(elm.Opamp(leads=True))
            d += elm.Line().at(op.in2).left().length(0.9)
            d += elm.Dot(open=True).label("$V_{in}$", loc="left")
            d += elm.Line().at(op.in1).left().length(0.5)
            n1 = d.here
            d += elm.Dot()
            d += elm.Line().up().length(1.3)
            d += elm.Resistor().right().to((op.out[0], n1[1] + 1.3)).label("$R_f$")
            d += elm.Line().down().to(op.out)
            d += elm.Dot()
            d += elm.Line().at(op.in1).left().length(0.5)
            d += elm.Line().down().length(1.5)
            d += elm.Resistor().down().length(1.4).label("$R_i$")
            d += elm.Ground()
            d += elm.Line().at(op.out).right().length(0.7)
            d += elm.Dot(open=True).label("$V_{out}$", loc="right")
            d.save(path, dpi=150)

    def draw_inv(path):
        with schemdraw.Drawing(show=False) as d:
            d.config(fontsize=11, unit=2.2)
            op = d.add(elm.Opamp(leads=True))
            d += elm.Resistor().at(op.in1).left().label("$R_i$")
            d += elm.Dot(open=True).label("$V_{in}$", loc="left")
            d += elm.Line().at(op.in2).left().length(0.4)
            d += elm.Ground()
            d += elm.Dot().at(op.in1)
            d += elm.Line().at(op.in1).up().length(1.3)
            d += elm.Resistor().right().to((op.out[0], op.in1[1] + 1.3)).label("$R_f$")
            d += elm.Line().down().to(op.out)
            d += elm.Dot()
            d += elm.Line().at(op.out).right().length(0.7)
            d += elm.Dot(open=True).label("$V_{out}$", loc="right")
            d.save(path, dpi=150)

    def draw_follower(path):
        with schemdraw.Drawing(show=False) as d:
            d.config(fontsize=11, unit=2.2)
            op = d.add(elm.Opamp(leads=True))
            d += elm.Dot(open=True).at(op.in2).label("$V_{in}$", loc="left")
            d += elm.Line().at(op.in1).left().length(0.5)
            d += elm.Line().up().length(1.2)
            d += elm.Line().right().to((op.out[0], op.in1[1] + 1.2))
            d += elm.Line().down().to(op.out)
            d += elm.Dot()
            d += elm.Line().at(op.out).right().length(0.7)
            d += elm.Dot(open=True).label("$V_{out}$", loc="right")
            d.save(path, dpi=150)

    tmp_paths = [os.path.join(OUT_DIR, f"_tmp_op{i}.png") for i in range(3)]
    draw_noninv(tmp_paths[0])
    draw_inv(tmp_paths[1])
    draw_follower(tmp_paths[2])

    titles = [
        "Không đảo: $A_{cl} = 1 + R_f/R_i$",
        "Đảo: $A_{cl} = -R_f/R_i$",
        "Theo điện áp: $A_{cl} = 1$",
    ]
    for ax, p, title in zip(axes, tmp_paths, titles):
        ax.imshow(plt.imread(p))
        ax.set_title(title, fontsize=10.5, fontweight="bold")
        os.remove(p)

    fig.tight_layout()
    save_fig(fig, "ch06_opamp_basic.png")


# 10. Ch06: Schmitt trigger hysteresis + triangular/square relaxation oscillator
def make_ch06_schmitt_wien():
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.1))

    # Left: Schmitt trigger hysteresis loop (UTP = +3 V, LTP = -3 V, Vout = +-12 V)
    ax = axes[0]
    ax.plot([-6, 3], [12, 12], color="#1565C0", lw=2.4)
    ax.plot([3, 3], [12, -12], color="#1565C0", lw=2.0, ls="--")
    ax.plot([3, 6], [-12, -12], color="#1565C0", lw=2.4)
    ax.plot([3, -3], [-12, -12], color="#C62828", lw=2.4)
    ax.plot([-3, -3], [-12, 12], color="#C62828", lw=2.0, ls="--")
    ax.plot([-3, -6], [12, 12], color="#C62828", lw=2.4)
    ax.axhline(0, color="black", lw=0.7)
    ax.axvline(0, color="black", lw=0.7)
    ax.annotate("UTP = +3 V", xy=(3, 0), xytext=(3.3, 3.0),
                arrowprops=dict(arrowstyle="->", color="#1565C0"), fontsize=8.5, color="#1565C0")
    ax.annotate("LTP = −3 V", xy=(-3, 0), xytext=(-5.6, -4.2),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=8.5, color="#C62828")
    ax.set_xlabel("$V_{in}$ (V)")
    ax.set_ylabel("$V_{out}$ (V)")
    ax.set_title("Đặc tuyến trễ mạch Schmitt Trigger (đảo)")
    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(-15, 15)
    ax.grid(True, ls=":", alpha=0.6)

    # Right: Relaxation oscillator waveforms (square + triangle)
    ax = axes[1]
    t = np.linspace(0, 4, 800)  # 2 full periods (T = 2 ms)
    v_sq = np.where((t % 2) < 1, 10.0, -10.0)
    v_tri = np.where((t % 2) < 1, -5.0 + 10.0 * (t % 2), 5.0 - 10.0 * ((t % 2) - 1))
    ax.plot(t, v_sq, color="#1565C0", lw=2.0, label="Ngõ ra so sánh ($V_{out1}$, xung vuông)")
    ax.plot(t, v_tri, color="#D84315", lw=2.2, label="Ngõ ra tích phân ($V_{out2}$, tam giác)")
    ax.axhline(0, color="black", lw=0.7)
    ax.set_xlabel("Thời gian $t$ (ms)")
    ax.set_ylabel("Điện áp (V)")
    ax.set_title("Dạng sóng mạch dao động tích thoát vuông–tam giác")
    ax.set_ylim(-13, 13)
    ax.legend(fontsize=8, loc="upper right")
    ax.grid(True, ls=":", alpha=0.6)

    fig.tight_layout()
    save_fig(fig, "ch06_schmitt_wien.png")


# 11. Ch07: Passive RC low-pass and high-pass filters
def make_ch07_passive_rc():
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.2))
    for ax in axes:
        ax.axis("off")

    p1 = os.path.join(OUT_DIR, "_tmp_lpf.png")
    p2 = os.path.join(OUT_DIR, "_tmp_hpf.png")
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.6)
        d += elm.Dot(open=True).label("$V_{in}$", loc="left")
        d += elm.Resistor().right().label("$R$")
        d += elm.Dot()
        d.push()
        d += elm.Capacitor().down().label("$C$")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Dot(open=True).label("$V_{out}$", loc="right")
        d.save(p1, dpi=150)

    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.6)
        d += elm.Dot(open=True).label("$V_{in}$", loc="left")
        d += elm.Capacitor().right().label("$C$")
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label("$R$")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Dot(open=True).label("$V_{out}$", loc="right")
        d.save(p2, dpi=150)

    axes[0].imshow(plt.imread(p1))
    axes[0].set_title("Hạ thông (Low-Pass) RC thụ động", fontweight="bold")
    axes[1].imshow(plt.imread(p2))
    axes[1].set_title("Thượng thông (High-Pass) RC thụ động", fontweight="bold")
    os.remove(p1)
    os.remove(p2)
    fig.tight_layout()
    save_fig(fig, "ch07_passive_rc.png")


# 12. Ch07: Bode plot of Butterworth LPF (order 1, 2, 4) and Band-Pass
def make_ch07_bode_filters():
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))

    fc = 1000.0
    f = np.logspace(1, 5, 800)
    r = f / fc

    ax = axes[0]
    for n, color, ls in [(1, "#1565C0", "-"), (2, "#2E7D32", "--"), (4, "#C62828", "-.")]:
        mag_db = -10.0 * np.log10(1.0 + r ** (2 * n))
        ax.semilogx(f, mag_db, color=color, ls=ls, lw=2.2, label=f"Bậc {n} ($-{20*n}\\,\\mathrm{{dB/dec}}$)")
    ax.axhline(-3, color="#607D8B", ls=":", lw=1.2)
    ax.axvline(fc, color="#607D8B", ls=":", lw=1.2)
    ax.text(fc * 1.12, -2.1, "$f_c = 1\\,\\mathrm{kHz}$ (−3 dB)", fontsize=8.5, color="#37474F")
    ax.set_xlabel("Tần số $f$ (Hz)")
    ax.set_ylabel("Độ lợi $A_v$ (dB)")
    ax.set_title("Đáp ứng Butterworth thông thấp theo bậc lọc")
    ax.set_ylim(-60, 5)
    ax.set_xlim(10, 1e5)
    ax.legend(fontsize=8.5, loc="lower left")
    ax.grid(True, which="both", ls=":", alpha=0.55)

    # Right: Band-pass filter (f0 = 1 kHz, Q = 2 -> BW = 500 Hz)
    ax = axes[1]
    f0 = 1000.0
    Q = 2.0
    x = f / f0
    mag_bp = 20.0 * np.log10((x / Q) / np.sqrt((1 - x ** 2) ** 2 + (x / Q) ** 2))
    ax.semilogx(f, mag_bp, color="#6A1B9A", lw=2.3, label="Thông dải ($f_0 = 1\\,\\mathrm{kHz}, Q = 2$)")
    fc1 = f0 * (-1 / (2 * Q) + np.sqrt(1 / (4 * Q ** 2) + 1))
    fc2 = f0 * (1 / (2 * Q) + np.sqrt(1 / (4 * Q ** 2) + 1))
    ax.axhline(-3, color="#607D8B", ls=":", lw=1.2)
    ax.plot([fc1, fc2], [-3, -3], "o", color="#C62828", ms=6)
    ax.annotate(f"$f_{{c1}}\\approx {fc1:.0f}\\,\\mathrm{{Hz}}$", xy=(fc1, -3), xytext=(120, -6),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=8.3)
    ax.annotate(f"$f_{{c2}}\\approx {fc2:.0f}\\,\\mathrm{{Hz}}$", xy=(fc2, -3), xytext=(2200, -6),
                arrowprops=dict(arrowstyle="->", color="#C62828"), fontsize=8.3)
    ax.set_xlabel("Tần số $f$ (Hz)")
    ax.set_ylabel("Độ lợi $A_v$ (dB)")
    ax.set_title("Đáp ứng thông dải: $BW = f_{c2}-f_{c1}$, $Q = f_0/BW$")
    ax.set_ylim(-35, 4)
    ax.set_xlim(50, 2e4)
    ax.legend(fontsize=8.5, loc="lower left")
    ax.grid(True, which="both", ls=":", alpha=0.55)

    fig.tight_layout()
    save_fig(fig, "ch07_bode_filters.png")


if __name__ == "__main__":
    make_ch01_thevenin()
    make_ch02_diode_vi()
    make_ch02_chinh_luu_song()
    make_ch02_zener_reg()
    make_ch03_bjt_loadline()
    make_ch03_voltage_divider()
    make_ch04_ce_ac()
    make_ch05_fet_curves()
    make_ch06_opamp_basic()
    make_ch06_schmitt_wien()
    make_ch07_passive_rc()
    make_ch07_bode_filters()
    print("ALL 12 DIAGRAMS GENERATED.")
