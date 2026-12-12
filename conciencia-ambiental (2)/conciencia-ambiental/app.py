"""
Test de Tipos de Conciencia Ambiental / Teste de Tipos de Consciência Ambiental
-------------------------------------------------------------------------------
Aplicación bilingüe (Español / Português) en Streamlit que determina, mediante
un test de elección única, el perfil de conciencia ambiental de una persona en
porcentajes que suman 100 %.

Tipos: ECO Ecocéntrica · ANT Antropocéntrica · TEC Tecnocéntrica ·
       ACT Activa/Proactiva · APA Apática/Indiferente

Ejecutar / Executar:  streamlit run app.py
"""

import datetime
import random

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from textos import IDIOMAS, ORDEN, PREGUNTAS, REFERENCIAS, TIPOS, TIPOS_BASE, UI

# Compatibilidad con versiones antiguas y nuevas de Streamlit
_VER = tuple(int(x) for x in st.__version__.split(".")[:2])
ANCHO = {"width": "stretch"} if _VER >= (1, 50) else {"use_container_width": True}

PAGINAS = ["inicio", "test", "resultados", "tipos", "grupo"]
N_PREG = len(PREGUNTAS["es"])

# ---------------------------------------------------------------------------
# Estado de sesión
# ---------------------------------------------------------------------------
ss = st.session_state
ss.setdefault("lang", "es")
ss.setdefault("pagina", "inicio")
ss.setdefault("semilla", random.randint(1, 10_000_000))
ss.setdefault("resultado", None)
ss.setdefault("registro", [])

st.set_page_config(page_title=UI[ss.lang]["page_title"], page_icon="🌎", layout="wide")


def L() -> str:
    return ss.lang


def t(clave: str, *args, **kwargs) -> str:
    texto = UI[L()][clave]
    return texto.format(*args, **kwargs) if (args or kwargs) else texto


def tipo(cod: str) -> dict:
    """Datos del tipo en el idioma actual + emoji y color."""
    return {**TIPOS[L()][cod], **TIPOS_BASE[cod]}


def etiqueta(cod: str) -> str:
    return f"{TIPOS_BASE[cod]['emoji']} {TIPOS[L()][cod]['nombre']}"


