# Contexto do Projeto: Analise_Hr — Estilos CSS & Scripts JS
- **Gerado em:** 11/12/2026 10:21
- **Total de arquivos:** 11 (.css: 11)

## Estrutura de Diretórios
```text
Analise_Hr/
├── app/
    ├── views/
        ├── css/
            └── analise_he.css
            └── convite.css
            └── dashboard_powerbi.css
            └── gestao_perfis.css
            └── historico_ocorrencias.css
            └── integracao_senior.css
            └── mapa_assistencial.css
            └── programacao_assistencial.css
            └── responsive_ui.css
            └── solicitacoes_he.css
            └── visao_global.css
```

---

## Código-Fonte Completo

### Arquivo: `app/views/css/analise_he.css`
```css
:root {
    --bg-body: #f1f5f9;
    --bg-surface: #ffffff;
    --bg-subtle: #f8fafc;
    --border-color: #e2e8f0;
    --border-strong: #cbd5e1;
    --funfarme-blue: #1e3a8a;
    --funfarme-blue-dark: #172554;
    --funfarme-blue-mid: #1d4ed8;
    --primary-accent: #0284c7;
    --success: #059669;
    --success-bright: #10b981;
    --warning: #d97706;
    --danger: #dc2626;
    --text-main: #0f172a;
    --text-secondary: #334155;
    --text-muted: #64748b;
    --sidebar-width: 268px;
    --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
    --shadow-sm: 0 4px 16px -4px rgba(15, 23, 42, 0.06);
    --shadow-md: 0 12px 28px -10px rgba(15, 23, 42, 0.12);
    --shadow-lg: 0 22px 48px -12px rgba(15, 23, 42, 0.24);
    --focus-ring: 0 0 0 3px rgba(29, 78, 216, 0.16);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

body {
    background-color: var(--bg-body);
    background-image:
        radial-gradient(circle at 8% 12%, rgba(30, 58, 138, 0.06), transparent 36%),
        radial-gradient(circle at 92% 88%, rgba(2, 132, 199, 0.06), transparent 40%);
    color: var(--text-main);
    min-height: 100vh;
    display: flex;
    line-height: 1.45;
}

.is-hidden {
    display: none !important;
}

.sidebar {
    width: var(--sidebar-width);
    height: 100vh;
    height: 100dvh;
    max-height: 100dvh;
    overflow: hidden;
    position: fixed;
    top: 0;
    left: 0;
    z-index: 60;
    background: linear-gradient(175deg, #1e3a8a 0%, #172554 100%);
    border-right: 1px solid rgba(255, 255, 255, 0.14);
    box-shadow: 6px 0 28px rgba(15, 23, 42, 0.18);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20px 16px 16px 16px;
    transition: transform 0.25s cubic-bezier(0.4, 0, 0.2, 1);
}

.sidebar-top {
    display: flex;
    flex-direction: column;
    gap: 18px;
    flex: 1 1 auto;
    min-height: 0;
    overflow-y: auto;
    overflow-x: hidden;
    padding-right: 4px;
    scrollbar-width: thin;
    scrollbar-color: rgba(255, 255, 255, 0.28) transparent;
}

.sidebar-top::-webkit-scrollbar {
    width: 5px;
}

.sidebar-top::-webkit-scrollbar-track {
    background: transparent;
}

.sidebar-top::-webkit-scrollbar-thumb {
    background: rgba(255, 255, 255, 0.26);
    border-radius: 999px;
}

.brand-box {
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding: 4px 8px 14px 8px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.14);
    flex-shrink: 0;
}

.brand-box img {
    height: 54px;
    width: fit-content;
    object-fit: contain;
    filter: brightness(0) invert(1);
}

.brand-title {
    font-size: 1rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.2px;
}

.nav-section-label {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.9px;
    color: #93c5fd;
    padding: 0 10px;
    margin-bottom: 8px;
}

.glass-menu {
    display: flex;
    flex-direction: column;
    gap: 7px;
    padding-bottom: 8px;
}

.glass-nav-btn {
    width: 100%;
    min-height: 44px;
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 9px 13px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.12);
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    color: #e2e8f0;
    font-size: 0.85rem;
    font-weight: 600;
    text-align: left;
    cursor: pointer;
    transition: background-color 0.18s ease, border-color 0.18s ease, color 0.18s ease, transform 0.18s ease, box-shadow 0.18s ease;
    position: relative;
    overflow: hidden;
}

.glass-nav-btn:hover {
    background: rgba(255, 255, 255, 0.16);
    border-color: rgba(255, 255, 255, 0.32);
    color: #ffffff;
    transform: translateX(3px);
}

.glass-nav-btn:active {
    transform: translateX(1px);
}

.glass-nav-btn.active {
    background: rgba(255, 255, 255, 0.97);
    border-color: #ffffff;
    color: var(--funfarme-blue);
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.24);
}

.glass-nav-btn.active::before {
    content: "";
    position: absolute;
    left: 0;
    top: 20%;
    height: 60%;
    width: 4px;
    border-radius: 0 4px 4px 0;
    background: #38bdf8;
}

.nav-icon-wrap {
    width: 32px;
    height: 32px;
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: #dbeafe;
    flex-shrink: 0;
    transition: background-color 0.18s ease, border-color 0.18s ease, color 0.18s ease;
}

.glass-nav-btn:hover .nav-icon-wrap {
    background: rgba(255, 255, 255, 0.22);
    color: #ffffff;
}

.glass-nav-btn.active .nav-icon-wrap {
    background: var(--funfarme-blue);
    border-color: var(--funfarme-blue);
    color: #ffffff;
}

.sidebar-footer {
    flex-shrink: 0;
    padding-top: 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.14);
    background: linear-gradient(180deg, rgba(23, 37, 84, 0) 0%, #172554 18%);
    display: flex;
    flex-direction: column;
    gap: 9px;
    z-index: 2;
}

.user-glass-card {
    background: rgba(255, 255, 255, 0.10);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 12px;
    padding: 11px 12px;
    display: flex;
    flex-direction: column;
    gap: 5px;
    transition: background-color 0.18s ease, border-color 0.18s ease, transform 0.18s ease;
}

.user-glass-card:hover {
    background: rgba(255, 255, 255, 0.16);
    border-color: rgba(255, 255, 255, 0.34);
    transform: translateY(-1px);
}

.user-name {
    font-size: 0.84rem;
    font-weight: 700;
    color: #ffffff;
}

.user-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
}

.user-cracha {
    font-size: 0.74rem;
    color: #bfdbfe;
    font-weight: 500;
    font-variant-numeric: tabular-nums;
}

.badge-role {
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 0.4px;
    text-transform: uppercase;
}

.badge-root {
    background: rgba(56, 189, 248, 0.22);
    color: #bae6fd;
    border: 1px solid rgba(125, 211, 252, 0.45);
}

.badge-gestor {
    background: rgba(16, 185, 129, 0.25);
    color: #a7f3d0;
    border: 1px solid rgba(110, 231, 183, 0.45);
}

.btn-logout {
    width: 100%;
    min-height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    background: rgba(239, 68, 68, 0.20);
    color: #fecaca;
    border: 1px solid rgba(252, 165, 165, 0.42);
    padding: 9px 14px;
    border-radius: 10px;
    font-size: 0.84rem;
    font-weight: 700;
    cursor: pointer;
    text-decoration: none;
    transition: background-color 0.18s ease, color 0.18s ease, border-color 0.18s ease;
}

.btn-logout:hover {
    background: #dc2626;
    color: #ffffff;
    border-color: #dc2626;
}

.main-wrapper {
    margin-left: var(--sidebar-width);
    flex: 1;
    min-width: 0;
    display: flex;
    flex-direction: column;
}

.mobile-topbar {
    display: none;
    background: var(--funfarme-blue);
    color: #ffffff;
    padding: 12px 16px;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 45;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.18);
}

.btn-menu-mobile {
    min-width: 40px;
    min-height: 40px;
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.25);
    color: #ffffff;
    padding: 7px 10px;
    border-radius: 9px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.sidebar-overlay {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.48);
    backdrop-filter: blur(2px);
    z-index: 55;
}

.container {
    max-width: 1320px;
    width: 100%;
    margin: 26px auto;
    padding: 0 26px;
    flex: 1;
}

@media (max-width: 920px) {
    .sidebar {
        transform: translateX(-100%);
    }

    .sidebar.open {
        transform: translateX(0);
    }

    .sidebar-overlay.open {
        display: block;
    }

    .main-wrapper {
        margin-left: 0;
    }

    .mobile-topbar {
        display: flex;
    }

    .container {
        padding: 0 16px;
        margin: 18px auto;
    }
}

.premium-kpi-panel {
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 55%, #eff6ff 100%);
    border: 1px solid var(--border-color);
    border-radius: 22px;
    padding: 22px 28px 20px;
    margin-bottom: 24px;
    box-shadow: var(--shadow-md);
}

.premium-kpi-panel::before {
    content: "";
    position: absolute;
    top: -40px;
    right: -40px;
    width: 140px;
    height: 140px;
    border-radius: 50%;
    background: rgba(30, 58, 138, 0.06);
    pointer-events: none;
}

.premium-kpi-panel::after {
    content: "";
    position: absolute;
    bottom: -45px;
    left: -30px;
    width: 130px;
    height: 130px;
    border-radius: 50%;
    background: rgba(5, 150, 105, 0.06);
    pointer-events: none;
}

.premium-kpi-header {
    position: relative;
    z-index: 1;
    text-align: center;
    font-size: 0.96rem;
    font-weight: 800;
    color: var(--funfarme-blue);
    margin-bottom: 20px;
    letter-spacing: -0.01em;
}

.premium-kpi-rings {
    position: relative;
    z-index: 1;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 36px;
}

.premium-kpi-ring-card {
    width: 136px;
    height: 136px;
    border-radius: 50%;
    background: linear-gradient(145deg, #ffffff 0%, #f8fafc 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 12px;
    transition: transform 0.2s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.2s ease;
}

.premium-kpi-ring-card:hover {
    transform: translateY(-3px) scale(1.03);
}

.ring-pendente {
    border: 4px solid #f59e0b;
    box-shadow:
        0 0 0 5px rgba(245, 158, 11, 0.14),
        0 12px 24px -10px rgba(217, 119, 6, 0.35),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}

.ring-pendente .premium-kpi-num {
    color: var(--warning);
}

.ring-analisada {
    border: 4px solid var(--success-bright);
    box-shadow:
        0 0 0 5px rgba(16, 185, 129, 0.14),
        0 12px 24px -10px rgba(5, 150, 105, 0.35),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}

.ring-analisada .premium-kpi-num {
    color: var(--success);
}

.ring-info {
    border: 4px solid var(--funfarme-blue-mid);
    box-shadow:
        0 0 0 5px rgba(29, 78, 216, 0.14),
        0 12px 24px -10px rgba(30, 58, 138, 0.35),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}

.ring-info .premium-kpi-num {
    color: var(--funfarme-blue);
}

.ring-neutro {
    border: 4px solid var(--text-muted);
    box-shadow:
        0 0 0 5px rgba(100, 116, 139, 0.12),
        0 12px 24px -10px rgba(15, 23, 42, 0.25),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}

.ring-neutro .premium-kpi-num {
    color: var(--text-main);
}

.premium-kpi-num {
    font-size: 1.8rem;
    font-weight: 800;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.premium-kpi-lbl {
    margin-top: 5px;
    font-size: 0.72rem;
    font-weight: 700;
    color: var(--text-muted);
    line-height: 1.2;
}

.premium-kpi-footer-pill {
    position: relative;
    z-index: 1;
    margin: 20px auto 0;
    width: fit-content;
    background: var(--bg-surface);
    border: 1px solid var(--border-color);
    border-radius: 999px;
    padding: 5px 16px;
    font-size: 0.73rem;
    font-weight: 600;
    color: var(--text-secondary);
    box-shadow: var(--shadow-xs);
}

.tab-content {
    display: none;
}

.tab-content.active {
    display: block;
    animation: fadeIn 0.2s ease;
}

.panel {
    background: var(--bg-surface);
    border: 1px solid var(--border-color);
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: var(--shadow-sm);
}

.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 20px;
}

.panel-title {
    font-size: 1.12rem;
    font-weight: 800;
    color: var(--funfarme-blue);
    letter-spacing: -0.25px;
}

.filters-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    align-items: center;
}

.input-control,
.select-control,
.textarea-control {
    background: var(--bg-surface);
    border: 1px solid var(--border-strong);
    color: var(--text-main);
    padding: 10px 13px;
    border-radius: 10px;
    font-size: 0.86rem;
    outline: none;
    transition: border-color 0.18s ease, box-shadow 0.18s ease, background-color 0.18s ease;
}

.input-control::placeholder,
.textarea-control::placeholder {
    color: #94a3b8;
}

.textarea-control {
    width: 100%;
    min-height: 88px;
    resize: vertical;
    line-height: 1.45;
}

.input-control:hover:not(:disabled),
.select-control:hover:not(:disabled),
.textarea-control:hover:not(:disabled) {
    border-color: #94a3b8;
}

.input-control:focus,
.select-control:focus,
.textarea-control:focus {
    border-color: var(--funfarme-blue-mid);
    box-shadow: var(--focus-ring);
}

.btn {
    min-height: 40px;
    padding: 10px 18px;
    border-radius: 10px;
    border: none;
    font-size: 0.85rem;
    font-weight: 700;
    cursor: pointer;
    transition: transform 0.16s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.18s ease, background-color 0.18s ease, border-color 0.18s ease, opacity 0.18s ease;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    letter-spacing: 0.1px;
    user-select: none;
}

.btn:hover:not(:disabled) {
    transform: translateY(-1px);
}

.btn:active:not(:disabled) {
    transform: translateY(0);
}

.btn-primary {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(30, 58, 138, 0.24);
}

.btn-primary:hover:not(:disabled) {
    box-shadow: 0 6px 18px rgba(29, 78, 216, 0.32);
}

.btn-outline {
    background: var(--bg-subtle);
    color: var(--funfarme-blue);
    border: 1px solid var(--border-strong);
}

.btn-outline:hover:not(:disabled) {
    background: #eff6ff;
    border-color: var(--funfarme-blue);
}

.btn-secondary {
    background: #e2e8f0;
    color: var(--text-secondary);
}

.btn-secondary:hover:not(:disabled) {
    background: #cbd5e1;
    color: var(--text-main);
}

.btn-success {
    background: linear-gradient(135deg, #059669 0%, #10b981 100%);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(5, 150, 105, 0.22);
}

.btn-success:hover:not(:disabled) {
    box-shadow: 0 6px 18px rgba(5, 150, 105, 0.30);
}

.btn-warning {
    background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(217, 119, 6, 0.22);
}

.btn-danger {
    background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(220, 38, 38, 0.22);
}

.btn-sm {
    min-height: 36px;
    padding: 6px 13px;
    font-size: 0.78rem;
    border-radius: 9px;
    gap: 6px;
    white-space: nowrap;
}

.btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
    transform: none !important;
}

.btn.is-loading {
    position: relative;
    pointer-events: none;
}

.skeleton-box,
.skeleton-line,
.skeleton-ring {
    position: relative;
    overflow: hidden;
    background: #e2e8f0;
}

.skeleton-box::after,
.skeleton-line::after,
.skeleton-ring::after {
    content: "";
    position: absolute;
    inset: 0;
    transform: translateX(-100%);
    background: linear-gradient(90deg, transparent 0%, rgba(255, 255, 255, 0.65) 50%, transparent 100%);
    animation: shimmerWave 1.35s infinite ease-in-out;
}

.skeleton-line {
    height: 12px;
    border-radius: 999px;
}

.skeleton-card {
    background: #ffffff;
    border: 1.5px solid var(--border-color);
    border-radius: 16px;
    padding: 18px;
    display: flex;
    flex-direction: column;
    gap: 12px;
}

@keyframes shimmerWave {
    100% {
        transform: translateX(100%);
    }
}

.table-wrapper {
    overflow: visible;
    border: 1px solid var(--border-color);
    border-radius: 14px;
    background: var(--bg-surface);
}

@media (max-width: 768px) {
    .table-wrapper {
        overflow-x: auto;
    }
}

table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.85rem;
    font-variant-numeric: tabular-nums;
}

th,
td {
    padding: 13px 16px;
    text-align: left;
    border-bottom: 1px solid var(--border-color);
    vertical-align: middle;
}

tbody tr:last-child td {
    border-bottom: none;
}

th {
    color: var(--text-muted);
    font-weight: 800;
    font-size: 0.72rem;
    text-transform: uppercase;
    background: var(--bg-subtle);
    letter-spacing: 0.4px;
}

tbody tr {
    transition: background-color 0.14s ease;
}

tbody tr:hover td {
    background: #f8fafc;
}

.status-pill {
    padding: 4px 11px;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    line-height: 1.25;
}

.pill-pendente {
    background: #fef3c7;
    color: #b45309;
    border: 1px solid #fde68a;
}

.pill-analisada,
.pill-disponivel,
.pill-ativo {
    background: #d1fae5;
    color: #065f46;
    border: 1px solid #a7f3d0;
}

.pill-utilizado {
    background: #dbeafe;
    color: #1e40af;
    border: 1px solid #bfdbfe;
}

.pill-gestor-badge {
    background: #f1f5f9;
    color: #334155;
    border: 1px solid #cbd5e1;
}

.pill-inativo,
.pill-expirado {
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fecaca;
}

.acoes-row {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    align-items: center;
}

.form-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 16px;
}

.field-group {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.field-group label {
    font-size: 0.8rem;
    color: var(--text-secondary);
    font-weight: 700;
}

.cc-checklist {
    max-height: 270px;
    overflow-y: auto;
    background: var(--bg-subtle);
    border: 1px solid var(--border-strong);
    border-radius: 12px;
    padding: 12px;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 8px;
}

.cc-item {
    min-height: 40px;
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 0.82rem;
    color: var(--text-secondary);
    cursor: pointer;
    padding: 8px 11px;
    border-radius: 9px;
    background: #ffffff;
    border: 1px solid var(--border-color);
    transition: border-color 0.16s ease, background-color 0.16s ease;
}

.cc-item:hover {
    border-color: var(--funfarme-blue);
    background: #eff6ff;
}

.step-pane {
    display: none;
}

.step-pane.active {
    display: block;
    animation: fadeIn 0.22s ease;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(4px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.56);
    backdrop-filter: blur(4px);
    -webkit-backdrop-filter: blur(4px);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 16px;
    z-index: 100;
}

.modal-backdrop.modal-top {
    z-index: 150;
}

.modal-card {
    background: #ffffff;
    border: 1px solid var(--border-color);
    border-radius: 18px;
    max-width: 560px;
    width: 100%;
    padding: 24px;
    box-shadow: var(--shadow-lg);
    max-height: 92vh;
    display: flex;
    flex-direction: column;
    animation: fadeIn 0.18s ease;
}

.modal-card.modal-lg {
    max-width: 1060px;
}

.modal-card.modal-md {
    max-width: 760px;
}

.modal-header {
    margin-bottom: 16px;
    border-bottom: 1px solid var(--border-color);
    padding-bottom: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}

.modal-header h3 {
    font-size: 1.1rem;
    font-weight: 800;
    color: var(--funfarme-blue);
    letter-spacing: -0.2px;
}

.modal-info {
    font-size: 0.82rem;
    color: var(--text-muted);
    margin-top: 3px;
}

.modal-body-scroll {
    overflow-y: auto;
    flex: 1;
}

.modal-actions {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-top: 18px;
    padding-top: 14px;
    border-top: 1px solid var(--border-color);
}

.confirm-card {
    max-width: 410px;
    text-align: center;
    padding: 28px 24px;
    animation: fadeIn 0.18s ease;
}

.confirm-icon-danger {
    width: 52px;
    height: 52px;
    border-radius: 14px;
    background: #fef2f2;
    border: 1px solid #fecaca;
    color: #dc2626;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 14px auto;
}

.confirm-title {
    font-size: 1.08rem;
    font-weight: 800;
    color: var(--text-main);
    margin-bottom: 6px;
}

.confirm-desc {
    font-size: 0.85rem;
    color: var(--text-muted);
    line-height: 1.45;
    margin-bottom: 22px;
}

.confirm-actions {
    display: flex;
    gap: 10px;
    justify-content: center;
}

.confirm-actions .btn {
    flex: 1;
    padding: 10px 14px;
}

.toast {
    position: fixed;
    bottom: 24px;
    right: 24px;
    padding: 13px 18px;
    border-radius: 12px;
    font-size: 0.85rem;
    font-weight: 700;
    color: #ffffff;
    background: var(--funfarme-blue);
    box-shadow: 0 12px 28px rgba(15, 23, 42, 0.28);
    display: none;
    z-index: 250;
    max-width: 480px;
    line-height: 1.4;
    animation: fadeIn 0.2s ease;
}

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
}
```

