# estilos.py — Material Design · Paleta fría/pastel + cálida
import streamlit as st

def aplicar_estilos_custom():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&family=Nunito+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap');

/* ── TOKENS ── */
:root {
    --pri:      #4A6FA5;
    --pri-dk:   #375889;
    --pri-lt:   #EBF0F8;
    --pri-md:   #C8D7EF;
    --sec:      #5B9B8E;
    --sec-lt:   #E6F4F2;
    --ter:      #C17A5A;
    --ter-lt:   #F8EEE8;
    --amb:      #D4956A;
    --amb-lt:   #FDF3EB;
    --bg:       #F7F5F2;   
    --surface:  #FFFFFF;
    --surf2:    #F2F4F8;
    --brd:      #E4E8EF;
    --t-hi:     #1E2A3A;
    --t-md:     #4A5568;
    --t-lo:     #8E9BB0;
    --sh1: 0 1px 3px rgba(74,111,165,.10), 0 1px 2px rgba(74,111,165,.06);
    --sh2: 0 4px 12px rgba(74,111,165,.12), 0 2px 4px rgba(74,111,165,.07);
    --sh3: 0 8px 24px rgba(74,111,165,.14), 0 4px 8px rgba(74,111,165,.08);
    --r4:4px; --r8:8px; --r12:12px; --r16:16px; --r24:24px; --r-full:100px;
}

*, *::before, *::after { box-sizing:border-box; margin:0; padding:0; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main {
    background: var(--bg) !important;
    font-family: 'Nunito Sans', sans-serif !important;
    color: var(--t-hi) !important;
}

[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], #MainMenu, footer { display:none !important; }

[data-testid="stMainBlockContainer"], .main .block-container {
    max-width: 1000px !important;
    padding-top: 0.5rem !important;  
    padding-bottom: 5rem !important;
    padding-left: 1.25rem !important;
    padding-right: 1.25rem !important;
    margin: 0 auto !important;       
}

.topbar {
    display:flex; align-items:center; gap:10px;
    padding: 1rem 0 .85rem;
    border-bottom: 1px solid var(--brd);
    margin-bottom: 1.5rem;
    background: var(--bg);
}
.tlogo {
    width:32px; height:32px;
    background: linear-gradient(135deg, var(--pri), var(--pri-dk));
    border-radius: var(--r8);
    display:flex; align-items:center; justify-content:center;
    flex-shrink:0; box-shadow: var(--sh1);
}
.tname { font-family:'Nunito',sans-serif; font-size:.78rem; font-weight:800;
         color:var(--pri); text-transform:uppercase; letter-spacing:1.1px; }
.tsep  { width:1px; height:14px; background:var(--brd); margin:0 2px; }
.tsub  { font-size:.76rem; color:var(--t-lo); font-weight:600; }

.hero {
    background: linear-gradient(145deg, var(--pri) 0%, #3D5F8F 45%, #2E4D76 100%);
    border-radius: var(--r16);
    padding: 2rem 1.75rem 1.75rem;
    text-align: center;
    margin-bottom: 1.5rem;
    position: relative; overflow: hidden;
    box-shadow: var(--sh3);
}

.chip {
    display:inline-flex; align-items:center; gap:5px;
    background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.2);
    border-radius:var(--r-full); padding:3px 12px;
    font-size:.68rem; font-weight:700;
    color:rgba(255,255,255,.92); text-transform:uppercase; letter-spacing:.8px;
    margin-bottom:.8rem;
}
.hero h1 {
    font-family:'Nunito',sans-serif !important;
    font-size:1.65rem !important; font-weight:800 !important;
    color:#fff !important; line-height:1.2 !important;
    margin-bottom:.45rem !important;
}
.hero h1 em { font-style:italic; color:#F5D8CC; font-weight:600; }
.hero p { font-size:.84rem; color:rgba(255,255,255,.68); line-height:1.6;
          max-width:380px; margin:0 auto; }

.slabel {
    font-size:.68rem; font-weight:800; text-transform:uppercase;
    letter-spacing:.9px; color:var(--ter);
    display:flex; align-items:center; gap:7px;
    margin-bottom:.9rem;
}
.slabel::after { content:''; flex:1; height:1px; background:var(--brd); }

.pitem {
    display:flex; gap:.75rem; align-items:flex-start;
    padding:.65rem 0; border-bottom:1px solid var(--brd);
}
.pitem:last-child { border-bottom:none; }
.pico {
    flex-shrink:0; width:26px; height:26px; border-radius:50%;
    background:var(--sec-lt); display:flex; align-items:center; justify-content:center;
}
.ptit { font-size:.85rem; font-weight:700; color:var(--t-hi); margin-bottom:1px; }
.pdsc { font-size:.78rem; color:var(--t-lo); line-height:1.5; }

/* Configuración de inputs nativos */
[data-testid="stTextInput"] input, [data-testid="stSelectbox"] > div > div {
    background:var(--surface) !important; border:1.5px solid var(--brd) !important;
    border-radius:var(--r8) !important; color:var(--t-hi) !important;
    font-family:'Nunito Sans',sans-serif !important; font-size:.88rem !important;
    font-weight:600 !important; box-shadow:var(--sh1) !important;
}

/* Ocultar líneas divisorias molestas */
[data-testid="stMainBlockContainer"] hr, 
[data-testid="stHorizontalBlock"] + hr,
div[data-testid="stBlock"] > hr,
.element-container:has(hr) {
    display: none !important;
}

/* ── BOTONES LIKERT: COLORES ORIGINALES RECUPERADOS ── */
div[data-testid="stColumn"]:has(.normal-likert-trigger) button {
    background-color: var(--pri-lt) !important;
    color: var(--pri-dk) !important;
    border: 1.5px solid var(--pri-md) !important;
    border-radius: var(--r12) !important;
    font-weight: 700 !important;
    padding: 0.7rem 0.5rem !important;
    transition: all 0.2s ease !important;
}

div[data-testid="stColumn"]:has(.normal-likert-trigger) button:hover {
    background-color: var(--pri-md) !important;
    color: var(--pri-dk) !important;
    transform: translateY(-1px) !important;
}

/* ── BOTÓN SELECCIONADO (MANTIENE EL ESTILO OUTLINE RESALTADO) ── */
div[data-testid="stColumn"]:has(.active-likert-trigger) button {
    background-color: var(--pri) !important;
    color: #FFFFFF !important;
    border: 2px solid var(--pri-dk) !important;
    box-shadow: 0 0 0 3px rgba(74, 111, 165, 0.35) !important;
}

/* Colapsar los disparadores de st.markdown del Likert */
.element-container:has(.active-likert-trigger),
.element-container:has(.normal-likert-trigger) {
    height: 0px !important;
    min-height: 0px !important;
    margin: 0px !important;
    padding: 0px !important;
    overflow: hidden !important;
    position: absolute !important;
    pointer-events: none !important;
    opacity: 0 !important;
    width: 0px !important;
}

/* Estilos de botones de acción generales */
.btn-teal button {
    background-color: var(--sec) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--r8) !important;
    font-weight: 700 !important;
}
.btn-outline button {
    background-color: transparent !important;
    color: var(--t-md) !important;
    border: 1.5px solid var(--brd) !important;
    border-radius: var(--r8) !important;
    font-weight: 700 !important;
}

/* ── COMPORTAMIENTO RESPONSIVE (MÓVIL EN COLUMNA / NAVEGACIÓN EN 1 FILA) ── */

/* Fuerza a los botones inferiores a compartir siempre 1 única fila horizontal simétrica */
.nav-footer-row div[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    width: 100% !important;
    gap: 0.75rem !important;
}
.nav-footer-row div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
    flex: 1 1 0% !important;
    min-width: 0px !important;
}

