# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture

Two-file Streamlit dashboard visualizing WhatsApp Business API adoption among Brazilian companies (Mai/2025–Abr/2026).

- **`data.py`** — single source of truth for all data. All figures are hardcoded constants (`MESES`, `EMPRESAS_MIL`, `MOTIVOS`, `SETORES`, `CRESCIMENTO_SETORES`) exposed via four factory functions that return DataFrames: `df_evolucao()`, `df_motivos()`, `df_setores()`, `df_crescimento()`.
- **`app.py`** — consumes those DataFrames and renders four Plotly charts (area, horizontal bar, donut pie, grouped bar) plus three KPI cards. All styling is injected via a single `st.markdown` CSS block at the top.

When adding new charts or KPI metrics, add the data constants to `data.py` and expose them via a new factory function; `app.py` should only handle layout and rendering.

## GitHub

Repository: https://github.com/jorgegestorp01/Projeto_Claude_01

All changes are automatically committed and pushed after each file edit.