### Arquivo: `app/views/css/convite.css`
```css
/* STEPPER & CONVITES DE ACESSO */
.stepper-bar { display: flex; align-items: center; justify-content: space-between; background: var(--bg-subtle); border: 1px solid var(--border-color); border-radius: 12px; padding: 14px 20px; margin-bottom: 22px; gap: 8px; }
.step-item { display: flex; align-items: center; gap: 9px; flex: 1; }
.step-circle { width: 30px; height: 30px; border-radius: 50%; background: #e2e8f0; color: var(--text-muted); font-weight: 800; font-size: 0.82rem; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.step-item.active .step-circle { background: var(--funfarme-blue); color: #ffffff; box-shadow: 0 0 0 4px rgba(30, 58, 138, 0.14); }
.step-item.completed .step-circle { background: var(--success); color: #ffffff; }
.step-title { font-size: 0.83rem; font-weight: 700; color: var(--text-muted); white-space: nowrap; }
.step-item.active .step-title { color: var(--funfarme-blue); }
.step-item.completed .step-title { color: var(--success); }
.step-divider { height: 2px; flex: 0.3; background: #cbd5e1; border-radius: 2px; }
@media (max-width: 820px) { .stepper-bar { flex-direction: column; align-items: flex-start; } .step-divider { display: none; } }

.step-actions { display: flex; justify-content: space-between; align-items: center; margin-top: 22px; padding-top: 16px; border-top: 1px solid var(--border-color); gap: 10px; }

.alerta-duplicado-box { margin-top: 14px; padding: 12px 16px; border-radius: 10px; background: #fef2f2; border: 1px solid #fecaca; color: #b91c1c; font-size: 0.84rem; font-weight: 600; display: none; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.gestor-pill-banner { display: inline-flex; align-items: center; gap: 8px; background: #eff6ff; border: 1px solid #bfdbfe; color: var(--funfarme-blue); padding: 8px 14px; border-radius: 10px; font-size: 0.84rem; font-weight: 700; margin-bottom: 14px; }

.review-card { background: var(--bg-subtle); border: 1px solid var(--border-color); border-radius: 12px; padding: 18px; display: flex; flex-direction: column; gap: 12px; }
.review-row { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px; padding-bottom: 10px; border-bottom: 1px dashed #cbd5e1; font-size: 0.86rem; }
.review-row:last-child { border-bottom: none; padding-bottom: 0; }
.review-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.review-chip { background: #dbeafe; color: var(--funfarme-blue); font-size: 0.75rem; font-weight: 700; padding: 3px 10px; border-radius: 999px; }

.step4-status-card { border-radius: 14px; padding: 26px 24px; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 12px; }
.step4-status-card.status-ok { background: #ecfdf5; border: 1.5px solid #6ee7b7; }
.step4-status-card.status-warn { background: #fffbeb; border: 1.5px solid #fcd34d; }
.step4-icon { width: 54px; height: 54px; border-radius: 16px; display: flex; align-items: center; justify-content: center; }
.status-ok .step4-icon { background: #d1fae5; color: #059669; border: 1px solid #a7f3d0; }
.status-warn .step4-icon { background: #fef3c7; color: #d97706; border: 1px solid #fde68a; }
.step4-title { font-size: 1.15rem; font-weight: 800; }
.status-ok .step4-title { color: #065f46; }
.status-warn .step4-title { color: #92400e; }
.step4-desc { font-size: 0.88rem; color: #334155; max-width: 520px; line-height: 1.45; }
.step4-erro-detalhe { background: #fef2f2; border: 1px solid #fecaca; color: #b91c1c; font-size: 0.8rem; padding: 8px 14px; border-radius: 8px; max-width: 560px; word-break: break-word; }
.step4-hash-box { display: inline-flex; align-items: center; gap: 12px; background: #ffffff; border: 1.5px dashed #94a3b8; padding: 10px 18px; border-radius: 12px; margin-top: 6px; }
.codigo-destaque { font-family: monospace; font-size: 1.4rem; font-weight: 800; letter-spacing: 3px; color: var(--funfarme-blue); }
```

### Arquivo: `app/views/css/dashboard_powerbi.css`
```css
.dashboard-pbi-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 10px 25px -10px rgba(15, 23, 42, 0.08);
    display: flex;
    flex-direction: column;
    gap: 18px;
}

.dashboard-pbi-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    padding-bottom: 16px;
    border-bottom: 1px solid #e2e8f0;
}

.dashboard-pbi-title-group h2 {
    margin: 6px 0 4px 0;
    font-size: 1.25rem;
    font-weight: 700;
    color: #0f172a;
}

.dashboard-pbi-title-group p {
    margin: 0;
    font-size: 0.9rem;
    color: #64748b;
}

.dashboard-pbi-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
    border: 1px solid rgba(37, 99, 235, 0.25);
}

.dashboard-pbi-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.btn-pbi-primary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #1d4ed8;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 0.88rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.2s ease, transform 0.15s ease;
}

.btn-pbi-primary:hover {
    background: #1e40af;
    transform: translateY(-1px);
}

.btn-pbi-secondary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #f1f5f9;
    color: #334155;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 0.88rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.2s ease;
}

.btn-pbi-secondary:hover {
    background: #e2e8f0;
}

.dashboard-pbi-frame-wrap {
    width: 100%;
    height: calc(100vh - 230px);
    min-height: 540px;
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #cbd5e1;
    background: #f8fafc;
}

.dashboard-pbi-frame-wrap iframe {
    width: 100%;
    height: 100%;
    display: block;
}

@media (max-width: 768px) {
    .dashboard-pbi-frame-wrap {
        height: 480px;
        min-height: 420px;
    }
}
```

