import pandas as pd
import os
import streamlit as st

try:
    from streamlit_gsheets import GSheetsConnection
    HAS_GSHEETS = True
except ImportError:
    HAS_GSHEETS = False

def guardar_datos_en_excel(datos_usuario, valores_pct, scores_calidad):
    timestamp_actual = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Mapeo estructurado (Corregido para usar las claves reales calculadas en CONDICIONES)
    nueva_fila_clinica = {
        "Fecha_Hora": timestamp_actual,
        "Nombre": datos_usuario.get("nombre") or "Anónimo",
        "Sexo": datos_usuario.get("sexo"),
        "Facultad": datos_usuario.get("facultad"),
        "Ciclo": datos_usuario.get("ciclo"),
        "Burnout_Academico_%": valores_pct.get("Cansancio Mental", 0),
        "Ansiedad_Academica_%": valores_pct.get("Ansiedad", 0),
        "Estres_Academico_%": valores_pct.get("Estrés Universitario", 0),
        "Somatizacion_%": valores_pct.get("Malestar Físico", 0),
        "Baja_Autoeficacia_%": valores_pct.get("Inseguridad Académica", 0)
    }
    df_nueva_clinica = pd.DataFrame([nueva_fila_clinica])
    
    # Mapeo estructurado calidad del sistema
    nueva_fila_calidad = {
        "Fecha_Hora": timestamp_actual,
        "Facultad": datos_usuario.get("facultad"),
        "Ciclo": datos_usuario.get("ciclo"),
        "Funcionalidad_Stars": scores_calidad.get("eq1"),
        "Usabilidad_Stars": scores_calidad.get("eq2"),
        "Eficiencia_Stars": scores_calidad.get("eq3")
    }
    df_nueva_calidad = pd.DataFrame([nueva_fila_calidad])
    
    # Determinar si Google Sheets está configurado en los secretos
    sheets_configuradas = False
    if HAS_GSHEETS:
        if "connections" in st.secrets and "gsheets" in st.secrets["connections"]:
            sheets_configuradas = True
        elif "gsheets" in st.secrets:
            sheets_configuradas = True
            
    # Intentar guardar en Google Sheets si está disponible y configurado
    if sheets_configuradas:
        try:
            conn = st.connection("gsheets", type=GSheetsConnection)
            
            # Verificar y crear las pestañas si no existen para evitar errores de hoja no encontrada
            try:
                client = conn.client._client
                url = conn.client._spreadsheet
                spreadsheet = client.open_by_url(url)
                worksheets = [ws.title for ws in spreadsheet.worksheets()]
                if "Evaluaciones_Psicoemocionales" not in worksheets:
                    spreadsheet.add_worksheet(title="Evaluaciones_Psicoemocionales", rows="1000", cols="15")
                if "Calidad_del_Sistema" not in worksheets:
                    spreadsheet.add_worksheet(title="Calidad_del_Sistema", rows="1000", cols="10")
            except Exception as e_wks:
                print(f"Advertencia al verificar/crear worksheets: {e_wks}")
            
            # 1. Hojas de Evaluaciones Psicoemocionales
            try:
                # Leer datos existentes (ttl=0 para desactivar la caché y evitar sobreescrituras desactualizadas)
                df_antiguo_clinico = conn.read(worksheet="Evaluaciones_Psicoemocionales", ttl=0)
                df_clinico_final = pd.concat([df_antiguo_clinico, df_nueva_clinica], ignore_index=True)
            except Exception:
                df_clinico_final = df_nueva_clinica
                
            conn.update(worksheet="Evaluaciones_Psicoemocionales", data=df_clinico_final)
            
            # 2. Hoja de Calidad del Sistema
            try:
                # Leer datos existentes
                df_antiguo_calidad = conn.read(worksheet="Calidad_del_Sistema", ttl=0)
                df_calidad_final = pd.concat([df_antiguo_calidad, df_nueva_calidad], ignore_index=True)
            except Exception:
                df_calidad_final = df_nueva_calidad
                
            conn.update(worksheet="Calidad_del_Sistema", data=df_calidad_final)
            
            # Éxito guardando en la nube de Google Drive
            return True
        except Exception as e:
            # Si falla, imprimimos el error y caemos en el guardado local como respaldo
            print(f"Error guardando en Google Sheets (usando respaldo local): {e}")

    # --- RESPALDO: Almacenamiento local en Excel ---
    nombre_archivo = "Data_Tesis_Bienestar_2026.xlsx"
    if os.path.exists(nombre_archivo):
        try:
            df_antiguo_clinico = pd.read_excel(nombre_archivo, sheet_name="Evaluaciones_Psicoemocionales")
            df_clinico_final = pd.concat([df_antiguo_clinico, df_nueva_clinica], ignore_index=True)
        except Exception:
            df_clinico_final = df_nueva_clinica
            
        try:
            df_antiguo_calidad = pd.read_excel(nombre_archivo, sheet_name="Calidad_del_Sistema")
            df_calidad_final = pd.concat([df_antiguo_calidad, df_nueva_calidad], ignore_index=True)
        except Exception:
            df_calidad_final = df_nueva_calidad
    else:
        df_clinico_final = df_nueva_clinica
        df_calidad_final = df_nueva_calidad

    # Almacenamiento modular en hojas diferenciadas
    with pd.ExcelWriter(nombre_archivo, engine="openpyxl") as writer:
        df_clinico_final.to_excel(writer, sheet_name="Evaluaciones_Psicoemocionales", index=False)
        df_calidad_final.to_excel(writer, sheet_name="Calidad_del_Sistema", index=False)
        
    return True