/* Ajustes por defecto de pantalla grande para el Likert */
.likert-container div[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    gap: 0.5rem !important;
}

.modal-panel {
    width: 100%;
    margin: 1.5rem 0;
    display: flex;
    justify-content: center;
}

.modal-card,
.survey-card {
    width: 100%;
    max-width: 760px;
    background: var(--surface);
    border: 1px solid var(--brd);
    border-radius: var(--r16);
    padding: 1.5rem;
    box-shadow: var(--sh3);
}

.modal-card h3,
.survey-card h3 {
    margin-top: 0;
    color: var(--t-hi);
}

.modal-card p,
.modal-card ul,
.modal-card a,
.survey-card p {
    color: var(--t-md);
}

.modal-card a {
    color: var(--ter) !important;
    text-decoration: underline !important;
}

.modal-footer,
.survey-footer {
    display: flex !important;
    justify-content: flex-end;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin-top: 1rem;
}

.survey-card .question-card {
    background: #F9FAFC;
    padding: 1rem;
    border-radius: 12px;
    border: 1px solid var(--brd);
    margin-bottom: 1rem;
}

.survey-card .question-card div:first-child {
    font-size: 0.68rem;
    font-weight: 800;
    color: var(--sec);
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}

.survey-card .question-card div:nth-child(2) {
    font-size: 0.84rem;
    font-weight: 600;
    color: var(--t-hi);
    margin-bottom: 0.75rem;
}

/* Pantallas Pequeñas (Móviles) */
@media (max-width: 768px) {
    /* Convierte las 5 opciones Likert en una columna vertical */
    .likert-container div[data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        gap: 0.5rem !important;
    }
    .likert-container div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
        width: 100% !important;
        flex: 1 1 auto !important;
    }
    .modal-footer,
    .survey-footer {
        flex-direction: column;
        align-items: stretch;
    }
}