### Arquivo: `app/views/css/gestao_perfis.css`
```css
/* DROPDOWN E MODAIS DE GESTÃO DE PERFIS */
.perfil-action-menu { position: relative; display: inline-flex; justify-content: flex-end; }
.btn-gerenciar-perfil {
    background: #ffffff;
    color: var(--funfarme-blue);
    border: 1px solid #cbd5e1;
    padding: 7px 13px;
    border-radius: 9px;
    font-size: 0.8rem;
    font-weight: 700;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
    transition: all 0.18s ease;
}
.btn-gerenciar-perfil:hover { background: #eff6ff; border-color: var(--funfarme-blue); }

.perfil-dropdown {
    position: fixed;
    min-width: 215px;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 12px;
    box-shadow: 0 16px 36px rgba(15, 23, 42, 0.22);
    padding: 6px;
    z-index: 200;
    display: none;
    flex-direction: column;
    gap: 2px;
    animation: fadeIn 0.14s ease;
}
.perfil-dropdown.open { display: flex; }

.dropdown-item {
    width: 100%;
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 9px 12px;
    border: none;
    background: transparent;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #0f172a;
    cursor: pointer;
    text-align: left;
    transition: background 0.15s ease, color 0.15s ease;
}
.dropdown-item:hover:not(:disabled) { background: #eff6ff; color: var(--funfarme-blue); }
.dropdown-item:disabled { color: #94a3b8; background: #f8fafc; cursor: not-allowed; }
.dropdown-item.item-danger { color: #dc2626; }
.dropdown-item.item-danger:hover:not(:disabled) { background: #fef2f2; color: #b91c1c; }
.dropdown-item.item-success { color: #059669; }
.dropdown-item.item-success:hover:not(:disabled) { background: #ecfdf5; color: #047857; }
.dropdown-divider { height: 1px; background: #e2e8f0; margin: 4px 6px; }

.role-option-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 14px 0; }
.role-option-card { border: 2px solid #cbd5e1; border-radius: 12px; padding: 16px; cursor: pointer; background: #f8fafc; display: flex; flex-direction: column; gap: 6px; }
.role-option-card:hover { border-color: var(--funfarme-blue); background: #eff6ff; }
.role-option-card.selected { border-color: var(--funfarme-blue); background: #eff6ff; }
.role-option-title { font-size: 0.95rem; font-weight: 800; color: var(--funfarme-blue); display: flex; align-items: center; justify-content: space-between; }
.role-option-desc { font-size: 0.78rem; color: var(--text-muted); line-height: 1.4; }
```

### Arquivo: `app/views/css/historico_ocorrencias.css`
```css
.hist-ocorr-panel {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 20px;
    padding: 24px 26px;
    box-shadow: 0 10px 30px -12px rgba(15, 23, 42, 0.08);
    display: flex;
    flex-direction: column;
    gap: 18px;
}

.hist-ocorr-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    padding-bottom: 18px;
    border-bottom: 1px solid #f1f5f9;
}

.hist-ocorr-title-wrap {
    display: flex;
    align-items: center;
    gap: 12px;
}

.hist-ocorr-title-icon {
    width: 44px;
    height: 44px;
    border-radius: 13px;
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 6px 14px -4px rgba(30, 58, 138, 0.35);
}

.hist-ocorr-title {
    margin: 0;
    font-size: 1.2rem;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.02em;
}

.hist-ocorr-subtitle {
    margin-top: 3px;
    font-size: 0.82rem;
    color: #64748b;
}

.hist-ocorr-filters {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}

.hist-ocorr-filters .input-control,
.hist-ocorr-filters .select-control,
.hist-ocorr-filters .btn {
    min-height: 42px;
}

.hist-ocorr-bento-summary {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
}

.hist-ocorr-kpi-tile {
    appearance: none;
    -webkit-appearance: none;
    width: 100%;
    text-align: left;
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 16px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    cursor: pointer;
    transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease, background-color 0.16s ease;
}

.hist-ocorr-kpi-tile:hover {
    transform: translateY(-2px);
    border-color: #93c5fd;
    box-shadow: 0 8px 20px -10px rgba(30, 58, 138, 0.2);
}

.hist-ocorr-kpi-tile:focus-visible {
    outline: 3px solid rgba(37, 99, 235, 0.35);
    outline-offset: 2px;
}

.hist-ocorr-kpi-tile.is-active {
    background: linear-gradient(135deg, #eff6ff 0%, #ffffff 100%);
    border-color: #2563eb;
    box-shadow: 0 8px 22px -10px rgba(37, 99, 235, 0.28);
}

.hist-ocorr-kpi-tile.kpi-assist.is-active {
    background: linear-gradient(135deg, #ecfdf5 0%, #ffffff 100%);
    border-color: #10b981;
}

.hist-ocorr-kpi-tile.kpi-adm.is-active {
    background: linear-gradient(135deg, #eff6ff 0%, #ffffff 100%);
    border-color: #1d4ed8;
}

.hist-ocorr-kpi-label {
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #64748b;
}

.hist-ocorr-kpi-value {
    margin-top: 4px;
    font-size: 1.65rem;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.hist-ocorr-kpi-tile.kpi-assist .hist-ocorr-kpi-value {
    color: #059669;
}

.hist-ocorr-kpi-tile.kpi-adm .hist-ocorr-kpi-value {
    color: #1d4ed8;
}

.hist-ocorr-kpi-badge {
    width: 40px;
    height: 40px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #e2e8f0;
    color: #1e3a8a;
    flex-shrink: 0;
}

.hist-ocorr-kpi-tile.kpi-assist .hist-ocorr-kpi-badge {
    background: #d1fae5;
    color: #059669;
}

.hist-ocorr-kpi-tile.kpi-adm .hist-ocorr-kpi-badge {
    background: #dbeafe;
    color: #1d4ed8;
}

.hist-ocorr-bento-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    font-size: 0.8rem;
    color: #64748b;
}

.hist-ocorr-folders {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 16px;
    align-items: start;
}

.hist-ocorr-folder {
    background: #ffffff;
    border: 1.5px solid #dbe4f0;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 6px 18px -10px rgba(15, 23, 42, 0.12);
    transition: border-color 0.18s ease, box-shadow 0.18s ease, transform 0.18s ease;
    display: flex;
    flex-direction: column;
}

.hist-ocorr-folder:hover {
    border-color: #93c5fd;
    box-shadow: 0 12px 24px -12px rgba(30, 58, 138, 0.18);
}

.hist-ocorr-folder.is-open {
    grid-column: 1 / -1;
    border-color: #2563eb;
    box-shadow: 0 14px 30px -14px rgba(30, 58, 138, 0.22);
}

.hist-ocorr-folder-header {
    appearance: none;
    -webkit-appearance: none;
    width: 100%;
    border: none;
    background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
    padding: 16px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    cursor: pointer;
    text-align: left;
    min-height: 74px;
    transition: background-color 0.16s ease;
}

.hist-ocorr-folder-header:hover {
    background: #eff6ff;
}

.hist-ocorr-folder-header:focus-visible {
    outline: 3px solid rgba(37, 99, 235, 0.35);
    outline-offset: -3px;
}

.hist-ocorr-folder.is-open .hist-ocorr-folder-header {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%);
    color: #ffffff;
}

.hist-ocorr-folder-left {
    display: flex;
    align-items: center;
    gap: 12px;
    min-width: 0;
}

.hist-ocorr-date-chip {
    padding: 8px 12px;
    border-radius: 12px;
    background: #dbeafe;
    color: #1e3a8a;
    font-size: 0.8rem;
    font-weight: 800;
    white-space: nowrap;
    flex-shrink: 0;
    font-variant-numeric: tabular-nums;
}

.hist-ocorr-folder.is-open .hist-ocorr-date-chip {
    background: rgba(255, 255, 255, 0.18);
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.26);
}

.hist-ocorr-folder-title {
    font-size: 0.95rem;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
}

.hist-ocorr-folder.is-open .hist-ocorr-folder-title {
    color: #ffffff;
}

.hist-ocorr-folder-meta {
    font-size: 0.76rem;
    font-weight: 600;
    color: #64748b;
    margin-top: 3px;
}

.hist-ocorr-folder.is-open .hist-ocorr-folder-meta {
    color: #dbeafe;
}

.hist-ocorr-folder-right {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-shrink: 0;
}

.hist-ocorr-count-pill {
    padding: 5px 12px;
    border-radius: 999px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.74rem;
    font-weight: 800;
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
}

.hist-ocorr-folder.is-open .hist-ocorr-count-pill {
    background: rgba(255, 255, 255, 0.16);
    border-color: rgba(255, 255, 255, 0.3);
    color: #ffffff;
}

.hist-ocorr-chevron {
    color: #475569;
    transition: transform 0.2s ease;
    flex-shrink: 0;
}

.hist-ocorr-folder.is-open .hist-ocorr-chevron {
    transform: rotate(180deg);
    color: #ffffff;
}

.hist-ocorr-folder-content {
    padding: 18px;
    border-top: 1px solid #e2e8f0;
    background: #f8fafc;
}

.hist-ocorr-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    grid-auto-flow: dense;
    gap: 14px;
}

.hist-ocorr-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-top: 4px solid #1d4ed8;
    border-radius: 16px;
    padding: 16px 18px;
    display: flex;
    flex-direction: column;
    gap: 11px;
    box-shadow: 0 4px 14px -8px rgba(15, 23, 42, 0.12);
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}

.hist-ocorr-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 22px -10px rgba(15, 23, 42, 0.18);
}

.hist-ocorr-card.is-assistencial {
    border-top-color: #10b981;
}

.hist-ocorr-card.is-wide {
    grid-column: span 2;
}

.hist-ocorr-card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
}

.hist-ocorr-card-date {
    font-size: 0.78rem;
    font-weight: 700;
    color: #64748b;
    font-variant-numeric: tabular-nums;
}

.hist-ocorr-turno {
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.03em;
}

.hist-ocorr-turno.is-diurno {
    background: #fef3c7;
    color: #b45309;
    border: 1px solid #fde68a;
}

.hist-ocorr-turno.is-noturno {
    background: #e0e7ff;
    color: #3730a3;
    border: 1px solid #c7d2fe;
}

.hist-ocorr-unidade {
    font-size: 0.96rem;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.3;
    word-break: break-word;
}

.hist-ocorr-tags-row {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
}

.hist-ocorr-subtag {
    padding: 3px 9px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 700;
    background: #f1f5f9;
    color: #334155;
    border: 1px solid #e2e8f0;
}

.hist-ocorr-relato {
    font-size: 0.84rem;
    color: #1e293b;
    line-height: 1.5;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 12px 14px;
    word-break: break-word;
    flex: 1;
}

.hist-ocorr-autor {
    font-size: 0.75rem;
    color: #64748b;
    line-height: 1.35;
    padding-top: 6px;
    border-top: 1px dashed #e2e8f0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
    font-variant-numeric: tabular-nums;
}

.hist-ocorr-empty,
.hist-ocorr-loading {
    background: #f8fafc;
    border: 1.5px dashed #cbd5e1;
    border-radius: 16px;
    padding: 36px 20px;
    text-align: center;
    color: #64748b;
    font-size: 0.88rem;
    font-weight: 600;
}

.hist-ocorr-error {
    background: #fef2f2;
    border: 1.5px solid #fecaca;
    border-radius: 16px;
    padding: 24px 20px;
    text-align: center;
    color: #b91c1c;
    font-size: 0.88rem;
    font-weight: 600;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
}

@media (max-width: 960px) {
    .hist-ocorr-bento-summary {
        grid-template-columns: 1fr;
    }

    .hist-ocorr-card.is-wide {
        grid-column: span 1;
    }
}

@media (max-width: 768px) {
    .hist-ocorr-panel {
        padding: 16px 14px;
    }

    .hist-ocorr-filters,
    .hist-ocorr-filters .input-control,
    .hist-ocorr-filters .select-control,
    .hist-ocorr-filters .btn {
        width: 100%;
    }

    .hist-ocorr-folders,
    .hist-ocorr-grid {
        grid-template-columns: 1fr;
    }

    .hist-ocorr-folder-header {
        flex-direction: column;
        align-items: flex-start;
    }

    .hist-ocorr-folder-right {
        width: 100%;
        justify-content: space-between;
    }
}
```

