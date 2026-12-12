# 🌎 Test de Tipos de Conciencia Ambiental / Teste de Tipos de Consciência Ambiental

**Bilingüe: Español 🇪🇸 y Português 🇧🇷** — el idioma se cambia en la barra lateral.

Aplicación web en **Streamlit** que determina, mediante un test sencillo de 20 preguntas,
el **tipo de conciencia ambiental** de cada persona expresado en **porcentajes que suman 100 %**.

## Tipos evaluados
| Tipo | Idea central | Base teórica |
|---|---|---|
| 🌿 Ecocéntrica | Valora la naturaleza por sí misma | Thompson y Barton (1994); Naess (1973) |
| 🏙️ Antropocéntrica | Cuida el ambiente por el bienestar humano | Thompson y Barton (1994) |
| ⚙️ Tecnocéntrica | Confía en la ciencia y la tecnología | O'Riordan (1981) |
| 📣 Activa / Proactiva | Convierte la preocupación en acción colectiva | Stern (2000); Gomera (2008) |
| 😐 Apática / Indiferente | Poco interés o responsabilidad ambiental | Thompson y Barton (1994) |

## Funciones
- Interfaz completa en **español y portugués** (preguntas, tipos, gráficos, informe y registro grupal).
- Test de 20 preguntas de elección única (orden de opciones mezclado para evitar sesgos).
- Cada respuesta vale 5 %; el resultado suma siempre 100 %.
- Gráficos: dona, barras, radar e indicador del **índice de compromiso ambiental** (100 % − % apático).
- Tipo dominante, perfil (marcado, predominante o mixto), características, fortalezas, aspectos a mejorar y recomendaciones.
- Página con la descripción de los 5 tipos y referencias.
- **Registro grupal**: acumula los resultados de varias personas, muestra el perfil promedio y permite descargar/cargar un CSV.
- Descarga del informe individual en **HTML** (con gráficos) y **CSV**.

## Estructura
```
conciencia-ambiental/
├── app.py          # lógica y pantallas
├── textos.py       # textos en español y portugués
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Ejecutar en tu computadora
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Subir a GitHub
1. Crea un repositorio nuevo en https://github.com/new (por ejemplo `conciencia-ambiental`), público.
2. Pulsa **Add file → Upload files** y arrastra todo el contenido de la carpeta (sobre todo `app.py` y `textos.py`)
   (incluida la carpeta `.streamlit`). Si la web no deja subir la carpeta oculta, créala con
   **Add file → Create new file** y escribe como nombre `.streamlit/config.toml`, pegando su contenido.
3. Pulsa **Commit changes**.

O desde la terminal:
```bash
git init
git add .
git commit -m "Test de tipos de conciencia ambiental"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/conciencia-ambiental.git
git push -u origin main
```

## Publicar en Streamlit Community Cloud
1. Entra a https://share.streamlit.io e inicia sesión con tu cuenta de GitHub.
2. Pulsa **Create app → Deploy a public app from GitHub**.
3. Elige el repositorio `conciencia-ambiental`, rama `main` y archivo principal `app.py`.
4. (Opcional) Personaliza la URL, por ejemplo `conciencia-ambiental.streamlit.app`.
5. En **Advanced settings** elige **Python 3.12**.
6. Pulsa **Deploy**. En unos minutos la app estará en línea.

### Si aparece «Error installing requirements»
- Verifica que `requirements.txt` esté en la misma carpeta que `app.py` y que contenga solo:
  `streamlit>=1.32`, `plotly>=5.0` y `pandas`.
- En share.streamlit.io: menú ⋮ de la app → **Delete**, y vuelve a crearla eligiendo **Python 3.12**
  en *Advanced settings* (la versión de Python no se puede cambiar en una app ya creada).
- Si sigue fallando, abre **Manage app** y revisa las últimas líneas rojas del registro.

## Nota
Test orientativo con fines educativos; no sustituye a un instrumento psicométrico validado.
El registro grupal se guarda solo durante la sesión: descarga el CSV antes de cerrar.

---

## 🇧🇷 Resumo em português
Aplicativo web em **Streamlit** que identifica, com um teste simples de 20 perguntas, o
**tipo de consciência ambiental** de cada pessoa em **porcentagens que somam 100 %**
(Ecocêntrica, Antropocêntrica, Tecnocêntrica, Ativa/Proativa e Apática/Indiferente).
Mostra gráficos, tipo dominante, características, recomendações, registro do grupo e
relatório para download. Para publicar: envie todos os arquivos para um repositório no
GitHub e, em https://share.streamlit.io, escolha o repositório e o arquivo `app.py`.