/* ── BOTONES DE ACCIÓN COMO TARJETAS (CARDS) HORIZONTALES ── */
/* Estilo base compartido para los tres botones */
.card-btn-link,
div[data-testid="stColumn"]:has(#consejos-trigger) button {
    border-radius: 14px !important;
    height: 74px !important;
    min-height: 74px !important;
    width: 100% !important;
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: flex-start !important;
    gap: 12px !important;
    padding: 12px 16px !important;
    box-sizing: border-box !important;
    margin: 0 !important;
    box-shadow: none !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
    text-decoration: none !important;
    font-family: 'Nunito Sans', sans-serif !important;
    border-style: solid !important;
    border-width: 1.5px !important;
}

/* 1: Descargar reporte PDF (Fondo azul pastel suave) */
.btn-pdf-card-link {
    background-color: #EFF6FF !important;
    border-color: #DBEAFE !important;
}
.btn-pdf-card-link:hover {
    background-color: #DBEAFE !important;
    border-color: #93C5FD !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(37,99,235,.08) !important;
}

/* 2: Ver consejos y recursos (Fondo púrpura pastel suave) */
div[data-testid="stColumn"]:has(#consejos-trigger) button {
    background-color: #FAF5FF !important;
    border-color: #F3E8FF !important;
}
div[data-testid="stColumn"]:has(#consejos-trigger) button:hover {
    background-color: #F3E8FF !important;
    border-color: #D8B4FE !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(124,58,237,.08) !important;
}

/* Colapsar por completo el contenedor invisible de st.markdown para evitar desfases verticales */
.element-container:has(#consejos-trigger) {
    display: none !important;
    height: 0px !important;
    min-height: 0px !important;
    margin: 0px !important;
    padding: 0px !important;
}

/* 3: Hablar con un orientador (Fondo verde pastel suave) */
.btn-whatsapp-card {
    background-color: #ECFDF5 !important;
    border-color: #D1FAE5 !important;
}
.btn-whatsapp-card:hover {
    background-color: #D1FAE5 !important;
    border-color: #6EE7B7 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(5,150,105,.08) !important;
}

/* Iconos de las tarjetas de enlace HTML (PDF y WhatsApp) */
.card-btn-icon {
    width: 44px !important;
    height: 44px !important;
    border-radius: 50% !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    font-size: 18px !important;
    flex-shrink: 0 !important;
    margin: 0 !important;
}

/* Color e imagen de fondo para el icono del PDF */
.btn-pdf-card-link .card-btn-icon {
    background-color: #DBEAFE !important;
    color: #1A73E8 !important;
}

/* Color e imagen de fondo para el icono de WhatsApp */
.btn-whatsapp-card .card-btn-icon {
    background-color: #D1FAE5 !important;
    color: #059669 !important;
}

/* Pseudo-elemento para el icono del botón de Consejos (Streamlit button) */
div[data-testid="stColumn"]:has(#consejos-trigger) button::before {
    content: "▶" !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 44px !important;
    height: 44px !important;
    background: #F3E8FF !important;
    color: #7C3AED !important;
    border-radius: 50% !important;
    font-size: 15px !important;
    flex-shrink: 0 !important;
    margin: 0 !important;
    padding-left: 3px !important; /* Centra el play */
}

/* Ajustes de tipografía para garantizar textos uniformes y negritas */
.card-btn-text,
div[data-testid="stColumn"]:has(#consejos-trigger) button div[data-testid="stMarkdownContainer"],
div[data-testid="stColumn"]:has(#consejos-trigger) button div[data-testid="stMarkdownContainer"] p {
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    line-height: 1.25 !important;
    color: #1E2A3A !important;
    margin: 0 !important;
    white-space: pre-line !important;
    text-align: left !important;
    text-decoration: none !important;
}

div[data-testid="stColumn"]:has(#consejos-trigger) button div[data-testid="stMarkdownContainer"] {
    flex: 1 !important;
    text-align: left !important;
}
</style>
""", unsafe_allow_html=True)


def topbar():
    st.markdown("""
    <div class="topbar">
        <div class="tlogo">
            <svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c0 2 2 3 6 3s6-1 6-3v-5"/></svg>
        </div>
        <div class="tname">Bienestar UCV</div>
        <div class="tsep"></div>
        <div class="tsub">Sistema de Acompañamiento</div>
    </div>
    """, unsafe_allow_html=True)


def ico(d, size=14, color="#3A3F58", sw=2):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{d}</svg>')


I = {
    "brain":   '<path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/>',
    "shield":  '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "check":   '<polyline points="20 6 9 17 4 12"/>',
    "user":    '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "leaf":    '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 3.5 1 9.8a7 7 0 0 1-13.1 3.7"/><path d="M9 22v-4h4"/>'
}