### Arquivo: `app/views/css/integracao_senior.css`
```css
/* INTEGRAÇÃO SENIOR VETORH — LAYOUT MODULAR COM SVG E PROGRESSO */
.etl-panel-full {
    width: 100%;
    max-width: 100%;
}

.etl-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 14px;
    padding-bottom: 16px;
    margin-bottom: 20px;
    border-bottom: 1px solid var(--border-color);
}

.etl-topbar-left {
    display: flex;
    align-items: center;
    gap: 10px;
}

.etl-recovery-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(16, 185, 129, 0.1);
    color: #047857;
    border: 1px solid rgba(16, 185, 129, 0.28);
}

/* SUB-ABAS LIMPAS SEM OUTLINE PRETO */
.etl-subnav {
    display: inline-flex;
    background: #f1f5f9;
    padding: 4px;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
    gap: 4px;
}

.etl-subtab {
    border: 1px solid transparent;
    outline: none;
    background: transparent;
    color: #475569;
    font-size: 0.82rem;
    font-weight: 600;
    padding: 7px 14px;
    border-radius: 7px;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    transition: all 0.18s ease;
}

.etl-subtab:focus,
.etl-subtab:focus-visible {
    outline: none;
}

.etl-subtab:hover {
    color: #0f172a;
    background: rgba(255, 255, 255, 0.55);
}

.etl-subtab.active {
    background: #ffffff;
    color: #0f172a;
    border-color: #e2e8f0;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06);
}

.subtab-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10b981;
}

.etl-subview {
    display: none;
}

.etl-subview.active {
    display: block;
}

/* CARDS DE CARGA */
.etl-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
    gap: 20px;
}

.etl-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 16px;
    box-shadow: 0 4px 16px -6px rgba(15, 23, 42, 0.06);
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.etl-card:hover {
    border-color: #cbd5e1;
    box-shadow: 0 8px 22px -8px rgba(15, 23, 42, 0.1);
}

.etl-card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.etl-card-title-wrap {
    display: flex;
    align-items: center;
    gap: 12px;
}

.etl-card-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.icon-blue {
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
}

.icon-amber {
    background: rgba(217, 119, 6, 0.12);
    color: #b45309;
}

.etl-card h4 {
    font-size: 0.98rem;
    font-weight: 700;
    color: #0f172a;
    margin: 0;
}

.etl-card-sub {
    display: block;
    font-size: 0.77rem;
    color: #64748b;
    margin-top: 2px;
}

/* BOX DE AGENDAMENTO + INPUT NUMÉRICO LIVRE */
.sched-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 12px;
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.sched-controls {
    display: flex;
    gap: 8px;
    align-items: center;
}

.input-unit-wrap {
    flex: 1;
    display: flex;
    align-items: center;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    overflow: hidden;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.input-unit-wrap:focus-within {
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
}

.sched-input {
    width: 100%;
    border: none;
    outline: none;
    padding: 8px 10px;
    font-size: 0.86rem;
    font-weight: 600;
    color: #0f172a;
    background: transparent;
}

.input-unit-suffix {
    padding: 0 10px;
    font-size: 0.76rem;
    font-weight: 600;
    color: #64748b;
    background: #f1f5f9;
    border-left: 1px solid #e2e8f0;
    align-self: stretch;
    display: flex;
    align-items: center;
}

/* PAINEL DO RELÓGIO DIGITAL CLEAN */
.sched-clock-clean {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.sched-clock-clean-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.sched-clock-clean-label {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: #64748b;
}

.clock-live-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #2563eb;
    box-shadow: 0 0 6px rgba(37, 99, 235, 0.55);
    animation: pulseClockDot 1.4s infinite ease-in-out;
    flex-shrink: 0;
}

.clock-live-dot.dot-amber {
    background: #d97706;
    box-shadow: 0 0 6px rgba(217, 119, 6, 0.55);
}

.clock-live-dot.dot-running {
    background: #059669;
    box-shadow: 0 0 8px rgba(5, 150, 105, 0.65);
}

@keyframes pulseClockDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.35); opacity: 0.4; }
}

.sched-clock-digits-clean {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 2.15rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    color: #0f172a;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.sched-clock-digits-clean.digits-running {
    color: #059669;
}

.sched-rem-pill {
    font-size: 0.72rem;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
    border: 1px solid rgba(37, 99, 235, 0.24);
}

.sched-rem-pill.pill-amber {
    background: rgba(217, 119, 6, 0.12);
    color: #b45309;
    border-color: rgba(217, 119, 6, 0.28);
}

.sched-pct-sub {
    font-size: 0.72rem;
    color: #64748b;
    font-weight: 600;
}

.sched-progress-track {
    width: 100%;
    height: 7px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.sched-progress-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.8s linear;
}

.fill-blue {
    background: linear-gradient(90deg, #2563eb, #38bdf8);
}

.fill-amber {
    background: linear-gradient(90deg, #d97706, #fbbf24);
}

.bar-indeterminate {
    background: linear-gradient(90deg, #059669, #34d399, #059669);
    background-size: 200% 100%;
    animation: shimmerExec 1.2s infinite linear;
}

@keyframes shimmerExec {
    0% { background-position: 200% 0; }
    100% { background-position: -200% 0; }
}

.sched-meta {
    font-size: 0.75rem;
    color: #64748b;
}

.sched-badge {
    font-size: 0.68rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    letter-spacing: 0.03em;
    white-space: nowrap;
}

.sched-on {
    background: rgba(16, 185, 129, 0.14);
    color: #059669;
    border: 1px solid rgba(16, 185, 129, 0.32);
}

.sched-off {
    background: #f1f5f9;
    color: #475569;
    border: 1px solid #e2e8f0;
}

/* BOTÕES MODERNOS COMPACTOS */
.etl-card-footer {
    display: flex;
    justify-content: flex-end;
    padding-top: 2px;
}

.btn-etl-sched {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 8px 13px;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    border: 1px solid transparent;
    transition: all 0.16s ease;
    white-space: nowrap;
}

.btn-sched-activate {
    background: #ffffff;
    color: #1e293b;
    border-color: #cbd5e1;
}

.btn-sched-activate:hover {
    background: #f1f5f9;
    border-color: #94a3b8;
}

.btn-sched-stop {
    background: rgba(239, 68, 68, 0.1);
    color: #dc2626;
    border-color: rgba(239, 68, 68, 0.3);
}

.btn-sched-stop:hover {
    background: #dc2626;
    color: #ffffff;
}

.btn-etl-run {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 7px;
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    border: none;
    transition: all 0.18s ease;
}

.btn-etl-run:disabled {
    opacity: 0.65;
    cursor: not-allowed;
}

.btn-run-primary {
    background: #1d4ed8;
    color: #ffffff;
    box-shadow: 0 2px 8px rgba(29, 78, 216, 0.25);
}

.btn-run-primary:hover:not(:disabled) {
    background: #1e40af;
    transform: translateY(-1px);
}

.btn-run-amber {
    background: #d97706;
    color: #ffffff;
    box-shadow: 0 2px 8px rgba(217, 119, 6, 0.25);
}

.btn-run-amber:hover:not(:disabled) {
    background: #b45309;
    transform: translateY(-1px);
}

/* TERMINAL DEDICADO */
.dev-console-wrap {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #1e293b;
    background: #0b1120;
    box-shadow: 0 12px 28px -10px rgba(2, 6, 23, 0.55);
}

.dev-console-header {
    background: #111827;
    padding: 10px 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid #1f2937;
    gap: 10px;
}

.dev-console-dots {
    display: flex;
    align-items: center;
    gap: 7px;
}

.dot-red, .dot-yellow, .dot-green {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    display: inline-block;
}
.dot-red { background: #ef4444; }
.dot-yellow { background: #f59e0b; }
.dot-green { background: #10b981; }

.dev-console-title {
    margin-left: 8px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.75rem;
    font-weight: 700;
    color: #38bdf8;
    letter-spacing: 0.04em;
}

.dev-console-actions {
    display: flex;
    align-items: center;
    gap: 12px;
}

.term-autoscroll {
    font-size: 0.75rem;
    color: #94a3b8;
    display: flex;
    align-items: center;
    gap: 5px;
    cursor: pointer;
}

.btn-term {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #1e293b;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 0.75rem;
    cursor: pointer;
}
.btn-term:hover { background: #334155; }

.dev-terminal-body {
    height: 400px;
    overflow-y: auto;
    padding: 14px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.8rem;
    line-height: 1.55;
}

.term-line {
    white-space: pre-wrap;
    word-break: break-word;
    margin-bottom: 3px;
}
.term-info { color: #cbd5e1; }
.term-success { color: #34d399; }
.term-warn { color: #fbbf24; }
.term-error { color: #f87171; }

/* CONSOLE SQL DEDICADO */
.sql-console-wrap {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.sql-console-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
}

.sql-header-left {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.sql-readonly-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(245, 158, 11, 0.14);
    color: #b45309;
    border: 1px solid rgba(245, 158, 11, 0.35);
}

.sql-hint-tip {
    font-size: 0.76rem;
    color: var(--text-muted);
}

.sql-toolbar {
    display: flex;
    align-items: center;
    gap: 8px;
}

.sql-tables-pills {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
}

.sql-table-pill {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.72rem;
    padding: 3px 9px;
    border-radius: 6px;
    background: #f1f5f9;
    color: #1e293b;
    border: 1px solid #cbd5e1;
    cursor: pointer;
    transition: all 0.15s ease;
}

.sql-table-pill:hover {
    background: #0f172a;
    color: #38bdf8;
    border-color: #0f172a;
}

.sql-editor-box {
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #334155;
}

.sql-editor-box .CodeMirror {
    height: 150px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.85rem;
    line-height: 1.5;
}

.CodeMirror-hints {
    z-index: 99999 !important;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.82rem;
    border-radius: 8px;
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.35);
}

.sql-feedback {
    font-size: 0.8rem;
    font-weight: 600;
    padding: 8px 12px;
    border-radius: 8px;
}

.sql-ok {
    background: rgba(16, 185, 129, 0.12);
    color: #047857;
    border: 1px solid rgba(16, 185, 129, 0.3);
}

.sql-err {
    background: rgba(239, 68, 68, 0.12);
    color: #b91c1c;
    border: 1px solid rgba(239, 68, 68, 0.3);
}

.sql-result-wrap {
    max-height: 360px;
    overflow: auto;
    border: 1px solid var(--border-color);
    border-radius: 10px;
    background: #ffffff;
}

.sql-result-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.79rem;
}

.sql-result-table th {
    position: sticky;
    top: 0;
    background: #f1f5f9;
    color: #0f172a;
    font-weight: 700;
    text-align: left;
    padding: 8px 12px;
    border-bottom: 1px solid var(--border-color);
}

.sql-result-table td {
    padding: 7px 12px;
    border-bottom: 1px solid #f1f5f9;
    color: #334155;
    white-space: nowrap;
}

.sql-result-table tr:hover td {
    background: #f8fafc;
}
```

