import streamlit as st
import time
import pandas as pd
import random

# 1. Configurare pagină (Trebuie să fie prima linie executabilă)
st.set_page_config(page_title="Simulare Completă Internet", page_icon="🌐", layout="wide")

def main():
    st.title("🌐 Călătoria Completă a unui Semnal")
    st.markdown("""
    **Bine ai venit în culisele internetului!** Vom urmări drumul informației în două etape:
    1. **În interiorul calculatorului** (Digitalizare & Împachetare)
    2. **În jurul lumii** (Rutare Fizică & Infrastructură)
    """)
    st.divider()

    # --- CONFIGURARE ---
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("🛠️ Pasul 1: Creează Mesajul")
        user_message = st.text_input("Ce vrei să trimiți?", "Salut lume!")
        traseu_tip = st.radio("Alege infrastructura de transport:",
                              ("Cablu Submarin (Fibră Optică)", "Satelit (Starlink/LEO)"))
        start_btn = st.button("🚀 INIȚIAZĂ TRANSMISIA", type="primary")

    # --- DEFINIRE TRASEE GEOGRAFICE ---
    # Traseu Cablu: RO -> Germania -> UK -> Atlantic -> SUA
    path_cable = [
        {"nume": "Laptopul Tău (București)", "lat": 44.4268, "lon": 26.1025, "tip": "Sursă"},
        {"nume": "Router ISP (București)", "lat": 44.4300, "lon": 26.0900, "tip": "Router"},
        {"nume": "Nod Frankfurt (Germania)", "lat": 50.1109, "lon": 8.6821, "tip": "Exchange"},
        {"nume": "Cablu Submarin (Oceanul Atlantic)", "lat": 45.000, "lon": -30.000, "tip": "Fibră Optică"},
        {"nume": "Landing Station (New York)", "lat": 40.7128, "lon": -74.0060, "tip": "Intrare SUA"},
        {"nume": "Server Google (Virginia)", "lat": 39.0438, "lon": -77.4874, "tip": "Destinație"}
    ]

    # Traseu Satelit: RO -> Spațiu -> SUA
    path_satellite = [
        {"nume": "Laptopul Tău (București)", "lat": 44.4268, "lon": 26.1025, "tip": "Sursă"},
        {"nume": "Antena Satelit (Sol)", "lat": 44.4500, "lon": 26.1100, "tip": "Uplink"},
        {"nume": "Satelit LEO 1 (Spațiu - Europa)", "lat": 48.00, "lon": 15.00, "tip": "Satelit"},
        {"nume": "Satelit LEO 2 (Spațiu - Atlantic)", "lat": 42.00, "lon": -40.00, "tip": "Satelit"},
        {"nume": "Gateway (Sol - SUA)", "lat": 41.00, "lon": -73.00, "tip": "Downlink"},
        {"nume": "Server Google (Virginia)", "lat": 39.0438, "lon": -77.4874, "tip": "Destinație"}
    ]

    active_path = path_cable if traseu_tip == "Cablu Submarin (Fibră Optică)" else path_satellite

    # --- ZONA DE SIMULARE ---
    if start_btn:

        # === ETAPA 1: LOGICA (DIGITALIZARE) ===
        st.subheader("💻 Etapa 1: Procesare Internă (Logic)")

        col_logic1, col_logic2 = st.columns(2)

        with col_logic1:
            st.info("🔄 1. Transformare în Binar")
            time.sleep(1)
            # Transformare text -> binar
            binary_rep = ' '.join(format(ord(x), 'b') for x in user_message)
            st.code(binary_rep, language="text")
            st.caption("Computerul transformă fiecare literă într-un șir de 0 și 1.")

        with col_logic2:
            time.sleep(1)
            st.info("📦 2. Împachetare IP")
            # Creare pachet virtual
            packet_data = {
                "Sursă": "192.168.1.10",
                "Destinație": "142.250.180.14",
                "Protocol": "TCP",
                "Payload (Conținut)": binary_rep[:20] + "..." # Arătăm doar începutul
            }
            st.json(packet_data)
            st.caption("Datele binare sunt puse într-un 'plic' digital cu adrese.")

        st.divider()

        # === ETAPA 2: FIZICA (TRAVEL) ===
        st.subheader(f"🌍 Etapa 2: Călătoria prin Lume via {traseu_tip}")

        # Locuri goale pentru hartă și loguri care se vor actualiza
        col_map, col_log = st.columns([2, 1])

        with col_map:
            map_placeholder = st.empty()

        with col_log:
            log_placeholder = st.empty()

        visited_locations = []

        # Bucla de animație
        for i, step in enumerate(active_path):
            visited_locations.append(step)

            # 1. Actualizare Hartă
            df = pd.DataFrame(visited_locations)
            # Culori diferite: Albastru pentru cablu, Roșu pentru satelit
            color_hex = '#0000FF' if "Cablu" in traseu_tip else '#FF0000'
            map_placeholder.map(df, latitude='lat', longitude='lon', size=300, color=color_hex)

            # 2. Actualizare Log
            with log_placeholder.container():
                st.write(f"**Pasul {i+1}/{len(active_path)}:**")
                st.success(f"📍 {step['nume']}")

                # Date tehnice simulate
                latency = (i + 1) * (15 if "Cablu" in traseu_tip else 25) # Satelitul are latență mai mare
                st.code(f"""
Status: FORWARDING...
Tip Nod: {step['tip']}
Latență: {latency} ms
TTL: {64 - i}
                """, language="yaml")

            # Pauză pentru efect dramatic
            time.sleep(1.5)

        # === FINAL ===
        st.balloons()
        st.success(f"✅ Mesajul '{user_message}' a ajuns la destinație!")

if __name__ == "__main__":
    main()