st.markdown(
    """
    <style>
    .tarjeta {border-radius: 14px; padding: 1.1rem 1.3rem; color: white; margin-bottom: .8rem;}
    .tarjeta h2, .tarjeta h3, .tarjeta p {color: white; margin: 0.2rem 0;}
    .pregunta {font-weight: 600; font-size: 1.05rem; margin-top: .6rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Cálculos
# ---------------------------------------------------------------------------
def porcentajes_100(valores: dict, total: float) -> dict:
    """Convierte valores a porcentajes con 1 decimal que suman exactamente 100."""
    brutos = {c: valores[c] * 100 / total for c in ORDEN}
    red = {c: int(brutos[c] * 10) / 10 for c in ORDEN}
    resto = round(100 - sum(red.values()), 1)
    orden_resid = sorted(ORDEN, key=lambda c: brutos[c] * 10 - int(brutos[c] * 10), reverse=True)
    i = 0
    while resto > 0.05:
        red[orden_resid[i % len(ORDEN)]] += 0.1
        resto -= 0.1
        i += 1
    return {c: round(v, 1) for c, v in red.items()}


def calcular_resultado(respuestas: list) -> dict:
    conteo = {c: 0 for c in ORDEN}
    for r in respuestas:
        conteo[r] += 1
    pct = porcentajes_100(conteo, len(respuestas))
    ranking = sorted(ORDEN, key=lambda c: (-pct[c], ORDEN.index(c)))
    return {"conteo": conteo, "pct": pct, "ranking": ranking}


def interpretar(pct: dict, ranking: list) -> tuple:
    a, b = TIPOS[L()][ranking[0]]["nombre"], TIPOS[L()][ranking[1]]["nombre"]
    p1, p2 = pct[ranking[0]], pct[ranking[1]]
    if p1 >= 50:
        return t("perfil_marcado"), t("txt_marcado", a=a, b=b)
    if p1 - p2 <= 5:
        return t("perfil_mixto"), t("txt_mixto", a=a, b=b)
    return t("perfil_predominante"), t("txt_predominante", a=a, b=b)


def nivel_compromiso(indice: float) -> str:
    if indice >= 80:
        return t("nivel_alto")
    if indice >= 60:
        return t("nivel_medio")
    if indice >= 40:
        return t("nivel_bajo")
    return t("nivel_muy_bajo")


# ---------------------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------------------
def grafico_dona(pct: dict, titulo: str = None) -> go.Figure:
    fig = go.Figure(
        go.Pie(
            labels=[etiqueta(c) for c in ORDEN],
            values=[pct[c] for c in ORDEN],
            hole=0.5,
            marker=dict(colors=[TIPOS_BASE[c]["color"] for c in ORDEN], line=dict(color="white", width=2)),
            textinfo="percent",
            sort=False,
            hovertemplate="%{label}: %{value:.1f} %<extra></extra>",
        )
    )
    fig.update_layout(
        title=titulo or t("g_dona"),
        margin=dict(t=60, b=10, l=10, r=10),
        legend=dict(orientation="h", y=-0.1),
        annotations=[dict(text="100 %", x=0.5, y=0.5, font_size=20, showarrow=False)],
    )
    return fig


def grafico_barras(pct: dict) -> go.Figure:
    orden = sorted(ORDEN, key=lambda c: pct[c])
    fig = go.Figure(
        go.Bar(
            x=[pct[c] for c in orden],
            y=[etiqueta(c) for c in orden],
            orientation="h",
            marker_color=[TIPOS_BASE[c]["color"] for c in orden],
            text=[f"{pct[c]:.1f} %" for c in orden],
            textposition="outside",
            hovertemplate="%{y}: %{x:.1f} %<extra></extra>",
        )
    )
    fig.update_layout(
        title=t("g_barras"),
        xaxis=dict(range=[0, max(100, max(pct.values()) + 10)], title="%"),
        margin=dict(t=60, b=10, l=10, r=10),
    )
    return fig


def grafico_radar(pct: dict, nombre: str = "") -> go.Figure:
    etiquetas = [TIPOS[L()][c]["nombre"] for c in ORDEN]
    valores = [pct[c] for c in ORDEN]
    fig = go.Figure(
        go.Scatterpolar(
            r=valores + [valores[0]],
            theta=etiquetas + [etiquetas[0]],
            fill="toself",
            name=nombre,
            line_color="#2E7D32",
            fillcolor="rgba(46,125,50,0.35)",
        )
    )
    fig.update_layout(
        title=t("g_radar"),
        polar=dict(radialaxis=dict(visible=True, range=[0, max(60, max(valores) + 10)])),
        showlegend=False,
        margin=dict(t=60, b=30, l=40, r=40),
    )
    return fig


def grafico_indicador(indice: float) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=indice,
            number={"suffix": " %"},
            title={"text": t("g_indicador")},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#1B5E20"},
                "steps": [
                    {"range": [0, 40], "color": "#FFCDD2"},
                    {"range": [40, 60], "color": "#FFE0B2"},
                    {"range": [60, 80], "color": "#FFF9C4"},
                    {"range": [80, 100], "color": "#C8E6C9"},
                ],
            },
        )
    )
    fig.update_layout(margin=dict(t=60, b=10, l=30, r=30), height=300)
    return fig


# ---------------------------------------------------------------------------
# Registro grupal: columnas en el idioma actual y lectura de CSV en ambos idiomas
# ---------------------------------------------------------------------------
CAMPOS = ["fecha", "nombre", "edad", "ocupacion"]


def columnas(lang: str) -> dict:
    u = UI[lang]
    cols = {"fecha": u["c_fecha"], "nombre": u["c_nombre"], "edad": u["c_edad"], "ocupacion": u["c_ocupacion"]}
    cols.update({c: f"{TIPOS[lang][c]['nombre']} (%)" for c in ORDEN})
    cols.update({"dom": u["c_dominante"], "indice": u["c_indice"]})
    return cols


def registro_df() -> pd.DataFrame:
    df = pd.DataFrame(ss.registro)
    df["dom"] = df["dom"].map(lambda c: TIPOS[L()][c]["nombre"])
    return df.rename(columns=columnas(L()))


def leer_csv_registro(archivo) -> list:
    df = pd.read_csv(archivo, encoding="utf-8-sig")
    inverso, nombre_a_cod = {}, {}
    for lang in UI:
        inverso.update({v: k for k, v in columnas(lang).items()})
        nombre_a_cod.update({TIPOS[lang][c]["nombre"]: c for c in ORDEN})
    df = df.rename(columns=inverso)
    faltantes = set(CAMPOS + ORDEN + ["dom", "indice"]) - set(df.columns)
    if faltantes:
        raise ValueError(faltantes)
    df["dom"] = df["dom"].map(lambda v: nombre_a_cod.get(v, v))
    return df[CAMPOS + ORDEN + ["dom", "indice"]].to_dict("records")


# ---------------------------------------------------------------------------
# Informe HTML descargable
# ---------------------------------------------------------------------------
def lista_html(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def informe_html(res: dict) -> str:
    pct, ranking = res["pct"], res["ranking"]
    dom = tipo(ranking[0])
    nivel, _ = interpretar(pct, ranking)
    filas = "".join(
        f"<tr><td>{etiqueta(c)}</td><td style='text-align:center'>{res['conteo'][c]}</td>"
        f"<td style='text-align:center'><b>{pct[c]:.1f} %</b></td></tr>"
        for c in ranking
    )
    figs = (
        grafico_dona(pct).to_html(full_html=False, include_plotlyjs="cdn")
        + grafico_barras(pct).to_html(full_html=False, include_plotlyjs=False)
        + grafico_radar(pct).to_html(full_html=False, include_plotlyjs=False)
    )
    detalle = ""
    for c in ranking:
        d = tipo(c)
        detalle += f"""
        <div class="tipo" style="border-left:6px solid {d['color']}">
          <h3>{d['emoji']} {d['nombre']} — {pct[c]:.1f} %</h3>
          <p>{d['descripcion']}</p>
          <p><b>{t('lbl_caract')}:</b></p>{lista_html(d['caracteristicas'])}
          <p><b>{t('lbl_fort')}:</b></p>{lista_html(d['fortalezas'])}
          <p><b>{t('lbl_mejorar')}:</b></p>{lista_html(d['mejorar'])}
          <p><b>{t('lbl_recom')}:</b></p>{lista_html(d['recomendaciones'])}
          <p style="font-size:12px;color:#666">{t('referencia', d['referencia'])}</p>
        </div>"""
    meta = t("res_meta", f=res["fecha"], e=res["edad"], o=res["ocupacion"])
    return f"""<!DOCTYPE html>
<html lang="{L()}"><head><meta charset="utf-8">
<title>{t('inf_titulo')} - {res['nombre']}</title>
<style>
body {{font-family: Arial, sans-serif; max-width: 960px; margin: 30px auto; color:#222; padding:0 16px}}
h1 {{color:#1B5E20}} table {{border-collapse: collapse; width:100%}}
td, th {{border:1px solid #ccc; padding:8px}} th {{background:#E8F5E9}}
.tipo {{background:#fafafa; padding:10px 16px; margin:14px 0; border-radius:8px}}
.dom {{background:{dom['color']}; color:white; padding:14px 18px; border-radius:10px}}
</style></head><body>
<h1>{t('inf_titulo')}</h1>
<p><b>{t('nombre')}:</b> {res['nombre']} &nbsp;|&nbsp; {meta}</p>
<div class="dom"><h2>{t('inf_dominante')}: {dom['emoji']} {dom['nombre']} ({pct[ranking[0]]:.1f} %)</h2>
<p>{nivel} · {t('inf_indice')}: {res['indice']:.1f} % ({nivel_compromiso(res['indice'])})</p></div>
<h2>{t('inf_resultados')}</h2>
<table><tr><th>{t('col_tipo')}</th><th>{t('col_n')}</th><th>{t('col_pct')}</th></tr>{filas}
<tr><td><b>{t('total')}</b></td><td style='text-align:center'>{N_PREG}</td><td style='text-align:center'><b>100 %</b></td></tr></table>
<h2>{t('inf_graficos')}</h2>{figs}
<h2>{t('inf_caract')}</h2>{detalle}
<p style="font-size:12px;color:#666">{t('aviso')}</p>
</body></html>"""


# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------
def ir_a(pagina: str):
    ss.pagina = pagina


def reiniciar_test():
    for i in range(N_PREG):
        ss.pop(f"q{i}", None)
    ss.resultado = None
    ss.semilla = random.randint(1, 10_000_000)
    ss.pagina = "test"


def enviar_test():
    respuestas = [ss.get(f"q{i}") for i in range(N_PREG)]
    if any(r is None for r in respuestas):
        return
    res = calcular_resultado(respuestas)
    res.update(
        {
            "nombre": (ss.get("nombre") or "").strip() or t("participante"),
            "edad": ss.get("edad") or "-",
            "ocupacion": (ss.get("ocupacion") or "").strip() or "-",
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "respuestas": respuestas,
            "indice": round(100 - res["pct"]["APA"], 1),
        }
    )
    ss.resultado = res
    ss.registro.append(
        {
            "fecha": res["fecha"],
            "nombre": res["nombre"],
            "edad": res["edad"],
            "ocupacion": res["ocupacion"],
            **{c: res["pct"][c] for c in ORDEN},
            "dom": res["ranking"][0],
            "indice": res["indice"],
        }
    )
    ss.pagina = "resultados"


# ---------------------------------------------------------------------------
# Barra lateral
# ---------------------------------------------------------------------------
with st.sidebar:
    st.radio(
        "🌐 Idioma",
        list(IDIOMAS),
        format_func=lambda k: IDIOMAS[k],
        key="lang",
        horizontal=True,
    )
    st.title(t("sidebar_titulo"))
    st.radio(t("navegacion"), PAGINAS, format_func=lambda p: t(f"pag_{p}"), key="pagina")
    st.divider()
    st.caption(t("sidebar_info", n=N_PREG))
    if ss.resultado:
        st.success(t("ultimo", etiqueta(ss.resultado["ranking"][0])))

pagina = ss.pagina

# ---------------------------------------------------------------------------
# INICIO
# ---------------------------------------------------------------------------
if pagina == "inicio":
    st.title(t("inicio_titulo"))
    st.markdown(t("inicio_intro"))
    for col, c in zip(st.columns(5), ORDEN):
        d = tipo(c)
        col.markdown(
            f"<div class='tarjeta' style='background:{d['color']}'>"
            f"<h3>{d['emoji']}</h3><p><b>{d['nombre']}</b></p></div>",
            unsafe_allow_html=True,
        )
    st.subheader(t("como_funciona"))
    st.markdown(t("pasos", n=N_PREG, v=f"{100 / N_PREG:.0f}"))
    st.button(t("comenzar"), type="primary", on_click=ir_a, args=("test",))
    st.info(t("aviso"))

# ---------------------------------------------------------------------------
# TEST
# ---------------------------------------------------------------------------
elif pagina == "test":
    st.title(t("test_titulo"))
    st.caption(t("test_caption"))

    with st.expander(t("datos"), expanded=True):
        c1, c2, c3 = st.columns([2, 1, 2])
        c1.text_input(t("nombre"), key="nombre", placeholder=t("ph_nombre"))
        c2.number_input(t("edad"), min_value=5, max_value=100, value=None, step=1, key="edad")
        c3.text_input(t("ocupacion"), key="ocupacion", placeholder=t("ph_ocupacion"))

    respondidas = sum(ss.get(f"q{i}") is not None for i in range(N_PREG))
    st.progress(respondidas / N_PREG, text=t("avance", a=respondidas, n=N_PREG))

    for i, preg in enumerate(PREGUNTAS[L()]):
        claves = ORDEN.copy()
        random.Random(ss.semilla + i).shuffle(claves)
        st.markdown(f"<div class='pregunta'>{i + 1}. {preg['texto']}</div>", unsafe_allow_html=True)
        st.radio(
            t("pregunta", i + 1),
            options=claves,
            format_func=lambda k, p=preg: p["opciones"][k],
            index=None,
            key=f"q{i}",
            label_visibility="collapsed",
        )

    st.divider()
    faltan = [str(i + 1) for i in range(N_PREG) if ss.get(f"q{i}") is None]
    c1, c2 = st.columns(2)
    c1.button(t("ver_resultados"), type="primary", disabled=bool(faltan), on_click=enviar_test, **ANCHO)
    c2.button(t("reiniciar"), on_click=reiniciar_test, **ANCHO)
    if faltan:
        st.warning(t("faltan", ", ".join(faltan)))

# ---------------------------------------------------------------------------
# RESULTADOS
# ---------------------------------------------------------------------------
elif pagina == "resultados":
    res = ss.resultado
    if not res:
        st.title(t("res_vacio_titulo"))
        st.info(t("res_vacio"))
        st.button(t("ir_test"), type="primary", on_click=ir_a, args=("test",))
    else:
        pct, ranking = res["pct"], res["ranking"]
        dom, seg = tipo(ranking[0]), tipo(ranking[1])
        nivel, texto = interpretar(pct, ranking)

        st.title(t("res_titulo", res["nombre"]))
        st.caption(t("res_meta", f=res["fecha"], e=res["edad"], o=res["ocupacion"]))
        st.markdown(
            f"<div class='tarjeta' style='background:{dom['color']}'>"
            f"<p>{t('tu_tipo')}</p>"
            f"<h2>{dom['emoji']} {dom['nombre']} — {pct[ranking[0]]:.1f} %</h2>"
            f"<p>{dom['descripcion']}</p></div>",
            unsafe_allow_html=True,
        )

        m1, m2, m3, m4 = st.columns(4)
        m1.metric(t("m_dom"), dom["nombre"], f"{pct[ranking[0]]:.1f} %")
        m2.metric(t("m_seg"), seg["nombre"], f"{pct[ranking[1]]:.1f} %")
        m3.metric(t("m_indice"), f"{res['indice']:.1f} %", nivel_compromiso(res["indice"]))
        m4.metric(t("m_perfil"), nivel)
        st.markdown(texto)
        st.caption(t("indice_nota"))

        g1, g2 = st.columns(2)
        g1.plotly_chart(grafico_dona(pct), **ANCHO)
        g2.plotly_chart(grafico_barras(pct), **ANCHO)
        g3, g4 = st.columns(2)
        g3.plotly_chart(grafico_radar(pct, res["nombre"]), **ANCHO)
        g4.plotly_chart(grafico_indicador(res["indice"]), **ANCHO)

        st.subheader(t("tabla_titulo"))
        tabla = pd.DataFrame(
            {
                t("col_tipo"): [etiqueta(c) for c in ranking],
                t("col_n"): [res["conteo"][c] for c in ranking],
                t("col_pct"): [pct[c] for c in ranking],
            }
        )
        tabla.loc[len(tabla)] = [t("total"), N_PREG, round(sum(pct.values()), 1)]
        st.dataframe(tabla, hide_index=True, **ANCHO)

        st.subheader(f"{dom['emoji']} " + t("caract_dom", dom["nombre"]))
        a, b, c = st.columns(3)
        a.markdown(f"**{t('lbl_caract')}**\n\n" + "\n".join(f"- {x}" for x in dom["caracteristicas"]))
        b.markdown(f"**{t('lbl_fort')}**\n\n" + "\n".join(f"- {x}" for x in dom["fortalezas"]))
        c.markdown(f"**{t('lbl_mejorar')}**\n\n" + "\n".join(f"- {x}" for x in dom["mejorar"]))
        st.success(f"**{t('recom_para_ti')}**\n\n" + "\n".join(f"- {x}" for x in dom["recomendaciones"]))

        st.subheader(t("otros_tipos"))
        for cod in ranking[1:]:
            d = tipo(cod)
            with st.expander(f"{d['emoji']} {d['nombre']} — {pct[cod]:.1f} %"):
                st.markdown(d["descripcion"])
                st.markdown(f"**{t('lbl_caract')}:**\n" + "\n".join(f"- {x}" for x in d["caracteristicas"]))
                st.markdown(f"**{t('lbl_recom')}:**\n" + "\n".join(f"- {x}" for x in d["recomendaciones"]))

        with st.expander(t("ver_respuestas")):
            preguntas = PREGUNTAS[L()]
            det = pd.DataFrame(
                {
                    t("col_num"): range(1, N_PREG + 1),
                    t("col_preg"): [p["texto"] for p in preguntas],
                    t("col_resp"): [preguntas[i]["opciones"][r] for i, r in enumerate(res["respuestas"])],
                    t("col_tipo"): [TIPOS[L()][r]["nombre"] for r in res["respuestas"]],
                }
            )
            st.dataframe(det, hide_index=True, **ANCHO)

        st.subheader(t("descargas"))
        arch = "".join(ch for ch in res["nombre"] if ch.isalnum() or ch in " _-").strip().replace(" ", "_") or "participante"
        d1, d2, d3 = st.columns(3)
        d1.download_button(
            t("dl_html"),
            data=informe_html(res).encode("utf-8"),
            file_name=f"{t('archivo_informe')}_{arch}.html",
            mime="text/html",
            **ANCHO,
        )
        d2.download_button(
            t("dl_csv"),
            data=tabla.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"{t('archivo_resultados')}_{arch}.csv",
            mime="text/csv",
            **ANCHO,
        )
        d3.button(t("otra_vez"), on_click=reiniciar_test, **ANCHO)

# ---------------------------------------------------------------------------
# TIPOS
# ---------------------------------------------------------------------------
elif pagina == "tipos":
    st.title(t("tipos_titulo"))
    st.markdown(t("tipos_intro"))
    for cod in ORDEN:
        d = tipo(cod)
        st.markdown(
            f"<div class='tarjeta' style='background:{d['color']}'>"
            f"<h3>{d['emoji']} {d['nombre']}</h3><p>{d['descripcion']}</p></div>",
            unsafe_allow_html=True,
        )
        a, b, c, e = st.columns(4)
        a.markdown(f"**{t('lbl_caract')}**\n\n" + "\n".join(f"- {x}" for x in d["caracteristicas"]))
        b.markdown(f"**{t('lbl_fort')}**\n\n" + "\n".join(f"- {x}" for x in d["fortalezas"]))
        c.markdown(f"**{t('lbl_mejorar')}**\n\n" + "\n".join(f"- {x}" for x in d["mejorar"]))
        e.markdown(f"**{t('lbl_recom')}**\n\n" + "\n".join(f"- {x}" for x in d["recomendaciones"]))
        st.caption(t("referencia", d["referencia"]))
        st.divider()
    st.subheader(t("referencias"))
    st.markdown(REFERENCIAS)

# ---------------------------------------------------------------------------
# REGISTRO GRUPAL
# ---------------------------------------------------------------------------
elif pagina == "grupo":
    st.title(t("grupo_titulo"))
    st.caption(t("grupo_caption"))

    subido = st.file_uploader(t("cargar"), type="csv")
    if subido is not None and ss.get("csv_cargado") != subido.file_id:
        try:
            previos = leer_csv_registro(subido)
            ss.registro = previos + ss.registro
            ss.csv_cargado = subido.file_id
            st.success(t("cargados", len(previos)))
        except Exception:
            st.error(t("error_csv"))

    if not ss.registro:
        st.info(t("grupo_vacio"))
    else:
        df = registro_df()
        cols = columnas(L())
        st.metric(t("personas"), len(df))
        st.dataframe(df, hide_index=True, **ANCHO)

        crudo = pd.DataFrame(ss.registro)
        prom = porcentajes_100({c: float(crudo[c].mean()) for c in ORDEN}, 100)

        g1, g2 = st.columns(2)
        g1.plotly_chart(grafico_dona(prom, t("g_prom")), **ANCHO)

        nombres = [TIPOS[L()][c]["nombre"] for c in ORDEN]
        colores = {TIPOS[L()][c]["nombre"]: TIPOS_BASE[c]["color"] for c in ORDEN}
        conteo = df[cols["dom"]].value_counts().reindex(nombres, fill_value=0)
        fig_dom = px.bar(
            x=conteo.index,
            y=conteo.values,
            color=conteo.index,
            color_discrete_map=colores,
            labels={"x": t("g_x_dom"), "y": t("g_y_personas")},
            title=t("g_dom_count"),
            text=conteo.values,
        )
        fig_dom.update_layout(showlegend=False)
        g2.plotly_chart(fig_dom, **ANCHO)

        if len(df) > 1:
            df_comp = df.copy()
            df_comp["_id"] = [f"{i + 1}. {n}" for i, n in enumerate(df[cols["nombre"]])]
            largo = df_comp.melt(
                id_vars=["_id"], value_vars=[cols[c] for c in ORDEN], var_name="Tipo", value_name="%"
            )
            largo["Tipo"] = largo["Tipo"].str.replace(" (%)", "", regex=False)
            fig_comp = px.bar(
                largo,
                x="_id",
                y="%",
                color="Tipo",
                color_discrete_map=colores,
                title=t("g_comp"),
                labels={"_id": t("c_nombre"), "Tipo": t("col_tipo")},
            )
            st.plotly_chart(fig_comp, **ANCHO)

        c1, c2 = st.columns(2)
        c1.download_button(
            t("dl_grupo"),
            data=df.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"{t('archivo_grupo')}.csv",
            mime="text/csv",
            **ANCHO,
        )
        if c2.button(t("borrar"), **ANCHO):
            ss.registro = []
            ss.pop("csv_cargado", None)
            st.rerun()

st.markdown("---")
st.caption(t("footer"))
