"""Dashboard Dash UDD PMI Kota Surabaya.
Jalankan SETELAH notebook selesai (membutuhkan dw_pmi_surabaya.db, dataset_rs_surabaya_58_clean.csv,
dan hasil_segmentasi_rs_surabaya_58.csv di folder yang sama):

    python dashboard_app.py

Lalu buka http://127.0.0.1:8050 (Laporan: Lampiran 12).
"""
import os

# Buat folder assets otomatis jika belum ada
os.makedirs("assets", exist_ok=True)

css_content = """/* assets/style.css — Gaya Antarmuka Dashboard UDD PMI Kota Surabaya */

:root {
    --bg-canvas: #f4f6f9;
    --bg-card: #ffffff;
    --text-primary: #0f172a;
    --text-secondary: #475569;
    --text-muted: #64748b;
    --border-subtle: #e2e8f0;
    --accent-crimson: #991b1b;
    --accent-crimson-soft: #fef2f2;
    --accent-navy: #1e3a8a;
    --accent-teal: #0f766e;
    --accent-amber: #b45309;
    --shadow-card: 0 2px 8px rgba(15, 23, 42, 0.04);
    --radius-lg: 12px;
    --radius-md: 8px;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 0;
    background-color: var(--bg-canvas);
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', Arial, sans-serif;
    color: var(--text-primary);
    -webkit-font-smoothing: antialiased;
}

.app-wrapper {
    max-width: 1480px;
    margin: 0 auto;
    padding: 18px 24px 36px 24px;
}

.header-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-left: 6px solid var(--accent-crimson);
    border-radius: var(--radius-lg);
    padding: 18px 24px;
    margin-bottom: 14px;
    box-shadow: var(--shadow-card);
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
}

.header-title {
    margin: 0;
    font-size: 20px;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.2px;
}

.header-subtitle {
    margin: 4px 0 0 0;
    font-size: 13px;
    color: var(--text-muted);
}

.header-badge {
    background-color: var(--accent-crimson-soft);
    color: var(--accent-crimson);
    border: 1px solid #fecaca;
    padding: 7px 15px;
    border-radius: 999px;
    font-size: 12.5px;
    font-weight: 600;
}

.filter-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 14px 20px 16px 20px;
    margin-bottom: 14px;
    box-shadow: var(--shadow-card);
}

.filter-top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
    flex-wrap: wrap;
    gap: 8px;
}

.filter-heading {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.4px;
    text-transform: uppercase;
    color: var(--text-secondary);
}

.filter-status-pill {
    font-size: 12px;
    color: var(--accent-navy);
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 4px 12px;
    border-radius: 999px;
    font-weight: 600;
}

.btn-reset {
    background-color: #f8fafc;
    color: var(--text-secondary);
    border: 1px solid #cbd5e1;
    border-radius: var(--radius-md);
    padding: 6px 14px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.18s ease;
}

.btn-reset:hover {
    background-color: var(--accent-crimson-soft);
    color: var(--accent-crimson);
    border-color: #fca5a5;
}

.filter-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 12px;
}

.filter-label {
    display: block;
    font-size: 11.5px;
    font-weight: 600;
    color: var(--text-secondary);
    margin-bottom: 4px;
}

.Select-control {
    border-radius: var(--radius-md) !important;
    border-color: #cbd5e1 !important;
    min-height: 36px !important;
    font-size: 12.5px !important;
}

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 14px;
    margin-bottom: 16px;
}

.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-top: 3px solid var(--accent-crimson);
    border-radius: var(--radius-lg);
    padding: 15px 18px;
    box-shadow: var(--shadow-card);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 14px rgba(15, 23, 42, 0.06);
}

.kpi-title {
    font-size: 12px;
    font-weight: 600;
    color: var(--text-muted);
}

.kpi-value {
    font-size: 22px;
    font-weight: 700;
    margin-top: 6px;
    color: var(--text-primary);
    line-height: 1.2;
}

.kpi-sub {
    font-size: 11.5px;
    color: var(--text-muted);
    margin-top: 5px;
}

.custom-tabs-container {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 14px 18px 20px 18px;
    box-shadow: var(--shadow-card);
}

.custom-tabs {
    border-bottom: 1px solid var(--border-subtle) !important;
    padding-bottom: 10px;
    gap: 8px;
    display: flex !important;
    flex-wrap: wrap;
}

.custom-tab {
    border: 1px solid transparent !important;
    background-color: #f8fafc !important;
    color: var(--text-secondary) !important;
    border-radius: var(--radius-md) !important;
    padding: 9px 16px !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    transition: all 0.18s ease !important;
}

.custom-tab:hover {
    background-color: #f1f5f9 !important;
    color: var(--text-primary) !important;
}

.custom-tab--selected {
    background-color: var(--accent-crimson) !important;
    color: #ffffff !important;
    border-color: var(--accent-crimson) !important;
    box-shadow: 0 2px 6px rgba(153, 27, 27, 0.22);
}

.tab-body {
    padding-top: 16px;
}

.row-2col-60-40 {
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 14px;
    margin-bottom: 14px;
}

.row-2col-50-50 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-bottom: 14px;
}

.row-3col {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-bottom: 16px;
}

.chart-box {
    background: #ffffff;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 10px 12px;
}

.section-heading {
    font-size: 14px;
    font-weight: 700;
    color: var(--text-primary);
    margin: 6px 0 10px 0;
}

.rs-banner {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    background: #f8fafc;
    border: 1px solid var(--border-subtle);
    border-left: 4px solid var(--accent-navy);
    border-radius: var(--radius-md);
    padding: 12px 16px;
    margin: 12px 0 14px 0;
}

.rs-banner-label {
    font-size: 11px;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
}

.rs-banner-val {
    font-size: 13px;
    font-weight: 700;
    color: var(--text-primary);
    margin-top: 3px;
}

@media (max-width: 1100px) {
    .filter-grid, .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
    }
    .row-2col-60-40, .row-2col-50-50, .row-3col, .rs-banner {
        grid-template-columns: 1fr;
    }
}
"""

with open("assets/style.css", "w", encoding="utf-8") as f:
    f.write(css_content)

print("Berhasil membuat file: assets/style.css")

import os
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import dash
from dash import dcc, html, dash_table, Input, Output

DB_PATH = "dw_pmi_surabaya.db"
CLEAN_CSV = "dataset_rs_surabaya_58_clean.csv"
SEG_CSV = "hasil_segmentasi_rs_surabaya_58.csv"