### Arquivo: `app/views/css/mapa_assistencial.css`
```css
.mapa-toolbar-premium {
    background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    border: 1px solid #dbe4f0;
    border-radius: 18px;
    padding: 18px 20px;
    margin-bottom: 18px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    box-shadow: 0 10px 28px -12px rgba(15, 23, 42, 0.12), inset 0 1px 0 #ffffff;
}

.mapa-header-row {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding-bottom: 13px;
    border-bottom: 1px solid #e2e8f0;
}

.mapa-view-switcher {
    display: inline-flex;
    background: #0f172a;
    padding: 4px;
    border-radius: 13px;
    gap: 4px;
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.18);
}

.mapa-view-btn {
    min-height: 36px;
    border: none;
    background: transparent;
    color: #94a3b8;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 8px 14px;
    border-radius: 9px;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    transition: background-color 0.18s ease, color 0.18s ease, box-shadow 0.18s ease;
}

.mapa-view-btn:hover {
    color: #ffffff;
}

.mapa-view-btn.active {
    background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
    color: #ffffff;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.42);
}

.mapa-view-btn:focus-visible,
.mapa-comp-btn:focus-visible,
.mapa-indice-pill:focus-visible,
.mapa-btn-refresh:focus-visible,
.unidade-room-card:focus-visible,
.matriz-dot-node:focus-visible {
    outline: 3px solid rgba(2, 132, 199, 0.45);
    outline-offset: 2px;
}

.mapa-filtros-premium-bar {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.mapa-filter-pill-group {
    display: inline-flex;
    background: #eef2f6;
    padding: 4px;
    border-radius: 12px;
    border: 1px solid #dce4ee;
    gap: 3px;
}

.mapa-comp-btn {
    min-height: 34px;
    border: none;
    background: transparent;
    color: #475569;
    font-size: 0.79rem;
    font-weight: 700;
    padding: 7px 14px;
    border-radius: 9px;
    cursor: pointer;
    transition: background-color 0.18s ease, color 0.18s ease, box-shadow 0.18s ease;
}

.mapa-comp-btn:hover {
    color: #1e3a8a;
}

.mapa-comp-btn.active {
    background: #1e3a8a;
    color: #ffffff;
    box-shadow: 0 3px 10px rgba(30, 58, 138, 0.28);
}

.mapa-filtros-controls {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
}

.mapa-premium-input,
.mapa-premium-select {
    height: 40px;
    padding: 0 12px;
    border-radius: 11px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    color: #0f172a;
    font-size: 0.8rem;
    font-weight: 600;
    outline: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

.mapa-premium-input:focus,
.mapa-premium-select:focus {
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

.mapa-search-wrap {
    position: relative;
    display: inline-flex;
    align-items: center;
}

.mapa-search-wrap svg {
    position: absolute;
    left: 11px;
    color: #64748b;
    pointer-events: none;
}

.mapa-premium-search {
    height: 40px;
    width: 185px;
    padding: 0 12px 0 32px;
    border-radius: 11px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    color: #0f172a;
    font-size: 0.8rem;
    font-weight: 600;
    outline: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease, width 0.2s ease;
}

.mapa-premium-search:focus {
    width: 215px;
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

.mapa-btn-refresh {
    height: 40px;
    padding: 0 16px;
    border: none;
    border-radius: 11px;
    background: linear-gradient(135deg, #1d4ed8 0%, #1e3a8a 100%);
    color: #ffffff;
    font-size: 0.8rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.26);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.mapa-btn-refresh:hover:not(:disabled) {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(29, 78, 216, 0.34);
}

.mapa-btn-refresh:disabled {
    opacity: 0.65;
    cursor: not-allowed;
}

.predio-wrapper {
    background: #e2e8f0;
    border: 3px solid #cbd5e1;
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 20px 45px -18px rgba(15, 23, 42, 0.28);
    margin-bottom: 28px;
}

.predio-roof-banner {
    background: linear-gradient(180deg, #ffffff 0%, #f1f5f9 100%);
    border-bottom: 4px solid #1e3a8a;
    padding: 18px 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    text-align: center;
}

.predio-roof-cross {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: #1e3a8a;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
    font-weight: 900;
    box-shadow: 0 6px 14px rgba(30, 58, 138, 0.28);
    flex-shrink: 0;
}

.predio-roof-title {
    font-size: 1.35rem;
    font-weight: 900;
    color: #1e3a8a;
    letter-spacing: 0.02em;
    line-height: 1.1;
}

.predio-roof-sub {
    font-size: 0.78rem;
    font-weight: 800;
    color: #334155;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-top: 2px;
}

.predio-andares-stack {
    display: flex;
    flex-direction: column;
    gap: 6px;
    padding: 10px;
    background: #cbd5e1;
}

.predio-andar-row {
    display: grid;
    grid-template-columns: 112px minmax(0, 1fr);
    gap: 8px;
    align-items: stretch;
}

@media (max-width: 820px) {
    .predio-andar-row {
        grid-template-columns: 1fr;
    }
}

.andar-badge-col {
    border-radius: 12px;
    padding: 12px 8px;
    color: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    font-weight: 900;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.25), 0 4px 10px rgba(15, 23, 42, 0.18);
    background: linear-gradient(160deg, #1e3a8a 0%, #172554 100%);
}

.andar-badge-col.is-terreo {
    background: linear-gradient(160deg, #b45309 0%, #78350f 100%);
}

.andar-badge-col.is-subsolo {
    background: linear-gradient(160deg, #b91c1c 0%, #7f1d1d 100%);
}

.andar-badge-num {
    font-size: 1.15rem;
    line-height: 1.1;
    letter-spacing: -0.02em;
}

.andar-badge-sub {
    font-size: 0.65rem;
    opacity: 0.85;
    margin-top: 4px;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
}

.andar-blocos-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 8px;
}

.predio-bloco-box {
    background: #1e293b;
    border-radius: 12px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    border: 1px solid rgba(255, 255, 255, 0.12);
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.14);
}

.bloco-header-bar {
    padding: 6px 12px;
    font-size: 0.74rem;
    font-weight: 900;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #ffffff;
    text-align: center;
    background: #1e3a8a;
}

.bloco-header-bar.bl-BLOCO_A { background: linear-gradient(90deg, #1e3a8a, #1d4ed8); }
.bloco-header-bar.bl-BLOCO_B { background: linear-gradient(90deg, #365314, #4d7c0f); }
.bloco-header-bar.bl-BLOCO_C { background: linear-gradient(90deg, #9a3412, #c2410c); }
.bloco-header-bar.bl-BLOCO_D { background: linear-gradient(90deg, #581c87, #7e22ce); }
.bloco-header-bar.bl-BLOCO_E { background: linear-gradient(90deg, #115e59, #0f766e); }
.bloco-header-bar.bl-EMERGENCIA { background: linear-gradient(90deg, #991b1b, #dc2626); }
.bloco-header-bar.bl-CENTRO_CIRURGICO { background: linear-gradient(90deg, #065f46, #059669); }
.bloco-header-bar.bl-UTI { background: linear-gradient(90deg, #312e81, #4338ca); }
.bloco-header-bar.bl-GERAL { background: linear-gradient(90deg, #334155, #475569); }

.bloco-unidades-list {
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    flex: 1;
    background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
}

.unidade-room-card {
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    border-left-width: 5px;
    border-radius: 10px;
    padding: 10px 11px;
    cursor: pointer;
    transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.unidade-room-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.12);
}

.unidade-room-card.risco-BAIXO { border-left-color: #10b981; }
.unidade-room-card.risco-MEDIO { border-left-color: #f59e0b; background: #fffbeb; }
.unidade-room-card.risco-ALTO  { border-left-color: #ef4444; background: #fef2f2; }
.unidade-room-card.risco-PENDENTE { border-left-color: #94a3b8; background: #f8fafc; opacity: 0.92; }

.room-top-line {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 6px;
}

.room-name {
    font-size: 0.78rem;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
}

.room-badge {
    font-size: 0.64rem;
    font-weight: 800;
    padding: 2px 7px;
    border-radius: 999px;
    white-space: nowrap;
    flex-shrink: 0;
    font-variant-numeric: tabular-nums;
}

.room-badge.ok { background: #d1fae5; color: #065f46; }
.room-badge.warn { background: #fef3c7; color: #92400e; }
.room-badge.crit { background: #fee2e2; color: #991b1b; }
.room-badge.pend { background: #e2e8f0; color: #475569; }

.room-conduta-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 8px;
    border-radius: 7px;
    background: #eff6ff;
    border: 1px solid #93c5fd;
    color: #1e40af;
    font-size: 0.68rem;
    font-weight: 700;
    line-height: 1.2;
}

.room-metrics-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 4px;
    background: rgba(241, 245, 249, 0.85);
    border-radius: 7px;
    padding: 5px 6px;
    text-align: center;
}

.room-metric-cell span {
    display: block;
    font-size: 0.6rem;
    font-weight: 700;
    color: #64748b;
    text-transform: uppercase;
}

.room-metric-cell strong {
    font-size: 0.78rem;
    font-weight: 800;
    color: #0f172a;
    font-variant-numeric: tabular-nums;
}

.room-progress-bar {
    width: 100%;
    height: 5px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.room-progress-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.3s ease;
}

.matriz-board-card {
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 18px 38px -15px rgba(15, 23, 42, 0.45);
    color: #f8fafc;
}

.matriz-board-header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding-bottom: 14px;
    margin-bottom: 16px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.16);
}

.matriz-board-kicker {
    display: block;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: #38bdf8;
}

.matriz-board-title {
    margin: 2px 0 0 0;
    font-size: 1.05rem;
    font-weight: 800;
    color: #ffffff;
}

.matriz-dots-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(168px, 1fr));
    gap: 10px;
}

.matriz-dot-node {
    appearance: none;
    background: #162033;
    border: 1.5px solid #334155;
    border-radius: 14px;
    padding: 10px 10px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    cursor: pointer;
    transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease;
    text-align: center;
}

.matriz-dot-node:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.42);
    z-index: 2;
}

.matriz-dot-node.is-below-75 {
    opacity: 0.48;
}

.dot-node-top {
    display: inline-flex;
    align-items: center;
    gap: 5px;
}

.dot-circle-indicator {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
}

.dot-risk-tag {
    font-size: 0.62rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.03em;
}

.dot-cols-stage {
    width: 100%;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 9px;
    padding: 6px 6px 5px 6px;
}

.dot-cols-stage.single-col {
    grid-template-columns: 1fr;
}

.dot-cols-stage.single-col .dot-col-track {
    width: 24px;
}

.dot-col-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
}

.dot-col-val {
    font-size: 0.74rem;
    font-weight: 800;
    font-variant-numeric: tabular-nums;
    line-height: 1;
}

.dot-col-track {
    width: 16px;
    height: 36px;
    background: rgba(30, 41, 59, 0.95);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 5px;
    display: flex;
    align-items: flex-end;
    overflow: hidden;
    padding: 1px;
}

.dot-col-fill {
    width: 100%;
    border-radius: 3px;
    transition: height 0.3s ease;
}

.dot-col-lbl {
    font-size: 0.54rem;
    font-weight: 800;
    color: #94a3b8;
    letter-spacing: 0.03em;
    line-height: 1;
}

.dot-node-label {
    font-size: 0.7rem;
    font-weight: 700;
    color: #f1f5f9;
    line-height: 1.25;
    width: 100%;
    min-height: 2.5em;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    word-break: break-word;
}

.matriz-conduta-pill {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 3px 8px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.28);
    border: 1px solid rgba(96, 165, 250, 0.65);
    color: #93c5fd;
    font-size: 0.63rem;
    font-weight: 800;
    letter-spacing: 0.02em;
    width: 100%;
    margin-top: 2px;
}

.matriz-dot-node.risco-borda-ALTO {
    border-color: rgba(239, 68, 68, 0.85);
    box-shadow: inset 0 0 0 1px rgba(239, 68, 68, 0.24);
}

.matriz-dot-node.risco-borda-MEDIO {
    border-color: rgba(245, 158, 11, 0.82);
    box-shadow: inset 0 0 0 1px rgba(245, 158, 11, 0.2);
}

.matriz-dot-node.risco-borda-BAIXO {
    border-color: rgba(16, 185, 129, 0.78);
    box-shadow: inset 0 0 0 1px rgba(16, 185, 129, 0.18);
}

.matriz-dot-node.risco-borda-PENDENTE {
    background: rgba(30, 41, 59, 0.55);
    border-color: #334155;
    opacity: 0.75;
}

.ro-check-card,
.ro-radio-row {
    min-height: 44px;
    display: flex;
    align-items: center;
    gap: 9px;
    padding: 10px 12px;
    border-radius: 10px;
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    font-size: 0.84rem;
    font-weight: 700;
    color: #0f172a;
    cursor: pointer;
    transition: border-color 0.15s ease, background-color 0.15s ease, color 0.15s ease;
}

.ro-check-card:hover,
.ro-radio-row:hover {
    border-color: #2563eb;
    background: #eff6ff;
}

.ro-check-card:has(input:checked),
.ro-radio-row:has(input:checked) {
    border-color: #1d4ed8;
    background: #eff6ff;
    color: #1e3a8a;
}

.ro-check-card input[type="checkbox"],
.ro-radio-row input[type="radio"] {
    width: 16px;
    height: 16px;
    accent-color: #1d4ed8;
    cursor: pointer;
    flex-shrink: 0;
}

.unidade-room-card.risco-ADEQUADO {
    border-left-color: #2563eb;
    background: #eff6ff;
}

.room-badge.info {
    background: #dbeafe;
    color: #1e40af;
}

.matriz-dot-node.risco-borda-ADEQUADO {
    border-color: rgba(37, 99, 235, 0.8);
    box-shadow: inset 0 0 0 1px rgba(37, 99, 235, 0.22);
}
```

