import streamlit as st
import time
import pandas as pd

import estilos
from excel_manager import guardar_datos_en_excel
from banco_preguntas import BANCO, CONDICIONES

st.set_page_config(
    page_title="Bienestar UCV",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

estilos.aplicar_estilos_custom()

for k, v in [
    ("etapa", "bienvenida"), ("datos_usuario", {}),
    ("pregunta_idx", 0), ("respuestas", {}),
    ("valores_finales_pct", {}), ("max_alcanzado", 0),
    ("abrir_encuesta", False), ("abrir_consejos", False)
]:
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════
ico = estilos.ico
I   = estilos.I

def construir_lista():
    res  = st.session_state.respuestas
    base = list(BANCO["base"])
    def avg_dim(dim):
        vals = [res[p["id"]] for p in base if p["dim"] == dim and p["id"] in res]
        return sum(vals)/len(vals) if vals else 0
    extra = []
    for dim, key in [
        ("Estres", "prof_Estres"), ("Ansiedad", "prof_Ansiedad"),
        ("Agotamiento", "prof_Agotamiento"), ("Cinismo", "prof_Cinismo"),
        ("Eficacia", "prof_Eficacia"), ("Somatico", "prof_Somatico"),
    ]:
        if avg_dim(dim) >= 3.5:
            extra.extend(BANCO[key])
    return base + extra


# ══════════════════════════════════════════
# BIENVENIDA
# ══════════════════════════════════════════
def mostrar_bienvenida():
    estilos.topbar()

    st.markdown(f"""
<div class="hero">
  <div class="chip">{ico(I["leaf"], 10, "rgba(255,255,255,.9)")} &nbsp;Sistema de Acompañamiento</div>
  <div class="hero-ico">{ico(I["brain"], 26, "#fff", 1.5)}</div>
  <h1>Tu bienestar<br><em>académico importa</em></h1>
  <p>Evalúa tus niveles de estrés en pocos minutos.<br>Confidencial · Anónimo · Sin juicios</p>
</div>""", unsafe_allow_html=True)

    st.markdown(f'<div class="slabel">{ico(I["user"], 12, "#C17A5A")} &nbsp;Datos de registro</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        nombre   = st.text_input("Nombre / pseudónimo (opcional)", placeholder="Ej. María G.")
        sexo     = st.selectbox("Sexo biológico", ["Seleccione...", "Masculino", "Femenino", "Prefiero no decirlo"])
    with col2:
        facultad = st.selectbox("Facultad", [
            "Seleccione...", "Ciencias Empresariales", "Ingeniería y Arquitectura",
            "Humanidades", "Ciencias de la Salud", "Derecho y Ciencias Políticas"])
        ciclo = st.selectbox("Ciclo académico", [
            "Seleccione...", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"
        ])

    st.write("")
    st.markdown('<div class="btn-teal">', unsafe_allow_html=True)
    if st.button("Comenzar evaluación →", use_container_width=True):
        if facultad == "Seleccione..." or sexo == "Seleccione..." or ciclo == "Seleccione...":
            st.error("Completa todos los campos obligatorios para continuar.")
        else:
            st.session_state.datos_usuario = {
                "nombre": nombre.strip() or "Anónimo",
                "sexo": sexo, 
                "facultad": facultad, 
                "ciclo": int(ciclo),
            }
            st.session_state.etapa = "consentimiento"
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════
# CONSENTIMIENTO
# ══════════════════════════════════════════
def mostrar_consentimiento():
    estilos.topbar()
    nombre = st.session_state.datos_usuario["nombre"]

    st.markdown(f"""
<div class="hero" style="padding:1.6rem 1.5rem;">
  <div class="chip">{ico(I["shield"], 10, "rgba(255,255,255,.9)")} &nbsp;Privacidad</div>
  <div class="hero-ico" style="width:44px;height:44px;border-radius:12px;">
    {ico(I["shield"], 22, "#fff", 1.6)}
  </div>
  <h1 style="font-size:1.45rem;">Hola, <em>{nombre}</em></h1>
  <p>Tu información está protegida bajo nuestro compromiso de confidencialidad.</p>
</div>""", unsafe_allow_html=True)

    for t, d in [
        ("Anonimato total",     "No registramos credenciales personales ni correos institucionales."),
        ("Uso exclusivo",       "Tus respuestas se procesarán únicamente con fines estadísticos académicos."),
        ("Participación libre", "Puedes retirarte en cualquier momento sin consecuencias."),
    ]:
        st.markdown(f"""
<div class="pitem">
  <div class="pico">{ico(I["check"], 13, "#5B9B8E", 2.2)}</div>
  <div><div class="ptit">{t}</div><div class="pdsc">{d}</div></div>
</div>""", unsafe_allow_html=True)

    st.write("")
    c1, c2 = st.columns([1, 2])
    with c1:
        st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
        if st.button("← Volver", use_container_width=True):
            st.session_state.etapa = "bienvenida"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="btn-teal">', unsafe_allow_html=True)
        if st.button("Acepto y continuar →", use_container_width=True):
            st.session_state.etapa = "chatbot"
            st.session_state.pregunta_idx = 0
            st.session_state.max_alcanzado = 0
            st.session_state.respuestas   = {}
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════
# CHATBOT / PREGUNTAS
# ══════════════════════════════════════════
def mostrar_chatbot():
    estilos.topbar()
    lista = construir_lista()
    total = len(lista)
    idx   = st.session_state.pregunta_idx

    if idx >= total:
        with st.spinner("Procesando indicadores..."):
            time.sleep(1.2)
        st.session_state.etapa = "resultados"
        st.rerun()

    pregunta = lista[idx]
    nombre   = st.session_state.datos_usuario["nombre"]
    pct_done = int((idx / total) * 100)

    st.progress(idx / total)
    st.markdown(f"""
    <div style="display:flex;justify-content:space-between;align-items:center; margin:-.1rem 0 1.1rem;">
      <span style="font-size:.74rem;color:#8E9BB0;font-weight:600;">Pregunta {idx+1} de {total}</span>
      <span style="font-size:.74rem;font-weight:800;color:#4A6FA5;">{pct_done}%</span>
    </div>""", unsafe_allow_html=True)

    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(f"**{nombre}**, indícanos con honestidad:")
        st.markdown(f"### {pregunta['txt']}")
        st.markdown("""
        <div style="text-align:center;margin:.9rem 0 .45rem;">
          <span style="font-size:.68rem;font-weight:700;text-transform:uppercase; letter-spacing:.8px;color:#8E9BB0;">¿Con qué frecuencia?</span>
        </div>""", unsafe_allow_html=True)

        OPTS = ["Nunca", "Casi nunca", "A veces", "Casi siempre", "Siempre"]
        respuesta_guardada = st.session_state.respuestas.get(pregunta["id"], None)

        st.markdown('<div class="likert-container">', unsafe_allow_html=True)
        cols = st.columns(5)
        for i, lbl in enumerate(OPTS):
            valor_opcion = i + 1
            with cols[i]:
                if respuesta_guardada == valor_opcion:
                    st.markdown('<span class="active-likert-trigger"></span>', unsafe_allow_html=True)
                else:
                    st.markdown('<span class="normal-likert-trigger"></span>', unsafe_allow_html=True)
                
                if st.button(lbl, key=f"p{pregunta['id']}_o{i}", use_container_width=True):
                    st.session_state.respuestas[pregunta["id"]] = valor_opcion
                    st.session_state.pregunta_idx += 1
                    if st.session_state.pregunta_idx > st.session_state.max_alcanzado:
                        st.session_state.max_alcanzado = st.session_state.pregunta_idx
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="nav-footer-row">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
        if st.button("← Atrás", key="btn_atras", use_container_width=True, disabled=(idx == 0)):
            st.session_state.pregunta_idx -= 1
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    with c2:
        st.markdown('<div class="btn-teal">', unsafe_allow_html=True)
        tiene_respuesta = pregunta["id"] in st.session_state.respuestas
        if st.button("Siguiente →", key="btn_siguiente", use_container_width=True, disabled=not tiene_respuesta):
            st.session_state.pregunta_idx += 1
            if st.session_state.pregunta_idx > st.session_state.max_alcanzado:
                st.session_state.max_alcanzado = st.session_state.pregunta_idx
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)




# ══════════════════════════════════════════════════════════════════════════
# HELPERS DE REPORTES Y CONSEJOS
# ══════════════════════════════════════════════════════════════════════════
def generar_reporte_pdf(datos_usuario, valores_finales, dim_alta, pct_alto, fecha):
    from fpdf import FPDF
    
    pdf = FPDF()
    pdf.add_page()
    
    def txt(s):
        return s.encode('latin-1', 'replace').decode('latin-1')

    pdf.set_text_color(30, 42, 58) 
    
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, txt("Reporte de Bienestar Académico"), new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 5, txt("Bienestar UCV — Sistema de Acompañamiento"), new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(8)
    
    pdf.set_fill_color(242, 244, 248)
    pdf.rect(10, pdf.get_y(), 190, 24, "F")
    
    y_start = pdf.get_y()
    
    pdf.set_xy(15, y_start + 4)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(24, 6, txt("Estudiante:"))
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(66, 6, txt(datos_usuario.get("nombre", "Anónimo")))
    
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(16, 6, txt("Fecha:"))
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(64, 6, txt(fecha), new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_x(15)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(24, 6, txt("Facultad:"))
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(66, 6, txt(datos_usuario.get("facultad", "")))
    
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(16, 6, txt("Ciclo:"))
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(64, 6, txt(f"{datos_usuario.get('ciclo', '')}°"), new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_y(y_start + 24)
    pdf.ln(8)
    

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, txt("Resultado General del Bienestar"), new_x="LMARGIN", new_y="NEXT")
    
    if pct_alto < 35:
        nivel = "Estable"
        desc = "Vas por buen camino. Sigue manteniendo tus hábitos saludables de estudio y descanso."
    elif pct_alto < 65:
        nivel = "Moderado"
        desc = "Ajusta tus hábitos de estudio para mejorar tu rendimiento. Es un buen momento para planificar pausas activas."
    else:
        nivel = "Crítico"
        desc = f"Atención prioritaria en la dimensión de {dim_alta}. Te sugerimos conversar con un orientador psicopedagógico o tutor académico."
        
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.cell(0, 6, txt(f"Nivel de Alerta General: {nivel} ({pct_alto}%)"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 5, txt(desc), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, txt("Resultados por Dimensión"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    
    pdf.set_fill_color(74, 111, 165) 
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(80, 8, txt("  Dimensión"), border=1, fill=True)
    pdf.cell(40, 8, txt("  Porcentaje"), border=1, fill=True, align="C")
    pdf.cell(70, 8, txt("  Estado"), border=1, fill=True, align="C", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_text_color(30, 42, 58)
    pdf.set_font("Helvetica", "", 10)
    
    for dim, pct in valores_finales.items():
        if pct < 35:
            d_nivel = "Estable"
        elif pct < 65:
            d_nivel = "Moderado"
        else:
            d_nivel = "Crítico"
            
        pdf.cell(80, 8, txt(f"  {dim}"), border=1)
        pdf.cell(40, 8, txt(f"  {pct}%"), border=1, align="C")
        pdf.cell(70, 8, txt(f"  {d_nivel}"), border=1, align="C", new_x="LMARGIN", new_y="NEXT")
    
    pdf.ln(8)
    
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, txt("Recomendaciones de Acompañamiento"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    
    pdf.set_fill_color(253, 243, 235) 
    pdf.rect(10, pdf.get_y(), 190, 28, "F")
    
    y_rec = pdf.get_y()
    pdf.set_xy(15, y_rec + 3)
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.cell(0, 5, txt(f"Punto prioritario a mejorar: {dim_alta} ({pct_alto}%)"), new_x="LMARGIN", new_y="NEXT")
    
    glosarios = {
        "Estres": "Reacción ante exigencias académicas excesivas o sobrecarga de tareas.",
        "Ansiedad": "Inquietud o temor anticipado ante evaluaciones y el rendimiento escolar.",
        "Agotamiento": "Falta de energía física y emocional por jornadas de estudio prolongadas.",
        "Cinismo": "Actitud indiferente o de pérdida de interés hacia la carrera.",
        "Eficacia": "Confianza en tus capacidades para alcanzar los objetivos académicos.",
        "Somatico": "Manifestaciones físicas del malestar emocional (dolores, insomnio)."
    }
    
    pdf.set_x(15)
    pdf.set_font("Helvetica", "", 9.5)
    desc_dim = glosarios.get(dim_alta, "")
    pdf.multi_cell(180, 4.5, txt(f"{desc_dim} Se recomienda conversar con el área de orientación psicopedagógica para recibir pautas personalizadas."), new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_xy(10, 275)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(142, 155, 176) 
    pdf.cell(0, 5, txt("Este reporte es estrictamente confidencial. Generado por Bienestar UCV."), new_x="LMARGIN", new_y="NEXT", align="C")
    
    return bytes(pdf.output())


@st.dialog("Consejos y Recursos", width="large")
def mostrar_consejos_modal(dim_alta):
    st.markdown("""
    <style>
    .modal-card-dialog {
        background: #fff;
        padding: 0.2rem;
        border-radius: 12px;
    }
    .modal-card-dialog h4 { margin-top: 0; color: #1E2A3A; }
    .modal-card-dialog p { color: #7C83A0; }
    .modal-card-dialog ul { color: #3A3F58; padding-left: 20px; line-height: 1.6; }
    .modal-card-dialog a { color: #C17A5A !important; text-decoration: underline !important; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)
    
    glosario_consejos = {
        "Estrés Universitario": [
            "Aplica la técnica Pomodoro (25 minutos de estudio y 5 minutos de descanso activo).",
            "Delimita un espacio físico exclusivo para estudiar, que esté limpio y libre de distracciones.",
            "Planifica tus tareas de forma diaria y prioriza aquellas entregas que sean más urgentes."
        ],
        "Ansiedad": [
            "Practica la respiración diafragmática (inhala en 4 segundos, mantén el aire 4 y exhala en 4) antes y durante tus exámenes.",
            "Reduce el consumo de cafeína, bebidas energéticas y azúcares durante semanas de alta exigencia.",
            "Divide tus proyectos o trabajos grandes en metas pequeñas diarias para evitar sentirte abrumado."
        ],
        "Cansancio Mental": [
            "Establece una rutina de sueño fija y asegúrate de dormir entre 7 y 8 horas diarias de forma ininterrumpida.",
            "Realiza pausas activas cada 45 minutos (estírate, camina un poco e hidrátate para reactivar tu cerebro).",
            "Separa los fines de semana tiempo exclusivo para el ocio, actividades recreativas y desconexión digital."
        ],
        "Inseguridad Académica": [
            "Recuerda y escribe en un papel los motivos personales e intereses vocacionales por los cuales elegiste esta carrera.",
            "Registra tus pequeños logros diarios y valora tu esfuerzo continuo, evitando compararte con otros.",
            "Solicita feedback o tutorías de acompañamiento psicopedagógico a tus docentes para guiar tu aprendizaje."
        ],
        "Malestar Físico": [
            "Realiza estiramientos ligeros de cuello, hombros y espalda baja al menos 2 veces al día para evitar sobrecarga muscular.",
            "Organiza tus horarios para comer a tus horas y mantén siempre agua a la mano mientras estudias.",
            "Si experimentas tensiones muy severas, dolores de cabeza persistentes o insomnio prolongado, acude al centro de salud."
        ]
    }
    
    tips = glosario_consejos.get(dim_alta, ["Aplica la técnica Pomodoro (25 minutos de estudio y 5 minutos de descanso)."])
    tips_html = "".join([f"<li style='margin-bottom:6px;'>{tip}</li>" for tip in tips])
    
    st.markdown(f"""
    <div class="modal-card-dialog">
      <h4 style="font-size:.95rem;color:#4A6FA5;margin-bottom:.5rem;">📌 Tips rápidos para {dim_alta}:</h4>
      <ul style="font-size:.85rem; margin-bottom: 1.2rem;">{tips_html}</ul>
      <h4 style="font-size:.95rem;color:#4A6FA5;margin-top:1rem;margin-bottom:.5rem;">🎥 Videos recomendados:</h4>
      <div style="background:#F2F4F8;padding:10px;border-radius:8px;font-size:.82rem;font-weight:600;margin-bottom:.75rem;">
        📺 <a href="https://www.youtube.com/watch?v=ErwsvIqoRyI" target="_blank">Cómo afecta el estrés a tu cerebro (TED-Ed)</a>
      </div>
      <div style="background:#F2F4F8;padding:10px;border-radius:8px;font-size:.82rem;font-weight:600;margin-bottom:0.5rem;">
        📺 <a href="https://www.youtube.com/watch?v=ZRB1JpOpyOM" target="_blank">¿Qué es el estrés académico y cómo manejarlo? (UFLO)</a>
      </div>
    </div>""", unsafe_allow_html=True)
    
    st.write("")
    if st.button("Cerrar consejos", use_container_width=True, key="cerrar_consejos"):
        st.session_state.abrir_consejos = False
        st.rerun()


# ══════════════════════════════════════════════════════════════════════════
# DASHBOARD DE RESULTADOS 
# ══════════════════════════════════════════════════════════════════════════
def mostrar_resultados():
    estilos.topbar()
    du  = st.session_state.datos_usuario
    res = st.session_state.respuestas
    lista_base   = list(BANCO["base"])
    fecha_actual = time.strftime("%d/%m/%Y")

    DISPLAY_NAMES = {
        "Estres":      "Estrés Universitario",
        "Ansiedad":    "Ansiedad",
        "Agotamiento": "Cansancio Mental",
        "Cinismo":     "Inseguridad Académica",
        "Eficacia":    "Eficacia Académica",
        "Somatico":    "Malestar Físico",
    }
    ICONOS = {
        "Estrés Universitario": "🎓",
        "Ansiedad":             "😰",
        "Cansancio Mental":      "🧠",
        "Inseguridad Académica": "📖",
        "Eficacia Académica":    "🎯",
        "Malestar Físico":       "💪",
    }

    dic_valores = {}
    for c in CONDICIONES:
        nd = c["nombre"]
        vals = [res[qid] for qid in c["ids"] if qid in res]
        dic_valores[nd] = int(((sum(vals)/len(vals) - 1) / 4) * 100) if vals else 0

    st.session_state.valores_finales_pct = dic_valores
    dim_alta = max(dic_valores, key=dic_valores.get)
    pct_alto = dic_valores[dim_alta]

    def color_dim(v):
        if v < 35:  return "#10B981", "#F0FDF4", "#DCFCE7", "#15803D", "Estable"
        if v < 65:  return "#F97316", "#FFF7ED", "#FFEDD5", "#C2410C", "Moderado"
        return              "#EF4444", "#FEF2F2", "#FEE2E2", "#B91C1C", "Crítico"

    c_gral, bg_gral, border_gral, text_gral, lbl_gral = color_dim(pct_alto)

    r = 36; circum = round(2 * 3.14159 * r, 1)
    offset = round(circum * (1 - pct_alto / 100), 1)
    gauge_svg = f"""
    <svg viewBox="0 0 88 88" width="88" height="88">
      <circle cx="44" cy="44" r="{r}" fill="none" stroke="{border_gral}" stroke-width="8"/>
      <circle cx="44" cy="44" r="{r}" fill="none" stroke="{c_gral}" stroke-width="8"
        stroke-dasharray="{circum}" stroke-dashoffset="{offset}"
        stroke-linecap="round" transform="rotate(-90 44 44)"/>
    </svg>"""

    plant_svg = f"""
    <svg width="90" height="90" viewBox="0 0 100 100" style="margin-left:auto;flex-shrink:0;align-self:flex-end;margin-bottom:-12px;margin-right:-8px;">
      <path d="M 0 100 Q 50 50 100 100 Z" fill="{border_gral}" opacity="0.5"/>
      <path d="M 50 95 Q 51 70 52 45" stroke="{c_gral}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
      <path d="M 51 75 Q 35 62 48 55 Q 51 65 51 75 Z" fill="{c_gral}"/>
      <path d="M 51 65 Q 68 52 55 45 Q 51 55 51 65 Z" fill="{c_gral}"/>
      <path d="M 52 45 Q 42 30 52 20 Q 62 30 52 45 Z" fill="{c_gral}"/>
    </svg>"""

    st.markdown(f"""
    <div style="display:flex;justify-content:space-between;align-items:flex-start;
                margin-bottom:1.2rem;">
      <div>
        <h2 style="font-size:1.4rem;font-weight:800;color:#1E2A3A;margin:0;">
          Tus resultados
        </h2>
        <p style="font-size:.82rem;color:#7C83A0;margin:3px 0 0;font-weight:500;">
          {du.get('facultad','')} &nbsp;·&nbsp; Ciclo {du.get('ciclo','')}°
          &nbsp;·&nbsp; <strong style="color:#1E2A3A;">{du.get('nombre','Anónimo')}</strong>
        </p>
      </div>
      <div style="background:#fff;border:0.5px solid #E4E8EF;border-radius:8px;
                  padding:5px 10px;font-size:.78rem;color:#7C83A0;font-weight:600;
                  white-space:nowrap;">
        📅 {fecha_actual}
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background:{bg_gral};border:1.5px solid {border_gral};border-radius:14px;
                padding:1.1rem 1.2rem;margin-bottom:1.2rem;
                display:flex;align-items:center;position:relative;overflow:hidden;min-height:115px;">
      <div style="display:flex;align-items:center;gap:1.1rem;flex:1;z-index:2;">
        <div style="position:relative;flex-shrink:0;">
          {gauge_svg}
          <div style="position:absolute;inset:0;display:flex;align-items:center;
                      justify-content:center;">
            <span style="font-size:1.15rem;font-weight:800;color:{text_gral};">{pct_alto}%</span>
          </div>
        </div>
        <div>
          <p style="font-size:.78rem;color:#7C83A0;margin:0 0 5px;font-weight:600;">Tu bienestar general</p>
          <div style="display:inline-flex;align-items:center;gap:5px;
                      background:{bg_gral};color:{text_gral};border:1.5px solid {border_gral};
                      padding:3px 10px;border-radius:20px;
                      font-size:.7rem;font-weight:800;margin-bottom:6px;">
            ● {lbl_gral.upper()}
          </div>
          <p style="font-size:.8rem;color:#3A3F58;margin:0;line-height:1.4;font-weight:600;">
            {"Vas por buen camino." if pct_alto < 35
             else "Ajusta hábitos para mejorar tu rendimiento." if pct_alto < 65
             else f"Atención en {DISPLAY_NAMES.get(dim_alta, dim_alta)}: busca apoyo especializado."}
          </p>
        </div>
      </div>
      {plant_svg}
    </div>""", unsafe_allow_html=True)

    st.markdown("<p style='font-size:.88rem;font-weight:700;color:#1E2A3A;"
                "margin-bottom:.6rem;'>Tus resultados por dimensión</p>",
                unsafe_allow_html=True)

    dims_ord = sorted(dic_valores.items(), key=lambda x: x[1], reverse=True)
    rows_html = ""
    for i, (nd, val) in enumerate(dims_ord):
        col_bar, bg_ico, border_ico, text_ico, lbl = color_dim(val)
        border = "border-bottom:0.5px solid #F0F2F7;" if i < len(dims_ord)-1 else ""
        disp_name = DISPLAY_NAMES.get(nd, nd)
        rows_html += f'<div style="display:flex;align-items:center;gap:12px;padding:12px 0;{border}">' \
                     f'<div style="width:38px;height:38px;border-radius:50%;background:{bg_ico};display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;color:{col_bar};">{ICONOS.get(nd,"📊")}</div>' \
                     f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:4px;">' \
                     f'<div style="font-size:0.84rem;font-weight:600;color:#1E2A3A;">{disp_name}</div>' \
                     f'<div style="height:6px;background:#F1F5F9;border-radius:100px;overflow:hidden;max-width:260px;width:100%;">' \
                     f'<div style="width:{val}%;height:100%;background:{col_bar};border-radius:100px;"></div>' \
                     f'</div>' \
                     f'</div>' \
                     f'<div style="font-size:0.95rem;font-weight:800;color:#1E2A3A;min-width:45px;text-align:right;margin-right:8px;">{val}%</div>' \
                     f'<div style="background:{bg_ico};color:{text_ico};border:1px solid {border_ico};padding:3px 12px;border-radius:20px;font-size:0.7rem;font-weight:700;min-width:75px;text-align:center;white-space:nowrap;">{lbl}</div>' \
                     f'</div>'

    st.markdown(f'<div style="background:#fff;border:0.5px solid #E4E8EF;border-radius:14px;padding:.5rem 1rem;margin-bottom:1.2rem;">{rows_html}</div>', unsafe_allow_html=True)

    c_top, bg_top, border_top, text_top, _ = color_dim(pct_alto)
    
    glosario_puntos_mejorar = {
        "Estres": ["Aplica técnicas de gestión del tiempo (Pomodoro).", "Identifica y prioriza tus tareas académicas de forma diaria."],
        "Ansiedad": ["Practica respiración consciente antes de tus evaluaciones.", "Evita sobrecargarte de cafeína y busca espacios de calma."],
        "Agotamiento": ["Asegura un sueño reparador de 7-8 horas diarias.", "Realiza pausas activas para descansar tu mente de forma regular."],
        "Cinismo": ["Consulta tus dudas directamente con tus docentes.", "Organiza tus tiempos de estudio y agenda tus entregas."],
        "Eficacia": ["Establece metas de estudio realistas y divídelas en pasos simples.", "Reconoce tus logros académicos por pequeños que parezcan."],
        "Somatico": ["Realiza estiramientos físicos suaves durante el estudio.", "Escucha las señales de tu cuerpo y haz descansos a tiempo."]
    }
    
    bullets = glosario_puntos_mejorar.get(dim_alta, ["Organiza tus actividades académicas.", "Busca apoyo cuando lo consideres necesario."])
    bullets_html = "".join([f"<li style='margin-bottom:4px;'>{b}</li>" for b in bullets])
    
    target_svg = """
    <svg width="76" height="76" viewBox="0 0 100 100" style="margin-left: auto; flex-shrink: 0; align-self: center;">
      <circle cx="50" cy="50" r="40" fill="#FEE2E2" />
      <circle cx="50" cy="50" r="30" fill="#EF4444" />
      <circle cx="50" cy="50" r="20" fill="#FFFFFF" />
      <circle cx="50" cy="50" r="10" fill="#EF4444" />
      <!-- Arrow -->
      <line x1="85" y1="15" x2="52" y2="48" stroke="#B91C1C" stroke-width="4" stroke-linecap="round" />
      <polygon points="50,50 50,42 58,50" fill="#B91C1C" />
      <path d="M 80 12 L 88 20" stroke="#B91C1C" stroke-width="3" />
      <path d="M 83 9 L 91 17" stroke="#B91C1C" stroke-width="3" />
    </svg>
    """

    st.markdown(f"""
    <div style="background:{bg_top};border:1.5px solid {border_top};border-radius:14px;
                padding:1.1rem 1.2rem;margin-bottom:1.2rem;
                display:flex;align-items:center;position:relative;overflow:hidden;min-height:115px;">
      <div style="display:flex;align-items:flex-start;gap:1.1rem;flex:1;z-index:2;">
        <div style="width:40px;height:40px;border-radius:50%;background:{border_top};
                    display:flex;align-items:center;justify-content:center;
                    font-size:18px;flex-shrink:0;">
          💡
        </div>
        <div style="flex:1;">
          <p style="font-size:.68rem;font-weight:800;color:{text_top};text-transform:uppercase;
                    letter-spacing:.07em;margin:0 0 4px;">Tu punto a mejorar</p>
          <p style="font-size:1rem;font-weight:800;color:#1E2A3A;margin:0 0 8px;">
            {DISPLAY_NAMES.get(dim_alta, dim_alta)} <span style="color:{text_top};">({pct_alto}%)</span>
          </p>
          <ul style="font-size:.78rem;color:#4B5563;margin:0;padding-left:16px;line-height:1.45;font-weight:600;">
            {bullets_html}
          </ul>
        </div>
      </div>
      {target_svg}
    </div>""", unsafe_allow_html=True)

    st.markdown("<p style='font-size:.88rem;font-weight:700;color:#1E2A3A;"
                "margin-bottom:.6rem;'>¿Qué puedes hacer ahora?</p>",
                unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        pdf_bytes = generar_reporte_pdf(du, dic_valores, dim_alta, pct_alto, fecha_actual)
        import base64
        pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")
        href = f"data:application/pdf;base64,{pdf_base64}"
        st.markdown(f"""
        <a class="card-btn-link btn-pdf-card-link" href="{href}" download="Reporte_Bienestar_{du.get('nombre', 'Anonimo')}.pdf">
          <div class="card-btn-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
              <path d="M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"/>
            </svg>
          </div>
          <span class="card-btn-text">Descargar<br>reporte PDF</span>
        </a>""", unsafe_allow_html=True)

    with col2:
        st.markdown('<span id="consejos-trigger"></span>', unsafe_allow_html=True)
        if st.button("Ver consejos\ny recursos", key="btn_consejos", use_container_width=True):
            st.session_state.abrir_consejos = True
            st.rerun()

    with col3:
        import urllib.parse
        msg = urllib.parse.quote(
            f"Hola, soy {du.get('nombre','Anónimo')}, ciclo {du.get('ciclo','')}. "
            f"Requiero orientación sobre {DISPLAY_NAMES.get(dim_alta, dim_alta)} ({pct_alto}%).")
        st.markdown(f"""
        <a class="card-btn-link btn-whatsapp-card" href="https://wa.me/51974363148?text={msg}" target="_blank">
          <div class="card-btn-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
              <path d="M20 2H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h14l4 4V4c0-1.1-.9-2-2-2zM6 9h2v2H6V9zm4 0h2v2h-2V9zm4 0h2v2h-2V9z"/>
            </svg>
          </div>
          <span class="card-btn-text">Hablar con un<br>orientador</span>
        </a>""", unsafe_allow_html=True)

    st.write("")
    c1, c2, c3 = st.columns([2, 3, 2])
    with c2:
        if st.button("Finalizar y responder encuesta de calidad",
                     type="primary", use_container_width=True):
            st.session_state.abrir_encuesta = True

    if st.session_state.abrir_encuesta:
        mostrar_encuesta_modal()

    if st.session_state.abrir_consejos:
        mostrar_consejos_modal(dim_alta)


            
# ══════════════════════════════════════════
# MODAL: ENCUESTA SATISFACCIÓN Y CALIDAD DE LA HERRAMIENTA
# ══════════════════════════════════════════
@st.dialog("Encuesta de Satisfacción", width="large")
def mostrar_encuesta_modal():
    st.markdown("""
    <style>
    [data-testid="stDialog"] header { background: #C0392B !important; border-radius: 12px 12px 0 0 !important; }
    [data-testid="stDialog"] header p { color: #fff !important; font-weight: 700 !important; font-size: 1.05rem !important; }
    [data-testid="stDialog"] button[aria-label="Close"] svg { stroke: #fff !important; }
    .q-block-modal { background: #FDF0EE; border-left: 4px solid #C0392B; padding: 0.75rem 1rem; margin-bottom: 0.6rem; }
    .q-cat { font-size: 10px; letter-spacing: 0.1em; color: #C0392B; font-weight: 700; text-transform: uppercase; margin-bottom: 3px; }
    .q-txt { font-size: 14px; color: #1E2A3A; font-weight: 600; line-height: 1.4; }
    [data-testid="stRadio"] label { font-size: 1.35rem !important; cursor: pointer; }
    
    /* Estilos unificados para botones de la encuesta */
    [data-testid="stDialog"] .btn-outline button,
    [data-testid="stDialog"] .btn-teal button {
        height: 40px !important;
        min-height: 40px !important;
        border-radius: 8px !important;
        font-size: 0.85rem !important;
        font-weight: 700 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        margin: 0 !important;
        padding: 0 16px !important;
        box-shadow: none !important;
        width: 100% !important;
    }
    
    [data-testid="stDialog"] .btn-outline button {
        background-color: transparent !important;
        color: #4A5568 !important;
        border: 1.5px solid #E4E8EF !important;
    }
    [data-testid="stDialog"] .btn-outline button:hover {
        background-color: #F8FAFC !important;
        border-color: #C8D7EF !important;
    }
    [data-testid="stDialog"] .btn-teal button {
        background-color: #5B9B8E !important;
        color: white !important;
        border: none !important;
    }
    [data-testid="stDialog"] .btn-teal button:hover {
        background-color: #4D8B7E !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<p style="font-size:0.85rem; color:#7C83A0; margin-top:-0.5rem; margin-bottom:1.2rem;">Tu opinión nos ayuda a mejorar la experiencia de soporte técnico y pedagógica de la plataforma.</p>', unsafe_allow_html=True)

    preguntas_finales = [
        ("UTILIDAD",       "¿Consideras útil esta herramienta para identificar tu estado emocional?",  "eq1"),
        ("INTERACTIVIDAD", "¿Te pareció cómodo y fluido el formato de respuestas tipo chat?",           "eq2"),
        ("OPTIMIZACIÓN",   "¿El tiempo invertido en completarlo fue el adecuado?",                     "eq3"),
    ]

    scores = {}
    for cat, enunciado, key in preguntas_finales:
        st.markdown(f"""
        <div class="q-block-modal">
            <div class="q-cat">{cat}</div>
            <div class="q-txt">{enunciado}</div>
        </div>""", unsafe_allow_html=True)

        scores[key] = st.radio(
            cat,
            [1, 2, 3, 4, 5],
            format_func=lambda x: "★" * x + "☆" * (5 - x),
            horizontal=True,
            key=key,
            label_visibility="collapsed"
        )
        st.markdown("<div style='height:0.5px; background:#E4E8EF; margin:0.25rem 0 0.9rem;'></div>", unsafe_allow_html=True)

    st.write("")
    c_cancel, c_send = st.columns(2)
    with c_cancel:
        st.markdown('<div class="btn-outline">', unsafe_allow_html=True)
        if st.button("Cancelar", use_container_width=True, key="encuesta_cancelar"):
            st.session_state.abrir_encuesta = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c_send:
        st.markdown('<div class="btn-teal">', unsafe_allow_html=True)
        if st.button("Enviar y cerrar ✓", use_container_width=True, key="encuesta_enviar", type="primary"):
            guardar_datos_en_excel(
                st.session_state.datos_usuario,
                st.session_state.valores_finales_pct,
                scores
            )
            for k, v in [
                ("etapa", "bienvenida"), ("pregunta_idx", 0),
                ("respuestas", {}), ("datos_usuario", {}),
                ("valores_finales_pct", {}), ("max_alcanzado", 0),
                ("abrir_encuesta", False), ("abrir_consejos", False)
            ]:
                st.session_state[k] = v
            st.toast("✓ Datos y encuesta de calidad guardados con éxito.")
            time.sleep(1)
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════
# ENRUTADOR 
# ══════════════════════════════════════════
if st.session_state.etapa == "bienvenida":
    mostrar_bienvenida()
elif st.session_state.etapa == "consentimiento":
    mostrar_consentimiento()
elif st.session_state.etapa == "chatbot":
    mostrar_chatbot()
elif st.session_state.etapa == "resultados":
    mostrar_resultados()