def ensure_assets_ready():
    """Membuat berkas assets/style.css dan assets/hover_dropdown.js secara otomatis."""
    os.makedirs("assets", exist_ok=True)

    css_content = """/* assets/style.css — Gaya Antarmuka Dashboard UDD PMI Kota Surabaya */

:root {
    --bg-canvas: #f4f6f9;
    --bg-card: #ffffff;
    --text-primary: #0f172a;
    --text-secondary: #475569;
    --text-muted: #64748b;
    --border-subtle: #e2e8f0;
    --accent-crimson: #991b1b;
    --accent-crimson-soft: #fef2f2;
    --accent-navy: #1e3a8a;
    --accent-teal: #0f766e;
    --accent-amber: #b45309;
    --shadow-card: 0 2px 8px rgba(15, 23, 42, 0.04);
    --radius-lg: 14px;
    --radius-md: 10px;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 0;
    background-color: var(--bg-canvas);
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', Arial, sans-serif;
    color: var(--text-primary);
    -webkit-font-smoothing: antialiased;
}

.app-wrapper {
    max-width: 1480px;
    margin: 0 auto;
    padding: 18px 24px 36px 24px;
}

/* Header Institusional */
.header-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-left: 6px solid var(--accent-crimson);
    border-radius: var(--radius-lg);
    padding: 18px 24px;
    margin-bottom: 14px;
    box-shadow: var(--shadow-card);
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
}

.header-title {
    margin: 0;
    font-size: 20px;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.2px;
}

.header-subtitle {
    margin: 4px 0 0 0;
    font-size: 13px;
    color: var(--text-muted);
}

.header-badge {
    background-color: var(--accent-crimson-soft);
    color: var(--accent-crimson);
    border: 1px solid #fecaca;
    padding: 7px 16px;
    border-radius: 999px;
    font-size: 12.5px;
    font-weight: 600;
}

/* Panel Filter OLAP */
.filter-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 15px 22px 18px 22px;
    margin-bottom: 14px;
    box-shadow: var(--shadow-card);
}

.filter-top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    flex-wrap: wrap;
    gap: 8px;
}

.filter-heading {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.4px;
    text-transform: uppercase;
    color: var(--text-secondary);
}

.filter-status-pill {
    font-size: 12px;
    color: var(--accent-navy);
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 4px 13px;
    border-radius: 999px;
    font-weight: 600;
}

.btn-reset {
    background-color: #f8fafc;
    color: var(--text-secondary);
    border: 1px solid #cbd5e1;
    border-radius: 999px;
    padding: 7px 16px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.18s ease;
}

.btn-reset:hover {
    background-color: var(--accent-crimson-soft);
    color: var(--accent-crimson);
    border-color: #fca5a5;
}

.filter-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
    gap: 12px;
}

.filter-label {
    display: block;
    font-size: 11.5px;
    font-weight: 600;
    color: var(--text-secondary);
    margin-bottom: 5px;
    padding-left: 6px;
}

/* Bentuk Melengkung (Pill) pada Kotak Dropdown & Daftar Opsinya */
.dash-dropdown .Select-control {
    border-radius: 999px !important;
    border: 1px solid #cbd5e1 !important;
    min-height: 38px !important;
    padding-left: 10px !important;
    padding-right: 8px !important;
    font-size: 12.5px !important;
    background-color: #ffffff !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
    cursor: pointer !important;
}

.dash-dropdown:hover .Select-control,
.dash-dropdown .is-open > .Select-control {
    border-color: var(--accent-crimson) !important;
    box-shadow: 0 0 0 3px rgba(153, 27, 27, 0.10) !important;
}

.dash-dropdown .Select-placeholder,
.dash-dropdown .Select--single > .Select-control .Select-value {
    padding-left: 14px !important;
    line-height: 36px !important;
    color: #475569 !important;
}

.dash-dropdown .Select--multi .Select-value {
    border-radius: 999px !important;
    background-color: #fef2f2 !important;
    border: 1px solid #fecaca !important;
    color: #991b1b !important;
    font-size: 11.5px !important;
    margin-top: 5px !important;
}

.dash-dropdown .Select-menu-outer {
    border-radius: 16px !important;
    margin-top: 6px !important;
    border: 1px solid #cbd5e1 !important;
    box-shadow: 0 12px 28px rgba(15, 23, 42, 0.12) !important;
    overflow: hidden !important;
    z-index: 9999 !important;
}

.dash-dropdown .VirtualizedSelectOption {
    font-size: 12.5px !important;
    padding: 8px 14px !important;
    cursor: pointer !important;
}

.dash-dropdown .VirtualizedSelectFocusedOption {
    background-color: #fef2f2 !important;
    color: #991b1b !important;
    font-weight: 600 !important;
}

/* Grid Kartu KPI */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 14px;
    margin-bottom: 16px;
}

.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-top: 3px solid var(--accent-crimson);
    border-radius: var(--radius-lg);
    padding: 15px 18px;
    box-shadow: var(--shadow-card);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 14px rgba(15, 23, 42, 0.06);
}

.kpi-title {
    font-size: 12px;
    font-weight: 600;
    color: var(--text-muted);
}

.kpi-value {
    font-size: 22px;
    font-weight: 700;
    margin-top: 6px;
    color: var(--text-primary);
    line-height: 1.2;
}

.kpi-sub {
    font-size: 11.5px;
    color: var(--text-muted);
    margin-top: 5px;
}

/* Custom Pill Tabs */
.custom-tabs-container {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 14px 18px 20px 18px;
    box-shadow: var(--shadow-card);
}

.custom-tabs {
    border-bottom: 1px solid var(--border-subtle) !important;
    padding-bottom: 10px;
    gap: 8px;
    display: flex !important;
    flex-wrap: wrap;
}

.custom-tab {
    border: 1px solid transparent !important;
    background-color: #f8fafc !important;
    color: var(--text-secondary) !important;
    border-radius: 999px !important;
    padding: 9px 18px !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    transition: all 0.18s ease !important;
}

.custom-tab:hover {
    background-color: #f1f5f9 !important;
    color: var(--text-primary) !important;
}

.custom-tab--selected {
    background-color: var(--accent-crimson) !important;
    color: #ffffff !important;
    border-color: var(--accent-crimson) !important;
    box-shadow: 0 2px 6px rgba(153, 27, 27, 0.22);
}

/* Chart & Section Cards */
.tab-body {
    padding-top: 16px;
}

.row-2col-60-40 {
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 14px;
    margin-bottom: 14px;
}

.row-2col-50-50 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-bottom: 14px;
}

.row-3col {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-bottom: 16px;
}

.chart-box {
    background: #ffffff;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 10px 12px;
}

.section-heading {
    font-size: 14px;
    font-weight: 700;
    color: var(--text-primary);
    margin: 6px 0 10px 0;
}

/* Drill-down RS Banner */
.rs-banner {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    background: #f8fafc;
    border: 1px solid var(--border-subtle);
    border-left: 4px solid var(--accent-navy);
    border-radius: var(--radius-md);
    padding: 12px 16px;
    margin: 12px 0 14px 0;
}

.rs-banner-label {
    font-size: 11px;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
}

.rs-banner-val {
    font-size: 13px;
    font-weight: 700;
    color: var(--text-primary);
    margin-top: 3px;
}

@media (max-width: 1100px) {
    .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
    }
    .row-2col-60-40, .row-2col-50-50, .row-3col, .rs-banner {
        grid-template-columns: 1fr;
    }
}
"""

    js_content = """// assets/hover_dropdown.js — Membuka opsi filter otomatis saat kursor diarahkan
(function () {
    let activeDropdown = null;
    let closeTimer = null;

    function isDropdownOpen(dd) {
        const sel = dd.querySelector('.Select');
        if (sel) return sel.classList.contains('is-open');
        const combo = dd.querySelector('[role="combobox"]');
        if (combo) return combo.getAttribute('aria-expanded') === 'true';
        return false;
    }

    function openDropdown(dd) {
        if (isDropdownOpen(dd)) return;
        const control = dd.querySelector('.Select-control') || dd.querySelector('[role="combobox"]');
        if (control) {
            control.dispatchEvent(new MouseEvent('mousedown', {
                bubbles: true,
                cancelable: true,
                view: window,
                button: 0
            }));
        }
    }

    function closeDropdown(dd) {
        if (!dd || !isDropdownOpen(dd)) return;
        document.body.dispatchEvent(new MouseEvent('mousedown', {
            bubbles: true,
            cancelable: true,
            view: window,
            button: 0
        }));
        const inp = dd.querySelector('input');
        if (inp) inp.blur();
    }

    document.addEventListener('mouseover', function (e) {
        const dd = e.target.closest('.dash-dropdown');
        if (dd) {
            if (closeTimer) {
                clearTimeout(closeTimer);
                closeTimer = null;
            }
            if (activeDropdown && activeDropdown !== dd) {
                closeDropdown(activeDropdown);
            }
            activeDropdown = dd;
            openDropdown(dd);
        }
    });

    document.addEventListener('mouseout', function (e) {
        const dd = e.target.closest('.dash-dropdown');
        if (dd) {
            const toEl = e.relatedTarget;
            if (toEl && dd.contains(toEl)) {
                return;
            }
            closeTimer = setTimeout(function () {
                closeDropdown(dd);
                if (activeDropdown === dd) activeDropdown = null;
            }, 140);
        }
    });
})();
"""

    with open("assets/style.css", "w", encoding="utf-8") as f:
        f.write(css_content)
    with open("assets/hover_dropdown.js", "w", encoding="utf-8") as f:
        f.write(js_content)