### Arquivo: `app/views/css/programacao_assistencial.css`
```css
.prog-wrapper {
    max-width: 960px;
    margin: 0 auto;
}

.prog-card-main {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 18px;
    padding: 24px 28px;
    box-shadow: 0 6px 24px -8px rgba(15, 23, 42, 0.07);
}

.prog-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 14px;
    padding-bottom: 18px;
    border-bottom: 1px solid #f1f5f9;
}

.prog-header-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.prog-header-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: rgba(16, 185, 129, 0.12);
    color: #059669;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.prog-title {
    margin: 0;
    font-size: 1.18rem;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.2px;
}

.prog-subtitle {
    margin: 2px 0 0 0;
    font-size: 0.8rem;
    color: #64748b;
}

.prog-header-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.prog-sync-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 12px;
    border-radius: 999px;
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    color: #15803d;
    font-size: 0.75rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
}

.prog-sync-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #16a34a;
}

.prog-progress-wrap {
    margin-top: 18px;
    padding: 14px 16px;
    border-radius: 14px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
}

.prog-progress-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 8px;
}

.prog-progress-label {
    font-size: 0.82rem;
    font-weight: 700;
    color: #0f172a;
}

.prog-progress-badge {
    font-size: 0.75rem;
    font-weight: 800;
    color: #059669;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    padding: 3px 10px;
    border-radius: 999px;
    font-variant-numeric: tabular-nums;
}

.prog-progress-track {
    width: 100%;
    height: 9px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.prog-progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #10b981, #059669);
    border-radius: 999px;
    transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.prog-edit-banner {
    margin-top: 14px;
    padding: 10px 14px;
    border-radius: 10px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.8rem;
    font-weight: 600;
}

.prog-section {
    padding: 20px 0;
}

.prog-section-title {
    font-size: 0.98rem;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 14px;
}

.prog-grid-step1 {
    display: grid;
    grid-template-columns: 2fr 1.1fr 1.3fr;
    gap: 14px;
    align-items: end;
}

.prog-grid-2-step2 {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
    align-items: start;
}

@media (max-width: 780px) {
    .prog-grid-step1,
    .prog-grid-2-step2 {
        grid-template-columns: 1fr;
    }
}

.prog-field {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.prog-field label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #475569;
}

.prog-input-pill {
    width: 100%;
    min-height: 42px;
    padding: 10px 14px;
    border-radius: 999px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    font-size: 0.88rem;
    font-weight: 600;
    color: #0f172a;
    outline: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease, background-color 0.16s ease;
}

.prog-input-pill:hover:not(:disabled) {
    border-color: #94a3b8;
}

.prog-input-pill:focus {
    border-color: #10b981;
    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.16);
}

.prog-input-pill:focus-visible,
.prog-turno-btn:focus-visible,
.prog-card-action-btn:focus-visible,
.pasta-data-header:focus-visible,
.prog-bento-card:focus-visible,
.prog-btn-del:focus-visible {
    outline: 3px solid rgba(2, 132, 199, 0.42);
    outline-offset: 2px;
}

@keyframes progShakeError {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-4px); }
    75% { transform: translateX(4px); }
}

.prog-field-error {
    border-color: #ef4444 !important;
    background-color: #fef2f2 !important;
    box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.18) !important;
    animation: progShakeError 0.25s ease;
}

.prog-turno-switch {
    display: inline-flex;
    min-height: 42px;
    background: #f1f5f9;
    padding: 4px;
    border-radius: 999px;
    border: 1px solid #e2e8f0;
    gap: 4px;
}

.prog-turno-btn {
    flex: 1;
    min-height: 34px;
    border: none;
    background: transparent;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    color: #64748b;
    cursor: pointer;
    transition: background-color 0.16s ease, color 0.16s ease, box-shadow 0.16s ease;
}

.prog-turno-btn:hover {
    color: #0f172a;
}

.prog-turno-btn.active {
    background: #ffffff;
    color: #0f172a;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.08);
}

.prog-autocomplete-wrap {
    position: relative;
    width: 100%;
}

.prog-autocomplete-results {
    display: none;
    position: absolute;
    top: calc(100% + 4px);
    left: 0;
    right: 0;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 14px;
    box-shadow: 0 12px 28px -6px rgba(15, 23, 42, 0.16);
    max-height: 220px;
    overflow-y: auto;
    z-index: 50;
}

.prog-autocomplete-item {
    min-height: 42px;
    padding: 10px 14px;
    cursor: pointer;
    border-bottom: 1px solid #f1f5f9;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 2px;
    transition: background-color 0.14s ease;
}

.prog-autocomplete-item:last-child {
    border-bottom: none;
}

.prog-autocomplete-item:hover {
    background: #ecfdf5;
}

.prog-autocomplete-item strong {
    font-size: 0.84rem;
    color: #0f172a;
}

.prog-autocomplete-item span {
    font-size: 0.74rem;
    color: #64748b;
}

.prog-chips-list {
    display: flex;
    flex-direction: column;
    gap: 6px;
    margin-top: 8px;
}

.prog-enf-chip {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 8px 12px;
    border-radius: 12px;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
}

.prog-enf-chip strong {
    display: block;
    font-size: 0.82rem;
    color: #065f46;
}

.prog-enf-chip span {
    display: block;
    font-size: 0.72rem;
    color: #059669;
}

.prog-enf-chip button {
    border: none;
    background: rgba(6, 95, 70, 0.12);
    color: #065f46;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    font-size: 1rem;
    font-weight: 800;
    line-height: 1;
    cursor: pointer;
    flex-shrink: 0;
    transition: background-color 0.15s ease, color 0.15s ease;
}

.prog-enf-chip button:hover {
    background: #dc2626;
    color: #ffffff;
}

.prog-rem-choice-card {
    position: relative;
    cursor: pointer;
}

.prog-rem-choice-card.is-locked {
    opacity: 0.45;
    pointer-events: none;
    cursor: not-allowed;
}

.prog-rem-choice-card input[type="radio"] {
    position: absolute;
    opacity: 0;
    pointer-events: none;
}

.prog-rem-choice-body {
    min-height: 46px;
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 14px 16px;
    border-radius: 14px;
    border: 1.5px solid #e2e8f0;
    background: #ffffff;
    transition: border-color 0.16s ease, background-color 0.16s ease, box-shadow 0.16s ease, transform 0.15s ease;
}

.prog-rem-choice-card:hover .prog-rem-choice-body {
    border-color: #94a3b8;
    background: #f8fafc;
    transform: translateY(-1px);
}

.prog-rem-choice-card.choice-neutral input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #475569;
    background: #f1f5f9;
    box-shadow: 0 4px 12px -2px rgba(71, 85, 105, 0.15);
}

.prog-rem-choice-card.choice-out input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #ef4444;
    background: #fef2f2;
    box-shadow: 0 4px 14px -2px rgba(239, 68, 68, 0.22);
}

.prog-rem-choice-card.choice-in input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #10b981;
    background: #ecfdf5;
    box-shadow: 0 4px 14px -2px rgba(16, 185, 129, 0.22);
}

.prog-rem-choice-card.choice-he input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #2563eb;
    background: #eff6ff;
    box-shadow: 0 4px 14px -2px rgba(37, 99, 235, 0.22);
}

.prog-rem-choice-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.prog-rem-choice-icon.icon-neutral { background: #f1f5f9; color: #475569; }
.prog-rem-choice-icon.icon-out { background: #fee2e2; color: #dc2626; }
.prog-rem-choice-icon.icon-in { background: #d1fae5; color: #059669; }
.prog-rem-choice-icon.icon-he { background: #dbeafe; color: #1d4ed8; }

.prog-rem-choice-body strong {
    display: block;
    font-size: 0.9rem;
    color: #0f172a;
}

.prog-rem-choice-body span {
    display: block;
    font-size: 0.74rem;
    color: #64748b;
    margin-top: 1px;
}

.prog-card-action-btn {
    width: 100%;
    min-height: 42px;
    border-radius: 999px;
    border: none;
    font-size: 0.84rem;
    font-weight: 700;
    color: #ffffff;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    cursor: pointer;
    transition: transform 0.15s ease, box-shadow 0.18s ease, background 0.18s ease;
}

.prog-card-action-btn:hover {
    transform: translateY(-1px);
}

.prog-card-action-btn.btn-state-out {
    background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%);
    box-shadow: 0 4px 12px -2px rgba(220, 38, 38, 0.32);
}

.prog-card-action-btn.btn-state-out:hover {
    background: linear-gradient(135deg, #b91c1c 0%, #dc2626 100%);
}

.prog-card-action-btn.btn-state-in {
    background: linear-gradient(135deg, #059669 0%, #10b981 100%);
    box-shadow: 0 4px 12px -2px rgba(5, 150, 105, 0.32);
}

.prog-card-action-btn.btn-state-in:hover {
    background: linear-gradient(135deg, #047857 0%, #059669 100%);
}

.prog-card-action-btn.btn-state-confirmed {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    box-shadow: 0 4px 12px -2px rgba(30, 58, 138, 0.32) !important;
}

.prog-remanejamento-box {
    margin-top: 14px;
    padding: 18px;
    border-radius: 16px;
    border: 1.5px solid #e2e8f0;
    background: #f8fafc;
}

.prog-remanejamento-box.mode-he {
    background: #f8fbff;
    border-color: #bfdbfe;
}

.prog-rem-box-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
}

.prog-mode-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 800;
    letter-spacing: 0.03em;
}

.prog-mode-badge.badge-he {
    background: #dbeafe;
    color: #1e40af;
    border: 1px solid #93c5fd;
}

.prog-rem-hint {
    font-size: 0.76rem;
    color: #64748b;
    font-weight: 500;
}

.prog-control-h {
    height: 42px;
    box-sizing: border-box;
}

.prog-lista-header {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    color: #64748b;
    margin-bottom: 8px;
}

.prog-rem-items {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.prog-rem-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 11px 14px;
    border-radius: 12px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left-width: 4px;
}

.prog-rem-row.row-out { border-left-color: #ef4444; background: #fffafa; }
.prog-rem-row.row-in { border-left-color: #10b981; background: #f6fef9; }

.prog-rem-row-left {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}

.prog-rem-tag {
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 800;
    white-space: nowrap;
}

.prog-rem-tag.tag-out { background: #fee2e2; color: #b91c1c; }
.prog-rem-tag.tag-in { background: #d1fae5; color: #065f46; }

.prog-rem-dest {
    font-size: 0.85rem;
    color: #1e293b;
}

.prog-btn-del {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    color: #64748b;
    cursor: pointer;
    width: 36px;
    height: 36px;
    border-radius: 9px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: border-color 0.15s ease, background-color 0.15s ease, color 0.15s ease;
}

.prog-btn-del:hover {
    color: #dc2626;
    border-color: #fca5a5;
    background: #fef2f2;
}

.prog-resumo-contexto {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1.5fr;
    gap: 12px;
}

@media (max-width: 780px) {
    .prog-resumo-contexto {
        grid-template-columns: 1fr;
    }
}

.prog-resumo-lbl {
    display: block;
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    color: #059669;
}

.prog-resumo-contexto strong {
    display: block;
    font-size: 0.86rem;
    color: #0f172a;
    margin-top: 2px;
}

.prog-equipe-cards {
    margin-top: 14px;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
}

.prog-mini-stat {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 12px 14px;
}

.prog-mini-stat.stat-highlight {
    background: #ecfdf5;
    border-color: #a7f3d0;
}

.prog-mini-lbl {
    display: block;
    font-size: 0.75rem;
    color: #64748b;
    font-weight: 600;
}

.prog-mini-val {
    display: block;
    font-size: 1.35rem;
    font-weight: 800;
    color: #0f172a;
    margin-top: 4px;
    font-variant-numeric: tabular-nums;
}

.val-red { color: #dc2626; }
.val-green { color: #059669; }
.val-blue { color: #059669; }

.prog-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 12px;
}

.prog-kpi-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 14px 16px;
}

.prog-kpi-lbl {
    display: block;
    font-size: 0.76rem;
    color: #64748b;
    font-weight: 600;
}

.prog-kpi-val {
    display: block;
    font-size: 1.45rem;
    font-weight: 800;
    color: #0f172a;
    margin-top: 4px;
    font-variant-numeric: tabular-nums;
}

.prog-ocupacao-bar-wrap {
    margin-top: 16px;
}

.prog-ocupacao-top {
    display: flex;
    justify-content: space-between;
    font-size: 0.8rem;
    font-weight: 600;
    color: #475569;
    margin-bottom: 6px;
    font-variant-numeric: tabular-nums;
}

.prog-ocupacao-track {
    width: 100%;
    height: 10px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.prog-ocupacao-fill {
    height: 100%;
    background: #10b981;
    border-radius: 999px;
    transition: width 0.35s cubic-bezier(0.4, 0, 0.2, 1);
}

.prog-footer-actions {
    display: flex;
    justify-content: flex-end;
    padding-top: 16px;
    border-top: 1px solid #f1f5f9;
}

.prog-footer-between {
    justify-content: space-between !important;
    gap: 10px;
}

.prog-bento-grid {
    margin-top: 20px;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 14px;
}

.prog-bento-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 16px 18px;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    gap: 12px;
    transition: transform 0.16s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.18s ease, border-color 0.18s ease;
}

.prog-bento-card:hover {
    transform: translateY(-2px);
    border-color: #10b981;
    box-shadow: 0 10px 24px -8px rgba(16, 185, 129, 0.22);
}

.prog-bento-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.prog-bento-date {
    font-size: 1.05rem;
    font-weight: 800;
    color: #0f172a;
    font-variant-numeric: tabular-nums;
}

.prog-bento-turno {
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.03em;
}

.prog-bento-turno.turno-diurno { background: #fef3c7; color: #b45309; }
.prog-bento-turno.turno-noturno { background: #e0e7ff; color: #3730a3; }

.prog-bento-unidade {
    font-size: 0.84rem;
    font-weight: 700;
    color: #334155;
    line-height: 1.3;
}

.prog-bento-metrics {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    padding: 10px 12px;
    border-radius: 12px;
    background: #f8fafc;
    border: 1px solid #f1f5f9;
}

.prog-bento-metrics small {
    display: block;
    font-size: 0.7rem;
    color: #64748b;
    font-weight: 600;
}

.prog-bento-metrics strong {
    display: block;
    font-size: 0.92rem;
    font-weight: 800;
    color: #0f172a;
    margin-top: 2px;
    font-variant-numeric: tabular-nums;
}

.prog-bento-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.75rem;
    font-weight: 700;
    color: #059669;
    padding-top: 4px;
    border-top: 1px solid #f1f5f9;
}

.pastas-datas-stack {
    display: flex;
    flex-direction: column;
    gap: 18px;
    margin-top: 14px;
}

.pasta-data-wrapper {
    position: relative;
    padding-top: 14px;
}

.pasta-data-tab {
    position: absolute;
    top: 0;
    left: 14px;
    height: 26px;
    padding: 0 16px 0 12px;
    background: linear-gradient(180deg, #dbeafe 0%, #bfdbfe 100%);
    border: 1.5px solid #93c5fd;
    border-bottom: none;
    border-radius: 10px 14px 0 0;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.72rem;
    font-weight: 800;
    color: #1e3a8a;
    letter-spacing: 0.03em;
    z-index: 2;
    box-shadow: 0 -2px 6px rgba(30, 58, 138, 0.06);
    font-variant-numeric: tabular-nums;
}

.pasta-data-wrapper.is-open .pasta-data-tab {
    background: linear-gradient(180deg, #2563eb 0%, #1d4ed8 100%);
    border-color: #1d4ed8;
    color: #ffffff;
}

.pasta-data-body {
    background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
    border: 1.5px solid #cbd5e1;
    border-radius: 16px;
    box-shadow: 0 8px 20px -10px rgba(15, 23, 42, 0.12), inset 0 1px 0 #ffffff;
    overflow: hidden;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.pasta-data-wrapper.is-open .pasta-data-body {
    border-color: #93c5fd;
    box-shadow: 0 12px 26px -10px rgba(37, 99, 235, 0.16);
}

.pasta-data-header {
    width: 100%;
    min-height: 68px;
    border: none;
    background: transparent;
    padding: 16px 18px 14px 18px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    cursor: pointer;
    text-align: left;
    transition: background-color 0.16s ease;
}

.pasta-data-header:hover {
    background: rgba(239, 246, 255, 0.75);
}

.pasta-header-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.pasta-folder-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1d4ed8;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: background-color 0.2s ease, border-color 0.2s ease, color 0.2s ease;
}

.pasta-data-wrapper.is-open .pasta-folder-icon {
    background: #1d4ed8;
    border-color: #1d4ed8;
    color: #ffffff;
}

.pasta-data-titulo {
    font-size: 1rem;
    font-weight: 900;
    color: #0f172a;
    line-height: 1.2;
}

.pasta-data-sub {
    font-size: 0.76rem;
    font-weight: 600;
    color: #64748b;
    margin-top: 2px;
}

.pasta-header-right {
    display: flex;
    align-items: center;
    gap: 10px;
}

.pasta-qtd-pill {
    padding: 4px 11px;
    border-radius: 999px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.75rem;
    font-weight: 800;
    font-variant-numeric: tabular-nums;
}

.pasta-chevron {
    color: #475569;
    transition: transform 0.22s ease, color 0.22s ease;
}

.pasta-data-wrapper.is-open .pasta-chevron {
    transform: rotate(180deg);
    color: #1d4ed8;
}

.pasta-data-content {
    padding: 4px 18px 18px 18px;
    border-top: 1px dashed #cbd5e1;
    background: #f8fafc;
}

.pasta-cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
    gap: 14px;
    margin-top: 14px;
}

@media (max-width: 640px) {
    .prog-card-main {
        padding: 18px 14px;
    }

    .pasta-cards-grid {
        grid-template-columns: 1fr;
    }
}
```

### Arquivo: `app/views/css/responsive_ui.css`
```css
html,
body {
    max-width: 100%;
    overflow-x: hidden;
    scroll-behavior: smooth;
}

.btn,
.input-control,
.select-control {
    min-height: 40px;
}

.btn.btn-sm {
    min-height: 36px;
}

.btn:focus-visible,
.input-control:focus-visible,
.select-control:focus-visible,
.textarea-control:focus-visible,
.glass-nav-btn:focus-visible,
.cg-hub-card:focus-visible,
.user-glass-card:focus-visible,
.btn-logout:focus-visible,
.btn-logout-mobile:focus-visible {
    outline: 3px solid rgba(2, 132, 199, 0.45);
    outline-offset: 2px;
}

.acoes-row {
    gap: 8px;
}

.acoes-row .btn-danger,
.modal-actions .btn-danger {
    margin-left: 8px;
}

.mobile-topbar-actions {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
}

.btn-logout-mobile {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    min-height: 36px;
    padding: 6px 12px;
    border-radius: 9px;
    background: rgba(239, 68, 68, 0.25);
    border: 1px solid rgba(252, 165, 165, 0.6);
    color: #ffffff;
    font-size: 0.76rem;
    font-weight: 700;
    text-decoration: none;
    transition: background-color 0.18s ease, border-color 0.18s ease;
}

.btn-logout-mobile:hover,
.btn-logout-mobile:active {
    background: #dc2626;
    border-color: #dc2626;
}

@media (max-width: 920px) {
    .mobile-topbar {
        gap: 10px;
    }

    .mobile-topbar-title {
        flex: 1;
        min-width: 0;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        text-align: center;
    }

    .panel {
        padding: 16px 14px;
        border-radius: 16px;
    }

    .panel-header {
        flex-direction: column;
        align-items: stretch;
        gap: 12px;
    }

    .filters-row,
    .toolbar-group-filters,
    .toolbar-group-actions {
        width: 100%;
        flex-direction: column;
        align-items: stretch;
    }

    .filters-row .input-control,
    .filters-row .select-control,
    .filters-row .btn,
    .toolbar-group-filters .input-control,
    .toolbar-group-filters .select-control,
    .toolbar-group-actions .btn {
        width: 100% !important;
        max-width: 100% !important;
        min-width: 0 !important;
        min-height: 42px;
    }

    .kpi-grid-root {
        grid-template-columns: 1fr !important;
    }
}

@media (max-width: 768px) {
    .table-wrapper,
    .cg-table-wrap {
        border: none !important;
        background: transparent !important;
        overflow: visible !important;
    }

    table.auto-responsive-table,
    table.auto-responsive-table thead,
    table.auto-responsive-table tbody,
    table.auto-responsive-table th,
    table.auto-responsive-table td,
    table.auto-responsive-table tr {
        display: block;
        width: 100%;
    }

    table.auto-responsive-table thead {
        position: absolute;
        width: 1px;
        height: 1px;
        overflow: hidden;
        clip: rect(0, 0, 0, 0);
        white-space: nowrap;
    }

    table.auto-responsive-table tbody {
        display: flex;
        flex-direction: column;
        gap: 12px;
    }

    table.auto-responsive-table tbody tr {
        background: #ffffff;
        border: 1.5px solid #e2e8f0;
        border-radius: 14px;
        padding: 12px 14px;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
    }

    table.auto-responsive-table tbody td {
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 12px;
        padding: 8px 0;
        border-bottom: 1px solid #f1f5f9;
        text-align: right;
        font-size: 0.82rem;
        white-space: normal !important;
        word-break: break-word;
    }

    table.auto-responsive-table tbody td:last-child {
        border-bottom: none;
        padding-bottom: 2px;
    }

    table.auto-responsive-table tbody td::before {
        content: attr(data-label);
        font-size: 0.7rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.03em;
        color: #64748b;
        text-align: left;
        flex-shrink: 0;
        max-width: 44%;
        padding-top: 2px;
    }

    table.auto-responsive-table tbody td[colspan] {
        display: block;
        text-align: center;
        padding: 18px 8px;
        border-bottom: none;
    }

    table.auto-responsive-table tbody td[colspan]::before {
        content: none;
        display: none;
    }

    table.auto-responsive-table tbody td.td-actions-cell {
        align-items: center;
        padding-top: 10px;
    }

    table.auto-responsive-table tbody td.td-actions-cell > * {
        display: inline-flex;
        flex-wrap: wrap;
        justify-content: flex-end;
        gap: 8px;
    }

    .modal-backdrop {
        padding: 10px;
    }

    .modal-card,
    .modal-card.modal-lg,
    .modal-card.modal-md {
        width: 100% !important;
        max-width: 100% !important;
        max-height: 92dvh !important;
        padding: 18px 14px !important;
        border-radius: 16px !important;
    }

    .modal-header {
        flex-direction: column;
        align-items: stretch;
        gap: 10px;
    }

    .modal-actions {
        flex-direction: column-reverse;
        align-items: stretch;
        gap: 10px;
    }

    .acoes-row .btn-danger,
    .modal-actions .btn-danger {
        margin-left: 0;
    }

    .modal-actions .btn {
        width: 100%;
        min-height: 44px;
    }

    .mp-senha-grid {
        grid-template-columns: 1fr !important;
    }
}

@media (max-width: 520px) {
    .premium-kpi-panel {
        padding: 16px 14px;
        border-radius: 18px;
    }

    .premium-kpi-rings {
        gap: 14px;
    }

    .premium-kpi-ring-card {
        width: 112px;
        height: 112px;
        padding: 8px;
    }

    .premium-kpi-num {
        font-size: 1.35rem !important;
    }

    .premium-kpi-lbl {
        font-size: 0.66rem !important;
    }

    .choice-cards-grid,
    .role-option-grid {
        grid-template-columns: 1fr !important;
    }

    .toast {
        left: 14px;
        right: 14px;
        bottom: 14px;
        max-width: none;
    }
}
```

### Arquivo: `app/views/css/solicitacoes_he.css`
```css
.sol-he-toolbar {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 18px 22px;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 14px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
}

.sol-he-title-wrap {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.sol-he-title-row {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.sol-he-live-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 11px;
    border-radius: 999px;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    color: #065f46;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.02em;
}

.sol-he-live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10b981;
}

.sol-he-subtitle {
    font-size: 0.8rem;
    color: #64748b;
}

.sol-he-filters {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}

.sol-he-check-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    min-height: 40px;
    padding: 0 14px;
    border-radius: 10px;
    background: #eff6ff;
    border: 1.5px solid #bfdbfe;
    color: #1e3a8a;
    font-size: 0.8rem;
    font-weight: 700;
    cursor: pointer;
    transition: border-color 0.16s ease, background-color 0.16s ease;
}

.sol-he-check-pill:hover {
    border-color: #2563eb;
    background: #dbeafe;
}

.sol-he-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(430px, 1fr));
    gap: 16px;
}

@media (max-width: 540px) {
    .sol-he-grid {
        grid-template-columns: 1fr;
    }
}

.sol-he-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    box-shadow: 0 4px 14px -4px rgba(15, 23, 42, 0.05);
    transition: border-color 0.18s ease, box-shadow 0.18s ease, transform 0.18s ease;
}

.sol-he-card:hover {
    border-color: #93c5fd;
    box-shadow: 0 10px 24px -8px rgba(30, 58, 138, 0.12);
}

.sol-he-card.is-mine {
    border-top: 4px solid #1e3a8a;
}

.sol-he-card-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 10px;
}

.sol-he-unit-name {
    font-size: 0.98rem;
    font-weight: 800;
    color: #1e3a8a;
    line-height: 1.25;
}

.sol-he-meta-line {
    font-size: 0.77rem;
    color: #64748b;
    font-weight: 600;
    margin-top: 3px;
    font-variant-numeric: tabular-nums;
}

.sol-he-badges {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
    justify-content: flex-end;
}

.sol-he-qty-pill {
    padding: 4px 10px;
    border-radius: 999px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.72rem;
    font-weight: 800;
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
}

.sol-he-dest-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 9px 12px;
    font-size: 0.78rem;
    color: #334155;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 6px;
}

.sol-he-mine-tag {
    padding: 2px 8px;
    border-radius: 999px;
    background: #dbeafe;
    color: #1e40af;
    font-size: 0.68rem;
    font-weight: 800;
}

.sol-he-items-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.sol-he-item-row {
    border-radius: 12px;
    padding: 11px 13px;
    border: 1px solid #e2e8f0;
    background: #f8fafc;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
}

.sol-he-item-row.st-APROVADA {
    background: #ecfdf5;
    border-color: #a7f3d0;
}

.sol-he-item-row.st-RECUSADA {
    background: #fef2f2;
    border-color: #fecaca;
}

.sol-he-item-info {
    display: flex;
    flex-direction: column;
    gap: 3px;
    flex: 1;
    min-width: 190px;
}

.sol-he-item-title {
    font-size: 0.81rem;
    font-weight: 700;
    color: #0f172a;
}

.sol-he-item-sub {
    font-size: 0.73rem;
    color: #64748b;
}

.sol-he-item-conduta-tag {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    margin-top: 3px;
    padding: 4px 9px;
    border-radius: 8px;
    background: #fee2e2;
    border: 1px solid #fca5a5;
    color: #991b1b;
    font-size: 0.73rem;
    font-weight: 800;
    width: fit-content;
}

.sol-he-item-actions {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    flex-shrink: 0;
}

.sol-he-btn-mini {
    min-height: 36px;
    padding: 0 14px;
    border-radius: 9px;
    font-size: 0.78rem;
    font-weight: 700;
    border: 1px solid transparent;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    transition: background-color 0.15s ease, border-color 0.15s ease, transform 0.15s ease;
}

.sol-he-btn-mini:hover {
    transform: translateY(-1px);
}

.sol-he-btn-mini:focus-visible {
    outline: 3px solid rgba(2, 132, 199, 0.45);
    outline-offset: 2px;
}

.sol-he-btn-mini.aprovar {
    background: #059669;
    color: #ffffff;
}

.sol-he-btn-mini.aprovar:hover {
    background: #047857;
}

.sol-he-btn-mini.recusar {
    background: #ffffff;
    color: #dc2626;
    border-color: #fca5a5;
}

.sol-he-btn-mini.recusar:hover {
    background: #fef2f2;
    border-color: #dc2626;
}

.sol-he-batch-bar {
    padding-top: 10px;
    border-top: 1px dashed #cbd5e1;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 10px;
    flex-wrap: wrap;
}

.sol-he-recusa-options {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
}

@media (max-width: 520px) {
    .sol-he-recusa-options {
        grid-template-columns: 1fr;
    }

    .sol-he-item-actions,
    .sol-he-batch-bar {
        width: 100%;
    }

    .sol-he-item-actions .sol-he-btn-mini,
    .sol-he-batch-bar .sol-he-btn-mini {
        flex: 1;
        min-height: 40px;
    }
}

.sol-he-recusa-card {
    position: relative;
    cursor: pointer;
    display: block;
}

.sol-he-recusa-card input[type="radio"] {
    position: absolute;
    opacity: 0;
    pointer-events: none;
}

.sol-he-recusa-card-body {
    min-height: 76px;
    border: 1.5px solid #e2e8f0;
    border-radius: 12px;
    padding: 12px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    gap: 4px;
    transition: border-color 0.16s ease, background-color 0.16s ease, box-shadow 0.16s ease;
}

.sol-he-recusa-card:hover .sol-he-recusa-card-body {
    border-color: #94a3b8;
    background: #f8fafc;
}

.sol-he-recusa-card input[type="radio"]:checked + .sol-he-recusa-card-body {
    border-color: #dc2626;
    background: #fef2f2;
    box-shadow: 0 4px 12px -2px rgba(220, 38, 38, 0.18);
}

.sol-he-recusa-card-body strong {
    font-size: 0.84rem;
    color: #0f172a;
}

.sol-he-recusa-card-body span {
    font-size: 0.73rem;
    color: #64748b;
    line-height: 1.35;
}

.sol-he-cc-origin-box {
    background: #fff1f2;
    border: 1.5px solid #fecdd3;
    border-radius: 12px;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}
```