def ensure_star_schema_ready():
    """Memastikan database SQLite Star Schema dan label klaster tersedia."""

    need_rebuild = not os.path.exists(DB_PATH)

    # =============================================
    # 1. PEMERIKSAAN STRUKTUR DATABASE
    # =============================================

    if not need_rebuild:
        conn = sqlite3.connect(DB_PATH)

        try:
            # Pemeriksaan Dimensi Rumah Sakit
            cols_rs = pd.read_sql_query(
                "PRAGMA table_info(Dim_Rumah_Sakit)",
                conn
            )["name"].tolist()

            required_rs_columns = [
                "segmen_singkat",
                "cluster_id"
            ]

            if not all(col in cols_rs for col in required_rs_columns):
                need_rebuild = True

            # Pemeriksaan Dimensi Waktu
            cols_waktu = pd.read_sql_query(
                "PRAGMA table_info(Dim_Waktu)",
                conn
            )["name"].tolist()

            required_waktu_columns = [
                "jumlah_hari",
                "triwulan",
                "semester"
            ]

            if not all(col in cols_waktu for col in required_waktu_columns):
                need_rebuild = True

            # Pemeriksaan pembaruan file sumber
            if (
                not need_rebuild
                and os.path.exists(CLEAN_CSV)
                and os.path.exists(SEG_CSV)
            ):
                latest_source = max(
                    os.path.getmtime(CLEAN_CSV),
                    os.path.getmtime(SEG_CSV)
                )

                db_modified = os.path.getmtime(DB_PATH)

                if latest_source > db_modified:
                    need_rebuild = True

        except Exception as e:
            print("Pemeriksaan struktur database gagal:", e)
            need_rebuild = True

        finally:
            conn.close()

    # =============================================
    # 2. DATABASE SUDAH SIAP
    # =============================================

    if not need_rebuild:
        print("Database Star Schema sudah siap digunakan.")
        return

    print("Database sedang dibangun atau diperbarui...")

    # Pastikan file sumber tersedia
    if not os.path.exists(CLEAN_CSV):
        raise FileNotFoundError(f"File tidak ditemukan: {CLEAN_CSV}")

    if not os.path.exists(SEG_CSV):
        raise FileNotFoundError(f"File tidak ditemukan: {SEG_CSV}")

    # Membaca data sumber
    df_clean = pd.read_csv(CLEAN_CSV)
    df_seg = pd.read_csv(SEG_CSV)

    # =============================================
    # 3. DIMENSI WAKTU
    # =============================================

    bulan_info = {
        "JAN": (1, "Januari", 31, "Triwulan 1", "Semester 1"),
        "FEB": (2, "Februari", 28, "Triwulan 1", "Semester 1"),
        "MAR": (3, "Maret", 31, "Triwulan 1", "Semester 1"),
        "APRIL": (4, "April", 30, "Triwulan 2", "Semester 1"),
        "MEI": (5, "Mei", 31, "Triwulan 2", "Semester 1"),
        "JUNI": (6, "Juni", 30, "Triwulan 2", "Semester 1"),
        "JULI": (7, "Juli", 31, "Triwulan 3", "Semester 2"),
        "AGUSTUS": (8, "Agustus", 31, "Triwulan 3", "Semester 2"),
    }

    dim_waktu = pd.DataFrame([
        {
            "id_waktu": v[0],
            "bulan_kode": k,
            "nama_bulan": v[1],
            "tahun": 2026,
            "jumlah_hari": v[2],
            "triwulan": v[3],
            "semester": v[4]
        }
        for k, v in bulan_info.items()
    ])

    # =============================================
    # 4. DIMENSI RUMAH SAKIT
    # =============================================

    dim_rs = (
        df_clean[
            ["nama_rs_standar", "kategori_kepemilikan", "wilayah"]
        ]
        .drop_duplicates()
        .sort_values(
            ["kategori_kepemilikan", "nama_rs_standar"]
        )
        .reset_index(drop=True)
    )

    dim_rs.insert(0, "id_rs", dim_rs.index + 1)

    seg_cols = [
        "nama_rs_standar",
        "cluster_id",
        "segmen_klaster",
        "segmen_singkat",
        "bulan_aktif",
        "intensitas_kantong_pasien",
        "rasio_bpjs_%",
        "rasio_tc_%",
        "rasio_prc_%",
        "PC1",
        "PC2"
    ]

    dim_rs = dim_rs.merge(
        df_seg[seg_cols],
        on="nama_rs_standar",
        how="left"
    )

    # =============================================
    # 5. DIMENSI KANAL LAYANAN
    # =============================================

    dim_kanal = pd.DataFrame([
        {
            "id_kanal": 1,
            "kategori_layanan": "Reguler",
            "kelompok_penjamin": "Non-BPJS / Umum",
            "jenis_rawat": "Rawat Inap / Umum"
        },
        {
            "id_kanal": 2,
            "kategori_layanan": "BPJS",
            "kelompok_penjamin": "BPJS Kesehatan",
            "jenis_rawat": "Rawat Inap"
        },
        {
            "id_kanal": 3,
            "kategori_layanan": "BPJS RJ",
            "kelompok_penjamin": "BPJS Kesehatan",
            "jenis_rawat": "Rawat Jalan"
        },
    ])

    # =============================================
    # 6. DIMENSI KOMPONEN DARAH (PERMENKES 91/2015)
    # =============================================

    komp_meta = [
        ("wb", "Whole Blood (Darah Lengkap)", "Whole Blood", "Aktif — Standar Permenkes 91/2015"),
        ("prc", "Packed Red Cells (Sel Darah Merah Pekat)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("pcl", "Packed Cell Leukodepleted (PRC Miskin Leukosit)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("pcls", "Packed Cell Leukodepleted / Split System", "Komponen Olahan", "Aktif — Perlu verifikasi kode lokal UDD PMI Surabaya"),
        ("pcr", "Packed Cell Resuspended / Washed Erythrocyte", "Komponen Olahan", "Aktif — Perlu verifikasi kode lokal UDD PMI Surabaya"),
        ("pl", "Liquid Plasma (Plasma Cair)", "Komponen Olahan", "0 Transaksi — Verifikasi kamus UDD PMI Surabaya"),
        ("fp", "Fresh Plasma (Plasma Segar)", "Komponen Olahan", "0 Transaksi — Verifikasi kamus UDD PMI Surabaya"),
        ("ffp", "Fresh Frozen Plasma (Plasma Segar Beku)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("pk", "Plasma Konvalesen / Khusus", "Komponen Olahan", "0 Transaksi — Verifikasi kamus UDD PMI Surabaya"),
        ("tc", "Thrombocyte Concentrate (Trombosit Pekat)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("tcp", "Thrombocyte Concentrate Pooled", "Komponen Olahan", "0 Transaksi — Verifikasi kamus UDD PMI Surabaya"),
        ("aph", "Thrombocyte Apheresis (Trombosit Aferesis)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("ped", "Pediatric Pack (Komponen Pediatrik)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("ahf", "Anti-Hemophilic Factor (Cryoprecipitate)", "Komponen Olahan", "Aktif — Standar Permenkes 91/2015"),
        ("bc", "Buffy Coat", "Komponen Olahan", "0 Transaksi — Verifikasi kamus UDD PMI Surabaya")
    ]

    dim_komponen = pd.DataFrame([
        {
            "id_komponen": i + 1,
            "kode_komponen": k[0].upper(),
            "nama_komponen": k[1],
            "kelompok_komponen": k[2],
            "status_kamus": k[3]
        }
        for i, k in enumerate(komp_meta)
    ])

    # =============================================
    # 7. DIMENSI GOLONGAN DARAH
    # =============================================

    goldar_meta = [
        ("o", "Golongan O"),
        ("a", "Golongan A"),
        ("b", "Golongan B"),
        ("ab", "Golongan AB")
    ]

    dim_goldar = pd.DataFrame([
        {
            "id_goldar": i + 1,
            "kode_goldar": g[0].upper(),
            "nama_goldar": g[1]
        }
        for i, g in enumerate(goldar_meta)
    ])

    # =============================================
    # 8. DIMENSI BAGIAN KLINIS
    # =============================================

    bagian_meta = [
        ("bedah", "Bedah"),
        ("kandungan", "Kandungan & Kebidanan"),
        ("interna", "Penyakit Dalam (Interna)"),
        ("anak", "Kesehatan Anak"),
        ("lain", "Bagian Lainnya")
    ]

    dim_bagian = pd.DataFrame([
        {
            "id_bagian": i + 1,
            "kode_bagian": b[0].upper(),
            "nama_bagian": b[1]
        }
        for i, b in enumerate(bagian_meta)
    ])

    # =============================================
    # 9. DAFTAR KOLOM NUMERIK
    # =============================================

    numeric_cols = [
        "jml_pasien",
        "perm_wb", "perm_prc", "perm_pcl", "perm_pcls", "perm_pcr",
        "perm_pl", "perm_fp", "perm_ffp", "perm_pk", "perm_tc",
        "perm_tcp", "perm_aph", "perm_ped", "perm_ahf", "perm_bc",
        "perm_jml_komponen_olahan", "perm_total",
        "perm_gol_o", "perm_gol_a", "perm_gol_b", "perm_gol_ab",
        "perm_total_goldar",
        "pemb_wb", "pemb_prc", "pemb_pcl", "pemb_pcls", "pemb_pcr",
        "pemb_pl", "pemb_fp", "pemb_ffp", "pemb_pk", "pemb_tc",
        "pemb_tcp", "pemb_aph", "pemb_ped", "pemb_ahf", "pemb_bc",
        "pemb_jml_komponen_olahan", "pemb_total",
        "pemb_bag_bedah", "pemb_bag_kandungan", "pemb_bag_interna",
        "pemb_bag_anak", "pemb_bag_lain", "pemb_total_bagian",
        "pemb_gol_o", "pemb_gol_a", "pemb_gol_b", "pemb_gol_ab",
        "pemb_total_goldar"
    ]

    # =============================================
    # 10. FACT TRANSAKSI DARAH
    # =============================================

    ft = (
        df_clean
        .merge(
            dim_waktu[["id_waktu", "bulan_kode"]],
            left_on="bulan",
            right_on="bulan_kode"
        )
        .merge(
            dim_rs[["id_rs", "nama_rs_standar"]],
            on="nama_rs_standar"
        )
        .merge(
            dim_kanal[["id_kanal", "kategori_layanan"]],
            on="kategori_layanan"
        )
    )

    ft["id_transaksi"] = ft.index + 1

    ft["selisih_perm_pemb"] = (
        ft["perm_total"] - ft["pemb_total"]
    )

    ft = ft[
        ["id_transaksi", "id_waktu", "id_rs", "id_kanal"]
        + numeric_cols
        + ["selisih_perm_pemb"]
    ]

    # =============================================
    # 11. FACT KOMPONEN DARAH
    # =============================================

    fk = pd.concat([
        ft[
            ["id_waktu", "id_rs", "id_kanal",
             f"perm_{k[0]}", f"pemb_{k[0]}"]
        ]
        .assign(id_komponen=i + 1)
        .rename(columns={
            f"perm_{k[0]}": "qty_permintaan",
            f"pemb_{k[0]}": "qty_pemberian"
        })
        for i, k in enumerate(komp_meta)
    ], ignore_index=True)

    # =============================================
    # 12. FACT GOLONGAN DARAH
    # =============================================

    fg = pd.concat([
        ft[
            ["id_waktu", "id_rs", "id_kanal",
             f"perm_gol_{g[0]}", f"pemb_gol_{g[0]}"]
        ]
        .assign(id_goldar=i + 1)
        .rename(columns={
            f"perm_gol_{g[0]}": "qty_permintaan",
            f"pemb_gol_{g[0]}": "qty_pemberian"
        })
        for i, g in enumerate(goldar_meta)
    ], ignore_index=True)

    # =============================================
    # 13. FACT BAGIAN KLINIS
    # =============================================

    fb = pd.concat([
        ft[
            ["id_waktu", "id_rs", "id_kanal",
             f"pemb_bag_{b[0]}"]
        ]
        .assign(id_bagian=i + 1)
        .rename(columns={
            f"pemb_bag_{b[0]}": "qty_pemberian"
        })
        for i, b in enumerate(bagian_meta)
    ], ignore_index=True)

    # =============================================
    # 14. MEMBANGUN DATABASE STAR SCHEMA
    # =============================================

    with sqlite3.connect(DB_PATH) as conn:

        tabel_database = [
            ("Dim_Waktu", dim_waktu),
            ("Dim_Rumah_Sakit", dim_rs),
            ("Dim_Kanal_Layanan", dim_kanal),
            ("Dim_Komponen", dim_komponen),
            ("Dim_Golongan_Darah", dim_goldar),
            ("Dim_Bagian_Klinis", dim_bagian),
            ("Fact_Transaksi_Darah", ft),
            ("Fact_Komponen_Darah", fk),
            ("Fact_Goldar_Darah", fg),
            ("Fact_Bagian_Klinis", fb)
        ]

        for nama_tabel, tabel in tabel_database:
            tabel.to_sql(
                nama_tabel,
                conn,
                if_exists="replace",
                index=False
            )

    print("Database Star Schema berhasil dibangun.")


# Inisialisasi aset antarmuka & database sebelum memuat aplikasi
ensure_assets_ready()
ensure_star_schema_ready()

conn = sqlite3.connect(DB_PATH)
dw = pd.read_sql_query("SELECT * FROM Dim_Waktu ORDER BY id_waktu", conn)
drs = pd.read_sql_query("SELECT * FROM Dim_Rumah_Sakit ORDER BY nama_rs_standar", conn)
dk = pd.read_sql_query("SELECT * FROM Dim_Kanal_Layanan ORDER BY id_kanal", conn)
dkomp = pd.read_sql_query("SELECT * FROM Dim_Komponen ORDER BY id_komponen", conn)
dgd = pd.read_sql_query("SELECT * FROM Dim_Golongan_Darah ORDER BY id_goldar", conn)
dbag = pd.read_sql_query("SELECT * FROM Dim_Bagian_Klinis ORDER BY id_bagian", conn)

ft = pd.read_sql_query("SELECT * FROM Fact_Transaksi_Darah", conn)
fk = pd.read_sql_query("SELECT * FROM Fact_Komponen_Darah", conn)
fg = pd.read_sql_query("SELECT * FROM Fact_Goldar_Darah", conn)
fb = pd.read_sql_query("SELECT * FROM Fact_Bagian_Klinis", conn)
conn.close()

# Opsi Filter
OPT_TRIWULAN = dw["triwulan"].unique().tolist()
OPT_BULAN = dw["nama_bulan"].tolist()
OPT_KEPEMILIKAN = sorted(drs["kategori_kepemilikan"].unique().tolist())
OPT_KANAL = dk["kategori_layanan"].tolist()
OPT_SEGMEN = sorted(drs["segmen_singkat"].unique().tolist())

FONT_FAMILY = "'Segoe UI', Roboto, Arial, sans-serif"
TABLE_HEADER_STYLE = {
    "backgroundColor": "#f1f5f9",
    "color": "#0f172a",
    "fontWeight": "700",
    "fontSize": "12px",
    "borderBottom": "2px solid #cbd5e1",
    "textAlign": "left",
    "padding": "9px 10px",
}
TABLE_CELL_STYLE = {
    "fontFamily": FONT_FAMILY,
    "fontSize": "12.5px",
    "color": "#334155",
    "padding": "8px 10px",
    "borderBottom": "1px solid #e2e8f0",
    "textAlign": "left",
    "whiteSpace": "normal",
    "height": "auto",
}


def style_figure(fig, title, height=350):
    fig.update_layout(
        title=dict(text=title, font=dict(size=13.5, color="#0f172a")),
        font=dict(family=FONT_FAMILY, size=11.5, color="#1e293b"),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        margin=dict(t=46, b=36, l=44, r=20),
        height=height,
    )
    fig.update_xaxes(showgrid=False, linecolor="#cbd5e1")
    fig.update_yaxes(gridcolor="#f1f5f9", linecolor="#cbd5e1")
    return fig


def empty_figure(title, msg="Tidak ada transaksi pada kombinasi filter aktif.", height=340):
    fig = go.Figure()
    fig.add_annotation(
        text=msg, x=0.5, y=0.5, xref="paper", yref="paper",
        showarrow=False, font=dict(size=13, color="#64748b")
    )
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return style_figure(fig, title, height=height)


def build_static_segmentation_components():
    """Membangun komponen statis Tab 4 (PCA 2D, Profil Segmen, & Tabel Rekomendasi 58 RS)."""
    fig_pca = px.scatter(
        drs,
        x="PC1",
        y="PC2",
        color="segmen_singkat",
        size=np.clip(drs["intensitas_kantong_pasien"] * 12, 12, 62),
        hover_name="nama_rs_standar",
        hover_data={
            "kategori_kepemilikan": True,
            "bulan_aktif": True,
            "intensitas_kantong_pasien": ":.2f",
            "rasio_bpjs_%": ":.1f",
            "rasio_tc_%": ":.1f",
            "rasio_prc_%": ":.1f",
            "PC1": False,
            "PC2": False,
        },
        color_discrete_map={
            "S1: Intensitas Klinis Tinggi": "#991b1b",
            "S2: Reguler Berkelanjutan": "#1e3a8a",
            "S3: Dominan BPJS": "#b45309",
            "S4: Permintaan Insidental": "#64748b",
        },
    )
    style_figure(fig_pca, "Peta Sebaran 4 Segmen Klaster (58 RS Surabaya pada Ruang PCA 2D — 72,2% Varians)", height=380)
    fig_pca.update_layout(
        xaxis_title="PC1 (47,9% Varians — Skala Volume & Frekuensi)",
        yaxis_title="PC2 (24,3% Varians — Kanal BPJS vs Intensitas Klinis)",
        legend_title="Segmen Klaster",
    )

    seg_bar = drs.groupby("segmen_singkat", as_index=False)[["rasio_bpjs_%", "rasio_tc_%", "rasio_prc_%"]].mean().round(1)
    seg_melt = seg_bar.melt(id_vars="segmen_singkat", var_name="Indikator", value_name="Persentase")
    seg_melt["Indikator"] = seg_melt["Indikator"].map({
        "rasio_bpjs_%": "Rasio Kanal BPJS (%)",
        "rasio_tc_%": "Rasio Produk TC (%)",
        "rasio_prc_%": "Rasio Produk PRC (%)",
    })
    fig_sb = px.bar(
        seg_melt,
        x="segmen_singkat",
        y="Persentase",
        color="Indikator",
        barmode="group",
        text="Persentase",
        color_discrete_map={
            "Rasio Kanal BPJS (%)": "#b45309",
            "Rasio Produk TC (%)": "#991b1b",
            "Rasio Produk PRC (%)": "#1e3a8a",
        },
    )
    fig_sb.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Proporsi: %{y:.1f}%<extra></extra>",
    )
    style_figure(fig_sb, "Perbandingan Karakteristik Kanal & Produk Antar-Segmen", height=380)
    fig_sb.update_layout(
        xaxis_title="",
        yaxis_title="Rata-rata Proporsi (%)",
        yaxis_range=[0, 114],
        legend=dict(orientation="h", y=-0.22),
    )

    rekomendasi_map = {
        "Segmen 1: Mitra Intensitas Klinis & Trombosit Tinggi": "Prioritas buffer stock Trombosit (TC) harian & peramalan mingguan untuk menekan risiko kedaluwarsa (masa simpan 5 hari).",
        "Segmen 2: Mitra Reguler Berkelanjutan (Core)": "Penjadwalan distribusi rutin terjadwal (milk-run) & menjaga stabilitas stok PRC serta Golongan O/B sebagai tulang punggung volume.",
        "Segmen 3: Mitra Dominan Penjaminan BPJS": "Standardisasi alur verifikasi klaim BPJS & sistem pre-order PRC untuk pasien transfusi rutin (talasemia/hemodialisis).",
        "Segmen 4: Mitra Permintaan Insidental": "Layanan distribusi on-demand sesuai permintaan darurat serta penjajakan kerja sama mobile unit donor darah.",
    }
    vol_seg = ft.merge(drs, on="id_rs").groupby("segmen_klaster", as_index=False)["perm_total"].sum()
    prof = (
        drs.groupby("segmen_klaster", as_index=False)
        .agg(
            jumlah_rs=("nama_rs_standar", "count"),
            rata2_aktif=("bulan_aktif", "mean"),
            rata2_intensitas=("intensitas_kantong_pasien", "mean"),
            rata2_bpjs=("rasio_bpjs_%", "mean"),
            rata2_tc=("rasio_tc_%", "mean"),
        )
        .merge(vol_seg, on="segmen_klaster")
        .rename(columns={"perm_total": "total_permintaan"})
    )
    prof["pangsa_%"] = (prof["total_permintaan"] / prof["total_permintaan"].sum() * 100).round(2)
    prof["rata2_aktif"] = prof["rata2_aktif"].round(2)
    prof["rata2_intensitas"] = prof["rata2_intensitas"].round(2)
    prof["rata2_bpjs"] = prof["rata2_bpjs"].round(1)
    prof["rata2_tc"] = prof["rata2_tc"].round(1)
    prof["total_permintaan_fmt"] = prof["total_permintaan"].map(lambda x: f"{x:,}")
    prof["rekomendasi"] = prof["segmen_klaster"].map(rekomendasi_map)
    prof = prof.sort_values("segmen_klaster")[[
        "segmen_klaster", "jumlah_rs", "total_permintaan_fmt", "pangsa_%",
        "rata2_aktif", "rata2_intensitas", "rata2_bpjs", "rata2_tc", "rekomendasi"
    ]]
    prof.columns = [
        "Segmen Klaster", "Jml RS", "Total Permintaan", "Pangsa (%)",
        "Aktif (Bln)", "Ktg/Pasien", "BPJS (%)", "TC (%)", "Rekomendasi Kebijakan Operasional"
    ]
    return fig_pca, fig_sb, prof


FIG_PCA_STATIC, FIG_SEG_BAR_STATIC, DF_SEG_TABLE_STATIC = build_static_segmentation_components()

# Inisialisasi Aplikasi Dash
app = dash.Dash(
    __name__,
    title="Dashboard BI & Segmentasi RS — UDD PMI Kota Surabaya",
    suppress_callback_exceptions=True,
)

app.layout = html.Div(
    className="app-wrapper",
    children=[
        # 1. Header
        html.Div(
            className="header-card",
            children=[
                html.Div([
                    html.H1("Monitoring Pelayanan, Distribusi Darah & Segmentasi RS Mitra", className="header-title"),
                    html.P(
                        "Unit Donor Darah (UDD) PMI Kota Surabaya  |  Periode Januari – Agustus 2026  |  Arsitektur Star Schema SQLite",
                        className="header-subtitle",
                    ),
                ]),
                html.Div("58 RS Individual Surabaya  •  43.040 Kantong Permintaan", className="header-badge"),
            ],
        ),

        # 2. Panel Filter OLAP (Melengkung + Hover Auto-Open)
        html.Div(
            className="filter-card",
            children=[
                html.Div(
                    className="filter-top-bar",
                    children=[
                        html.Div([
                            html.Span("Filter Dimensi OLAP  ", className="filter-heading"),
                            html.Span(id="filter-status-badge", className="filter-status-pill"),
                        ]),
                        html.Button("Reset Semua Filter", id="btn-reset-filters", n_clicks=0, className="btn-reset"),
                    ],
                ),
                html.Div(
                    className="filter-grid",
                    children=[
                        html.Div([
                            html.Label("Triwulan", className="filter-label"),
                            dcc.Dropdown(id="f-triwulan", options=OPT_TRIWULAN, value=[], multi=True, placeholder="Semua Triwulan (TR 1–3)"),
                        ]),
                        html.Div([
                            html.Label("Bulan", className="filter-label"),
                            dcc.Dropdown(id="f-bulan", options=OPT_BULAN, value=[], multi=True, placeholder="Semua Bulan (Jan–Agu)"),
                        ]),
                        html.Div([
                            html.Label("Kepemilikan RS", className="filter-label"),
                            dcc.Dropdown(id="f-kepemilikan", options=OPT_KEPEMILIKAN, value=[], multi=True, placeholder="Pemerintah & Swasta"),
                        ]),
                        html.Div([
                            html.Label("Kanal Layanan", className="filter-label"),
                            dcc.Dropdown(id="f-kanal", options=OPT_KANAL, value=[], multi=True, placeholder="Reguler, BPJS, BPJS RJ"),
                        ]),
                        html.Div([
                            html.Label("Segmen Klaster RS", className="filter-label"),
                            dcc.Dropdown(id="f-segmen", options=OPT_SEGMEN, value=[], multi=True, placeholder="Semua 4 Segmen RS"),
                        ]),
                    ],
                ),
            ],
        ),

        # 3. 5 Kartu KPI Dinamis
        html.Div(id="kpi-cards-container", className="kpi-grid"),

        # 4. Kontainer 4 Tab Analisis
        html.Div(
            className="custom-tabs-container",
            children=[
                dcc.Tabs(
                    id="main-tabs",
                    value="tab-1",
                    className="custom-tabs",
                    children=[
                        dcc.Tab(label="1. Tren Pelayanan & Pareto Mitra", value="tab-1", className="custom-tab", selected_className="custom-tab--selected"),
                        dcc.Tab(label="2. Produk, Poli Klinis & Matriks OLAP", value="tab-2", className="custom-tab", selected_className="custom-tab--selected"),
                        dcc.Tab(label="3. Profil Drill-Down per RS & Direktori", value="tab-3", className="custom-tab", selected_className="custom-tab--selected"),
                        dcc.Tab(label="4. Segmentasi Klaster RS & Strategi", value="tab-4", className="custom-tab", selected_className="custom-tab--selected"),
                    ],
                ),
                html.Div(id="tab-content-area", className="tab-body"),
            ],
        ),
    ],
)


# Callback 1: Reset Filter sekali klik
@app.callback(
    Output("f-triwulan", "value"),
    Output("f-bulan", "value"),
    Output("f-kepemilikan", "value"),
    Output("f-kanal", "value"),
    Output("f-segmen", "value"),
    Input("btn-reset-filters", "n_clicks"),
    prevent_initial_call=True,
)
def reset_all_filters(_):
    return [], [], [], [], []


def filter_star_schema(v_triwulan, v_bulan, v_kepemilikan, v_kanal, v_segmen):
    sel_tw = v_triwulan if v_triwulan else OPT_TRIWULAN
    sel_bln = v_bulan if v_bulan else OPT_BULAN
    sel_kep = v_kepemilikan if v_kepemilikan else OPT_KEPEMILIKAN
    sel_knl = v_kanal if v_kanal else OPT_KANAL
    sel_seg = v_segmen if v_segmen else OPT_SEGMEN

    vw = dw[dw["triwulan"].isin(sel_tw) & dw["nama_bulan"].isin(sel_bln)]["id_waktu"]
    vrs_df = drs[drs["kategori_kepemilikan"].isin(sel_kep) & drs["segmen_singkat"].isin(sel_seg)]
    vrs = vrs_df["id_rs"]
    vk = dk[dk["kategori_layanan"].isin(sel_knl)]["id_kanal"]

    def _slice(df_in):
        return df_in[df_in["id_waktu"].isin(vw) & df_in["id_rs"].isin(vrs) & df_in["id_kanal"].isin(vk)]

    return _slice(ft), _slice(fk), _slice(fg), _slice(fb), vrs_df


# Callback 2: Update Kartu KPI & Badge Status Filter
@app.callback(
    Output("kpi-cards-container", "children"),
    Output("filter-status-badge", "children"),
    Input("f-triwulan", "value"),
    Input("f-bulan", "value"),
    Input("f-kepemilikan", "value"),
    Input("f-kanal", "value"),
    Input("f-segmen", "value"),
)
def update_kpis(v_tw, v_bln, v_kep, v_knl, v_seg):
    ft_f, fk_f, fg_f, fb_f, _ = filter_star_schema(v_tw, v_bln, v_kep, v_knl, v_seg)

    tot_pasien = int(ft_f["jml_pasien"].sum())
    tot_perm = int(ft_f["perm_total"].sum())
    tot_pemb = int(ft_f["pemb_total"].sum())
    selisih = tot_pemb - tot_perm
    rasio_pem = (tot_pemb / tot_perm * 100) if tot_perm > 0 else 0.0
    intensitas = (tot_perm / tot_pasien) if tot_pasien > 0 else 0.0
    aktif_rs = int(ft_f[ft_f["perm_total"] > 0]["id_rs"].nunique())

    komp_agg = (
        fk_f.merge(dkomp, on="id_komponen")
        .groupby("kode_komponen", as_index=False)["qty_permintaan"]
        .sum()
        .sort_values("qty_permintaan", ascending=False)
    )
    if len(komp_agg) > 0 and komp_agg["qty_permintaan"].sum() > 0:
        top_prod = f"{komp_agg.iloc[0]['kode_komponen']} ({int(komp_agg.iloc[0]['qty_permintaan']):,})"
        top_prod_sub = f"{komp_agg.iloc[0]['qty_permintaan'] / tot_perm * 100:.1f}% dari total permintaan"
    else:
        top_prod, top_prod_sub = "-", "Tidak ada permintaan"

    poli_agg = (
        fb_f.merge(dbag, on="id_bagian")
        .groupby("nama_bagian", as_index=False)["qty_pemberian"]
        .sum()
        .sort_values("qty_pemberian", ascending=False)
    )
    goldar_agg = (
        fg_f.merge(dgd, on="id_goldar")
        .groupby("kode_goldar", as_index=False)["qty_permintaan"]
        .sum()
        .sort_values("qty_permintaan", ascending=False)
    )
    if len(poli_agg) > 0 and poli_agg["qty_pemberian"].sum() > 0:
        poli_lbl = poli_agg.iloc[0]["nama_bagian"].replace("Penyakit Dalam (Interna)", "Interna")
        top_poli = f"{poli_lbl} ({int(poli_agg.iloc[0]['qty_pemberian']):,})"
        top_gd = f"Gol. Darah {goldar_agg.iloc[0]['kode_goldar']} ({int(goldar_agg.iloc[0]['qty_permintaan']):,} ktg)"
    else:
        top_poli, top_gd = "-", "-"

    cards = [
        html.Div(className="kpi-card", children=[
            html.Div("Total Pasien Transfusi", className="kpi-title"),
            html.Div(f"{tot_pasien:,}", className="kpi-value"),
            html.Div(f"Rata-rata {intensitas:.2f} kantong / pasien", className="kpi-sub"),
        ]),
        html.Div(className="kpi-card", children=[
            html.Div("Total Permintaan Darah", className="kpi-title"),
            html.Div(f"{tot_perm:,}", className="kpi-value", style={"color": "#1e3a8a"}),
            html.Div(f"Dari {aktif_rs} RS aktif bertransaksi", className="kpi-sub"),
        ]),
        html.Div(className="kpi-card", children=[
            html.Div("Total Pemberian & Pemenuhan", className="kpi-title"),
            html.Div(f"{tot_pemb:,}", className="kpi-value", style={"color": "#0f766e"}),
            html.Div(f"Pemenuhan {rasio_pem:.2f}% (selisih {selisih:+,})", className="kpi-sub"),
        ]),
        html.Div(className="kpi-card", children=[
            html.Div("Produk / Komponen Terbanyak", className="kpi-title"),
            html.Div(top_prod, className="kpi-value", style={"color": "#991b1b"}),
            html.Div(top_prod_sub, className="kpi-sub"),
        ]),
        html.Div(className="kpi-card", children=[
            html.Div("Poli Klinis & Gol. Darah Utama", className="kpi-title"),
            html.Div(top_poli, className="kpi-value", style={"color": "#b45309", "fontSize": "18.5px"}),
            html.Div(top_gd, className="kpi-sub"),
        ]),
    ]

    status_txt = f"Menampilkan {aktif_rs} RS Aktif ({len(ft_f):,} baris transaksi)"
    return cards, status_txt


# Callback 3: Render Konten Tab Aktif
@app.callback(
    Output("tab-content-area", "children"),
    Input("main-tabs", "value"),
    Input("f-triwulan", "value"),
    Input("f-bulan", "value"),
    Input("f-kepemilikan", "value"),
    Input("f-kanal", "value"),
    Input("f-segmen", "value"),
)
def render_tab_content(active_tab, v_tw, v_bln, v_kep, v_knl, v_seg):
    ft_f, fk_f, fg_f, fb_f, vrs_df = filter_star_schema(v_tw, v_bln, v_kep, v_knl, v_seg)

    # --- TAB 1: TREN PELAYANAN & PARETO MITRA ---
    if active_tab == "tab-1":
        if len(ft_f) == 0 or ft_f["perm_total"].sum() == 0:
            return html.Div([
                html.Div(className="chart-box", children=[dcc.Graph(figure=empty_figure("Tren Bulanan & Pareto Mitra"))])
            ])

        tren = (
            ft_f.merge(dw, on="id_waktu")
            .groupby(["id_waktu", "nama_bulan"], as_index=False)[["jml_pasien", "perm_total", "pemb_total"]]
            .sum()
            .sort_values("id_waktu")
        )
        fig_tren = go.Figure()
        fig_tren.add_trace(go.Bar(
            x=tren["nama_bulan"], y=tren["perm_total"], name="Permintaan",
            marker_color="#1e3a8a", text=tren["perm_total"], texttemplate="%{text:,}", textposition="outside",
            hovertemplate="<b>%{x}</b><br>Permintaan: %{y:,} kantong<extra></extra>",
        ))
        fig_tren.add_trace(go.Scatter(
            x=tren["nama_bulan"], y=tren["pemb_total"], name="Pemberian",
            mode="lines+markers", line=dict(color="#991b1b", width=2.5),
            hovertemplate="<b>%{x}</b><br>Pemberian: %{y:,} kantong<extra></extra>",
        ))
        fig_tren.add_trace(go.Scatter(
            x=tren["nama_bulan"], y=tren["jml_pasien"], name="Pasien",
            mode="lines+markers", line=dict(color="#0f766e", width=2, dash="dot"),
            hovertemplate="<b>%{x}</b><br>Pasien: %{y:,} orang<extra></extra>",
        ))
        style_figure(fig_tren, "Tren Bulanan Permintaan, Pemberian & Jumlah Pasien", height=350)
        fig_tren.update_layout(
            legend=dict(orientation="h", y=-0.22),
            yaxis_range=[0, max(tren["perm_total"].max() * 1.22, 10)],
        )

        kanal_df = ft_f.merge(dk, on="id_kanal").groupby("kategori_layanan", as_index=False)["perm_total"].sum()
        fig_kanal = px.pie(
            kanal_df, names="kategori_layanan", values="perm_total", hole=0.5,
            color="kategori_layanan",
            color_discrete_map={"Reguler": "#1e3a8a", "BPJS": "#b45309", "BPJS RJ": "#0f766e"},
        )
        fig_kanal.update_traces(
            textinfo="label+percent",
            textposition="outside",
            hovertemplate="<b>%{label}</b><br>Jumlah: %{value:,} kantong (%{percent})<extra></extra>",
        )
        style_figure(fig_kanal, "Proporsi Permintaan per Kanal Layanan", height=350)
        fig_kanal.update_layout(showlegend=False)

        rs_pareto = (
            ft_f.merge(drs, on="id_rs")
            .groupby("nama_rs_standar", as_index=False)["perm_total"]
            .sum()
            .sort_values("perm_total", ascending=False)
        )
        rs_pareto = rs_pareto[rs_pareto["perm_total"] > 0].reset_index(drop=True)
        rs_pareto["cum_pct"] = (rs_pareto["perm_total"].cumsum() / rs_pareto["perm_total"].sum() * 100).round(1)
        top15 = rs_pareto.head(15)

        fig_pareto = go.Figure()
        fig_pareto.add_trace(go.Bar(
            x=top15["nama_rs_standar"], y=top15["perm_total"], name="Permintaan (Kantong)",
            marker_color="#991b1b", text=top15["perm_total"], texttemplate="%{text:,}", textposition="outside",
            hovertemplate="<b>%{x}</b><br>Jumlah: %{y:,} kantong<extra></extra>",
        ))
        fig_pareto.add_trace(go.Scatter(
            x=top15["nama_rs_standar"], y=top15["cum_pct"], name="Kumulatif (%)",
            yaxis="y2", mode="lines+markers+text", text=top15["cum_pct"].astype(str) + "%",
            textposition="top center", line=dict(color="#1e3a8a", width=2.2),
            hovertemplate="<b>%{x}</b><br>Kumulatif: %{y:.1f}%<extra></extra>",
        ))
        fig_pareto.add_hline(y=80, yref="y2", line_dash="dash", line_color="#0f766e", annotation_text="Batas 80% Pareto")
        style_figure(fig_pareto, "Kurva Pareto Top 15 Rumah Sakit Mitra Surabaya (Volume & Kumulatif %)", height=390)
        fig_pareto.update_layout(
            xaxis_tickangle=-26,
            yaxis=dict(title="Permintaan (Kantong)", range=[0, max(top15["perm_total"].max() * 1.24, 10)]),
            yaxis2=dict(title="Kumulatif (%)", overlaying="y", side="right", range=[0, 115], showgrid=False),
            legend=dict(orientation="h", y=1.12, x=0.72),
        )

        return html.Div([
            html.Div(className="row-2col-60-40", children=[
                html.Div(className="chart-box", children=[dcc.Graph(figure=fig_tren)]),
                html.Div(className="chart-box", children=[dcc.Graph(figure=fig_kanal)]),
            ]),
            html.Div(className="chart-box", children=[dcc.Graph(figure=fig_pareto)]),
        ])

    # --- TAB 2: PRODUK, POLI KLINIS & MATRIKS OLAP ---
    if active_tab == "tab-2":
        if len(ft_f) == 0 or ft_f["perm_total"].sum() == 0:
            return html.Div([
                html.Div(className="chart-box", children=[dcc.Graph(figure=empty_figure("Produk, Poli & Matriks OLAP"))])
            ])

        komp_agg = (
            fk_f.merge(dkomp, on="id_komponen")
            .groupby("kode_komponen", as_index=False)["qty_permintaan"]
            .sum()
            .sort_values("qty_permintaan", ascending=True)
        )
        fig_komp = px.bar(
            komp_agg, x="qty_permintaan", y="kode_komponen", orientation="h",
            text="qty_permintaan", color_discrete_sequence=["#991b1b"]
        )
        fig_komp.update_traces(
            texttemplate="%{text:,}",
            textposition="outside",
            hovertemplate="<b>%{y}</b>: %{x:,} kantong<extra></extra>",
        )
        style_figure(fig_komp, "Permintaan per Produk / Komponen Darah (15 Jenis)", height=400)
        fig_komp.update_layout(xaxis_title="Kantong", yaxis_title="", xaxis_range=[0, max(komp_agg["qty_permintaan"].max() * 1.22, 10)])

        goldar_agg = (
            fg_f.merge(dgd, on="id_goldar")
            .groupby(["id_goldar", "kode_goldar"], as_index=False)[["qty_permintaan", "qty_pemberian"]]
            .sum()
            .sort_values("qty_permintaan", ascending=False)
        )
        fig_gd = go.Figure()
        fig_gd.add_trace(go.Bar(
            x=goldar_agg["kode_goldar"], y=goldar_agg["qty_permintaan"], name="Permintaan",
            marker_color="#1e3a8a", text=goldar_agg["qty_permintaan"], texttemplate="%{text:,}", textposition="outside",
            hovertemplate="<b>Gol. %{x}</b><br>Permintaan: %{y:,} kantong<extra></extra>",
        ))
        fig_gd.add_trace(go.Bar(
            x=goldar_agg["kode_goldar"], y=goldar_agg["qty_pemberian"], name="Pemberian",
            marker_color="#0f766e",
            hovertemplate="<b>Gol. %{x}</b><br>Pemberian: %{y:,} kantong<extra></extra>",
        ))
        style_figure(fig_gd, "Permintaan vs Pemberian per Golongan Darah", height=400)
        fig_gd.update_layout(
            barmode="group", xaxis_title="Golongan Darah", yaxis_title="Kantong",
            yaxis_range=[0, max(goldar_agg["qty_permintaan"].max() * 1.22, 10)],
            legend=dict(orientation="h", y=-0.18),
        )

        poli_agg = (
            fb_f.merge(dbag, on="id_bagian")
            .groupby("nama_bagian", as_index=False)["qty_pemberian"]
            .sum()
            .sort_values("qty_pemberian", ascending=True)
        )
        fig_poli = px.bar(
            poli_agg, x="qty_pemberian", y="nama_bagian", orientation="h",
            text="qty_pemberian", color_discrete_sequence=["#b45309"]
        )
        fig_poli.update_traces(
            texttemplate="%{text:,}",
            textposition="outside",
            hovertemplate="<b>%{y}</b>: %{x:,} kantong<extra></extra>",
        )
        style_figure(fig_poli, "Distribusi Pemberian per Bagian Klinis / Poli", height=350)
        fig_poli.update_layout(xaxis_title="Kantong", yaxis_title="", xaxis_range=[0, max(poli_agg["qty_pemberian"].max() * 1.24, 10)])

        # Korelasi Spearman Komposisional (Proporsi % dalam RS — bebas confounding ukuran RS & tanpa .fillna(0))
        rs_corr = ft_f.groupby("id_rs")[
            ["pemb_total", "pemb_total_bagian",
             "pemb_bag_interna", "pemb_bag_bedah", "pemb_bag_anak", "pemb_bag_kandungan",
             "pemb_prc", "pemb_tc", "pemb_ffp", "pemb_wb", "pemb_ped"]
        ].sum()
        rs_corr = rs_corr[(rs_corr["pemb_total"] > 0) & (rs_corr["pemb_total_bagian"] > 0)].copy()

        if len(rs_corr) >= 5:
            for p_c in ["pemb_bag_interna", "pemb_bag_bedah", "pemb_bag_anak", "pemb_bag_kandungan"]:
                rs_corr[p_c + "_pct"] = rs_corr[p_c] / rs_corr["pemb_total_bagian"] * 100.0
            for pr_c in ["pemb_prc", "pemb_tc", "pemb_ffp", "pemb_wb", "pemb_ped"]:
                rs_corr[pr_c + "_pct"] = rs_corr[pr_c] / rs_corr["pemb_total"] * 100.0

            cmat = (
                rs_corr.corr(method="spearman")
                .loc[["pemb_bag_interna_pct", "pemb_bag_bedah_pct", "pemb_bag_anak_pct", "pemb_bag_kandungan_pct"],
                     ["pemb_prc_pct", "pemb_tc_pct", "pemb_ffp_pct", "pemb_wb_pct", "pemb_ped_pct"]]
                .round(2)
            )
            cmat.index = ["Interna (%)", "Bedah (%)", "Anak (%)", "Kandungan (%)"]
            cmat.columns = ["PRC (%)", "TC (%)", "FFP (%)", "WB (%)", "PED (%)"]
            fig_hm = px.imshow(
                cmat, text_auto=True, color_continuous_scale="RdBu_r",
                color_continuous_midpoint=0, zmin=-0.6, zmax=0.8, aspect="auto"
            )
            fig_hm.update_traces(hovertemplate="Poli: <b>%{y}</b> | Produk: <b>%{x}</b><br>Korelasi Proporsi ρ: %{z:.2f}<extra></extra>")
            style_figure(fig_hm, "Korelasi Spearman Komposisional Level RS (Proporsi % dalam RS)", height=350)
        else:
            fig_hm = empty_figure("Korelasi Spearman Komposisional", "Butuh minimal 5 RS aktif pada filter.", height=350)

        # OLAP Pivot Cube: Komponen Darah x Bulan
        cube_raw = fk_f.merge(dkomp, on="id_komponen").merge(dw, on="id_waktu")
        cube_piv = cube_raw.pivot_table(index="kode_komponen", columns="bulan_kode", values="qty_permintaan", aggfunc="sum", fill_value=0)
        ordered_months = [m for m in ["JAN", "FEB", "MAR", "APRIL", "MEI", "JUNI", "JULI", "AGUSTUS"] if m in cube_piv.columns]
        cube_piv = cube_piv[ordered_months]
        cube_piv["TOTAL"] = cube_piv.sum(axis=1)
        cube_piv = cube_piv[cube_piv["TOTAL"] > 0].sort_values("TOTAL", ascending=False).reset_index()
        cube_piv = cube_piv.rename(columns={"kode_komponen": "Komponen"})

        # Tabel Audit Selisih Pemenuhan
        gap_sub = ft_f[ft_f["selisih_perm_pemb"] != 0].merge(dw, on="id_waktu").merge(drs, on="id_rs").merge(dk, on="id_kanal")
        if len(gap_sub) > 0:
            audit_df = gap_sub[["bulan_kode", "nama_rs_standar", "kategori_layanan", "perm_total", "pemb_total", "selisih_perm_pemb"]].copy()
            audit_df.columns = ["Bulan", "Nama Rumah Sakit", "Kanal", "Permintaan", "Pemberian", "Selisih (Ktg)"]
        else:
            audit_df = pd.DataFrame([{"Status Audit": "Pemenuhan 100,00% — Tidak terdapat selisih permintaan vs pemberian pada filter aktif."}])

        return html.Div([
            html.Div(className="row-2col-50-50", children=[
                html.Div(className="chart-box", children=[dcc.Graph(figure=fig_komp)]),
                html.Div(className="chart-box", children=[dcc.Graph(figure=fig_gd)]),
            ]),
            html.Div(className="row-2col-50-50", children=[
                html.Div(className="chart-box", children=[dcc.Graph(figure=fig_poli)]),
                html.Div(className="chart-box", children=[dcc.Graph(figure=fig_hm)]),
            ]),
            html.Div(className="row-2col-60-40", children=[
                html.Div(className="chart-box", children=[
                    html.Div("Matriks OLAP Pivot Cube: Permintaan Komponen Darah × Bulan", className="section-heading"),
                    dash_table.DataTable(
                        data=cube_piv.to_dict("records"),
                        columns=[{"name": c, "id": c} for c in cube_piv.columns],
                        style_header=TABLE_HEADER_STYLE,
                        style_cell=TABLE_CELL_STYLE,
                        style_table={"overflowX": "auto"},
                    ),
                ]),
                html.Div(className="chart-box", children=[
                    html.Div("Audit Selisih Permintaan vs Pemberian", className="section-heading"),
                    dash_table.DataTable(
                        data=audit_df.to_dict("records"),
                        columns=[{"name": c, "id": c} for c in audit_df.columns],
                        style_header=TABLE_HEADER_STYLE,
                        style_cell=TABLE_CELL_STYLE,
                        style_table={"overflowX": "auto"},
                    ),
                ]),
            ]),
        ])

    # --- TAB 3: PROFIL DRILL-DOWN PER RS & DIREKTORI MITRA ---
    if active_tab == "tab-3":
        avail_rs = sorted(vrs_df["nama_rs_standar"].unique().tolist())
        if len(avail_rs) == 0 or len(ft_f) == 0:
            return html.Div([
                html.Div(className="chart-box", children=[dcc.Graph(figure=empty_figure("Profil Drill-Down RS"))])
            ])

        default_rs = "RSPAL dr. Ramelan" if "RSPAL dr. Ramelan" in avail_rs else avail_rs[0]

        rs_sum = (
            ft_f.merge(drs, on="id_rs")
            .groupby(["id_rs", "nama_rs_standar", "kategori_kepemilikan", "segmen_singkat"], as_index=False)[
                ["jml_pasien", "perm_total", "pemb_total"]
            ]
            .sum()
            .sort_values("perm_total", ascending=False)
        )
        tk = (
            fk_f.merge(dkomp, on="id_komponen")
            .groupby(["id_rs", "kode_komponen"], as_index=False)["qty_permintaan"]
            .sum()
            .sort_values("qty_permintaan", ascending=False)
            .drop_duplicates("id_rs")
        )
        tk["produk_utama"] = np.where(tk["qty_permintaan"] > 0, tk["kode_komponen"] + " (" + tk["qty_permintaan"].astype(str) + ")", "-")

        tg = (
            fg_f.merge(dgd, on="id_goldar")
            .groupby(["id_rs", "kode_goldar"], as_index=False)["qty_permintaan"]
            .sum()
            .sort_values("qty_permintaan", ascending=False)
            .drop_duplicates("id_rs")
        )
        tg["goldar_utama"] = np.where(tg["qty_permintaan"] > 0, "Gol. " + tg["kode_goldar"] + " (" + tg["qty_permintaan"].astype(str) + ")", "-")

        tp = (
            fb_f.merge(dbag, on="id_bagian")
            .groupby(["id_rs", "nama_bagian"], as_index=False)["qty_pemberian"]
            .sum()
            .sort_values("qty_pemberian", ascending=False)
            .drop_duplicates("id_rs")
        )
        tp["poli_utama"] = np.where(
            tp["qty_pemberian"] > 0,
            tp["nama_bagian"].str.replace("Penyakit Dalam (Interna)", "Interna", regex=False) + " (" + tp["qty_pemberian"].astype(str) + ")",
            "-",
        )

        tbl_rs = (
            rs_sum.merge(tk[["id_rs", "produk_utama"]], on="id_rs", how="left")
            .merge(tg[["id_rs", "goldar_utama"]], on="id_rs", how="left")
            .merge(tp[["id_rs", "poli_utama"]], on="id_rs", how="left")
            .fillna("-")
            .drop(columns=["id_rs"])
        )
        tbl_rs.columns = [
            "Nama Rumah Sakit", "Kepemilikan", "Segmen Klaster",
            "Pasien", "Permintaan", "Pemberian", "Produk Utama", "Gol. Darah Utama", "Poli Utama"
        ]

        return html.Div([
            html.Div(
                style={"display": "flex", "alignItems": "center", "gap": "12px", "flexWrap": "wrap"},
                children=[
                    html.Label("Pilih Rumah Sakit untuk Drill-Down:", style={"fontWeight": "700", "fontSize": "13px"}),
                    dcc.Dropdown(
                        id="dd-rs-drilldown",
                        options=avail_rs,
                        value=default_rs,
                        clearable=False,
                        style={"width": "380px"},
                    ),
                ],
            ),
            html.Div(id="rs-drilldown-banner"),
            html.Div(className="row-3col", children=[
                html.Div(className="chart-box", children=[dcc.Graph(id="fig-rs-tren")]),
                html.Div(className="chart-box", children=[dcc.Graph(id="fig-rs-prod")]),
                html.Div(className="chart-box", children=[dcc.Graph(id="fig-rs-poli")]),
            ]),
            html.Div(className="chart-box", children=[
                html.Div("Direktori Rekapitulasi Rumah Sakit Mitra (Sesuai Filter Aktif)", className="section-heading"),
                dash_table.DataTable(
                    data=tbl_rs.to_dict("records"),
                    columns=[{"name": c, "id": c} for c in tbl_rs.columns],
                    page_size=12,
                    sort_action="native",
                    filter_action="native",
                    style_header=TABLE_HEADER_STYLE,
                    style_cell=TABLE_CELL_STYLE,
                    style_table={"overflowX": "auto"},
                ),
            ]),
        ])

    # --- TAB 4: SEGMENTASI KLASTER RS & STRATEGI LAYANAN ---
    return html.Div([
        html.Div(className="row-2col-60-40", children=[
            html.Div(className="chart-box", children=[dcc.Graph(figure=FIG_PCA_STATIC)]),
            html.Div(className="chart-box", children=[dcc.Graph(figure=FIG_SEG_BAR_STATIC)]),
        ]),
        html.Div(className="chart-box", children=[
            html.Div("Profil 4 Segmen RS Mitra Surabaya & Rekomendasi Kebijakan Operasional UDD PMI", className="section-heading"),
            dash_table.DataTable(
                data=DF_SEG_TABLE_STATIC.to_dict("records"),
                columns=[{"name": c, "id": c} for c in DF_SEG_TABLE_STATIC.columns],
                style_header=TABLE_HEADER_STYLE,
                style_cell=TABLE_CELL_STYLE,
                style_table={"overflowX": "auto"},
            ),
        ]),
    ])


# Callback 4: Drill-Down Spesifik per Rumah Sakit (Hover ringkas: Bulan & Jumlah)
@app.callback(
    Output("rs-drilldown-banner", "children"),
    Output("fig-rs-tren", "figure"),
    Output("fig-rs-prod", "figure"),
    Output("fig-rs-poli", "figure"),
    Input("dd-rs-drilldown", "value"),
    Input("f-triwulan", "value"),
    Input("f-bulan", "value"),
    Input("f-kanal", "value"),
)
def update_rs_drilldown(selected_rs, v_tw, v_bln, v_knl):
    if not selected_rs or selected_rs not in drs["nama_rs_standar"].values:
        empty_b = html.Div("Silakan pilih rumah sakit.", className="rs-banner")
        ef = empty_figure("Detail RS", height=300)
        return empty_b, ef, ef, ef

    rs_info = drs[drs["nama_rs_standar"] == selected_rs].iloc[0]
    rs_id = int(rs_info["id_rs"])

    sel_tw = v_tw if v_tw else OPT_TRIWULAN
    sel_bln = v_bln if v_bln else OPT_BULAN
    sel_knl = v_knl if v_knl else OPT_KANAL
    vw = dw[dw["triwulan"].isin(sel_tw) & dw["nama_bulan"].isin(sel_bln)]["id_waktu"]
    vk = dk[dk["kategori_layanan"].isin(sel_knl)]["id_kanal"]

    ft_r = ft[(ft["id_rs"] == rs_id) & (ft["id_waktu"].isin(vw)) & (ft["id_kanal"].isin(vk))]
    fk_r = (
        fk[(fk["id_rs"] == rs_id) & (fk["id_waktu"].isin(vw)) & (fk["id_kanal"].isin(vk))]
        .merge(dkomp, on="id_komponen")
        .groupby("kode_komponen", as_index=False)["qty_permintaan"]
        .sum()
        .sort_values("qty_permintaan", ascending=False)
    )
    fg_r = (
        fg[(fg["id_rs"] == rs_id) & (fg["id_waktu"].isin(vw)) & (fg["id_kanal"].isin(vk))]
        .merge(dgd, on="id_goldar")
        .groupby("kode_goldar", as_index=False)["qty_permintaan"]
        .sum()
        .sort_values("qty_permintaan", ascending=False)
    )
    fb_r = (
        fb[(fb["id_rs"] == rs_id) & (fb["id_waktu"].isin(vw)) & (fb["id_kanal"].isin(vk))]
        .merge(dbag, on="id_bagian")
        .groupby("nama_bagian", as_index=False)["qty_pemberian"]
        .sum()
        .sort_values("qty_pemberian", ascending=False)
    )

    tot_p = int(ft_r["perm_total"].sum())
    tot_psn = int(ft_r["jml_pasien"].sum())

    if tot_p > 0:
        top_k = f"{fk_r.iloc[0]['kode_komponen']} ({int(fk_r.iloc[0]['qty_permintaan']):,})"
        top_g = f"Gol. {fg_r.iloc[0]['kode_goldar']} ({int(fg_r.iloc[0]['qty_permintaan']):,})"
        poli_nm = fb_r.iloc[0]["nama_bagian"].replace("Penyakit Dalam (Interna)", "Interna")
        top_b = f"{poli_nm} ({int(fb_r.iloc[0]['qty_pemberian']):,} ktg)"
    else:
        top_k, top_g, top_b = "-", "-", "-"

    banner = html.Div(
        className="rs-banner",
        children=[
            html.Div([
                html.Div("Klasifikasi & Segmen Klaster", className="rs-banner-label"),
                html.Div(f"RS {rs_info['kategori_kepemilikan']}  |  {rs_info['segmen_singkat']}", className="rs-banner-val"),
            ]),
            html.Div([
                html.Div("Permintaan & Pasien (Filter Aktif)", className="rs-banner-label"),
                html.Div(f"{tot_p:,} kantong ({tot_psn:,} pasien)", className="rs-banner-val", style={"color": "#1e3a8a"}),
            ]),
            html.Div([
                html.Div("Produk & Gol. Darah Utama", className="rs-banner-label"),
                html.Div(f"{top_k}  |  {top_g}", className="rs-banner-val", style={"color": "#991b1b"}),
            ]),
            html.Div([
                html.Div("Poli Klinis Terbanyak", className="rs-banner-label"),
                html.Div(top_b, className="rs-banner-val", style={"color": "#b45309"}),
            ]),
        ],
    )

    if tot_p == 0:
        ef = empty_figure(f"Tidak ada transaksi — {selected_rs}", height=300)
        return banner, ef, ef, ef

    tren_r = (
        ft_r.merge(dw, on="id_waktu")
        .groupby(["id_waktu", "nama_bulan"], as_index=False)["perm_total"]
        .sum()
        .sort_values("id_waktu")
    )
    fig_rt = px.bar(tren_r, x="nama_bulan", y="perm_total", text="perm_total", color_discrete_sequence=["#1e3a8a"])
    fig_rt.update_traces(
        texttemplate="%{text:,}",
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Jumlah: %{y:,} kantong<extra></extra>",
    )
    style_figure(fig_rt, f"Tren Bulanan — {selected_rs}", height=300)
    fig_rt.update_layout(xaxis_title="", yaxis_title="Kantong", yaxis_range=[0, max(tren_r["perm_total"].max() * 1.25, 5)])

    fk_pos = fk_r[fk_r["qty_permintaan"] > 0].sort_values("qty_permintaan", ascending=True)
    fig_rp = px.bar(fk_pos, x="qty_permintaan", y="kode_komponen", orientation="h", text="qty_permintaan", color_discrete_sequence=["#991b1b"])
    fig_rp.update_traces(
        texttemplate="%{text:,}",
        textposition="outside",
        hovertemplate="<b>%{y}</b>: %{x:,} kantong<extra></extra>",
    )
    style_figure(fig_rp, "Rincian Produk Darah Diminta", height=300)
    fig_rp.update_layout(xaxis_title="Kantong", yaxis_title="", xaxis_range=[0, max(fk_pos["qty_permintaan"].max() * 1.26, 5)])

    fb_pos = fb_r.sort_values("qty_pemberian", ascending=True).copy()
    fb_pos["label_poli"] = fb_pos["nama_bagian"].str.replace("Penyakit Dalam (Interna)", "Interna", regex=False)
    fig_rpol = px.bar(fb_pos, x="qty_pemberian", y="label_poli", orientation="h", text="qty_pemberian", color_discrete_sequence=["#b45309"])
    fig_rpol.update_traces(
        texttemplate="%{text:,}",
        textposition="outside",
        hovertemplate="<b>%{y}</b>: %{x:,} kantong<extra></extra>",
    )
    style_figure(fig_rpol, "Distribusi Pemberian per Poli Klinis", height=300)
    fig_rpol.update_layout(xaxis_title="Kantong", yaxis_title="", xaxis_range=[0, max(fb_pos["qty_pemberian"].max() * 1.26, 5)])

    return banner, fig_rt, fig_rp, fig_rpol


if __name__ == "__main__":
    app.run(port=8050, debug=False)