### Arquivo: `app/views/css/visao_global.css`
```css
.gestores-global-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(265px, 1fr));
    gap: 16px;
}

.gestor-global-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 14px;
    cursor: pointer;
    transition: transform 0.18s cubic-bezier(0.4, 0, 0.2, 1), border-color 0.18s ease, box-shadow 0.18s ease;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}

.gestor-global-card:hover {
    transform: translateY(-3px);
    border-color: var(--funfarme-blue);
    box-shadow: 0 12px 26px rgba(30, 58, 138, 0.12);
}

.gestor-global-card:focus-visible,
.bento-person-card:focus-visible,
.timeline-entry:focus-visible {
    outline: 3px solid rgba(2, 132, 199, 0.45);
    outline-offset: 2px;
}

.gestor-global-nome {
    font-size: 0.98rem;
    font-weight: 800;
    color: var(--funfarme-blue);
    line-height: 1.3;
}

.gestor-global-sub {
    font-size: 0.75rem;
    color: var(--text-muted);
    font-weight: 600;
    margin-top: 2px;
    font-variant-numeric: tabular-nums;
}

.gestor-global-stats {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 2px;
}

.gestor-stat-box {
    border-radius: 11px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.gestor-stat-feitas {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    color: #065f46;
}

.gestor-stat-pend {
    background: #fffbeb;
    border: 1px solid #fde68a;
    color: #92400e;
}

.gestor-stat-num {
    font-size: 1.35rem;
    font-weight: 800;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.gestor-stat-lbl {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.02em;
}

.gestor-detalhe-banner {
    display: none;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 14px;
    padding: 13px 16px;
    margin-bottom: 14px;
    animation: fadeIn 0.18s ease;
}

.ocorrencias-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 11px 14px;
    margin-bottom: 18px;
}

.toolbar-group-filters {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    flex: 1;
    min-width: 240px;
}

.toolbar-group-filters .input-control {
    min-width: 240px;
    max-width: 340px;
    flex: 1;
}

.toolbar-group-actions {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.bento-ocorrencias-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: 16px;
}

.bento-person-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 20px 16px 16px 16px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 10px;
    cursor: pointer;
    position: relative;
    transition: transform 0.2s cubic-bezier(0.4, 0, 0.2, 1), border-color 0.2s ease, box-shadow 0.2s ease;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}

.bento-person-card:hover {
    transform: translateY(-4px);
    border-color: var(--funfarme-blue);
    box-shadow: 0 12px 26px rgba(30, 58, 138, 0.12);
}

.bento-person-card.card-movimentado {
    border: 2px solid #4f46e5;
    border-top: 5px solid #4f46e5;
    background: linear-gradient(180deg, #e0e7ff 0%, #eef2ff 24%, #ffffff 55%);
    box-shadow: 0 6px 18px rgba(79, 70, 229, 0.14);
}

.bento-movimentado-badge {
    width: 100%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    padding: 5px 10px;
    border-radius: 8px;
    background: #4f46e5;
    color: #ffffff;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.3px;
    text-transform: uppercase;
    box-shadow: 0 2px 6px rgba(79, 70, 229, 0.25);
}

.bento-status-dot {
    position: absolute;
    top: 13px;
    right: 13px;
    width: 10px;
    height: 10px;
    border-radius: 50%;
}

.dot-pendente {
    background: #f59e0b;
    box-shadow: 0 0 0 3px rgba(245, 158, 11, 0.22);
}

.dot-analisada {
    background: #10b981;
    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.22);
}

.bento-avatar-circle {
    width: 64px;
    height: 64px;
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s ease;
}

.bento-person-card:hover .bento-avatar-circle {
    transform: scale(1.06);
}

.avatar-masculino {
    background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
    color: #1e3a8a;
    border: 1.5px solid #93c5fd;
}

.avatar-feminino {
    background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 100%);
    color: #9d174d;
    border: 1.5px solid #f472b6;
}

.avatar-neutro {
    background: linear-gradient(135deg, #e2e8f0 0%, #cbd5e1 100%);
    color: #1e293b;
    border: 1.5px solid #94a3b8;
}

.avatar-analisada {
    box-shadow: inset 0 0 0 2px rgba(5, 150, 105, 0.45);
}

.bento-person-name {
    font-size: 0.9rem;
    font-weight: 800;
    color: var(--text-main);
    line-height: 1.3;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.bento-person-role {
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--text-muted);
    line-height: 1.3;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.bento-timeline {
    width: 100%;
    margin-top: 4px;
    padding: 10px 10px 10px 22px;
    border-radius: 12px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    display: flex;
    flex-direction: column;
    gap: 8px;
    position: relative;
    text-align: left;
}

.bento-timeline::before {
    content: "";
    position: absolute;
    left: 11px;
    top: 15px;
    bottom: 15px;
    width: 2px;
    background: #cbd5e1;
    border-radius: 2px;
}

.timeline-entry {
    min-height: 34px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    position: relative;
    padding: 5px 8px;
    border-radius: 8px;
    border: 1px solid transparent;
    cursor: pointer;
    transition: background-color 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease, transform 0.16s ease;
}

.timeline-entry:hover {
    background: #dbeafe;
    border-color: #60a5fa;
    box-shadow: 0 2px 8px rgba(30, 58, 138, 0.14);
    transform: translateX(2px);
}

.timeline-entry:hover .timeline-date {
    color: #1e3a8a;
}

.timeline-entry::before {
    content: "";
    position: absolute;
    left: -14px;
    top: 50%;
    transform: translateY(-50%);
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--funfarme-blue);
    border: 2px solid #ffffff;
    box-shadow: 0 0 0 1px var(--funfarme-blue);
}

.timeline-date {
    font-size: 0.75rem;
    font-weight: 800;
    color: var(--text-main);
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
}

.timeline-icons {
    display: inline-flex;
    align-items: center;
    gap: 4px;
}

.tl-icon-badge {
    width: 22px;
    height: 22px;
    border-radius: 7px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border: 1px solid transparent;
}

.tl-icon-1 {
    background: #eff6ff;
    color: #1d4ed8;
    border-color: #bfdbfe;
}

.tl-icon-2 {
    background: #fef3c7;
    color: #b45309;
    border-color: #fde68a;
}

.tl-icon-3 {
    background: #ecfdf5;
    color: #059669;
    border-color: #a7f3d0;
}

.detalhe-hero {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 14px 16px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    margin-bottom: 16px;
}

.detalhe-hero-avatar {
    width: 52px;
    height: 52px;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.detalhe-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-bottom: 16px;
}

@media (max-width: 520px) {
    .detalhe-grid {
        grid-template-columns: 1fr;
    }
}

.detalhe-item {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 11px;
    padding: 10px 13px;
}

.detalhe-item-label {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    color: var(--text-muted);
    letter-spacing: 0.3px;
    margin-bottom: 3px;
}

.detalhe-item-val {
    font-size: 0.86rem;
    font-weight: 700;
    color: var(--text-main);
    font-variant-numeric: tabular-nums;
}

.mover-cc-box {
    margin-top: 12px;
    padding: 14px;
    border-radius: 12px;
    background: #eff6ff;
    border: 1.5px solid #93c5fd;
    display: none;
    animation: fadeIn 0.2s ease;
}

.desfazer-motivo-box {
    margin-top: 10px;
    padding: 14px;
    border-radius: 12px;
    background: #fef2f2;
    border: 1.5px solid #fca5a5;
    display: none;
    animation: fadeIn 0.18s ease;
}

.progress-container {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 12px 16px;
    margin-bottom: 18px;
}

.progress-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
}

.progress-step-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--text-secondary);
}

.progress-pct-badge {
    font-size: 0.82rem;
    font-weight: 800;
    color: #059669;
    background: #d1fae5;
    border: 1px solid #6ee7b7;
    padding: 2px 10px;
    border-radius: 999px;
    font-variant-numeric: tabular-nums;
}

.progress-track {
    width: 100%;
    height: 11px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    width: 25%;
    background: linear-gradient(90deg, #10b981 0%, #059669 100%);
    border-radius: 999px;
    transition: width 0.35s cubic-bezier(0.4, 0, 0.2, 1);
}

.single-question-card {
    background: var(--bg-subtle);
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 20px 18px;
}

.single-question-title {
    font-size: 1rem;
    font-weight: 800;
    color: var(--text-main);
    margin-bottom: 16px;
    line-height: 1.4;
}

.choice-cards-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}

.choice-card {
    min-height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 13px 16px;
    background: #ffffff;
    border: 2px solid #cbd5e1;
    border-radius: 12px;
    font-size: 0.92rem;
    font-weight: 700;
    color: var(--text-secondary);
    cursor: pointer;
    transition: border-color 0.16s ease, background-color 0.16s ease, color 0.16s ease, transform 0.15s ease;
}

.choice-card:hover {
    border-color: var(--funfarme-blue);
    background: #eff6ff;
    transform: translateY(-1px);
}

.choice-card input[type="radio"] {
    accent-color: var(--funfarme-blue);
    width: 17px;
    height: 17px;
    cursor: pointer;
}

.choice-card:has(input:checked) {
    border-color: var(--funfarme-blue);
    background: #eff6ff;
    color: var(--funfarme-blue);
    box-shadow: 0 4px 12px rgba(30, 58, 138, 0.12);
}

.sub-question-block {
    margin-top: 18px;
    padding-top: 16px;
    border-top: 1px dashed #cbd5e1;
    display: none;
    animation: fadeIn 0.2s ease;
}

.sub-question-title {
    font-size: 0.92rem;
    font-weight: 700;
    color: var(--funfarme-blue);
    margin-bottom: 12px;
}

.redivisao-detalhes-box {
    margin-top: 16px;
    padding: 16px;
    border-radius: 12px;
    background: #ffffff;
    border: 1.5px solid #93c5fd;
    display: none;
    animation: fadeIn 0.2s ease;
}

.redivisao-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
}

@media (max-width: 520px) {
    .redivisao-grid {
        grid-template-columns: 1fr;
    }
}

.cobertura-box {
    background: #ffffff;
    border: 1.5px solid #93c5fd;
    border-radius: 12px;
    padding: 14px;
    margin-top: 14px;
    display: none;
    animation: fadeIn 0.2s ease;
}

.cobertura-label {
    display: block;
    font-size: 0.84rem;
    font-weight: 700;
    color: var(--funfarme-blue);
    margin-bottom: 8px;
}

.autocomplete-wrap {
    position: relative;
}

.autocomplete-results {
    position: absolute;
    top: calc(100% + 4px);
    left: 0;
    right: 0;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 11px;
    box-shadow: 0 12px 28px rgba(15, 23, 42, 0.16);
    max-height: 220px;
    overflow-y: auto;
    z-index: 120;
    display: none;
}

.autocomplete-item {
    min-height: 42px;
    padding: 10px 12px;
    cursor: pointer;
    border-bottom: 1px solid #f1f5f9;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 3px;
    transition: background-color 0.14s ease;
}

.autocomplete-item:last-child {
    border-bottom: none;
}

.autocomplete-item:hover {
    background: #eff6ff;
}

.autocomplete-item strong {
    font-size: 0.84rem;
    color: var(--text-main);
}

.autocomplete-item span {
    font-size: 0.75rem;
    color: var(--text-muted);
}

.cobridor-selecionado-card {
    margin-top: 10px;
    padding: 10px 12px;
    border-radius: 10px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    display: none;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.cobridor-selecionado-info {
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.cobridor-selecionado-info strong {
    font-size: 0.84rem;
    color: var(--funfarme-blue);
}

.cobridor-selecionado-info span {
    font-size: 0.76rem;
    color: #334155;
    font-weight: 600;
}
```
